"""Largo da Fonte e Parque Leite Monteiro, a poente da igreja."""

import math
from itertools import pairwise

from arquitetura import casa, janela, mosaico, telhado
from encosta import (
    AGUA,
    AR,
    BAS,
    BR,
    CAL,
    CINZA,
    GRADE,
    LUZ,
    PEDRA,
    RELVA,
    TABUA,
    TELHA,
)


def coreto(m):
    # Estrutura octogonal, oito pilares metálicos, saia recortada e lanternim.
    x, z = -70, -199
    for i in range(-7, 8):
        for j in range(-7, 8):
            r = max(abs(i), abs(j), math.ceil((abs(i) + abs(j)) * 0.7))
            if r > 7:
                continue
            if r <= 6:
                m.p(x + i, 117, z + j, PEDRA)
                m.p(x + i, 118, z + j, 'oak_planks')
            if r == 6 and (j <= 0 or abs(i) > 1):
                m.p(x + i, 119, z + j, GRADE)
            y = 124 + int(5 * (7 - r) / 7)
            m.p(x + i, y, z + j, 'dark_prismarine')
            if r == 7:
                m.p(x + i, y - 1, z + j, 'dark_prismarine_slab')
    for i, j in ((5, 2), (5, -2), (-5, 2), (-5, -2), (2, 5), (2, -5), (-2, 5), (-2, -5)):
        m.c(x + i, 119, z + j, x + i, 124, z + j, 'nether_brick_fence')
        m.p(x + i, 123, z + j, 'oxidized_copper')
    m.laje(x - 2, z + 7, x + 2, z + 7, 117, 'stone_brick_stairs@N')
    m.laje(x - 2, z + 6, x + 2, z + 6, 118, 'stone_brick_stairs@N')
    m.c(x, 124, z, x, 128, z, 'iron_chain@y')
    m.p(x, 123, z, LUZ)
    m.disco(x, 129, z, 1, 'oxidized_copper')
    m.c(x, 130, z, x, 131, z, GRADE)
    m.p(x, 132, z, 'gold_block')
    m.placa(-74, 117, -191, 'S', 'Coreto|Largo da Fonte')


def fonte(m):
    x, z = -50, -210
    m.c(x - 9, 115, z - 1, x + 7, 124, z - 1, 'mossy_cobblestone')
    for i in range(-9, 8):
        m.c(x + i, 125, z - 1, x + i, 126 + abs(i) % 2, z - 1, 'oak_leaves')
    m.c(x - 3, 117, z, x + 3, 123, z, CAL)
    for i in (-3, 3):
        for j in (0, 4):
            m.p(x + i, 117, z + j, 'chiseled_quartz_block')
            m.c(x + i, 118, z + j, x + i, 122, z + j, 'quartz_pillar')
            m.p(x + i, 123, z + j, 'chiseled_quartz_block')
    m.laje(x - 4, z, x + 4, z + 5, 124, 'quartz_bricks')
    for i in range(1, 4):
        m.laje(x - 4 + i, z, x + 4 - i, z + 5, 124 + i, CAL)
    m.p(x, 128, z + 2, 'chiseled_quartz_block')
    m.c(x - 1, 120, z, x + 1, 122, z, 'blue_concrete')
    m.p(x, 121, z + 1, CAL)
    m.p(x, 122, z + 1, 'gold_block')
    for i in (-2, 2):
        m.c(x + i, 117, z + 2, x + i, 118, z + 2, 'quartz_pillar')
        m.p(x + i, 119, z + 2, 'azalea_leaves_flowered')
    m.laje(x - 1, z + 1, x + 1, z + 3, 116, AGUA)
    m.p(x, 117, z + 1, AGUA)
    m.p(x, 118, z + 1, 'oxidized_copper')
    for i in (-1, 1):
        m.p(x + i, 117, z + 1, CAL)
    m.laje(x - 1, z + 2, x + 1, z + 2, 117, 'quartz_slab')
    m.placa(-46, 117, -204, 'S', 'Fonte|da Virgem')
    for i in (-54, -46):
        m.poste(i, 117, -201)


def estacao(m):
    """Antiga estação do comboio. Varanda sobre o soco vermelho, a poente."""
    m.c(-110, 117, -214, -95, 135, -200, AR)
    m.laje(-109, -214, -96, -201, 116, CINZA)
    for y in (117, 122):
        x = -109 if y == 117 else -105
        m.c(x, y, -214, -96, y + 4, -201, BR)
        m.c(x + 1, y, -213, -97, y + 3, -202, AR)
        m.laje(x + 1, -213, -97, -202, y - 1, TABUA)
        m.aro(-109, -214, -96, -201, y + 4, CINZA)
        for i in (-104, -101, -98):
            janela(m, i, y + 1, -201, 'S', altura=2)
        for j in (-212, -209, -206, -203):
            janela(m, -96, y + 1, j, 'E', altura=2)
            janela(m, x, y + 1, j, 'O', altura=2)
        for i in (-103, -99):
            for j in (-204, -210):
                m.p(i, y + 4, j, LUZ)
    for y in (117, 118):
        m.aro(-109, -214, -96, -201, y, TELHA)
    for i in (-104, -98):
        m.c(i, 117, -201, i + 1, 119, -201, AR)
    # Galeria aberta, com passagem a partir da sala de cima.
    m.laje(-109, -214, -106, -201, 121, CAL)
    m.laje(-109, -214, -109, -201, 122, GRADE)
    m.laje(-109, -201, -106, -201, 122, GRADE)
    for j in (-214, -210, -206, -201):
        m.c(-109, 122, j, -109, 125, j, 'quartz_pillar')
        m.laje(-109, max(-214, j - 1), -109, min(-201, j + 1), 125, CAL)
    m.c(-105, 122, -205, -105, 124, -204, AR)
    for k in range(5):
        j = -205 - k
        m.c(-98, 117 + k, j, -97, 124, j, AR)
        m.laje(-98, j, -97, j, 117 + k, 'oak_stairs@N')
    telhado(m, -109, -214, -96, -201, 127)
    # Em baixo, uma miniatura da locomotiva e da carruagem vista de lado.
    m.laje(-107, -212, -105, -203, 116, 'dark_oak_planks')
    for i in (-107, -105):
        m.laje(i, -212, i, -203, 117, 'iron_chain@z')
    for j in (-212, -209, -207, -205):
        m.p(-106, 117, j, 'polished_blackstone')
    m.laje(-106, -212, -106, -209, 118, TELHA)
    m.laje(-106, -212, -106, -209, 119, 'light_blue_stained_glass')
    m.laje(-106, -212, -106, -209, 120, 'dark_oak_slab')
    m.c(-106, 118, -208, -106, 119, -207, 'dark_prismarine')
    m.laje(-106, -208, -106, -207, 120, 'polished_blackstone_slab')
    m.laje(-106, -206, -106, -204, 118, 'polished_blackstone')
    m.p(-106, 119, -205, BAS)
    m.p(-106, 118, -203, 'gold_block')
    m.placa(-104, 117, -207, 'E', 'O comboio|do Monte|Miniatura')
    m.placa(-101, 122, -211, 'S', 'Pombal|Monte|Terreiro|da Luta')
    m.banco(-104, 122, -213, 'S', 7)
    m.placa(-101, 117, -200, 'S', 'Estação|do Monte|Comboio', 'Largo da Fonte|Coreto >')
    m.poste(-95, 117, -200)
    # Pequeno anexo com telhado em pirâmide.
    m.c(-93, 117, -212, -89, 121, -208, BR)
    m.aro(-93, -212, -89, -208, 117, TELHA)
    m.c(-92, 118, -208, -90, 120, -208, TELHA)
    for r in range(3):
        m.laje(-93 + r, -212 + r, -89 - r, -208 - r, 122 + r, TELHA)
    m.p(-91, 125, -210, GRADE)


def largo(m):
    # Faixas de calçada no antigo largo da estação.
    m.aro(-108, -212, -44, -183, 116, BAS)
    m.aro(-107, -211, -45, -184, 116, 'polished_diorite')
    for x in (-97, -83, -58):
        for j in range(-209, -184):
            m.p(x + (j % 8) // 4, 116, j, CINZA)
    mosaico(m, -57, 116, -192, 5)
    for i in (-107, -90, -77, -63, -48):
        for z in (-209, -185):
            if z == -209 and i in (-107, -90, -63, -48):
                continue
            m.disco(i, 116, z, 2, RELVA)
            m.arvore(i, 117, z, 13, 5, 0)
    for i in (-103, -88, -66, -55):
        m.banco(i, 117, -187, 'N', 5)
    for i in (-108, -81, -44):
        m.poste(i, 117, -190)
    casa(m, -98, 117, -229, -74, -216, BR, 2)
    for x in range(-98, -73):
        m.laje(x, -215, x, -213, 121, 'dark_prismarine' if x % 4 < 2 else BR)
    m.placa(-84, 117, -211, 'S', 'Café|do parque')
    m.placa(-75, 117, -182, 'N', 'Jardim|do Monte|Lago e igreja', 'Largo|da Fonte')
    m.placa(-52, 117, -184, 'S', 'Largo|da Fonte', 'Adro da igreja|Pelo jardim')
    estacao(m)
    coreto(m)
    fonte(m)


def lago(m):
    x, z = -84, -96
    for i in range(-14, 15):
        for j in range(-15, 16):
            d = (i / 12) ** 2 + (j / 12) ** 2
            if d < 1.17:
                m.p(x + i, 116, z + j, 'mossy_cobblestone')
            if d < 1:
                m.p(x + i, 115, z + j, 'gravel')
                m.p(x + i, 116, z + j, AGUA)
    # Miniatura de pedra. O extremo comprido a leste representa São Lourenço.
    ilha = (
        '###...............',
        '######............',
        '.##########.......',
        '..############....',
        '..#############.##',
        '.###############..',
        '...###########....',
        '.......#####......',
        '.........##.......',
    )
    for k, linha in enumerate(ilha):
        for i, b in enumerate(linha):
            if b == '#':
                m.c(x - 9 + i, 116, z - 4 + k, x - 9 + i, 117, z - 4 + k, 'andesite')
                if 3 <= i <= 10 and abs(k - 3 - (i // 6)) < 2:
                    m.p(x - 9 + i, 118, z - 4 + k, 'mossy_cobblestone')
    # Abrigo dos patos e canteiros de hortênsias.
    for i in range(-92, -86):
        m.c(i, 117, -109, i, 118, -107, PEDRA)
        m.laje(i, -110, i, -106, 119, TELHA)
        m.laje(i, -109, i, -107, 120, TELHA)
    for i in (-91, -88):
        m.c(i, 117, -107, i, 118, -107, AR)
    for i in (-98, -73):
        m.arvore(i, 117, -109, 10, 4, 0)
        m.arvore(i, 117, -80, 10, 3, 5)
    m.canteiro(-94, -83, -88, -82, 117)
    m.canteiro(-80, -83, -75, -82, 117)
    m.canteiro(-82, -111, -76, -110, 117)
    m.placa(-87, 117, -81, 'S', 'Jardim do Monte|A ilha em pedra', '< Largo|Igreja >')
    m.placa(-82, 117, -114, 'S', 'Largo da Fonte|Pelo jardim')
    m.banco(-71, 117, -100, 'O')
    m.banco(-98, 117, -100, 'E')
    m.poste(-95, 117, -86)
    m.poste(-74, 117, -106)


def ribeiro(m):
    # Ribeiro de Santa Maria. As margens e o fundo são fechados antes de pôr a ponte.
    curva = [
        (-94, -181, 114),
        (-103, -162, 110),
        (-111, -143, 106),
        (-111, -125, 105),
        (-110, -118, 102),
        (-113, -85, 100),
        (-108, -64, 98),
        (-109, -58, 98),
    ]
    linhas = []
    for (x, z, y), (u, w, t) in pairwise(curva):
        for j in range(z, w):
            k = (j - z) / (w - z)
            linhas.append((round(x + (u - x) * k), j, round(y + (t - y) * k)))
    for i, j, y in linhas:
        for x in (i - 3, i - 2, i + 2, i + 3):
            h = max(y + 2, m.y(x, j))
            m.c(x, y - 8, j, x, h - 1, j, 'mossy_cobblestone')
            m.p(x, h, j, 'azalea_leaves' if j % 4 == 0 else AR)
        m.c(i - 1, y, j, i + 1, max(y + 4, m.y(i, j) + 4), j, AR)
        m.laje(i - 1, j, i + 1, j, y - 1, 'cobblestone')
        m.laje(i - 1, j, i + 1, j, y, AGUA)
    for i, j, y in (linhas[0], linhas[-1]):
        m.laje(i - 2, j, i + 2, j, y, 'mossy_cobblestone')
    m.c(-116, 111, -135, -106, 117, -129, AR)
    m.laje(-116, -134, -106, -130, 110, TABUA)
    for j in (-134, -130):
        m.laje(-116, j, -106, j, 111, 'spruce_fence')
        for i in (-115, -107):
            m.c(i, 103, j, i, 111, j, 'spruce_log')
            m.p(i, 112, j, 'lantern')
    m.placa(-116, 111, -131, 'O', 'Ribeiro|de Santa Maria')


def construir(m):
    largo(m)
    lago(m)
    ribeiro(m)
