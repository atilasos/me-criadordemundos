"""Verificação dos percursos em blocos e extração de linhas para o mapa de visita."""

from collections import deque
from itertools import pairwise

from encosta import AR, FLOR, GRADE, LIMITE, R, segmento
from tracado import ESTRADAS_VISITA, PASSEIOS, PONTE
from visita import CARIMBOS, LOCAIS

# Alturas dos pés e pontos de controlo dentro dos edifícios.
INTERIORES = {
    'Biblioteca': (-127, 100, 24),
    'Sala de aula': (-127, 110, 24),
    'Varanda': (-113, 105, 14),
    'Ala': (-83, 106, -29),
    'Ala superior': (-91, 111, -29),
    'Campo': (17, 112, -47),
    'Pavilhão': (-50, 100, 14),
    'Adro': (-39, 130, -98),
    'Nave': (-39, 130, -120),
    'Mirante do adro': (-63, 130, -100),
    'Margem norte': (-84, 117, -111),
    'Coreto': (-70, 119, -199),
    'Fonte': (-50, 117, -204),
    'Ponte': (-111, 111, -132),
    'Portão': (96, 113, -109),
    'Jardim oriental': (72, 98, 10),
    'Antiga estação': (-102, 117, -209),
    'Varanda da estação': (-107, 122, -205),
    'Pagode': (-50, 83, 70),
    'Palacete': (-71, 73, 143),
    'Galeria': (-71, 83, 143),
    'Arcada': (5, 76, 84),
    'Santana': (-70, 64, 185),
    'Miradouro': (299, 120, -150),
    'Capela': (264, 123, -190),
    'Cabina no cais': (171, 118, -55),
}

DIRECOES = ((1, 0, 'E', 'O'), (-1, 0, 'O', 'E'), (0, 1, 'S', 'N'), (0, -1, 'N', 'S'))
VAZIO = {AR, 'red_carpet', 'blue_carpet', 'short_grass', 'fern', *FLOR}


def livre(b):
    return b in VAZIO or 'standing_sign' in b


def apoio(m, p):
    x, y, z = p
    piso = m.b(x, y - 1, z)
    return (
        not livre(piso)
        and piso not in (GRADE, 'azalea', 'flowering_azalea')
        and not piso.startswith(('water', 'lantern'))
        and not piso.endswith(('carpet', 'fence', 'slab'))
        and 'leaves' not in piso
        and livre(m.b(x, y, z))
        and livre(m.b(x, y + 1, z))
    )


def rede(m, origem, faixa=None, alvo=None, solo=True):
    """Só passos ortogonais em pisos preparados, sem saltar, nadar ou voar."""
    fila = deque([origem])
    anterior = {origem: None}
    while fila:
        x, y, z = fila.popleft()
        if (x, y, z) == alvo:
            break
        for dx, dz, l, r in DIRECOES:
            i, j = x + dx, z + dz
            if faixa is not None and (i, j) not in faixa:
                continue
            if max(abs(i), abs(j)) >= LIMITE or (solo and not m.reserva[i + R, j + R]):
                continue
            for a in (y, y - 1, y + 1):
                p = i, a, j
                if p in anterior or not apoio(m, p):
                    continue
                if a > y and (not livre(m.b(x, y + 2, z)) or not m.b(i, y, j).endswith('stairs@' + l)):
                    continue
                if a < y and (not livre(m.b(i, y + 2, j)) or not m.b(x, a, z).endswith('stairs@' + r)):
                    continue
                anterior[p] = (x, y, z)
                fila.append(p)
    return anterior


def rota(m, a, b, raio=5):
    """Um troço tem de ser transitável na sua vizinhança, mesmo havendo alternativas."""
    x, z, y = a
    u, w, v = b
    faixa = {
        (i + dx, j + dz)
        for i, j in segmento(x, z, u, w)
        for dx in range(-raio, raio + 1)
        for dz in range(-raio, raio + 1)
    }
    origem, alvo = (x, y, z), (u, v, w)
    if not apoio(m, origem) or not apoio(m, alvo):
        return []
    ant = rede(m, origem, faixa, alvo)
    if alvo not in ant:
        return []
    caminho = [alvo]
    while caminho[-1] != origem:
        caminho.append(ant[caminho[-1]])
    return caminho[::-1]


def circuito(m):
    """Unir os seis carimbos pela linha do guia, passando pelo Belvedere e pela ponte."""

    def destino(k):
        x, y, z = LOCAIS[k].chegada[:3]
        return (x, z, y)

    monte, fonte, babosas = ESTRADAS_VISITA
    guia = [
        destino('colegio'),
        *PASSEIOS[2][::-1],
        *PASSEIOS[1][-2::-1],
        *monte[2::-1],
        destino('igreja'),
        *PASSEIOS[8][0:3],
        destino('jardim'),
        *PASSEIOS[9],
        *PASSEIOS[12][1:],
        destino('fonte'),
        *PASSEIOS[15][2::-1],
        *fonte[-2::-1],
        *monte[4:],
        *PASSEIOS[24][1:7],
        *PASSEIOS[25][1:],
        *PASSEIOS[27][3:5],
        *PASSEIOS[23][-2::-1],
        *PASSEIOS[20][11:7:-1],
        destino('palacio'),
        *PASSEIOS[20][7::-1],
        (53, 25, 94),
        destino('oriental'),
        (53, 10, 94),
        (72, 10, 98),
        (91, 10, 94),
        (91, -6, 94),
        *PASSEIOS[16][:0:-1],
        *babosas[7:12],
        destino('estacao'),
        (178, -81, 118),
        *babosas[12:-1],
        destino('babosas'),
    ]
    caminho = []
    for a, b in pairwise(guia):
        passos = rota(m, a, b, raio=9)
        assert passos, ('Percurso do guia', a, b)
        caminho.extend(passos if not caminho else passos[1:])
    vistos = []
    for x, y, z in caminho:
        for nome in CARIMBOS:
            i, j, k = LOCAIS[nome].pos
            if nome not in vistos and (i - x) ** 2 + (j - y) ** 2 + (k - z) ** 2 <= 121:
                vistos.append(nome)
    assert tuple(vistos) == CARIMBOS, vistos
    return caminho


def verificar(m):
    metas = set(INTERIORES.values())
    for nome, p in LOCAIS.items():
        for ponto in (p.pos, p.chegada[:3]):
            assert apoio(m, ponto), (nome, ponto)
            x, y, z = ponto
            assert m.b(x, y, z) == m.b(x, y + 1, z) == AR, (nome, ponto)
            if nome != 'cabina':
                metas.add(ponto)
    inicio = LOCAIS['colegio'].chegada[:3]
    faltam = metas - rede(m, inicio).keys()
    assert not faltam, faltam
    for z in range(-88, -64):
        for x in range(-43, -34):
            a = m.y(x, z)
            assert apoio(m, (x, a, z))
            if a > m.y(x, z + 1):
                assert m.b(x, a - 1, z) == 'polished_andesite_stairs@N', (x, a, z)
    # A cabina aérea só tem acesso por botão.
    c = LOCAIS['cabina']
    assert c.pos in rede(
        m, c.chegada[:3], {(x, z) for x in range(169, 174) for z in range(39, 44)}, solo=False
    )
    travessia = [(53, 10, 94), (72, 10, 98), (91, 10, 94)]
    linhas = PASSEIOS + [PONTE, travessia, travessia[::-1]] + ESTRADAS_VISITA
    erros = [(a, b) for linha in linhas for a, b in pairwise(linha) if not rota(m, a, b)]
    assert not erros, erros
    print(
        len(metas),
        'pontos ligados a pé,',
        sum(len(l) - 1 for l in linhas),
        'troços testados e cabina segura.',
    )
    print(
        len(circuito(m)) - 1,
        'passos ortogonais no itinerário do mapa. Seis carimbos pela ordem prevista.',
    )


if __name__ == '__main__':
    from montar import construir

    verificar(construir())
