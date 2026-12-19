"""Confere a edição publicada, com o leitor de chunks independente do gerador."""
from collections import deque
import json
import math
import struct
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import leveldb
import numpy as np

from missoes import preparar, TITULOS
from paisagem import BLOCOS, R
from mundo import carregar
from verificar import ler_mapa


def percursos(a):
    v=a.m.v

    def livre(x,y,z):
        return BLOCOS[v[x+R,z+R,y+64]] in ('air','red_carpet')

    def apoio(x,y,z):
        piso=BLOCOS[v[x+R,z+R,y+63]]
        return (piso not in ('air','water','iron_bars','spruce_fence','red_carpet')
                and livre(x,y,z) and livre(x,y+1,z))

    metas=set(a.locais.values())|{p[:3] for p in a.destinos.values()}
    for p in metas:
        assert apoio(*p),p
    for x,y,z,l,f in a.m.grelhas:
        ponte=a.tema=='oficinas' and x==-39
        for i in range(x,x+l):
            for j in range(z,z+f):
                assert BLOCOS[v[i+R,j+R,y+64-(3 if ponte else 2)]]=='allow'
                assert livre(i,y,j) and livre(i,y+1,j),(i,y,j)
    # O barco e as duas ilhas estão separados pelo oceano. Cada paragem tem
    # de permitir ir a pé até ao respetivo guia e regressar ao ponto de chegada.
    por_visitar=metas.copy()
    componentes=[]
    while por_visitar:
        inicio=next(iter(por_visitar))
        grupo={inicio}
        fila=deque([inicio])
        while fila:
            x,y,z=fila.popleft()
            for dx,dz in ((1,0),(-1,0),(0,1),(0,-1)):
                i,j=x+dx,z+dz
                if abs(i)>90 or abs(j)>78:
                    continue
                for altura in (y,y-1,y+1):
                    p=(i,altura,j)
                    if p in grupo or not apoio(*p):
                        continue
                    if not livre(x,max(altura,y)+1,z) or not livre(i,max(altura,y)+1,j):
                        continue
                    grupo.add(p)
                    fila.append(p)
        componentes.append(grupo & metas)
        por_visitar-=grupo
    for nome,p in a.locais.items():
        assert any(p in g and a.destinos[nome][:3] in g for g in componentes),nome
    if a.tema!='viagem':
        assert len(componentes)==1,componentes
    print(f'{len(metas)} pontos seguros, {len(componentes)} zonas ligadas a pé.')


def guias(a,db,ed,cenas):
    chaves=[k for k in db.keys() if k.startswith(b'actorprefix')]
    assert len(chaves)==len(cenas)==len(a.locais)==5
    assert not any(k.startswith((b'~local_player',b'player_')) for k in db.keys())
    vistos=set()
    rede={nome:set() for nome in a.locais}
    destinos={p[:3]:nome for nome,p in a.destinos.items()}
    for k in chaves:
        reg=carregar(db.get(k))
        pessoa=str(reg['CustomName'])
        x,y,z=ed.locais[pessoa]
        assert [p.py_float for p in reg['Pos']]==[x+.5,y,z+.5]
        assert str(reg['identifier'])=='minecraft:npc'
        tag=str(reg['Tags'][0])
        assert tag==ed.etiquetas[list(ed.locais).index(pessoa)]
        assert tag not in vistos
        vistos.add(tag)
        assert k[11:] in db.get(b'digp'+struct.pack('<ii',x//16,z//16))
        cena=next(c for c in cenas if c['scene_tag']==tag)
        assert cena['text']==str(reg['InterativeText'])==ed.falas[pessoa][1]
        acoes=json.loads(str(reg['Actions']))
        assert len(acoes)==len(cena['buttons'])==len(ed.falas[pessoa][2])
        for cmd,b,original in zip(acoes,cena['buttons'],ed.falas[pessoa][2]):
            assert b['name']==cmd['button_name']==original[0]
            assert b['commands']==[t['cmd_line'] for t in cmd['data']]==original[1]
            for linha in b['commands']:
                verbo,alvo,*args=linha.split()
                if verbo=='/function':
                    assert alvo in ed.comandos
                    continue
                assert alvo=='@initiator' and verbo in ('/tp','/title','/tellraw')
                if verbo=='/tp':
                    ponto=tuple(math.floor(float(f)) for f in args[:3])
                    rede[pessoa].add(destinos[ponto])
                elif verbo=='/tellraw':
                    assert json.loads(linha.split(' ',2)[2])['rawtext'][0]['text']
    for origem in rede:
        alcance={origem}
        for _ in rede:
            alcance=alcance.union(*(rede[n] for n in alcance))
        assert alcance==set(rede),origem
    print(len(vistos),'guias,', sum(len(c['buttons']) for c in cenas),'botões e rotas de ida e volta.')


def efeitos(a):
    alteracoes={}
    for comandos in a.partilhadas.values():
        for cmd in comandos:
            op,*args,bloco=cmd.split()
            assert op in ('fill','setblock')
            x,y,z,u,v,w=map(int,args if op=='fill' else args*2)
            for i in range(x,u+1):
                for j in range(y,v+1):
                    for k in range(z,w+1):
                        assert abs(i)<R and abs(k)<R and -64<=j<320
                        alteracoes[i,j,k]=bloco
    for (x,y,z),estado in alteracoes.items():
        assert BLOCOS[a.m.v[x+R,z+R,y+64]]==estado,(x,y,z,estado)
    if a.tema=='cidade':
        assert 1000-(2*240+135+190)==195
        assert sum((a.m.v[:,:,71]==BLOCOS.index(b)).sum() for b in ('lime_concrete','green_concrete'))==48
    if a.tema=='agua':
        assert len(a.partilhadas['regar'])==2+4+6==12


def testar(k):
    a=preparar(k)
    ed=a.construir()
    print(ed.nome,flush=True)
    percursos(a)
    efeitos(a)
    with TemporaryDirectory() as tmp,ZipFile(ed.ficheiro) as z:
        assert z.testzip() is None
        dados=carregar(z.read('level.dat')[8:])
        assert str(dados['LevelName'])==ed.nome and not str(dados['EducationOid'])
        assert tuple(dados['Spawn'+e].py_int for e in 'XYZ')==ed.chegada
        assert dados['immutableWorld'].py_int==1
        assert z.read('world_icon.jpeg')==ed.icone.read_bytes()
        manifest=json.loads(z.read(ed.pasta+'manifest.json'))
        assert manifest['header']['uuid']==ed.uuid
        assert manifest['modules'][0]['uuid']==ed.modulo
        assert json.loads(z.read('world_behavior_packs.json'))==[{'pack_id':ed.uuid,'version':ed.versao}]
        cenas=json.loads(z.read(ed.pasta+'dialogue/scene.json'))['minecraft:npc_dialogue']['scenes']
        for f,comandos in ed.comandos.items():
            assert z.read(ed.pasta+'functions/'+f+'.mcfunction').decode().splitlines()==comandos
        z.extractall(tmp)
        db=leveldb.LevelDB(str(Path(tmp)/'db'))
        try:
            guias(a,db,ed,cenas)
            ler_mapa(db,a.m)
        finally:
            db.close()
    return ed.uuid,ed.modulo


if __name__=='__main__':
    nomes=sys.argv[1:] or list(TITULOS)
    ids=[u for k in nomes for u in testar(k)]
    assert len(set(ids))==2*len(nomes)
