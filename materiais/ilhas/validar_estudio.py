"""Verificar o estúdio sem abrir o jogo. Conferir os blocos e cada movimento."""
import json
import math
import struct
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import leveldb
from paisagem import BLOCOS, R
from rodagem import DESVIO, PLANOS, TITULOS, comandos, preparar
from verificar import descodificar


def validar(ficheiro):
    with TemporaryDirectory() as t,ZipFile(ficheiro) as z:
        assert z.testzip() is None
        pasta='behavior_packs/Rodagem/functions/'
        assert json.loads(z.read(pasta+'tick.json'))=={'values':['relogio']}
        funcoes=comandos()
        for f,linhas in funcoes.items():
            assert z.read(pasta+f+'.mcfunction').decode().splitlines()==linhas
        z.extractall(t)
        db=leveldb.LevelDB(t+'/db')
        try:
            for j,k in enumerate(TITULOS):
                m=preparar(k).m
                dx=DESVIO*j
                for x in range(-R,R,16):
                    for z0 in range(-R,R,16):
                        chave=struct.pack('<ii',(x+dx)//16,z0//16)
                        assert db.get(chave+b',')==bytes([42])
                        for y in range(-4,20):
                            sec=chave+b'/'+bytes([y%256])
                            vol=m.v[x+R:x+R+16,z0+R:z0+R+16,64+16*y:80+16*y]
                            if sec in db:
                                assert (descodificar(db.get(sec),y)[0]==vol).all()
                            else:
                                assert not vol.any()
                grelhas={(x+i,z0+u) for x,y,z0,l,h in m.grelhas for i in range(l) for u in range(h)}
                for i in range(len(PLANOS[k])):
                    movimentos=0
                    for linha in funcoes[f'visitas/{k}{i+1}']:
                        ordem=linha.split(' run ')[1].split()
                        if ordem[0]=='tp':
                            movimentos+=1
                            x,y,z0=map(float,ordem[2:5])
                            for xx in (x-.3,x+.3):
                                for zz in (z0-.3,z0+.3):
                                    for h in (.01,.9,1.65):
                                        b=m.v[math.floor(xx)-dx+R,math.floor(zz)+R,math.floor(y+h)+64]
                                        assert BLOCOS[b] in ('air','red_carpet'),linha
                        elif ordem[0]=='setblock':
                            x,y,z0=map(int,ordem[1:4])
                            assert (x-dx,z0) in grelhas
                            assert m.v[x-dx+R,z0+R,y+64]==0
                        elif ordem[0]=='fill':
                            assert k=='agua' and i==1
                            x,y,z0,u,v,w=map(int,ordem[1:7])
                            assert dx-13<=x<=u<=dx-11 and 19<=y<=v<=22 and -8<=z0<=w<=-6
                    assert movimentos==102
                print(k,'— 400 chunks, quatro planos e 408 posições verificados.',flush=True)
        finally:
            db.close()


if __name__=='__main__':
    validar(Path(sys.argv[1]))
