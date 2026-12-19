"""Mundo descartável para gravar sequências em primeira pessoa no cliente Education.

Cada cenário usa os chunks da atividade. Só se alteram os índices horizontais,
os identificadores das entidades e o pacote de comandos da cópia de filmagem.
"""
import struct
import sys
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import NAMESPACE_URL, uuid5
from zipfile import ZIP_DEFLATED, ZipFile

import leveldb
import amulet_nbt as n

from missoes import BASE, TITULOS, preparar
from mundo import carregar, serializar, pacote

# Posição dos pés, orientação horizontal e inclinação. As três últimas entradas
# de uma ação são as coordenadas do bloco tocado, em coordenadas do mundo local.
PLANOS={
 'funchal':[
    ((31.5,8,4.5,91,9),(16.7,8,4.5,101,-8),'compass'),
    ((-3.5,8,6.6,180,-9),(-3.5,8,-5.7,180,-32),'paper'),
    ((-28.5,16.3,22.5,-23,14),(-39.5,16.3,22.5,22,10),'compass'),
    ((36.4,8,30.2,175,29),(37.4,8,29.9,184,22),'polished_basalt')],
 'agua':[
    ((-45.5,25,-2.3,-86,9),(-29,22,-2.3,-88,7),'compass'),
    ((-17,21.6,-2.5,-131,24),(-13.3,21.3,-3,-160,25),'wooden_axe'),
    ((3.5,21,1.1,-46,30),(15.5,20,1.1,11,26),'wheat'),
    ((63.6,8,12.5,146,11),(57.1,8,8.2,204,21),'bucket')],
 'cidade':[
    ((-13,8,-16.3,90,3),(-26.5,8,-16.3,118,0),'emerald'),
    ((-41,8,-19.2,-138,1),(-32,8,-19.2,-216,3),'emerald'),
    ((17.4,9,-20.4,-148,34),(25.8,9,-20.4,-216,29),'stick'),
    ((22.7,8,27.7,174,31),(23.1,8,27.1,189,25),'yellow_wool')],
 'viagem':[
    ((11.9,6.6,-2.8,64,26),(8.8,6.4,.4,93,39),'compass'),
    ((49.5,4,-19.5,185,3),(49.5,4,-33.5,177,-5),'compass'),
    ((-58.6,11,55,141,-2),(-67,9,51,172,-14),'paper'),
    ((-52.5,8,42,183,32),(-52,8,41.4,173,23),'light_blue_wool')],
 'oficinas':[
    ((-3,8,.5,90,3),(-20,8,.5,87,-3),'book'),
    ((-31.4,8,.5,88,40),(-32.8,8,.5,92,25),'oak_planks'),
    ((29,10,7.6,-120,25),(35.5,11,7.6,-165,45),'book'),
    ((.5,8,7,.5,-2),(.5,8,18.3,-2,-7),'writable_book')],
}
# Só os primeiros gestos, sem revelar o resultado da atividade.
PECAS={
 'funchal':(3,[(35,8,26),(35,9,26),(38,8,26),(38,9,26)]),
 'cidade':(3,[(21,8,24),(22,8,24),(23,8,24),(23,8,23)]),
 'viagem':(3,[(-54,8,38),(-53,8,38),(-52,8,38),(-52,9,38)]),
 'oficinas':(1,[(-34,7,0),(-35,7,0),(-36,7,0),(-36,7,1)]),
}
DURACAO=132
PAUSA=48
INICIO=110
MUNDO=len(PLANOS['agua'])*DURACAO+PAUSA
DESVIO=640


def posicao(k,i,t):
    p,q,_=PLANOS[k][i]
    u=t*.65+.35*t*t*(3-2*t)
    x,y,z,yaw,pitch=[a*(1-u)+b*u for a,b in zip(p,q)]
    if k=='agua' and i==0:
        y=17-x/6+1.1
    return (x,y,z,yaw,pitch)


def comandos():
    fun={'relogio':['execute if entity @a[tag=em_cena] run function passo'],
         'parar':['tag @a remove em_cena','title @a clear']}
    passo=['scoreboard players add Cena rolo 1']
    entrada=['gamerule showcoordinates false','gamerule sendcommandfeedback false',
             'scoreboard objectives add rolo dummy','tag @a add em_cena']
    fun['rodar']=entrada+[f'scoreboard players set Cena rolo {-INICIO}']
    for j,k in enumerate(PLANOS):
        dx=DESVIO*j
        fun[k]=entrada+[f'scoreboard players set Cena rolo {j*MUNDO}']
        for i,(_,_,objeto) in enumerate(PLANOS[k]):
            def movimento(t):
                x,y,z,yaw,pitch=posicao(k,i,t)
                return f'tp @a {x+dx:.3f} {y:.3f} {z:.3f} {yaw:.2f} {pitch:.2f}'

            def marcar(t,*linhas):
                plano.extend(f'execute if score Cena rolo matches {base+t} run {linha}' for linha in linhas)

            base=j*MUNDO+i*DURACAO
            plano=[]
            nome=f'visitas/{k}{i+1}'
            passo.append(f'execute if score Cena rolo matches {base+1}..{base+DURACAO} run function {nome}')
            marcar(1,movimento(0),f'replaceitem entity @a slot.hotbar 0 {objeto} 1')
            for n_passo in range(101):
                marcar(23+n_passo,movimento(n_passo/100))
            if k in PECAS and i==PECAS[k][0]:
                for tempo,(x,y,z) in zip((45,62,81,98),PECAS[k][1]):
                    marcar(14,f'setblock {x+dx} {y} {z} air')
                    marcar(tempo,f'setblock {x+dx} {y} {z} {objeto}')
            if k=='agua' and i==1:
                for t,b in ((14,'dark_oak_planks'),(69,'air')):
                    marcar(t,f'fill {dx-12} 19 -8 {dx-12} 22 -6 {b}')
                for x,y in [(-13,20),(-11,19)]:
                    marcar(14,f'fill {dx+x} {y} -8 {dx+x} {y} -6 dark_prismarine')
                    marcar(70,f'fill {dx+x} {y} -8 {dx+x} {y} -6 water')
                marcar(70,f'fill {dx-12} 19 -8 {dx-12} 19 -6 water')
            if k=='cidade' and i==1:
                marcar(57,'replaceitem entity @a slot.hotbar 0 melon_slice 1')
                marcar(94,'replaceitem entity @a slot.hotbar 0 bread 1')
            fun[nome]=plano
    fim=MUNDO*len(PLANOS)-PAUSA+1
    passo.extend([f'execute if score Cena rolo matches {fim} run title @a title Fim',
                  f'execute if score Cena rolo matches {fim}.. run tag @a remove em_cena'])
    fun['passo']=passo
    return fun


def copiar(destino,k,j):
    dx=DESVIO*j
    def mudar(chave):
        return struct.pack('<i',struct.unpack('<i',chave[:4])[0]+dx//16)+chave[4:]

    with TemporaryDirectory() as t, ZipFile(BASE/k/(k+'.mcworld')) as z:
        z.extractall(t)
        db=leveldb.LevelDB(t+'/db')
        lote={}
        try:
            atores={}
            for chave in db.keys():
                if chave.startswith(b'actorprefix'):
                    atores[chave[11:]]=struct.pack('>II',1,16+len(atores)+5*j)
            assert len(atores)==5
            for chave,dado in db.items():
                if chave.startswith(b'actorprefix'):
                    ent=carregar(dado)
                    id_novo=atores[chave[11:]]
                    ent['UniqueID']=n.LongTag(-2**32+struct.unpack('>II',id_novo)[1])
                    ent['internalComponents']['EntityStorageKeyComponent']['StorageKey']=n.StringTag(id_novo.decode())
                    ent['Pos'][0]=n.FloatTag(ent['Pos'][0].py_float+dx)
                    ent['Actions']=n.StringTag('[]')
                    ent['InterativeText']=n.StringTag('')
                    lote[b'actorprefix'+id_novo]=serializar(ent)
                elif chave.startswith(b'digp'):
                    lote[b'digp'+mudar(chave[4:])]=b''.join(atores[dado[i:i+8]] for i in range(0,len(dado),8))
                elif len(chave) in (9,10) and chave!=b'WorldClocks':
                    lote[mudar(chave)]=dado
                elif not j:
                    lote[chave]=dado
        finally:
            db.close()
        destino.putBatch(lote)
        if not j:
            return z.read('level.dat')


def rodagem(ficheiro):
    assert ficheiro.suffix=='.mcworld' and ficheiro.resolve() not in [BASE/k/(k+'.mcworld') for k in TITULOS]
    nome='Madeira | Estúdio de filmagem'
    ed=replace(preparar('funchal').construir(),nome=nome,comandos=comandos(),tick=('relogio',),
               pasta='behavior_packs/Rodagem/',uuid=str(uuid5(NAMESPACE_URL,'madeira-cinema-1')),
               modulo=str(uuid5(NAMESPACE_URL,'madeira-cinema-cenas-1')),descricao='Cópia de filmagem para cinco visitas')
    with TemporaryDirectory() as t:
        raiz=Path(t)/'db'
        db=leveldb.LevelDB(str(raiz),create_if_missing=True)
        try:
            for j,k in enumerate(TITULOS):
                dados=copiar(db,k,j)
                if j==0:
                    cabecalho=dados[:4]
                    nivel=carregar(dados[8:])
            assert sum(k.startswith(b'actorprefix') for k in db.keys())==25
            assert sum(len(k)==9 and k.endswith(b',') for k in db.keys())==2000
            db.compact()
        finally:
            db.close()
        nivel['LevelName']=n.StringTag(nome)
        nivel['showcoordinates']=n.ByteTag(0)
        data=serializar(nivel)
        with ZipFile(ficheiro,'w',ZIP_DEFLATED,compresslevel=5) as z:
            z.writestr('level.dat',cabecalho+struct.pack('<i',len(data))+data)
            z.writestr('levelname.txt',nome)
            pacote(z,[],ed)
            for p in sorted(raiz.iterdir()):
                if p.name not in ('LOCK','LOG','LOG.old'):
                    z.write(p,'db/'+p.name)
    print(ficheiro,ficheiro.stat().st_size)


if __name__=='__main__':
    rodagem(Path(sys.argv[1]))
