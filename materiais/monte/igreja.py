"""Igreja de Nossa Senhora do Monte. Frente a sul e escadaria em três lanços."""

from arquitetura import arco, casa, cruz, mosaico, telhado
from encosta import AR, BAS, BR, CAL, CINZA, GRADE, LUZ, PEDRA, TABUA, VIDRO, rect

X, Z, Y = -39, -103, 130
OURO = 'gold_block'
CEDRO = 'dark_oak_planks'


def torre(m, x, relogio):
    a, b = x - 3, Z - 7
    m.c(a, Y, b, x + 3, Y + 23, Z, BR)
    for i in (a, x + 3):
        for j in (b, Z):
            m.c(i, Y, j, i, Y + 23, j, BAS)
    for h in (0, 6, 13, 22):
        m.aro(a - 1, b - 1, x + 4, Z + 1, Y + h, BAS)
    # Sineira aberta nos quatro lados. A luz atrás do sino recorta a silhueta.
    m.c(x - 2, Y + 17, b + 1, x + 2, Y + 21, Z - 1, AR)
    for j in (b, Z):
        arco(m, x, Y + 17, j, 2, 5, CINZA)
    for i in (a, x + 3):
        m.c(i, Y + 17, Z - 5, i, Y + 20, Z - 3, AR)
        m.p(i, Y + 21, Z - 4, AR)
    m.c(x, Y + 20, Z - 4, x, Y + 21, Z - 4, 'iron_chain@y')
    m.c(x, Y + 18, Z - 4, x, Y + 19, Z - 4, OURO)
    m.laje(x - 1, Z - 4, x + 1, Z - 4, Y + 18, OURO)
    m.p(x, Y + 17, Z - 4, 'lantern')
    m.p(x, Y + 21, Z - 5, LUZ)
    # Mostrador e óculo nas torres do adro.
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i * i + j * j <= 5:
                b1 = BAS if i * i + j * j > 2 else (CAL if relogio else CINZA)
                if relogio and ((i == 0 and 0 <= j <= 1) or (i == 1 and j == 0)):
                    b1 = 'black_concrete'
                m.p(x + i, Y + 15 + j, Z + 1, b1)
    for y, r in ((23, 3), (24, 3), (25, 2), (26, 1)):
        m.disco(x, Y + y, Z - 4, r, CAL)
    cruz(m, x, Y + 27, Z - 4, 3)


def fachada(m):
    # Nártex. Três arcos no piso térreo e cinco janelões à altura do coro.
    m.c(X - 9, Y, Z - 4, X + 9, Y + 13, Z, BR)
    m.c(X - 8, Y, Z - 3, X + 8, Y + 5, Z - 1, AR)
    for i in (-6, 0, 6):
        arco(m, X + i, Y, Z, 3, 6, CINZA)
        if i:
            m.c(X + i - 1, Y, Z - 4, X + i + 1, Y + 3, Z - 4, CEDRO)
    m.c(X - 1, Y, Z - 5, X + 1, Y + 4, Z - 4, AR)
    m.laje(X - 9, Z + 1, X + 9, Z + 1, Y + 6, BAS)
    for i in (-12, -6, 0, 6, 12):
        x = X + i
        m.c(x - 2, Y + 7, Z, x + 2, Y + 11, Z, CINZA)
        m.c(x - 1, Y + 7, Z, x + 1, Y + 10, Z, VIDRO)
        m.c(x, Y + 7, Z, x, Y + 10, Z, CAL)
        m.laje(x - 1, Z, x + 1, Z, Y + 9, CAL)
        m.laje(x - 2, Z + 1, x + 2, Z + 1, Y + 7, GRADE)
        m.laje(x - 2, Z + 1, x + 2, Z + 1, Y + 11, BAS)
        m.laje(x - 1, Z + 1, x + 1, Z + 1, Y + 12, BAS)
    # Frontão recortado e nicho acima da janela central.
    for i in range(-8, 9):
        h = (18, 18, 18, 17, 16, 15, 15, 15, 14)[abs(i)]
        m.c(X + i, Y + 13, Z - 4, X + i, Y + h, Z, BR)
        m.laje(X + i, Z - 4, X + i, Z + 1, Y + h, BAS)
    m.c(X - 1, Y + 13, Z, X + 1, Y + 16, Z, CINZA)
    m.p(X, Y + 14, Z + 1, CAL)
    m.p(X, Y + 15, Z + 1, 'light_blue_concrete')
    m.p(X, Y + 16, Z + 1, OURO)
    cruz(m, X, Y + 19, Z, 4)
    for i in (-8, 8):
        m.c(X + i, Y, Z + 1, X + i, Y + 14, Z + 1, BAS)
    for i in (-12, 12):
        m.laje(X + i - 1, Z + 1, X + i + 1, Z + 1, Y + 3, CINZA)
        m.c(X + i, Y + 2, Z + 1, X + i, Y + 4, Z + 1, CINZA)
        m.p(X + i, Y + 3, Z + 1, LUZ)


def nave(m):
    m.c(X - 10, Y, -144, X + 10, Y + 12, Z - 5, BR)
    m.c(X - 9, Y, -143, X + 9, Y + 11, Z - 5, AR)
    m.laje(X - 10, -144, X + 10, Z - 5, Y - 1, 'polished_diorite')
    telhado(m, X - 10, -144, X + 10, Z - 5, Y + 13, duas=True)
    for i in (-1, 1):
        for j in range(-140, -109, 6):
            x = X + 10 * i
            m.c(x, Y + 3, j - 1, x, Y + 9, j + 1, BAS)
            for k, cor in enumerate(('blue_stained_glass', 'yellow_stained_glass', 'red_stained_glass')):
                m.c(x, Y + 4, j + k - 1, x, Y + 8, j + k - 1, cor)
            m.p(x, Y + 9, j, 'yellow_stained_glass')
            x = X + 9 * i
            m.c(x, Y, j + 3, x, Y + 10, j + 3, 'quartz_pillar')
            m.p(x, Y + 3, j + 3, 'lantern')
        a, b = sorted((X + 3 * i, X + 7 * i))
        for j in range(-130, -109, 3):
            m.laje(a, j, b, j, Y, 'dark_oak_stairs@S')
            m.laje(a, j - 1, b, j - 1, Y, 'dark_oak_slab')
    # Abóbada de madeira, nervuras e três lustres.
    for i in range(-9, 10):
        y = Y + 12 - max(0, abs(i) - 5)
        m.laje(X + i, -143, X + i, Z - 6, y, TABUA)
        for j in range(-140, -109, 6):
            m.p(X + i, y - 1, j, CEDRO)
    for j in (-136, -124, -112):
        m.c(X, Y + 8, j, X, Y + 11, j, 'iron_chain@y')
        m.disco(X, Y + 7, j, 1, OURO)
        for dx, dz in ((0, 2), (0, -2), (2, 0), (-2, 0)):
            m.p(X + dx, Y + 7, j + dz, LUZ)
        m.p(X, Y + 6, j, 'lantern@suspensa')
    for i in (-2, 2):
        m.laje(X + i, -134, X + i, -107, Y - 1, BAS)
    m.laje(X - 1, -135, X + 1, -107, Y, 'red_carpet')
    # Capela-mor com talha dourada.
    m.laje(X - 8, -143, X + 8, -137, Y, CAL)
    m.laje(X - 8, -136, X + 8, -136, Y, 'quartz_stairs@N')
    m.c(X - 6, Y + 1, -143, X + 6, Y + 10, -143, CEDRO)
    for i in (-6, -4, 4, 6):
        m.c(X + i, Y + 1, -142, X + i, Y + 9, -142, OURO)
        m.p(X + i, Y + 10, -142, LUZ)
    m.c(X - 3, Y + 2, -142, X + 3, Y + 9, -142, 'blue_concrete')
    cruz(m, X, Y + 3, -141, 6, OURO)
    m.c(X - 2, Y + 1, -139, X + 2, Y + 1, -138, CAL)
    for i in (-3, 3):
        m.p(X + i, Y + 1, -139, OURO)
        m.p(X + i, Y + 2, -139, 'lantern')


def escadaria(m):
    for z in range(-89, -64):
        y = m.y(X, z)
        for i in (-6, 6):
            x = X + i
            m.c(x, y - 10, z, x, y - 1, z, PEDRA)
            m.c(x, y, z, x, y + 5, z, AR)
            m.p(x, y, z, GRADE)
            if z in (-88, -81, -73, -66):
                m.poste(x, y, z)
            x += i // 3
            m.c(x - 1, y - 9, z, x + 1, y - 1, z, 'moss_block')
            m.c(x - 1, y, z, x + 1, y + 4, z, AR)
            m.laje(x - 1, z, x + 1, z, y, 'azalea_leaves')
            if z % 3 == 0:
                m.p(x, y, z, 'azalea_leaves_flowered')
    m.laje(-59, -89, -58, -89, 130, GRADE)
    m.laje(-52, -89, -46, -89, 130, GRADE)
    m.laje(-32, -89, -17, -89, 130, GRADE)
    for x in (-51, -23):
        m.poste(x, 130, -91)
    for x in (-50, -28):
        mosaico(m, x, 129, -96, 3)
    m.placa(-43, 116, -64, 'S', 'Igreja de|Nossa Senhora|do Monte')
    m.placa(-34, 130, -99, 'S', 'Igreja|do Monte|Nave central')
    m.placa(-54, 130, -95, 'E', '< Lago|Largo da Fonte')
    # O limite do adro prolonga-se num mirante sobre a ilha de pedra.
    m.laje(-58, -127, -58, -104, 130, GRADE)
    m.reserva[rect(-64, -103, -58, -96)] = True
    m.laje(-64, -103, -58, -96, 129, CINZA)
    m.c(-65, 130, -103, -58, 134, -96, AR)
    for z in (-103, -96):
        m.c(-63, 118, z, -63, 128, z, PEDRA)
        m.laje(-64, z, -58, z, 130, GRADE)
    m.laje(-64, -102, -64, -97, 130, 'glass_pane')
    m.placa(-56, 130, -98, 'E', 'Vista do adro|Ilha de pedra')


def cestos(m):
    # Patins compridos, caixa entrelaçada e dois lugares vermelhos.
    for x, z in ((-32, -60), (-26, -60), (-49, -59)):
        for i in (-2, 2):
            m.laje(x + i, z - 2, x + i, z + 3, 116, 'dark_oak_slab')
            m.p(x + i, 116, z + 4, 'dark_oak_stairs@S')
        m.laje(x - 2, z - 2, x + 2, z + 2, 116, 'bamboo_mosaic')
        m.laje(x - 2, z - 2, x + 2, z - 2, 117, 'bamboo_planks')
        for i in (-2, 2):
            m.laje(x + i, z - 1, x + i, z + 1, 117, 'oak_slab')
        m.laje(x - 1, z - 1, x + 1, z, 117, 'red_carpet')
    m.placa(-29, 116, -56, 'S', 'Carros|de cesto|< Descida')
    m.placa(-50, 116, -52, 'E', '< Colégio|Jardim e lago')
    m.placa(-23, 116, -53, 'O', 'Monte Palace|Teleférico|Babosas >')
    # Frente de rua que acompanha a volta junto à escadaria.
    casa(m, -14, 119, -76, -4, -62, 'smooth_sandstone', 2)
    for x in range(-14, -3):
        m.laje(x, -61, x, -59, 122, BR if x % 4 < 2 else 'red_wool')


def construir(m):
    nave(m)
    for i in (-12, 12):
        torre(m, X + i, i == 12)
    fachada(m)
    escadaria(m)
    cestos(m)
