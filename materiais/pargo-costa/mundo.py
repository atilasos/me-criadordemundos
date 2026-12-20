"""Monta um mundo Education com chunks Bedrock v9 e diálogos incorporados."""
import json
import struct
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

import amulet_nbt as n
import leveldb
import numpy as np

from terreno import Cabo, BLOCOS, BASE
from farol import Recinto
from luz import funcoes
from roteiro import CHEGADA, LOCAIS, FALAS

NOME = 'Ponta do Pargo 2.2 | A luz na noite'
FICHEIRO = BASE / 'Ponta-do-Pargo.mcworld'
MODELO = BASE / 'fonte' / 'estrutura.zip'
UUID = '23097c53-558f-4428-9d8b-25c9ca1a7be4'
VERSAO = [2,2,0]
PASTA = 'behavior_packs/CostaPargo/'
NBT = dict(compressed=False, little_endian=True)


@dataclass(frozen=True)
class Edicao:
    nome: str
    ficheiro: Path
    chegada: tuple
    locais: dict
    falas: dict
    etiquetas: list
    pasta: str
    uuid: str
    modulo: str
    versao: list
    descricao: str
    comandos: dict
    icone: Path
    tick: tuple = ()
    rotacoes: tuple = ()


def farol():
    etiquetas = ['costa_'+tag for tag in ('lia','rui','eva','tomas','ines')]
    fun = {'costa/'+k:v for k,v in funcoes().items()}
    fun['costa/inicio'] = ['tp @s 5.5 98 -30.5 8 -7']
    fun['costa/guias'] = ['dialogue change @e[type=npc,tag='+tag+',c=1] '+tag for tag in etiquetas]
    return Edicao(NOME, FICHEIRO, CHEGADA, LOCAIS, FALAS, etiquetas, PASTA, UUID,
                  '97197603-ca49-4c79-9ad9-d3c58824fc9a', VERSAO,
                  'Visita à Ponta da Vigia. Madeira, Portugal.', fun,
                  BASE/'fonte'/'world_icon.jpeg', ('costa/relogio',))


def carregar(buf):
    return n.load(buf,string_decoder=n.utf8_escape_decoder,**NBT).compound


def serializar(tag):
    return n.NamedTag(tag).save_to(string_encoder=n.utf8_escape_encoder,**NBT)


def estado(nome):
    props = n.CompoundTag()
    # O sufixo é local ao desenho. No mundo só se gravam estados nativos.
    nome, _, lado = nome.partition('@')
    if nome.endswith('_stairs'):
        props['upside_down_bit'] = n.ByteTag(0)
        props['weirdo_direction'] = n.IntTag(('E','O','S','N').index(lado))
    elif nome.endswith('standing_sign'):
        props['ground_sign_direction'] = n.IntTag(4*('S','O','N','E').index(lado))
    elif nome == 'iron_chain':
        if lado not in ('x','y','z'):
            raise ValueError((nome,lado))
        props['pillar_axis'] = n.StringTag(lado)
    elif nome == 'water':
        nivel = int(lado or 0)
        if not 0 <= nivel <= 15:
            raise ValueError(nivel)
        props['liquid_depth'] = n.IntTag(nivel)
    elif nome == 'lantern':
        props['hanging'] = n.ByteTag(('', 'suspensa').index(lado))
    elif lado:
        raise ValueError((nome, lado))
    if nome in ('basalt','polished_basalt','deepslate','smooth_quartz',
                'quartz_block','chiseled_quartz_block','quartz_pillar','bamboo_block') or nome.endswith('_log'):
        props['pillar_axis'] = n.StringTag('y')
    if nome.endswith('_slab'):
        props['minecraft:vertical_half'] = n.StringTag('bottom')
    if nome.endswith('_leaves') or nome=='azalea_leaves_flowered':
        props['persistent_bit'] = n.ByteTag(1)
        props['update_bit'] = n.ByteTag(0)
    if nome == 'bedrock':
        props['infiniburn_bit'] = n.ByteTag(0)
    if nome == 'border_block':
        for lado in ['west','east','north','south']:
            props['wall_connection_type_'+lado] = n.StringTag('none')
        props['wall_post_bit'] = n.ByteTag(1)
    return serializar(n.CompoundTag({'name':n.StringTag('minecraft:'+nome),
                                    'states':props, 'version':n.IntTag(18168865)}))


@lru_cache(None)
def padrao(unico):
    # Uma única entrada. Utilizar armazenamento de um bit como no cliente escolar.
    return bytes([2]) + bytes(512) + struct.pack('<i',1) + estado(BLOCOS[unico])


def camada(blocos,paleta):
    minimo = int(blocos.min())
    if minimo == blocos.max():
        return padrao(minimo)
    a = blocos.ravel()
    presentes = np.flatnonzero(np.bincount(a))
    bits = next(b for b in (1,2,3,4,5,6,8) if len(presentes) <= 1<<b)
    por_palavra = 32//bits
    mapa = np.zeros(256,dtype='u1')
    mapa[presentes] = np.arange(len(presentes))
    ids = mapa[a]
    if bits in (1,2,4,8):
        if bits == 1:
            dados = np.packbits(ids,bitorder='little').tobytes()
        else:
            ids = ids.reshape(-1,8//bits)
            dados = np.bitwise_or.reduce(ids << (np.arange(8//bits,dtype='u1')*bits),axis=1).tobytes()
    else:
        pads = (-len(a)) % por_palavra
        ind = np.zeros(len(a)+pads,dtype='<u4')
        ind[:len(a)] = ids
        dados = np.bitwise_or.reduce(ind.reshape(-1,por_palavra) <<
                                     (np.arange(por_palavra,dtype='<u4')*bits),axis=1).tobytes()
    return (bytes([bits*2])+dados+struct.pack('<i',len(presentes))+
            b''.join(paleta[i] for i in presentes))


def terreno(db,m):
    R = m.v.shape[0]//2
    assert R%16 == 0 and m.v.shape == (2*R,2*R,384)
    paleta = [estado(b) for b in BLOCOS]
    for x in range(-R,R,16):
        lote = {}
        for z in range(-R,R,16):
            k = struct.pack('<ii',x//16,z//16)
            a = m.v[R+x:R+x+16,R+z:R+z+16,:]
            # Data3D armazena as alturas pela ordem Z,X, relativas ao fundo (-64).
            alt = 384 - (a[:,:,::-1]!=0).argmax(axis=2)
            biome = 0 if (alt<=64).mean()>.65 else 1
            lote[k+b'+'] = alt.T.astype('<i2').tobytes()+struct.pack('<Bi',1,biome)+b'\xff'*23
            lote[k+b','] = bytes([42])
            lote[k+b'6'] = struct.pack('<i',2)
            lote[k+b'?'] = bytes.fromhex('f91d8eeee138c689')
            lote[k+b'@'] = bytes([0,9])
            lote[k+b'A'] = bytes([0])
            for i in range((int(alt.max())+15)//16):
                parte = a[:,:,16*i:16*i+16]
                if parte.any():
                    y = bytes([(i-4)%256])
                    lote[k+b'/'+y] = bytes([9,1])+y+camada(parte,paleta)
        db.putBatch(lote)


def placas(db, textos):
    """Concatenar as entidades de bloco de cada chunk na chave BlockEntity."""
    def face(texto):
        return n.CompoundTag({'Text':n.StringTag(texto), 'SignTextColor':n.IntTag(-16777216),
                              'IgnoreLighting':n.ByteTag(0), 'PersistFormatting':n.ByteTag(1),
                              'TextOwner':n.StringTag('')})
    lote = {}
    for (x,y,z), (frente,verso) in textos.items():
        placa = n.CompoundTag({'id':n.StringTag('Sign'), 'x':n.IntTag(x), 'y':n.IntTag(y),
                               'z':n.IntTag(z), 'isMovable':n.ByteTag(0), 'IsWaxed':n.ByteTag(1),
                               'FrontText':face(frente), 'BackText':face(verso)})
        chave = struct.pack('<ii',x//16,z//16)+b'1'
        lote[chave] = lote.get(chave,b'')+serializar(placa)
    if lote:
        db.putBatch(lote)


def personagens(modelo,db,ed):
    cenas = []
    origens = ('Lia','Rui','Eva','Lia','Lia')
    variantes = (0,3,6,8,2,4,5,7,1,9)
    if ed.rotacoes and len(ed.rotacoes)!=len(ed.locais):
        raise ValueError('Indique uma rotação para cada personagem.')
    for i,(nome,(x,y,z)) in enumerate(ed.locais.items()):
        ator = carregar(modelo.read('npc/'+origens[i%len(origens)]+'.nbt'))
        chave = struct.pack('>II',1,16+i)
        ator['UniqueID'] = n.LongTag(-(2**32)+16+i)
        ator['internalComponents']['EntityStorageKeyComponent']['StorageKey'] = n.StringTag(chave.decode())
        ator['Pos'] = n.ListTag([n.FloatTag(t) for t in (x+.5,y,z+.5)])
        yaw = ed.rotacoes[i] if ed.rotacoes else (180 if i!=2 else -90)
        ator['Rotation'] = n.ListTag([n.FloatTag(yaw),n.FloatTag(0)])
        cargo, texto, botoes = ed.falas[nome]
        nome_longo = nome+' | '+cargo
        tag = ed.etiquetas[i]
        ator['CustomName'] = n.StringTag(nome)
        ator['RawtextName'] = n.StringTag(nome_longo)
        ator['Tags'] = n.ListTag([n.StringTag(tag)])
        ator['InterativeText'] = n.StringTag(texto)
        ator['Variant'] = n.IntTag(variantes[i%len(variantes)])
        acoes = []
        for bt,cmd in botoes:
            acoes.append(dict(button_name=bt,mode=0,type=1,text='\n'.join(cmd)+'\n',
                              data=[dict(cmd_line=s,cmd_ver=39) for s in cmd]))
        ator['Actions'] = n.StringTag(json.dumps(acoes,ensure_ascii=False,indent=2)+'\n')
        cenas.append(dict(scene_tag=tag,npc_name=nome_longo,text=texto,
                          buttons=[dict(name=bt,commands=cmd) for bt,cmd in botoes]))
        db.put(b'actorprefix'+chave,serializar(ator))
        indice = b'digp'+struct.pack('<ii',x//16,z//16)
        db.put(indice,(db.get(indice) if indice in db else b'')+chave)
    return cenas


def dados_mundo(modelo,ed):
    original = modelo.read('level.dat')
    a = carregar(original[8:])
    # Geração só além da malha escrita. O visitante fica dentro da costa.
    externo = json.loads(str(a['FlatWorldLayers']))
    externo['block_layers'] = [dict(block_name='minecraft:'+b,count=i)
                               for b,i in [('bedrock',1),('stone',30),('water',33)]]
    a['FlatWorldLayers'] = n.StringTag(json.dumps(externo)+'\n')
    a['LevelName'] = n.StringTag(ed.nome)
    for eixo,num in zip('XYZ',ed.chegada):
        a['Spawn'+eixo] = n.IntTag(num)
    for k in ('domobspawning','allowmobs','spawnMobs','allowdestructiveobjects','dofiretick',
              'tntexplodes','pvp','falldamage','drowningdamage','dodaylightcycle','doweathercycle',
              'cloudsave','commandblockoutput','sendcommandfeedback'):
        a[k] = n.ByteTag(0)
    for k in ('immutableWorld','keepinventory','showcoordinates','doimmediaterespawn'):
        a[k] = n.ByteTag(1)
    a['Time'] = n.LongTag(3500)
    a['spawnradius'] = n.IntTag(0)
    a['randomtickspeed'] = n.IntTag(0)
    data = serializar(a)
    return original[:4]+struct.pack('<i',len(data))+data


def pacote(z,cenas,ed):
    def escrever(nome,valor):
        z.writestr(nome,json.dumps(valor,ensure_ascii=False,indent=2))
    info = dict(uuid=ed.uuid,version=ed.versao,name=ed.nome)
    escrever('world_behavior_packs.json',[dict(pack_id=ed.uuid,version=ed.versao)])
    escrever('world_behavior_pack_history.json',dict(packs=[dict(**info,can_be_redownloaded=False)]))
    escrever('world_resource_packs.json',[])
    escrever(ed.pasta+'manifest.json',dict(format_version=2,
             header=dict(**info,min_engine_version=[1,21,0],description=ed.descricao),
             modules=[dict(type='data',uuid=ed.modulo,version=ed.versao)]))
    escrever(ed.pasta+'dialogue/scene.json',{'format_version':'1.20.80','minecraft:npc_dialogue':dict(scenes=cenas)})
    if ed.tick:
        escrever(ed.pasta+'functions/tick.json',{'values':ed.tick})
    for nome, comandos in ed.comandos.items():
        z.writestr(ed.pasta+'functions/'+nome+'.mcfunction','\n'.join(comandos)+'\n')


def gerar(m,ed=None):
    ed = ed or farol()
    with TemporaryDirectory() as pasta, ZipFile(MODELO) as modelo:
        destino = Path(pasta)/'db'
        db = leveldb.LevelDB(str(destino),create_if_missing=True)
        for k in modelo.namelist():
            if k.startswith('npc/') or k=='level.dat':
                continue
            data = modelo.read(k)
            if k=='WorldClocks':
                clock=carregar(data)
                clock['clocks'][0]['Time']=n.IntTag(3500)
                data=serializar(clock)
            db.put(k.encode(),data)
        cenas = personagens(modelo,db,ed)
        terreno(db,m)
        placas(db,getattr(m,'placas',{}))
        db.compact()
        db.close()
        with ZipFile(ed.ficheiro,'w',ZIP_DEFLATED,compresslevel=7) as z:
            z.writestr('level.dat',dados_mundo(modelo,ed))
            z.writestr('levelname.txt',ed.nome.encode())
            pacote(z,cenas,ed)
            for p in sorted(destino.iterdir()):
                if p.name not in ('LOCK','LOG','LOG.old'):
                    z.write(p,'db/'+p.name)
            icon = ed.icone
            if icon.exists():
                z.write(icon,'world_icon.jpeg')
    print(ed.ficheiro, ed.ficheiro.stat().st_size)


if __name__ == '__main__':
    m = Cabo()
    Recinto(m).construir()
    gerar(m)
