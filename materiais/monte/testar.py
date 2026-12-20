"""Reabrir o arquivo final, descodificar os blocos e simular o passaporte por jogador."""

import argparse
import hashlib
import json
import math
import re
import struct
from collections import Counter
from dataclasses import replace
from itertools import permutations
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import amulet_nbt as n
import leveldb
import numpy as np
from encosta import AR, BLOCOS, FLOR, LIMITE, R
from montar import construir
from mundo import carregar, estado, gerar
from percursos import apoio, verificar
from PIL import Image
from verificar import ler_mapa
from visita import CARIMBOS, FICHEIRO, LOCAIS, PASTA, edicao


def paleta(ficheiro):
    """Confrontar cada par nome/estados com o catálogo Bedrock 1.26.30."""
    catalogo = json.loads(ficheiro.read_text(encoding='utf-8'))

    def assinatura(item):
        return (
            item['name'],
            item['version'],
            tuple(sorted((k, v['type'], v['value']) for k, v in item['states'].items())),
        )

    validos = {assinatura(item) for item in catalogo}
    for bloco in BLOCOS:
        tag = carregar(estado(bloco))
        valores = {
            k: {'type': type(v).__name__.lower().removesuffix('tag'), 'value': v.py_data}
            for k, v in tag['states'].items()
        }
        atual = assinatura(
            {
                'name': str(tag['name']).removeprefix('minecraft:'),
                'version': tag['version'].py_int,
                'states': valores,
            }
        )
        assert atual in validos, (bloco, atual)
    print(len(BLOCOS), 'combinações de blocos e estados reconhecidas pelo catálogo Bedrock.')


def suportes(m):
    """A água de cada degrau do ribeiro descarrega no leito seguinte."""
    plantas = {*FLOR, 'fern', 'short_grass', 'azalea', 'flowering_azalea'}
    relevante = np.array(
        [b.startswith(('water', 'lantern')) or b in plantas | {'gravel', 'sand'} for b in BLOCOS]
    )
    total = Counter()
    for i in range(0, len(m.v), 32):
        for u, w, v in zip(*np.where(relevante[m.v[i : i + 32]]), strict=True):
            x, y, z = p = int(u + i - R), int(v - 64), int(w - R)
            nome = m.b(*p)
            total[nome] += 1
            base = m.b(x, y - 1, z)
            if nome in plantas:
                assert base in ('grass_block', 'moss_block'), (p, nome, base)
            elif nome == 'lantern@suspensa':
                assert m.b(x, y + 1, z) == 'gold_block', p
            elif nome == 'water':
                assert base != AR, p
                for a, b in ((x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1)):
                    if m.b(a, y, b) == AR:
                        assert m.b(a, y - 1, b) == 'water', p
            elif nome in ('water@1', 'water@8'):
                assert m.b(x, y - 1, z) in ('water@8', 'water'), p
            else:
                assert base != AR and not base.startswith('water'), (p, nome, base)
    assert total['water@1'] == 3 and total['water@8'] == 21
    print(sum(total.values()), 'apoios e posições de água verificados.')


def placas(m, db):
    grupos = Counter(struct.pack('<ii', x // 16, z // 16) + b'1' for x, _, z in m.placas)
    chaves_db = list(db.keys())
    chaves = {k for k in chaves_db if len(k) == 9 and k[-1:] == b'1'}
    assert chaves == set(grupos)
    textos = {}
    for chave, conta in grupos.items():
        buf = db.get(chave)
        ctx = n.ReadContext()
        registos = n.load_array(buf, count=conta, compressed=False, little_endian=True, read_context=ctx)
        assert ctx.offset == len(buf)
        for registo in registos:
            a = registo.compound
            assert str(a['id']) == 'Sign' and a['IsWaxed'].py_int == 1
            x, y, z = ponto = tuple(a[k].py_int for k in 'xyz')
            assert struct.pack('<ii', x // 16, z // 16) == chave[:8]
            assert m.b(x, y, z).startswith('birch_standing_sign@'), (ponto, m.b(x, y, z))
            assert apoio(m, ponto) and 'stairs' not in m.b(x, y - 1, z), ponto
            textos[ponto] = tuple(str(a[face]['Text']) for face in ('FrontText', 'BackText'))
    assert textos == m.placas
    ids = [i for i, b in enumerate(BLOCOS) if b.startswith('birch_standing_sign@')]
    assert sum(np.count_nonzero(m.v == i) for i in ids) == len(textos)
    print(len(textos), 'placas orientadas com frente, verso e apoio.')


def guias(m, db, ed, cenas):
    chaves_db = list(db.keys())
    chaves = [k for k in chaves_db if k.startswith(b'actorprefix')]
    assert not any(k.startswith((b'~local_player', b'player_')) for k in chaves_db)
    assert len(chaves) == len(LOCAIS) == len(cenas) == len(ed.etiquetas) == 9
    destinos = {p.chegada: k for k, p in LOCAIS.items()}
    nomes = {p.pessoa: k for k, p in LOCAIS.items()}
    ligacoes = {k: set() for k in LOCAIS}
    ids = set()
    total = 0
    for chave in chaves:
        a = carregar(db.get(chave))
        assert str(a['identifier']) == 'minecraft:npc'
        nome = str(a['CustomName'])
        k = nomes[nome]
        p = LOCAIS[k]
        x, y, z = p.pos
        assert [v.py_float for v in a['Pos']] == [x + 0.5, y, z + 0.5]
        assert a['Rotation'][0].py_float == p.yaw
        assert a['UniqueID'].py_int not in ids
        ids.add(a['UniqueID'].py_int)
        indice = db.get(b'digp' + struct.pack('<ii', x // 16, z // 16))
        assert chave[11:] in [indice[i : i + 8] for i in range(0, len(indice), 8)]
        assert (
            str(a['internalComponents']['EntityStorageKeyComponent']['StorageKey']).encode()
            == chave[11:]
        )
        assert str(a['Tags'][0]) == 'monte_' + k
        cena = next(c for c in cenas if c['scene_tag'] == 'monte_' + k)
        assert str(a['InterativeText']) == p.texto == cena['text']
        assert cena['npc_name'] == str(a['RawtextName']) == nome + ' | ' + ed.falas[nome][0]
        acoes = json.loads(str(a['Actions']))
        for acao, b, (titulo, linhas) in zip(acoes, cena['buttons'], ed.falas[nome][2], strict=True):
            total += 1
            assert titulo == b['name'] == acao['button_name']
            assert (
                b['commands']
                == linhas
                == [v['cmd_line'] for v in acao['data']]
                == acao['text'].splitlines()
            )
            for cmd in linhas:
                verbo, alvo, *args = cmd.split()
                if verbo == '/execute':
                    assert cmd == '/execute as @initiator at @s run function monte/passaporte'
                    continue
                assert alvo == '@initiator' and verbo in ('/title', '/tp', '/tellraw')
                if verbo == '/tp':
                    i, j, l, yaw, pitch = map(float, args)
                    destino = destinos[(math.floor(i), j, math.floor(l), yaw, pitch)]
                    ligacoes[k].add(destino)
                if verbo == '/tellraw':
                    assert json.loads(cmd.split(' ', 2)[2])['rawtext'][0]['text']
        # A pessoa deve estar ao alcance de quem chega, sem paredes entre ambos.
        i, j, l, yaw, pitch = p.chegada
        assert math.dist((i, j, l), p.pos) < 5 and math.dist((i, j, l), p.pos) > 1
        rumo = math.degrees(math.atan2(i - x, z - l))
        assert abs((rumo - yaw + 180) % 360 - 180) < 1, (nome, rumo, yaw)
        altura = j + 1.62 - math.hypot(i - x, l - z) * math.tan(math.radians(pitch))
        assert 1.1 < altura - y < 2, (nome, altura - y)
        for px, py, pz in np.linspace((i + 0.5, j + 1.6, l + 0.5), (x + 0.5, y + 1.5, z + 0.5), 32):
            assert m.b(math.floor(px), math.floor(py), math.floor(pz)) == AR, nome
    for k in LOCAIS:
        visto = {k}
        for _ in LOCAIS:
            visto.update(set.union(*(ligacoes[j] for j in visto)))
        assert visto == set(LOCAIS)
        if k != 'colegio':
            assert 'colegio' in ligacoes[k]
    print(len(ids), 'guias e', total, 'botões verificados. Há regresso direto ao colégio.')


def passaporte(z, ed):
    prefixo = PASTA + 'functions/'
    fun = {
        p[len(prefixo) : -len('.mcfunction')]: z.read(p).decode().splitlines()
        for p in z.namelist()
        if p.startswith(prefixo) and p.endswith('.mcfunction')
    }
    assert fun == ed.comandos and json.loads(z.read(prefixo + 'tick.json')) == {
        'values': ['monte/relogio']
    }
    circulos = {}
    for cmd in fun['monte/relogio'][1:-1]:
        a = re.fullmatch(
            r'execute as @a\[x=(-?\d+),y=(\d+),z=(-?\d+),r=(\d+),tag=!mt_(\w+)\] at @s run function monte/selo/(\w+)',
            cmd,
        )
        assert a and a[5] == a[6]
        chave = a[5]
        centro = tuple(map(int, a.group(1, 2, 3)))
        assert centro == LOCAIS[chave].pos
        circulos[chave] = (centro, int(a[4]))
        assert fun['monte/selo/' + chave][0] == 'tag @s add mt_' + chave
    assert set(circulos) == set(CARIMBOS)
    fim = fun['monte/relogio'][-1]
    assert fim.endswith('tag=!mt_fim] at @s run function monte/fim')
    assert set(re.findall('tag=mt_([a-z]+)', fim)) == set(circulos)
    assert fun['monte/fim'][0] == 'tag @s add mt_fim'
    assert all(
        '@a' not in linha for f, linhas in fun.items() if f != 'monte/relogio' for linha in linhas
    )
    assert not any('@p' in linha for linhas in fun.values() for linha in linhas)
    for ordem in permutations(CARIMBOS):
        vistos = set()
        mensagens = []
        for k in ordem + ordem:
            pos = LOCAIS[k].chegada[:3]
            for nome, (c, r) in circulos.items():
                if math.dist(c, pos) <= r and nome not in vistos:
                    vistos.add(nome)
                    mensagens.append(nome)
            if set(circulos) <= vistos and 'fim' not in vistos:
                vistos.add('fim')
                mensagens.append('fim')
        assert mensagens == [*ordem, 'fim']
    print('Simulação das 720 ordens de visita com repetição. Seis carimbos e uma conclusão por jogador.')


def comparar(original, db, ed):
    """Datas e organização interna de LevelDB variam. Comparar o conteúdo."""
    with TemporaryDirectory() as nome:
        raiz = Path(nome)
        copia = replace(ed, ficheiro=raiz / 'copia.mcworld')
        gerar(construir(), copia)
        with ZipFile(copia.ficheiro) as novo:
            externos = {k for k in original.namelist() if not k.startswith('db/')}
            assert externos == {k for k in novo.namelist() if not k.startswith('db/')}
            for k in externos:
                assert original.read(k) == novo.read(k), k
            novo.extractall(raiz)
        outro = leveldb.LevelDB(str(raiz / 'db'))
        try:
            chaves = set(db.keys())
            assert chaves == set(outro.keys())
            for k in chaves:
                assert db.get(k) == outro.get(k), k
        finally:
            outro.close()
    print(len(externos), 'ficheiros e', len(chaves), 'registos iguais numa segunda geração.')


def testar(estados=None, repetir=False):
    m = construir()
    if estados:
        paleta(estados)
    suportes(m)
    ed = edicao()
    with TemporaryDirectory() as pasta, ZipFile(FICHEIRO) as z:
        assert z.testzip() is None
        dados = z.read('level.dat')
        assert len(dados) - 8 == struct.unpack_from('<I', dados, 4)[0]
        a = carregar(dados[8:])
        assert str(a['LevelName']) == z.read('levelname.txt').decode() == ed.nome
        assert tuple(a['Spawn' + i].py_int for i in 'XYZ') == ed.chegada
        assert not str(a['EducationOid']) and a['immutableWorld'].py_int == 1
        assert not any(str(a[k]) for k in a if k.startswith('Education') and k.endswith('Id'))
        assert z.read('world_icon.jpeg') == ed.icone.read_bytes()
        assert all(
            a[k].py_int
            for k in (
                'commandsEnabled',
                'cheatsEnabled',
                'educationFeaturesEnabled',
                'showcoordinates',
                'commandblocksenabled',
            )
        )
        assert a['spawnradius'].py_int == a['falldamage'].py_int == a['drowningdamage'].py_int == 0
        with Image.open(z.open('world_icon.jpeg')) as im:
            assert im.size == (800, 450)
            im.verify()
        manifest = json.loads(z.read(PASTA + 'manifest.json'))
        assert manifest['header']['uuid'] == ed.uuid and manifest['header']['version'] == ed.versao
        assert manifest['modules'][0]['uuid'] == ed.modulo
        assert json.loads(z.read('world_behavior_packs.json')) == [
            {'pack_id': ed.uuid, 'version': ed.versao}
        ]
        cenas = json.loads(z.read(PASTA + 'dialogue/scene.json'))['minecraft:npc_dialogue']['scenes']
        passaporte(z, ed)
        z.extractall(pasta)
        db = leveldb.LevelDB(str(Path(pasta) / 'db'))
        try:
            guias(m, db, ed, cenas)
            placas(m, db)
            ler_mapa(db, m)
            if repetir:
                comparar(z, db, ed)
        finally:
            db.close()
    for lado in (-LIMITE, LIMITE):
        for i in range(-LIMITE, LIMITE + 1):
            assert m.b(i, -62, lado) == m.b(lado, -62, i) == 'border_block'
    verificar(m)
    print('SHA-256', hashlib.sha256(FICHEIRO.read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--estados', type=Path, help='blockStates.json do projeto PrismarineJS')
    parser.add_argument('--repetir', action='store_true', help='Comparar com uma geração temporária')
    args = parser.parse_args()
    testar(args.estados, args.repetir)
