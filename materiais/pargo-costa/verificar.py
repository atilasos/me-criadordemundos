"""Abre uma cópia temporária do .mcworld e confronta os blocos com o projeto."""
from collections import Counter, deque
import hashlib
import json
from math import floor
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import amulet_nbt as n
import leveldb
import numpy as np

from mundo import FICHEIRO, NOME, PASTA, UUID, VERSAO, carregar
from roteiro import CHEGADA, LOCAIS, FALAS, MAR, VISTA, OFICINA
from farol import Recinto
from terreno import Cabo, R, BLOCOS


def descodificar(data,y):
    assert data[:3]==bytes([9,1,y%256])
    bits,flag=divmod(data[3],2)
    assert not flag and bits in (1,2,3,4,5,6,8,16)
    npor=32//bits
    tam=(4095//npor+1)*4
    indices=np.frombuffer(data[4:4+tam],'<u4')
    ids=((indices[:,None]>>np.arange(0,npor*bits,bits,dtype='<u4')) & ((1<<bits)-1))
    quantidade=struct.unpack_from('<I',data,4+tam)[0]
    ctx=n.ReadContext()
    palette=n.load_array(data[8+tam:],count=quantidade,compressed=False,
                        little_endian=True,read_context=ctx)
    assert ctx.offset==len(data)-8-tam
    mapa=[]
    for item in palette:
        tag=item.compound
        nome=str(tag['name']).removeprefix('minecraft:')
        assert tag['version'].py_int==18168865
        if nome=='water':
            nivel=tag['states']['liquid_depth'].py_int
            assert 0<=nivel<=15
            if nivel:
                nome+='@'+str(nivel)
        if nome=='lantern' and tag['states']['hanging'].py_int:
            nome+='@suspensa'
        if nome.endswith('_leaves') or nome=='azalea_leaves_flowered':
            assert tag['states']['persistent_bit'].py_int==1
        if nome.endswith('_stairs'):
            assert tag['states']['upside_down_bit'].py_int==0
            nome+='@'+('E','O','S','N')[tag['states']['weirdo_direction'].py_int]
        if nome.endswith('standing_sign'):
            direcao=tag['states']['ground_sign_direction'].py_int
            assert direcao%4==0
            nome+='@'+('S','O','N','E')[direcao//4]
        if nome=='iron_chain':
            nome+='@'+str(tag['states']['pillar_axis'])
        mapa.append(BLOCOS.index(nome))
    return np.array(mapa,dtype='u1')[ids.ravel()[:4096]].reshape(16,16,16),bits


def ler_mapa(db,m):
    R = m.v.shape[0]//2
    bits=Counter()
    for x in range(-R,R,16):
        for z in range(-R,R,16):
            chave=struct.pack('<ii',x//16,z//16)
            assert db.get(chave+b',')==bytes([42])
            assert db.get(chave+b'6')==struct.pack('<I',2)
            dados=db.get(chave+b'+')
            alt=np.frombuffer(dados[:512],'<i2').reshape(16,16).T
            assert len(dados)==540 and dados[512]==1 and dados[517:]==b'\xff'*23
            col=np.zeros((16,16,384),dtype='u1')
            for i in range(24):
                k=chave+b'/'+bytes([(i-4)%256])
                if k in db:
                    camada,b=descodificar(db.get(k),i-4)
                    col[:,:,16*i:16*i+16]=camada
                    bits[b]+=1
            assert np.array_equal(alt,384-(col[:,:,::-1]!=0).argmax(axis=2)),(x,z)
            assert np.array_equal(col,m.v[R+x:R+x+16,R+z:R+z+16,:]),(x,z)
    print(f'{(2*R//16)**2} chunks, {sum(bits.values())} subchunks, {m.v.size} posições verificadas.')


def ler_guias(db,cenas):
    chaves=[k for k in db.keys() if k.startswith(b'actorprefix')]
    assert len(chaves)==len(LOCAIS)==len(cenas)==5
    assert not any(k.startswith((b'~local_player',b'player_')) for k in db.keys())
    vistos=set()
    for chave in chaves:
        a=carregar(db.get(chave))
        assert str(a['identifier'])=='minecraft:npc'
        nome=str(a['CustomName'])
        x,y,z=LOCAIS[nome]
        indice=db.get(b'digp'+struct.pack('<ii',x//16,z//16))
        assert chave[11:] in [indice[i:i+8] for i in range(0,len(indice),8)]
        assert str(a['internalComponents']['EntityStorageKeyComponent']['StorageKey']).encode()==chave[11:]
        assert [v.py_float for v in a['Pos']]==[x+.5,y,z+.5]
        assert a['UniqueID'].py_int not in vistos
        vistos.add(a['UniqueID'].py_int)
        cena=next(c for c in cenas if c['scene_tag']==str(a['Tags'][0]))
        assert cena['text']==str(a['InterativeText'])==FALAS[nome][1]
        acoes=json.loads(str(a['Actions']))
        assert len(acoes)==len(cena['buttons'])==len(FALAS[nome][2])
        for acao,b in zip(acoes,cena['buttons']):
            assert b['name']==acao['button_name']
            assert b['commands']==[c['cmd_line'] for c in acao['data']]==acao['text'].splitlines()
            for cmd in b['commands']:
                if cmd.startswith('/function '):
                    assert cmd in ('/function costa/dia','/function costa/noite')
                    continue
                assert cmd.split()[1]=='@initiator'
                if cmd.startswith('/tellraw '):
                    assert json.loads(cmd.split(' ',2)[2])['rawtext'][0]['text']
    print('Cinco NPCs e 23 botões verificados nos registos de entidades e nos diálogos.')


def destino(cmd):
    return tuple(map(float,cmd.split()[2:5]))


def percursos(m):
    def nome(x,y,z):
        return BLOCOS[m.v[x+R,z+R,y+64]]

    def livre(x,y,z):
        return nome(x,y,z) in ('air','red_carpet','cyan_carpet','short_grass','fern')

    def apoio(x,y,z):
        base=nome(x,y-1,z)
        return (not livre(x,y-1,z) and base not in ('water','iron_bars','glass_pane')
                and not base.endswith('_fence') and livre(x,y,z) and livre(x,y+1,z))

    chegadas={tuple(map(floor,destino(cmd))) for _,_,botoes in FALAS.values()
              for _,cmds in botoes for cmd in cmds if cmd.startswith('/tp ')}
    pontos=chegadas | set(LOCAIS.values()) | {CHEGADA}
    for pos in pontos:
        assert apoio(*pos),pos
    # Verifica ligações ortogonais com desnível máximo de um bloco e dois blocos livres.
    def alcance(origem):
        fila=deque([origem])
        visto={origem}
        while fila:
            x,y,z=fila.popleft()
            for dx,dz in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=x+dx,z+dz
                if not (-136<=a<=125 and -60<=b<=30):
                    continue
                for v in [y,y-1,y+1]:
                    pos=(a,v,b)
                    if pos in visto or not apoio(*pos):
                        continue
                    if not livre(x,max(y,v)+1,z) or not livre(a,max(y,v)+1,b):
                        continue
                    visto.add(pos)
                    fila.append(pos)
        return visto

    terra=alcance(CHEGADA)
    barco=alcance(LOCAIS['Tomás'])
    assert not pontos-terra-barco, pontos-terra-barco
    assert tuple(map(floor,destino(MAR))) in barco and tuple(map(floor,destino(VISTA))) in terra
    assert {(0,98,1),(4,104,0),(75,102,-27),(118,113,-33)}<=terra
    for x,z,w,d,b in [(36,5,4,3,'gold_block'),(47,5,6,2,'diamond_block'),
                      (35,13,8,6,'allow'),(46,13,8,6,'allow')]:
        for i in range(x,x+w):
            for j in range(z,z+d):
                assert (i,100,j) in terra
                assert nome(i,98 if b=='allow' else 99,j)==b
    print('Apoios e acessos das personagens, da torre, do terraço, do túnel e das duas oficinas verificados.')

    def desimpedida(inicio,fim):
        pontos=np.linspace(inicio,fim,3000,endpoint=False)
        p=np.floor(pontos).astype(int)
        for x,y,z in np.unique(p,axis=0):
            if nome(x,y,z).endswith('_slab'):
                assert np.min(pontos[np.all(p==(x,y,z),axis=1),1])>=y+.50
            else:
                assert livre(x,y,z) or nome(x,y,z) in ('glass_pane','white_stained_glass'),(x,y,z,nome(x,y,z))
    olho=np.array(destino(MAR))+[0,1.62,0]
    desimpedida(olho,(-2.01,113.95,.9))
    desimpedida(olho,(-2.01,114.95,.5))
    assert nome(-2,113,0)=='white_stained_glass' and nome(-2,114,0)=='red_concrete'
    desimpedida(np.array(destino(VISTA))+[0,1.62,0],(-128,10.99,-43))
    assert nome(-128,10,-43)=='sea_lantern' and nome(-1,112,0)=='sea_lantern'
    assert nome(-140,-1,-50)=='water'
    for b in ('diamond_block','gold_block'):
        pontos=np.argwhere(m.v[:,:,163]==BLOCOS.index(b))
        assert len(pontos)==12
        for i,j in pontos:
            desimpedida(np.array(destino(OFICINA))+[0,1.62,0],(i-R+.5,100.001,j-R+.5))
    print('Os 24 centros dos quadrados dos pisos estão à vista a partir do patamar.')
    print('Linhas de visão do convés à vidraça e à cúpula e do miradouro à luz do barco verificadas.')


def verificar_sinal(z,m,cenas):
    """Confere os comandos empacotados e simula três voltas ao contador de ticks."""
    import re
    pasta=PASTA+'functions/'
    nomes={p[len(pasta):-len('.mcfunction')]:z.read(p).decode().splitlines()
           for p in z.namelist() if p.startswith(pasta) and p.endswith('.mcfunction')}
    assert json.loads(z.read(pasta+'tick.json'))=={'values':['costa/relogio']}
    assert nomes['costa/relogio']==['execute if entity @a[tag=turno_pargo] run function costa/passo']
    assert 'time set 18000' in nomes['costa/noite'] and 'time set 3500' in nomes['costa/dia']
    assert 'tag @a add turno_pargo' in nomes['costa/noite']
    assert 'tag @a remove turno_pargo' in nomes['costa/repor']
    assert 'tickingarea add -16 0 -16 15 0 15 pargo_lanterna true' in nomes['costa/preparar_luz']
    assert 'tickingarea remove pargo_lanterna' in nomes['costa/repor']
    for cmd in [s for c in cenas for b in c['buttons'] for s in b['commands']]+[
            s for lista in nomes.values() for s in lista]:
        if 'function ' in cmd:
            assert cmd.split('function ')[-1] in nomes,cmd

    passo=nomes['costa/passo']
    assert passo[0]=='scoreboard players add Pargo pargo_foco 1'
    assert passo[1]=='execute if score Pargo pargo_foco matches 401.. run scoreboard players set Pargo pargo_foco 1'
    tabela={}
    for linha in passo[2:]:
        r=re.fullmatch(r'execute if score Pargo pargo_foco matches (\d+) run function costa/(clarao|eclipse)',linha)
        assert r,linha
        tempo=int(r[1])
        assert tempo not in tabela
        tabela[tempo]=r[2]
    assert len(tabela)==6
    rotina=nomes['costa/noite']
    relogio=int(next(s.split()[-1] for s in rotina if s.startswith('scoreboard players set Pargo pargo_foco ')))
    assert relogio==-40 and rotina[-1]=='function costa/eclipse'
    estado='eclipse'
    for instante in range(-40,1200):
        relogio+=1
        if relogio>=401:
            relogio=1
        estado=tabela.get(relogio,estado)
        fase=instante%400
        esperado=instante>=0 and (fase<10 or 66<=fase<76 or 132<=fase<142)
        assert (estado=='clarao')==esperado,(instante,estado)

    # Aplicar os comandos sobre a zona da lanterna e exigir a reposição exata.
    area=m.v[R-3:R+4,R-3:R+4,174:179]
    original=area.copy()
    for estado in ['eclipse','clarao','eclipse','clarao','repor']:
        for linha in nomes['costa/'+estado]:
            if linha.startswith('fill '):
                _,*coords,material=linha.split()
                x,y,z0,u,v,w=map(int,coords)
                assert -2<=x<=u<=2 and 111<=y<=v<=113 and -2<=z0<=w<=2
                m.caixa((x,y,z0),(u,v,w),material)
        assert (area==BLOCOS.index('sea_lantern')).sum()=={'eclipse':0,'clarao':33,'repor':9}[estado]
    assert np.array_equal(area,original)
    print('Três ciclos de 400 ticks, seis transições por ciclo. Reposição diurna integral.')



def verificar():
    m=Cabo()
    Recinto(m).construir()
    with TemporaryDirectory() as t, ZipFile(FICHEIRO) as z:
        assert z.testzip() is None
        dados=z.read('level.dat')
        assert len(dados)-8==struct.unpack_from('<I',dados,4)[0]
        a=carregar(dados[8:])
        assert str(a['LevelName'])==NOME==z.read('levelname.txt').decode()
        assert tuple(a['Spawn'+i].py_int for i in 'XYZ')==CHEGADA
        assert not str(a['EducationOid']) and a['immutableWorld'].py_int==1
        assert not a['falldamage'].py_int and not a['drowningdamage'].py_int
        manifest=json.loads(z.read(PASTA+'manifest.json'))
        assert manifest['header']['uuid']==UUID and manifest['header']['version']==VERSAO
        assert json.loads(z.read('world_behavior_packs.json'))==[{'pack_id':UUID,'version':VERSAO}]
        cenas=json.loads(z.read(PASTA+'dialogue/scene.json'))['minecraft:npc_dialogue']['scenes']
        verificar_sinal(z,m,cenas)
        z.extractall(t)
        db=leveldb.LevelDB(str(Path(t)/'db'))
        try:
            ler_guias(db,cenas)
            ler_mapa(db,m)
        finally:
            db.close()
    percursos(m)
    print('SHA-256',hashlib.sha256(FICHEIRO.read_bytes()).hexdigest())


if __name__=='__main__':
    verificar()
