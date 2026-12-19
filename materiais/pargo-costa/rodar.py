"""Preparar uma cópia do Farol para filmar em primeira pessoa no Education."""
from dataclasses import replace
from math import floor
from pathlib import Path
import struct
import sys
from uuid import uuid5, NAMESPACE_URL
from zipfile import ZipFile, ZIP_DEFLATED

import amulet_nbt as n

from mundo import FICHEIRO, carregar, farol, pacote, serializar
from terreno import Cabo, R, BLOCOS
from farol import Recinto

# Pés do jogador, azimute e inclinação. O cenário e a luz são os da atividade.
PLANOS = [
    ('lia', (7.5,98,-35, 18,-12), (5.4,98,-29.4, 17,3), 'compass'),
    ('torre', (-10,98,-18, -38,-17), (-10,98,-5, -63,-39), 'compass'),
    ('miradouro', (-24.1,93,-2.5, 107,12), (-25.65,93,-2.5, 124,51), 'paper'),
    ('oficina', (39.5,100,10.6, 1,29), (38.1,100,11.4, -26,26), 'red_wool'),
    ('barco', (-127.5,2,-49.8, -99,4), (-127.5,2,-47.6, -68,-23), 'compass'),
    ('vigia', (-127.5,2,-48.5, -79,-15), (-127.5,2,-48.5, -68,-22), 'clock'),
    ('lanterna', (-10,98,-7, -53,-42), (-10,98,4, -108,-45), 'clock'),
]
PECAS = [(38,100,14), (39,100,14), (40,100,14)]
PASSOS = 160
ESPERA = 110


def posicao(i, t):
    _, inicio, fim, _ = PLANOS[i]
    u = min(1, max(0, (t-20)/(83 if i == 5 else 130)))
    u = u*.45 + .55*u*u*(3-2*u)
    return tuple(a+(b-a)*u for a,b in zip(inicio, fim))


def comandos():
    fun = farol().comandos.copy()
    fun['rodar'] = ['gamerule showcoordinates false', 'gamerule sendcommandfeedback false',
                    'function costa/dia', 'scoreboard objectives add rolo dummy',
                    f'scoreboard players set Cena rolo {-ESPERA}', 'tag @a add filmar']
    fun['parar'] = ['tag @a remove filmar', 'function costa/dia', 'title @a clear']
    fun['motor'] = ['execute if entity @a[tag=filmar] run function passo']
    passo = ['scoreboard players add Cena rolo 1']
    for i, (nome, _, _, objeto) in enumerate(PLANOS):
        base = PASSOS*i
        passo.append(f'execute if score Cena rolo matches {base+1}..{base+PASSOS} run function planos/{nome}')
        plano = []
        def acao(t, linha):
            plano.append(f'execute if score Cena rolo matches {base+t} run {linha}')
        acao(1, f'replaceitem entity @a slot.hotbar 0 {objeto} 1')
        for t in (1, *range(20,151)):
            acao(t, 'tp @a '+' '.join(f'{v:.3f}' for v in posicao(i,t)))
        if nome == 'oficina':
            for t, (x,y,z) in zip((50,79,106),PECAS):
                acao(13, f'setblock {x} {y} {z} air')
                acao(t, f'setblock {x} {y} {z} {objeto}')
        if nome in ('vigia','lanterna'):
            acao(1,'function costa/noite')
        fun['planos/'+nome] = plano
    fim = PASSOS*len(PLANOS)+1
    passo.extend(f'execute if score Cena rolo matches {fim} run '+cmd for cmd in
                 ('function costa/dia','title @a title Fim','tag @a remove filmar'))
    fun['passo'] = passo
    return fun


def verificar():
    m = Cabo()
    Recinto(m).construir()
    for i in range(len(PLANOS)):
        for t in range(1,PASSOS+1):
            x,y,z,*_ = posicao(i,t)
            for dx in (-.3,.3):
                for dz in (-.3,.3):
                    a,b = floor(x+dx)+R,floor(z+dz)+R
                    assert not m.v[a,b,int(y)+64:int(y)+66].any(), (i,t,x,y,z)
            assert m.v[floor(x)+R,floor(z)+R,int(y)+63], (i,t,x,y,z)
    for x,y,z in PECAS:
        assert not m.v[x+R,z+R,y+64] and BLOCOS[m.v[x+R,z+R,y+62]] == 'allow'


def preparar(destino):
    if destino.resolve() == FICHEIRO.resolve() or destino.suffix != '.mcworld':
        raise ValueError('Escolha outro ficheiro .mcworld para a filmagem.')
    verificar()
    ed = replace(farol(), nome='Pargo | Estúdio de filmagem', ficheiro=destino,
                 pasta='behavior_packs/EstudioPargo/', comandos=comandos(),
                 uuid=str(uuid5(NAMESPACE_URL,'pargo-estudio')),
                 modulo=str(uuid5(NAMESPACE_URL,'pargo-planos')),
                 tick=('costa/relogio','motor'), descricao='Sete planos do farol')
    with ZipFile(FICHEIRO) as fonte, ZipFile(destino,'w',ZIP_DEFLATED) as z:
        for item in fonte.namelist():
            if item.startswith('db/') or item == 'world_icon.jpeg':
                z.writestr(item,fonte.read(item))
        cab = fonte.read('level.dat')
        nivel = carregar(cab[8:])
        nivel['LevelName'] = n.StringTag(ed.nome)
        nivel['showcoordinates'] = n.ByteTag(0)
        data = serializar(nivel)
        z.writestr('level.dat',cab[:4]+struct.pack('<i',len(data))+data)
        z.writestr('levelname.txt',ed.nome)
        pacote(z,[],ed)


if __name__ == '__main__':
    preparar(Path(sys.argv[1]))
