"""Palacete, lago com arcada e jardins do Monte Palace."""

from arquitetura import arco, mosaico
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

VERMELHO = 'red_concrete'
VARANDA = 'mangrove_fence'
ROSADO = 'pink_terracotta'
PEDRA_CLARA = 'polished_diorite'
VERDE = 'dark_prismarine'


def azulejos(m, x, y, z, n):
    """Painel de azulejaria em pequenos módulos azuis sobre fundo branco."""
    m.c(x - 1, y, z, x + n, y + 5, z, BAS)
    for i in range(n):
        for j in range(4):
            azul = (i % 4, j) in ((0, 1), (0, 2), (1, 3), (2, 3), (3, 2), (3, 1), (1, 0), (2, 0))
            m.p(x + i, y + 1 + j, z, 'blue_concrete' if azul else CAL)


def telha_estampada(m):
    # Cobertura íngreme. Losangos claros na telha e águas-furtadas com pináculo.
    for i in range(-87, -54):
        for j in range(132, 155):
            k = min(i + 87, -55 - i, j - 132, 154 - j)
            d = min(abs(i - a) for a in (-79, -63)) if abs(j - 143) >= 11 - k else abs(abs(j - 143) - 5)
            t = CAL if d + abs(k - 4) == 2 or k == 0 else TELHA
            if abs(j - 143) == 11 - k and abs(i + 71) == 16 - k:
                t = ROSADO
            m.p(i, 88 + k, j, t)
    # Empenas brancas. O telhado de cada vão entra na cobertura principal.
    for lado in (-1, 1):
        for x in (-83, -71, -59):
            for k in range(-3, 4):
                frente = 143 + lado * 11
                h = 96 - 2 * abs(k)
                for d in range(9 - 2 * abs(k)):
                    z = frente - lado * d
                    m.c(x + k, 88 + d, z, x + k, h, z, BR if not d else TELHA)
                    m.p(x + k, h, z, ROSADO if not d else TELHA)
                m.p(x + k, h + 1, frente, CINZA)
            m.c(x - 1, 88, frente, x + 1, 91, frente, 'gray_stained_glass')
            m.p(x, 92, frente, BAS)
            m.c(x, 98, frente, x, 99, frente, GRADE)
        frente = -71 + lado * 16
        for k in range(-3, 4):
            h = 96 - 2 * abs(k)
            for d in range(9 - 2 * abs(k)):
                i = frente - lado * d
                m.c(i, 88 + d, 143 + k, i, h, 143 + k, BR if not d else TELHA)
                m.p(i, h, 143 + k, ROSADO if not d else TELHA)
        m.c(frente, 88, 142, frente, 91, 144, 'gray_stained_glass')
        m.c(frente, 97, 143, frente, 99, 143, GRADE)
    # Cumeeira e chaminés.
    m.laje(-77, 143, -65, 143, 99, TELHA)
    for i in (-84, -58):
        for j in (135, 151):
            m.c(i, 88, j, i, 95, j, ROSADO)
            m.p(i, 96, j, CAL)
            m.p(i, 97, j, GRADE)


def palacete(m):
    x, z, u, w = -87, 132, -55, 154
    for y in (73, 78, 83):
        m.c(x, y, z, u, y + 4, w, PEDRA_CLARA)
        m.c(x + 1, y, z + 1, u - 1, y + 3, w - 1, AR)
        m.laje(x + 1, z + 1, u - 1, w - 1, y - 1, 'birch_planks')
        m.aro(x - 1, z - 1, u + 1, w + 1, y + 4, CINZA)
        for i in range(-83, -56, 6):
            for j in (z, w):
                m.c(i - 1, y + 1, j, i + 1, y + 3, j, BAS)
                m.c(i, y + 1, j, i, y + 3, j, 'gray_stained_glass')
                m.laje(i - 1, j, i + 1, j, y + 4, CAL)
        for j in (136, 143, 150):
            for i in (x, u):
                m.c(i - 1 if i == x else i, y + 1, j - 1, i if i == x else i + 1, y + 3, j + 1, BAS)
                m.c(
                    i - 1 if i == x else i,
                    y + 1,
                    j,
                    i if i == x else i + 1,
                    y + 3,
                    j,
                    'gray_stained_glass',
                )
                m.laje(i, j - 1, i, j + 1, y + 4, CAL)
        for i in (x, u):
            for j in (z, w):
                m.c(i, y, j, i, y + 4, j, CAL)
        # Exposição de pedras, padrões e cores em salas abertas.
        for i, b in enumerate(
            ('amethyst_block', 'gold_block', 'lapis_block', 'quartz_block', 'emerald_block')
        ):
            a = -79 + 4 * i
            for j in (138, 148):
                m.p(a, y, j, CAL)
                m.p(a, y + 1, j, b)
                m.p(a, y + 4, j, LUZ)
        m.laje(-85, 143, -56, 143, y, 'red_carpet')
    m.laje(-89, 130, -53, 156, 87, CINZA)
    m.aro(-89, 130, -53, 156, 88, GRADE)
    for i in (x, u):
        m.c(i - 1, 73, 142, i + 1, 76, 144, AR)
    m.c(-72, 73, 154, -70, 76, 154, AR)
    # Lanços em direções contrárias, ligados por um patamar.
    for i in range(5):
        m.c(-84 + i, 73 + i, 134, -84 + i, 79, 135, AR)
        m.laje(-84 + i, 134, -84 + i, 135, 73 + i, 'oak_stairs@E')
        m.c(-75 - i, 78 + i, 134, -75 - i, 84, 135, AR)
        m.laje(-75 - i, 134, -75 - i, 135, 78 + i, 'oak_stairs@O')
    azulejos(m, -73, 73, 133, 12)
    telha_estampada(m)
    m.placa(-52, 73, 146, 'E', 'Monte Palace|Palácio|e galeria')
    m.placa(-70, 73, 127, 'S', 'Pagode|e Belvedere', 'Galeria|Monte Palace')
    for x, z in ((-95, 132), (-95, 152), (-47, 132), (-49, 156), (-87, 161), (-61, 162)):
        m.palmeira(x, 73, z, 11)
    for i in (-85, -66):
        m.canteiro(i, 127, i + 9, 129, 73, ('poppy', 'white_tulip', 'pink_tulip'))
    m.banco(-82, 73, 157, 'S', 6)


def lago_central(m):
    # Lago assimétrico e ilhota das cicas.
    for x in range(-32, 28):
        for z in range(80, 124):
            q = ((x + 3) / 28) ** 2 + ((z - 102 + 0.20 * (x + 3)) / 18) ** 2
            if q < 1.17:
                m.p(x, 68, z, 'mossy_cobblestone')
            if q <= 1:
                m.p(x, 66, z, 'gravel')
                m.c(x, 67, z, x, 68, z, AGUA)
    m.disco(-5, 68, 106, 5, 'mossy_cobblestone')
    m.disco(-5, 69, 106, 4, RELVA)
    for i, j, h in ((-7, 107, 9), (-4, 104, 7), (-3, 108, 5)):
        m.palmeira(i, 70, j, h)
    for x in range(-7, -2):
        m.p(x, 70, 105, 'fern')
    # A água entra no lago sobre uma galeria de arcos de pedra.
    for x in range(-25, 13, 6):
        for z in (83, 85):
            arco(m, x, 69, z, 3, 6, 'mossy_stone_bricks')
    m.laje(-29, 82, 15, 86, 75, 'stone_bricks')
    m.laje(-29, 82, 15, 82, 76, 'spruce_fence')
    for a, b in ((-29, -22), (-16, 15)):
        m.laje(a, 86, b, 86, 76, GRADE)
    for i in range(7):
        m.c(16 + i, 68, 83, 16 + i, 74 - i, 85, PEDRA)
        m.laje(16 + i, 83, 16 + i, 85, 75 - i, 'stone_brick_stairs@O')
        m.c(-30, 68, 81 + i, -28, 74 - i, 81 + i, PEDRA)
        m.laje(-30, 81 + i, -28, 81 + i, 75 - i, 'stone_brick_stairs@N')
    m.laje(-30, 81, -28, 83, 75, PEDRA)
    m.laje(-30, 82, -28, 84, 76, AR)
    m.laje(-21, 86, -17, 93, 67, 'gravel')
    m.laje(-21, 86, -17, 93, 68, AGUA)
    # A nascente fica contida na arcada. A lâmina já cai em vez de criar
    # novas nascentes a toda a altura da cascata.
    m.laje(-20, 86, -18, 86, 76, AGUA)
    m.laje(-20, 87, -18, 87, 76, 'water@1')
    m.c(-20, 69, 87, -18, 75, 87, 'water@8')
    m.laje(-21, 85, -17, 85, 76, 'mossy_cobblestone')
    for x in (-21, -17):
        m.laje(x, 86, x, 87, 76, 'mossy_cobblestone')
    # Rochas, bancos e folhagem nos pontos de onde se vê o palácio.
    for x, z in ((24, 113), (21, 117), (-29, 119), (-32, 96), (17, 80), (4, 121)):
        m.palmeira(x, 69, z, 8)
    for x in (8, 13):
        m.banco(x, 69, 119, 'N', 5)
    m.banco(25, 69, 97, 'O', 6)
    m.canteiro(26, 104, 27, 110, 69)
    m.canteiro(-17, 121, -4, 122, 69, ('red_tulip', 'pink_tulip', 'white_tulip'))
    m.placa(28, 69, 104, 'N', 'Lago central|< Cascata|Palácio >')
    m.placa(-32, 69, 116, 'E', 'Palácio >|< Pagode')


def cobertura(m, x, y, z, r):
    # Telha vidrada, canto levantado e faixa dourada sob o beirado.
    for i in range(-r, r + 1):
        for j in range(-r, r + 1):
            t = max(abs(i), abs(j))
            h = y + (r - t) // 2 + int(abs(i) + abs(j) >= 2 * r - 1)
            m.p(x + i, h, z + j, VERMELHO if t == r else TELHA)
            if t == r and abs(i) + abs(j) >= 2 * r - 1:
                m.p(x + i, h + 1, z + j, 'gold_block')
    m.disco(x, y + r // 2 + 1, z, 1, VERMELHO)


def pagode(m, x, y, z, duplo=True):
    m.laje(x - 5, z - 5, x + 5, z + 5, y - 1, TABUA)
    for i in (-4, 4):
        for j in (-4, 4):
            m.c(x + i, y, z + j, x + i, y + 5, z + j, VERMELHO)
            m.p(x + i, y + 4, z + j, 'gold_block')
    for i in (-5, 5):
        for a, b in ((-4, -2), (2, 4)):
            m.laje(x + i, z + a, x + i, z + b, y, VARANDA)
            m.laje(x + a, z + i, x + b, z + i, y, VARANDA)
    m.aro(x - 4, z - 4, x + 4, z + 4, y + 4, VERMELHO)
    m.p(x, y + 5, z, LUZ)
    cobertura(m, x, y + 5, z, 6)
    if duplo:
        m.c(x - 2, y + 7, z - 2, x + 2, y + 10, z + 2, VERMELHO)
        for i in (-2, 2):
            m.c(x + i, y + 8, z - 1, x + i, y + 9, z + 1, 'yellow_stained_glass')
            m.c(x - 1, y + 8, z + i, x + 1, y + 9, z + i, 'yellow_stained_glass')
        cobertura(m, x, y + 10, z, 4)
        m.c(x, y + 13, z, x, y + 15, z, 'gold_block')


def oriental(m):
    for i in range(-15, 16):
        for j in range(-13, 14):
            q = (i / 14) ** 2 + (j / 11) ** 2
            x, z = 72 + i, 10 + j
            if q <= 1.15:
                m.p(x, 93, z, 'mossy_cobblestone')
            if q < 1:
                m.p(x, 92, z, VERDE)
                m.p(x, 93, z, AGUA)
    # Ponte arqueada branca com varandins vermelhos.
    for x in range(55, 90):
        d = abs(x - 72)
        # Um patamar no centro permite atravessar em ambos os sentidos.
        y = 94 + max(0, (17 - d) // 4)
        m.laje(x, 8, x, 12, y - 1, CAL)
        if d in (13, 9, 5, 1):
            m.laje(x, 8, x, 12, y - 1, 'quartz_stairs@' + ('E' if x < 72 else 'O'))
        for z in (8, 12):
            m.p(x, y, z, VARANDA)
            if d in (4, 12, 16):
                m.p(x, y, z, VERMELHO)
                m.p(x, y + 1, z, 'lantern')
    # Torii à entrada, junto ao lago.
    for x in (52, 54):
        for z in (7, 13):
            m.c(x, 94, z, x, 101, z, VERMELHO)
            m.p(x, 94, z, BAS)
        m.laje(x, 6, x, 14, 99, VERMELHO)
        m.laje(x, 5, x, 15, 101, VERMELHO)
        m.laje(x, 5, x, 15, 102, VERDE)
    m.laje(52, 10, 54, 10, 100, 'gold_block')
    pagode(m, 90, 94, 10, False)
    for x, z in ((60, 2), (79, -2), (63, 21), (82, 21)):
        m.disco(x, 94, z, 1, PEDRA_CLARA)
        m.c(x, 95, z, x, 96, z, CINZA)
        m.p(x, 97, z, LUZ)
        m.disco(x, 98, z, 1, 'polished_andesite_slab')
        m.p(x, 98, z, CINZA)
        m.p(x, 99, z, 'lantern')
    for x, z in ((54, 0), (68, 28), (92, -4), (93, 24), (50, 22), (86, 17)):
        m.palmeira(x, 94, z, 8)
    for x in range(57, 78, 2):
        m.c(x, 94, -8, x, 101 + x % 5, -8, 'bamboo_block')
        m.disco(x, 102 + x % 5, -8, 2, 'jungle_leaves')
    m.canteiro(71, 22, 79, 23, 94, ('azalea', 'flowering_azalea'))
    m.canteiro(78, 26, 88, 27, 94, ('cornflower', 'pink_tulip', 'allium'))
    m.placa(55, 94, 15, 'O', 'Jardim|oriental|Ponte')
    m.placa(73, 94, 26, 'N', 'Lago central|e palácio', 'Jardim oriental')
    m.placa(85, 94, -5, 'S', 'Saída|C. das Babosas|Teleférico')


def jardim(m):
    # Entrada do Caminho das Babosas e azulejos na alameda.
    for i in (91, 101):
        m.c(i, 113, -110, i, 119, -110, 'mossy_stone_bricks')
        m.p(i, 120, -110, LUZ)
        m.p(i, 121, -110, 'stone_brick_slab')
    m.laje(91, -110, 101, -110, 119, VERDE)
    m.placa(94, 113, -109, 'N', 'Monte Palace|Madeira|Jardim tropical', 'Saída|Igreja <|Babosas >')
    azulejos(m, 86, 113, -104, 7)
    mosaico(m, 102, 112, -102, 3)
    pagode(m, -50, 83, 70)
    for x, z in ((-60, 61), (-42, 63), (-58, 76), (-42, 79)):
        m.arvore(x, 83, z, 10, 3, 5)
    m.placa(-57, 83, 72, 'O', 'Pagode|< J. oriental|Palácio >')
    m.placa(-44, 83, 67, 'E', 'Belvedere|e colégio')
    # Jardim inferior. Talhões de rosas e pequena casa de Santana.
    for x in (-98, -84, -70):
        for z in (180, 192):
            m.laje(x, z, x + 7, z + 5, 64, 'azalea_leaves')
            m.canteiro(x + 1, z + 1, x + 6, z + 4, 64, ('poppy', 'white_tulip', 'red_tulip'))
    for i in range(-5, 6):
        y = 64 + 8 - round(abs(i) * 1.6)
        m.c(-70 + i, 64, 182, -70 + i, y, 188, BR)
        m.c(-70 + i, max(64, y - 1), 181, -70 + i, y + 1, 189, 'yellow_terracotta')
        m.laje(-70 + i, 189, -70 + i, 189, y, VERMELHO)
    m.c(-73, 64, 183, -67, 66, 187, AR)
    m.c(-71, 64, 188, -69, 66, 188, AR)
    for i in (-73, -67):
        m.c(i, 65, 188, i, 66, 188, 'blue_concrete')
    m.placa(-76, 64, 190, 'S', 'Casa|de Santana')
    for x in (-103, -114, -124):
        z = {-103: 50, -114: 46, -124: 46}[x]
        for j in (-5, 5):
            m.arvore(x, m.y(x, z + j), z + j, 21, 5, 6)
    m.placa(-149, 100, 23, 'N', 'Belvedere|Monte Palace')


def construir(m):
    jardim(m)
    palacete(m)
    lago_central(m)
    oriental(m)
