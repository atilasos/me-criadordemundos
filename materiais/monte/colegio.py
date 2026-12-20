"""Antigo Grande Hotel Belmonte, ala escolar, campo e jardim de buxo."""

from arquitetura import janela, mosaico, telhado
from encosta import AR, BR, CAL, CINZA, GRADE, LUZ, RELVA, TABUA, TELHA, VIDRO

MARFIM = 'smooth_sandstone'
PORTADA = 'dark_prismarine'
BALAUSTRE = 'birch_fence'


def mansardas(m):
    # Cinco águas-furtadas para o jardim e cinco para o Caminho do Monte.
    for lado in (-1, 1):
        x = -127 + lado * 10
        for z in range(2, 27, 6):
            for a in range(5):
                i = x - a * lado
                m.c(i, 115, z - 2, i, 118, z + 2, MARFIM)
                m.laje(i, z - 1, i, z + 1, 119, CAL)
                for k in range(-2, 3):
                    m.p(i, 120 - abs(k), z + k, TELHA)
            m.c(x, 115, z - 1, x, 117, z + 1, CAL)
            m.c(x, 115, z, x, 117, z, PORTADA)
            for k in range(-2, 3):
                m.p(x + lado, 120 - abs(k), z + k, TELHA)
            m.p(x, 121, z, GRADE)
        for i in (-131, -123):
            z = 14 + lado * 16
            for a in range(5):
                j = z - a * lado
                m.c(i - 2, 115, j, i + 2, 118, j, MARFIM)
                for k in range(-2, 3):
                    m.p(i + k, 120 - abs(k), j, TELHA)
            m.c(i, 115, z, i, 117, z, PORTADA)


def belmonte(m):
    x, z, u, w = -138, -3, -116, 31
    for y in (100, 105, 110):
        m.c(x, y, z, u, y + 4, w, MARFIM)
        m.c(x + 1, y, z + 1, u - 1, y + 3, w - 1, AR)
        m.laje(x + 1, z + 1, u - 1, w - 1, y - 1, 'birch_planks')
        m.aro(x, z, u, w, y + 4, CAL)
        for i in (x, u):
            for j in range(-2, 31, 4):
                m.c(i, y, j - 1, i, y + 3, j + 1, CAL)
                m.c(i, y + 1, j, i, y + 3, j, VIDRO)
                for b in (j - 1, j + 1):
                    m.c(i, y + 1, b, i, y + 3, b, PORTADA)
        for j in (z, w):
            for i in range(-135, -118, 4):
                m.c(i - 1, y, j, i + 1, y + 3, j, CAL)
                m.c(i, y + 1, j, i, y + 3, j, VIDRO)
                for a in (i - 1, i + 1):
                    m.c(a, y + 1, j, a, y + 3, j, PORTADA)
        for i in (-133, -122):
            for j in (3, 14, 25):
                m.p(i, y - 1, j, LUZ)
                m.p(i, y + 4, j, LUZ)
    # O acesso do recreio superior abre-se no andar da varanda.
    m.c(-129, 105, -3, -125, 108, -3, AR)
    m.laje(-130, -5, -124, -3, 104, CAL)
    m.laje(-130, -5, -124, -5, 105, 'quartz_stairs@N')
    m.c(-130, 106, -5, -124, 109, -4, AR)
    # Colunata e balaustrada viradas ao jardim, com retorno a sul.
    m.laje(-116, -3, -111, 35, 104, CAL)
    m.laje(-138, 32, -111, 35, 104, CAL)
    for j in range(0, 34, 4):
        m.p(-111, 100, j, 'chiseled_quartz_block')
        m.c(-111, 101, j, -111, 103, j, 'quartz_pillar')
    for i in range(-137, -113, 4):
        m.c(i, 100, 35, i, 103, 35, 'quartz_pillar')
    m.laje(-138, 35, -111, 35, 105, BALAUSTRE)
    m.laje(-111, -3, -111, 35, 105, BALAUSTRE)
    m.laje(-138, 32, -138, 35, 105, BALAUSTRE)
    for j in range(0, 34, 4):
        m.p(-111, 105, j, CAL)
    for y in (100, 105):
        m.c(-116, y, 13, -116, y + 3, 15, AR)
        m.c(-129, y, 31, -125, y + 3, 31, AR)
        m.c(-116, y, 12, -116, y + 3, 12, 'quartz_pillar')
        m.c(-116, y, 16, -116, y + 3, 16, 'quartz_pillar')
        m.laje(-116, 12, -116, 16, y + 4, CAL)
    m.laje(-116, 9, -110, 19, 109, CAL)
    for j in (9, 12, 16, 19):
        m.c(-111, 105, j, -111, 108, j, 'quartz_pillar')
    # Remate da varanda principal, sobre o vão central.
    for j in range(10, 19):
        y = 110 + (4 - abs(j - 14)) // 2
        m.c(-111, 110, j, -111, y, j, CAL)
        m.p(-111, y + 1, j, 'quartz_slab')
    m.p(-111, 111, 14, 'chiseled_quartz_block')
    for i in (-138, -116):
        for j in (-3, 31):
            m.c(i, 100, j, i, 114, j, CAL)
    telhado(m, x, z, u, w, 115)
    mansardas(m)
    interior(m)


def interior(m):
    # As salas são uma interpretação livre. A escada em U liga três pisos.
    for y in (100, 105, 110):
        for z in (8, 20):
            m.c(-137, y, z, -117, y + 3, z, BR)
            m.c(-129, y, z, -126, y + 2, z, AR)
        for z in (3, 14, 25):
            for i in (-133, -122):
                m.p(i, y + 4, z, LUZ)
        m.laje(-128, 10, -127, 18, y, 'blue_carpet')
    for y in (100, 105):
        for k in range(5):
            z = 11 + k if y == 100 else 17 - k
            x = -136 if y == 100 else -133
            m.c(x, y + k, z, x + 1, y + 6, z, AR)
            m.laje(x, z, x + 1, z, y + k, 'spruce_stairs@' + ('S' if y == 100 else 'N'))
            m.laje(x + 2, z, x + 2, z, y + k, 'spruce_fence')
            if k:
                m.c(x, y, z, x + 1, y + k - 1, z, TABUA)
    # Biblioteca, bússola em mosaico e leitura junto à varanda.
    for i in (-137, -117):
        for z in (0, 2, 4, 22, 24, 27):
            m.c(i, 100, z, i, 102, z + 1, 'bookshelf')
    for z in (3, 25):
        m.laje(-133, z, -131, z + 1, 100, 'oak_planks')
        m.banco(-134, 100, z - 2, 'S', 5)
        m.banco(-134, 100, z + 3, 'N', 5)
        m.laje(-123, z, -121, z + 1, 100, 'oak_planks')
        m.banco(-124, 100, z - 2, 'S', 5)
    mosaico(m, -122, 99, 14, 3)
    # Salas de aula nos patamares de cima.
    for y in (105, 110):
        for z in (0, 22):
            m.c(-137, y + 1, z, -137, y + 2, z + 5, 'green_concrete')
            m.laje(-136, z, -136, z + 5, y, 'spruce_slab')
            for i in (-134, -130, -126, -122):
                for j in (z, z + 4):
                    m.laje(i, j, i, j + 1, y, 'oak_planks')
                    m.laje(i + 1, j, i + 1, j + 1, y, 'spruce_stairs@E')
            m.c(-118, y, z, -118, y + 2, z + 1, 'bookshelf')
    m.placa(-119, 100, 11, 'E', 'Biblioteca|e salas|do colégio')
    m.placa(-130, 105, 9, 'S', 'Antigo Hotel|Belmonte|Colégio desde|1958')


def buxo(m):
    # Quatro canteiros de cantos cortados em torno de dois passeios perpendiculares.
    m.laje(-109, 1, -73, 28, 99, MARFIM)
    m.aro(-108, 1, -73, 28, 99, 'polished_diorite')
    for cx in (-99, -86):
        for cz in (8, 21):
            for a in range(-5, 6):
                for b in range(-4, 5):
                    x, z = cx + a, cz + b
                    d = abs(a) + abs(b)
                    if d > 7:
                        continue
                    m.p(x, 99, z, RELVA)
                    if abs(a) == 5 or abs(b) == 4 or d == 7:
                        m.p(x, 100, z, 'azalea_leaves')
                    elif d == 3:
                        m.p(x, 100, z, ('white_tulip', 'pink_tulip', 'allium')[a % 3])
                    elif abs(a) == abs(b) == 1:
                        m.p(x, 100, z, 'fern')
            m.palmeira(cx, 100, cz, 9 if cx == -99 else 7)
    # Canteiro estreito ao fundo e floreiras na escadaria.
    for i in (-102, -90, -78):
        m.canteiro(i, -3, i + 9, -2, 100, ('white_tulip', 'blue_orchid', 'allium'))
        m.laje(i, -4, i + 9, -4, 100, 'azalea_leaves')
    for i in (-109, -103):
        m.p(i, 100, 0, 'chiseled_quartz_block')
        m.p(i, 101, 0, PORTADA)
        m.p(i, 102, 0, 'azalea_leaves_flowered')
    m.laje(-105, 31, -78, 32, 99, RELVA)
    m.aro(-105, 31, -78, 32, 100, 'azalea_leaves')
    for x in range(-104, -78, 4):
        m.p(x, 100, 31, 'azalea_leaves_flowered')
    for i in (-109, -105, -81):
        m.canteiro(i, 2, i, 3, 100)
        m.canteiro(i, 26, i, 27, 100)
    # Pequeno aviário junto ao recreio, com cobertura de zinco.
    m.disco(-76, 99, 14, 3, RELVA)
    m.disco(-76, 100, 14, 3, 'azalea_leaves', 2.4)
    for y in (100, 101, 102):
        m.aro(-78, 12, -74, 16, y, GRADE)
        m.p(-76, y, 14, 'oak_fence')
    m.disco(-76, 103, 14, 3, 'smooth_stone_slab')
    m.disco(-76, 103, 14, 2, 'iron_block')
    for i, j in ((-2, -2), (-2, 2), (2, -2), (2, 2)):
        m.c(-76 + i, 100, 14 + j, -76 + i, 102, 14 + j, PORTADA)
    m.disco(-76, 104, 14, 1, 'oxidized_copper')
    m.p(-76, 105, 14, 'lantern')
    m.banco(-101, 100, 29, 'N', 6)
    m.banco(-88, 100, 29, 'N', 6)
    for x, z in ((-109, 5), (-109, 24), (-79, 25), (-79, 4), (-67, 30), (-45, 30)):
        m.poste(x, 100, z)
    # Baloiços e recreio.
    m.laje(-73, 19, -64, 26, 99, 'brown_terracotta')
    for i in (-72, -65):
        m.c(i, 100, 22, i, 104, 22, 'blue_concrete')
    m.laje(-72, 22, -65, 22, 104, 'yellow_concrete')
    for i in (-71, -70, -67, -66):
        m.c(i, 101, 22, i, 103, 22, 'iron_chain@y')
        m.p(i, 100, 22, 'red_carpet')
    for z in (8, 16, 24):
        m.laje(-58, z - 2, -41, z + 2, 99, 'cyan_terracotta')
    # Cobertura leve do pavilhão a nascente.
    for x in (-61, -37):
        for z in (5, 13, 21, 29):
            m.c(x, 100, z, x, 107, z, 'iron_block')
    for x in range(-63, -34):
        y = 110 - abs(x + 49) // 5
        m.laje(x, 3, x, 31, y, BR)
        for z in (5, 13, 21, 29):
            m.p(x, y - 1, z, LUZ if x == -49 else CINZA)
    m.laje(-109, 34, -36, 34, 100, GRADE)
    m.placa(-70, 100, 11, 'O', 'Recreio|do colégio|Pavilhão >')


def ala(m):
    # Ala comprida de dois pisos voltada para o recreio superior.
    x, z, u, w = -112, -36, -59, -23
    for y in (106, 111):
        m.c(x, y, z, u, y + 4, w, BR)
        m.c(x + 1, y, z + 1, u - 1, y + 3, w - 1, AR)
        m.laje(x + 1, z + 1, u - 1, w - 1, y - 1, 'birch_planks')
        m.aro(x, z, u, w, y + 4, CAL)
        for i in range(-109, -60, 5):
            for j in (z, w):
                janela(m, i, y + 1, j, 'S', VIDRO, PORTADA, 2)
            m.p(i, y + 4, -30, LUZ)
        m.c(-106, y, -24, -106, y + 3, -24, 'bookshelf')
        m.c(-79, y, -30, -66, y + 2, -30, 'bookshelf')
        for i in range(-103, -79, 6):
            for j in (-32, -27):
                m.laje(i, j, i + 2, j, y, 'oak_planks')
                m.banco(i, y, j + 1, 'N', 3)
    for i in (-107, -84, -65):
        m.c(i, 106, w, i + 2, 109, w, AR)
        m.laje(i - 1, w + 1, i + 3, w + 2, 109, CAL)
    for k in range(5):
        m.c(-110, 106 + k, -33 + k, -109, 112, -33 + k, AR)
        m.laje(-110, -33 + k, -109, -33 + k, 106 + k, 'spruce_stairs@S')
    telhado(m, x, z, u, w, 116)
    for i in (-115, -97, -78, -57):
        m.poste(i, 106, -18)
    mosaico(m, -94, 105, -13, 4)
    for x in (-111, -101):
        m.laje(x, -13, x + 1, -7, 105, RELVA)
        m.arvore(x, 106, -10, 7, 3, 5)
    for j in range(-7, 0):
        m.p(-109, m.y(-106, j), j, GRADE)
        m.p(-103, m.y(-106, j), j, GRADE)
    for a, b in ((-123, -110), (-102, -55)):
        m.laje(a, -5, b, -5, 106, GRADE)
    # Mesas de ténis de mesa junto à fachada das traseiras.
    for i in (-130, -121):
        for j in (-12, -8):
            m.laje(i - 1, j, i + 1, j, 106, GRADE)
        m.laje(i - 1, -13, i + 1, -7, 107, 'cyan_terracotta')
        m.laje(i - 1, -10, i + 1, -10, 108, 'quartz_slab')
    for x in (-123, -115):
        m.c(x, 106, -38, x, 110, -38, CAL)
        m.p(x, 111, -38, 'lantern')
    m.laje(-123, -38, -115, -38, 110, PORTADA)
    m.placa(-121, 106, -37, 'N', 'Colégio|Infante Dom|Henrique', '< Belvedere|Igreja >|Cestos >')
    m.placa(-108, 100, 1, 'S', 'Subida|ao portão|e à igreja')
    m.placa(-103, 106, -13, 'O', 'Campo >|de jogos', '< Belmonte|Jardim|do colégio')


def campo(m):
    m.laje(-7, -64, 42, -30, 111, 'green_concrete')
    for i in range(-6, 42, 8):
        m.laje(i, -63, i + 3, -31, 111, 'lime_terracotta')
    m.aro(-5, -62, 40, -32, 111, BR)
    m.laje(17, -62, 17, -32, 111, BR)
    m.disco(17, 111, -47, 6, BR, 5.25)
    m.p(17, 111, -47, BR)
    for i, s in ((-5, 1), (40, -1)):
        a, b = sorted((i, i + 7 * s))
        m.aro(a, -55, b, -39, 111, BR)
        for z in (-50, -44):
            m.c(i, 112, z, i, 115, z, CAL)
        m.laje(i, -50, i, -44, 115, CAL)
        m.c(i - 2 * s, 112, -50, i - 2 * s, 115, -44, GRADE)
    for z in (-67, -27):
        m.c(-10, 112, z, 45, 114, z, GRADE)
    for x in (-10, 45):
        m.c(x, 112, -67, x, 114, -27, GRADE)
        m.c(x, 112, -38, x, 114, -34, AR)
        for z in (-66, -28):
            m.c(x, 112, z, x, 120, z, CINZA)
            m.c(x, 121, z - 1, x, 121, z + 1, LUZ)
    m.placa(-12, 112, -34, 'O', 'Campo|de jogos')


def construir(m):
    belmonte(m)
    buxo(m)
    ala(m)
    campo(m)
    m.placa(-112, 100, 17, 'E', 'Colégio|Infante Dom|Henrique', 'Jardim|do colégio')
    m.placa(-141, 100, 23, 'O', 'Colégio|Infante Dom|Henrique', '< Monte Palace|Igreja >')
