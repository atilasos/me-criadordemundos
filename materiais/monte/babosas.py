"""Largo e capela das Babosas. Estação verde do teleférico e cabinas panorâmicas."""

import numpy as np
from arquitetura import arco, casa, cruz, mosaico, telhado
from encosta import AR, BAS, BR, CAL, CINZA, GRADE, LUZ, PEDRA, TABUA, VIDRO

EIXO = 178
CABO = ((-69, 126), (-35, 126), (76, 119), (222, 98), (371, 74), (446, 58))


def altura(z):
    return round(np.interp(z, *zip(*CABO, strict=True)))


def capela(m):
    # Edifício branco reconstruído. Duas pequenas sineiras, roseta e janelas ogivais.
    x, z, y = 264, -179, 123
    m.c(x - 6, y, -199, x + 6, y + 11, z, BR)
    m.c(x - 5, y, -198, x + 5, y + 10, z - 1, AR)
    m.laje(x - 5, -198, x + 5, z - 1, y - 1, TABUA)
    telhado(m, x - 6, -199, x + 6, z, y + 12, duas=True)
    m.c(x - 7, y + 12, z + 1, x + 7, y + 16, z + 1, AR)
    for i in (-6, 6):
        for j in (-194, -187):
            m.c(x + i, y + 3, j - 1, x + i, y + 7, j + 1, CINZA)
            m.c(x + i, y + 4, j - 1, x + i, y + 6, j + 1, VIDRO)
            m.c(x + i, y + 4, j, x + i, y + 7, j, 'yellow_stained_glass')
    for i in range(-7, 8):
        h = (16, 16, 15, 14, 14, 13, 12, 12)[abs(i)]
        m.c(x + i, y + 10, z, x + i, y + h, z, BR)
        m.p(x + i, y + h, z + 1, BAS)
        m.p(x + i, y + h, z, CINZA)
        if abs(i) > 4:
            m.laje(x + i, z - 1, x + i, z + 1, y + h, BAS)
    cruz(m, x, y + 17, z, 3)
    for i in (-6, 6):
        m.c(x + i, y, z, x + i, y + 11, z, CINZA)
        for k in range(0, 12, 2):
            m.p(x + i - (1 if i > 0 else -1), y + k, z, CINZA)
        m.c(x + i - 1, y + 13, z - 1, x + i + 1, y + 16, z, BR)
        m.c(x + i, y + 13, z - 1, x + i, y + 15, z, AR)
        m.p(x + i, y + 14, z, 'gold_block')
        m.laje(x + i - 1, z - 1, x + i + 1, z, y + 16, BAS)
        m.p(x + i, y + 17, z, GRADE)
    arco(m, x, y, z, 2, 5, CINZA)
    for i in (-3, 0, 3):
        h = 10 if i == 0 else 9
        m.c(x + i - 1, y + 6, z, x + i + 1, y + h - 1, z, CINZA)
        m.c(x + i, y + 6, z, x + i, y + h - 1, z, 'gray_stained_glass')
        m.p(x + i, y + h, z, CINZA)
    for i in (-1, 0, 1):
        m.p(x + i, y + 12, z, BAS)
        m.p(x, y + 12 + i, z, BAS)
    m.p(x, y + 12, z, LUZ)
    # Interior, bancos baixos e caminho central desimpedido.
    for j in (-193, -190, -187, -184):
        for i in (-4, 2):
            m.banco(x + i, y, j, 'N', 3)
        m.p(x, y + 11, j, LUZ)
    m.laje(x - 2, -197, x + 2, -196, y, CAL)
    cruz(m, x, y + 2, -198, 5, 'gold_block')
    m.placa(267, 123, -176, 'S', 'Capela|das Babosas|N. S. da|Conceição')
    for i in (-11, 11):
        m.canteiro(x + i - 1, -197, x + i + 1, -176, y, ('pink_tulip', 'white_tulip', 'allium'))
    for a in (249, 276):
        m.laje(a, -199, a, -170, y, GRADE)
    for i in (-4, 4):
        for j in range(-170, -163):
            h = m.y(x, j)
            m.c(x + i, 117, j, x + i, h - 1, j, PEDRA)
            m.c(x + i, h, j, x + i, 124, j, AR)
            m.p(x + i, h, j, GRADE)
        m.poste(x + i, 120, -163)


def miradouro(m):
    for x, z in ((253, -158), (277, -158), (254, -135), (284, -134)):
        m.disco(x, 119, z, 3, 'grass_block')
        m.arvore(x, 120, z, 14, 5, 0)
    for x in (256, 270, 285):
        m.banco(x, 120, -163, 'S', 6)
        m.banco(x, 120, -132, 'N', 6)
    for a in range(4):
        mosaico(m, 255 + 10 * a, 119, -143, 3)
    m.laje(301, -169, 301, -128, 120, GRADE)
    m.laje(278, -169, 301, -169, 120, GRADE)
    m.laje(283, -128, 301, -128, 120, GRADE)
    for z in (-166, -155, -143, -131):
        m.poste(300, 120, z)
    m.banco(296, 120, -142, 'E', 8)
    m.canteiro(297, -166, 299, -157, 120)
    m.placa(297, 120, -153, 'O', 'Miradouro|das Babosas|Vale a leste')
    m.placa(280, 120, -138, 'S', 'Largo|das Babosas', 'Teleférico|e Monte Palace')
    # Esplanada a caminho do miradouro.
    casa(m, 212, 118, -91, 233, -82, 'white_terracotta', 2)
    casa(m, 246, 118, -110, 261, -99, 'smooth_sandstone', 2)
    for x, z in ((215, -78), (225, -78), (252, -95)):
        m.p(x, 118, z, 'oak_fence')
        m.disco(x, 119, z, 1, 'oak_slab')
        m.c(x, 119, z, x, 121, z, 'oak_fence')
        m.disco(x, 122, z, 2, 'red_wool')
        m.disco(x, 123, z, 1, BR)
        m.banco(x - 1, 118, z - 2, 'S', 3)
        m.banco(x - 1, 118, z + 2, 'N', 3)


def cabina(m, x, z, estacao=False):
    topo = altura(z)
    y = topo - 8
    m.laje(x - 3, z - 3, x + 3, z + 3, y - 1, 'gray_concrete')
    m.c(x - 2, y, z - 2, x + 2, y + 3, z + 2, AR)
    m.aro(x - 3, z - 3, x + 3, z + 3, y, 'blue_concrete')
    if z == 41:
        m.laje(x - 2, z + 3, x + 2, z + 3, y, 'glass')
    for a in (1, 2, 3):
        m.aro(x - 3, z - 3, x + 3, z + 3, y + a, VIDRO)
    for i in (-3, 3):
        for j in (-3, 3):
            m.c(x + i, y, z + j, x + i, y + 4, z + j, BAS)
    m.laje(x - 3, z - 3, x + 3, z + 3, y + 4, 'gray_concrete')
    m.p(x, y + 4, z, LUZ)
    m.laje(x - 2, z - 2, x + 2, z + 2, y + 5, 'iron_block')
    m.c(x, y + 6, z, x, topo - 1, z, 'gray_concrete')
    m.laje(x, z - 1, x, z + 1, topo, BAS)
    if estacao:
        m.c(x + 3, y, z - 1, x + 3, y + 2, z + 1, AR)
    m.laje(x - 2, z - 2, x - 2, z + 2, y, 'dark_oak_stairs@O')


def estacao(m):
    # Estrutura leve verde, plataforma de vidro e bilheteira.
    m.laje(159, -83, 203, -45, 117, 'smooth_stone')
    for i in (160, 179, 196, 202):
        for j in (-81, -67, -48):
            if i == 179 and j != -48:
                continue
            m.c(i, 118, j, i, 128, j, 'oxidized_copper')
    for z in (-80, -69, -59, -49):
        m.laje(159, z, 202, z, 127, 'dark_prismarine')
        m.laje(159, z, 202, z, 128, 'oxidized_copper')
    for i in range(156, 206):
        y = 129 + max(0, 3 - abs(i - 177) // 5)
        m.laje(i, -85, i, -44, y, 'oxidized_copper')
        for z in (-85, -44):
            m.p(i, y - 1, z, 'dark_prismarine')
    m.c(189, 118, -79, 201, 125, -56, 'cyan_stained_glass')
    m.c(190, 118, -78, 200, 124, -57, AR)
    m.c(189, 118, -65, 189, 121, -62, AR)
    m.laje(196, -78, 197, -57, 118, TABUA)
    m.c(196, 119, -78, 197, 119, -57, 'oak_slab')
    for j in (-73, -60, -47):
        m.banco(161, 118, j, 'E', 4)
        m.poste(157, 118, j)
    for z in (-64, -50):
        m.laje(166, z, 188, z, 126, 'gray_concrete')
    m.laje(159, -44, 204, -44, 118, GRADE)
    m.canteiro(162, -83, 171, -82, 118)
    m.placa(175, 118, -80, 'N', 'Teleférico|do Funchal|Monte', 'Saída|< Babosas|Jardim >')
    m.placa(176, 118, -57, 'N', 'Cabina|no cais')
    # A catenária é estilizada com segmentos, abraçadeiras e apoios intermédios.
    for z in range(-69, 447):
        y = altura(z)
        for i in (-7, 7):
            x = EIXO + i
            m.p(x, y, z, 'iron_chain@z')
            if y != altura(z - 1):
                m.c(x, y, z, x, y + 1, z, BAS)
    for z, y in CABO[1:-1]:
        h = m.y(EIXO, z)
        m.c(177, h - 3, z - 1, 179, y - 2, z + 1, 'oxidized_copper')
        m.c(169, y - 1, z - 1, 187, y - 1, z + 1, 'dark_prismarine')
        for a in range(1, 6):
            for i in (-1, 1):
                m.p(EIXO + i * a, y - 7 + a, z, CINZA)
    for z in (-55, 41, 131, 246, 353, 424):
        cabina(m, 171, z, z == -55)
    for z in (-15, 89, 190, 295, 390):
        cabina(m, 185, z)


def construir(m):
    capela(m)
    miradouro(m)
    estacao(m)
