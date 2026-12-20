"""Visita livre com seis carimbos pessoais. Os atalhos nunca mudam a posição da turma."""

import json
from dataclasses import dataclass
from uuid import NAMESPACE_URL, uuid5

from encosta import BASE
from mundo import Edicao

NOME = 'O Monte | Colégio Infante Dom Henrique'
FICHEIRO = BASE / 'Monte-Colegio-Infante-Dom-Henrique.mcworld'
PASTA = 'behavior_packs/MonteMadeira/'
INICIO = 'colegio'


@dataclass(frozen=True)
class Paragem:
    pessoa: str
    lugar: str
    pos: tuple
    chegada: tuple
    yaw: int
    texto: str
    botoes: tuple


LOCAIS = {
    'colegio': Paragem(
        'Lia',
        'Colégio Infante Dom Henrique',
        (-96, 100, 14),
        (-93, 100, 14, 90, -5),
        -90,
        'Bem-vindo ao Colégio Infante Dom Henrique! A escola mudou-se para o antigo Hotel Belmonte em 1958. '
        'Entra pela varanda ou sobe ao portão. Procura seis guias a pé ou por atalhos. '
        'Em Começar vês os carimbos que faltam.',
        (
            ('Começar', 'passaporte'),
            ('Igreja', 'igreja'),
            ('Largo da Fonte', 'fonte'),
            ('Jardim do Monte', 'jardim'),
            ('Monte Palace', 'palacio'),
            ('Babosas', 'babosas'),
        ),
    ),
    'igreja': Paragem(
        'Duarte',
        'Igreja do Monte',
        (-41, 116, -60),
        (-39, 116, -56, 153, -3),
        -25,
        'Os carros de cesto partem daqui. Sobe ao adro e procura o relógio nas duas torres. '
        'Consegues ver a encosta de onde vieste? Para ir ao lago, volta aos cestos e segue o caminho para poente.',
        (
            (
                'Observar',
                'Visto de frente, o relógio com ponteiros está à direita. Procura também os três arcos sobre a entrada.',
            ),
            ('Jardim', 'jardim'),
            ('Largo da Fonte', 'fonte'),
            ('J. oriental', 'oriental'),
            ('Teleférico', 'estacao'),
        ),
    ),
    'jardim': Paragem(
        'Íris',
        'Jardim do Monte',
        (-84, 117, -83),
        (-84, 117, -79, 180, 4),
        0,
        'No Parque Leite Monteiro há uma surpresa no lago. Vê a pedra da margem ou sobe ao mirante do adro. '
        'Que ilha reconheces? Contorna o lago e segue os pontos dourados até ao coreto.',
        (
            (
                'Verificar',
                'É a Madeira em miniatura. A ponta estreita da direita, vista deste lado, representa São Lourenço.',
            ),
            ('Largo da Fonte', 'fonte'),
            ('Igreja', 'igreja'),
            ('Monte Palace', 'palacio'),
        ),
    ),
    'fonte': Paragem(
        'Simão',
        'Largo da Fonte',
        (-66, 117, -190),
        (-66, 117, -186, 180, -3),
        0,
        'Onde colocarias uma banda? Sobe ao coreto e conta os pilares. Ao lado fica a fonte branca com um nicho. '
        'Procura o comboio em miniatura no edifício branco e vermelho da antiga estação.',
        (
            (
                'Contar',
                'Oito pilares sustentam o coreto. Desenha a sua base vista de cima. Que nome tem esta figura?',
            ),
            ('Jardim', 'jardim'),
            ('Igreja', 'igreja'),
            ('Babosas', 'babosas'),
        ),
    ),
    'palacio': Paragem(
        'Rita',
        'Monte Palace',
        (26, 69, 103),
        (29, 69, 103, 90, -4),
        -90,
        'Chegaste ao lago central. Procura a água a cair da arcada e a ilha com palmeiras. '
        'Compara este lago com o do jardim municipal. Qual tem um mapa em pedra? Do outro lado podes entrar no palácio.',
        (
            (
                'Comparar',
                'O mapa fica no Jardim do Monte. Aqui há um palácio com losangos no telhado e uma cascata sobre o lago.',
            ),
            ('J. oriental', 'oriental'),
            ('Jardim do Monte', 'jardim'),
            ('Teleférico', 'estacao'),
            ('Babosas', 'babosas'),
        ),
    ),
    'babosas': Paragem(
        'Eva',
        'Largo das Babosas',
        (270, 120, -151),
        (269, 120, -147, -166, -3),
        12,
        'Por entre as árvores vê-se a Capela das Babosas. Foi reconstruída em 2022. '
        'Repara nas duas pequenas sineiras. Compara-as com as torres da igreja. Para ver o vale, segue até à grade do miradouro.',
        (
            (
                'Encontrei',
                'As torres da igreja sobem desde o chão. As duas sineiras da capela rematam a fachada, junto ao telhado.',
            ),
            ('Teleférico', 'estacao'),
            ('Igreja', 'igreja'),
            ('Monte Palace', 'palacio'),
        ),
    ),
    'oriental': Paragem(
        'Nuno',
        'Jardim oriental',
        (57, 94, 14),
        (53, 94, 14, -90, -3),
        90,
        'Estás na parte alta do Monte Palace. Atravessa a ponte branca e procura as lanternas de pedra. '
        'O caminho a sul, entre flores, desce até à cascata. A norte fica a saída para o Caminho das Babosas.',
        (
            ('Lago central', 'palacio'),
            ('Teleférico', 'estacao'),
            ('Babosas', 'babosas'),
            ('Igreja', 'igreja'),
        ),
    ),
    'estacao': Paragem(
        'Clara',
        'Teleférico do Funchal',
        (175, 118, -61),
        (175, 118, -65, 0, -3),
        180,
        'As cabinas desta maquete estão paradas. Queres ver a encosta lá de cima? Escolhe Cabina no ar. '
        'O Tomás ajuda-te a voltar ao cais. Para chegar à capela a pé, sai a norte e vira à direita.',
        (
            ('Cabina no ar', 'cabina'),
            ('Babosas', 'babosas'),
            ('J. oriental', 'oriental'),
            ('Monte Palace', 'palacio'),
        ),
    ),
    'cabina': Paragem(
        'Tomás',
        'Vista da cabina',
        (172, 113, 42),
        (171, 113, 40, -27, 3),
        150,
        'Olha pelo vidro, primeiro para a estação e depois para o vale. Em que direção desce o cabo? '
        'A cabina serve de miradouro. Podes regressar à estação ou continuar a visita.',
        (('Voltar ao cais', 'estacao'), ('Babosas', 'babosas'), ('Lago central', 'palacio')),
    ),
}

CARIMBOS = ('colegio', 'igreja', 'jardim', 'fonte', 'palacio', 'babosas')


def tp(k, alvo='@initiator'):
    x, y, z, yaw, pitch = LOCAIS[k].chegada
    return f'tp {alvo} {x + 0.5} {y} {z + 0.5} {yaw} {pitch}'


def mensagem(s):
    return 'tellraw @s ' + json.dumps({'rawtext': [{'text': s}]}, ensure_ascii=False)


def passaporte():
    # O primeiro olhar fica virado para a fachada, sem afetar quem volta ao mundo.
    x, y, z = LOCAIS[INICIO].chegada[:3]
    ciclo = [f'execute as @a[x={x},y={y},z={z},r=2,tag=!mt_inicio] at @s run function monte/chegada']
    lista = [mensagem('Passaporte do Monte  |  + visitado   ·   – por visitar')]
    fun = {
        'monte/chegada': [tp(INICIO, '@s'), 'tag @s add mt_inicio'],
        'monte/passaporte': lista,
        'monte/relogio': ciclo,
    }
    for k in CARIMBOS:
        p = LOCAIS[k]
        x, y, z = p.pos
        ciclo.append(
            f'execute as @a[x={x},y={y},z={z},r=11,tag=!mt_{k}] at @s run function monte/selo/{k}'
        )
        fun['monte/selo/' + k] = [
            'tag @s add mt_' + k,
            'title @s actionbar Carimbo | ' + p.lugar,
            'playsound random.orb @s ~ ~ ~ 0.45 1.15',
        ]
        for teste, sinal in (('if', '+'), ('unless', '–')):
            lista.append(
                'execute '
                + teste
                + ' entity @s[tag=mt_'
                + k
                + '] run '
                + mensagem(sinal + '  ' + p.lugar)
            )
    sel = ','.join('tag=mt_' + k for k in CARIMBOS)
    ciclo.append('execute as @a[' + sel + ',tag=!mt_fim] at @s run function monte/fim')
    fun['monte/fim'] = [
        'tag @s add mt_fim',
        'title @s times 10 70 15',
        'title @s subtitle Seis carimbos no passaporte',
        'title @s title Guia do Monte',
        mensagem('Escolhe dois lugares e descreve o caminho entre eles. Qual foi a tua melhor pista?'),
    ]
    return fun


def edicao():
    locais, falas = {}, {}
    fun = passaporte()
    for k, p in LOCAIS.items():
        locais[p.pessoa] = p.pos
        botoes = []
        for etiqueta, acao in p.botoes:
            if acao == 'passaporte':
                cmds = [
                    '/title @initiator times 8 50 12',
                    '/title @initiator subtitle Do colégio às Babosas',
                    '/title @initiator title O Monte',
                    '/execute as @initiator at @s run function monte/passaporte',
                ]
            elif acao in LOCAIS:
                cmds = ['/' + tp(acao)]
            else:
                cmds = ['/' + mensagem(acao).replace('@s', '@initiator')]
            botoes.append((etiqueta, cmds))
        if k != INICIO:
            botoes.append(('Colégio', ['/' + tp(INICIO)]))
        cargo = 'Jardim do colégio' if k == INICIO else p.lugar
        assert len(botoes) <= 6 and all(len(b[0]) <= 16 for b in botoes)
        assert len(p.pessoa + ' | ' + cargo) <= 32 and len(p.texto) <= 256
        falas[p.pessoa] = (cargo, p.texto, botoes)
        fun['monte/' + ('inicio' if k == INICIO else k)] = [tp(k, '@s')]
    chave = 'https://github.com/atilasos/me-criadordemundos/monte'
    return Edicao(
        NOME,
        FICHEIRO,
        LOCAIS[INICIO].chegada[:3],
        locais,
        falas,
        ['monte_' + k for k in LOCAIS],
        PASTA,
        str(uuid5(NAMESPACE_URL, chave)),
        str(uuid5(NAMESPACE_URL, chave + '/dados')),
        [1, 0, 0],
        'Do Colégio Infante Dom Henrique às Babosas, no Funchal.',
        fun,
        BASE / 'fonte' / 'world_icon.jpeg',
        ('monte/relogio',),
        tuple(p.yaw for p in LOCAIS.values()),
    )
