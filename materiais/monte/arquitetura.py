"""Cantaria, telhados de quatro águas, galerias e casario da encosta."""

import numpy as np
from encosta import AR, BAS, BR, CAL, CINZA, LUZ, TABUA, TELHA, VIDRO, R, rect
from scipy import ndimage as nd


def telhado(m, x, z, u, w, y, telha=TELHA, beiral=1, duas=False):
    """Quatro águas com meia telha entre camadas. Em duas águas, empena virada a sul."""
    a, b, c, d = x - beiral, z - beiral, u + beiral, w + beiral
    n = (c - a) // 2 if duas else min(c - a, d - b) // 2
    for k in range(n + 1):
        nivel = y + k // 2
        j, l = (b, d) if duas else (b + k, d - k)
        m.laje(a + k, j, c - k, l, nivel, telha)
        if k % 2:
            m.aro(a + k, j, c - k, l, nivel + 1, 'brick_slab')
        if duas and beiral <= k < n:
            for t in (z, w):
                m.laje(a + k + 1, t, c - k - 1, t, nivel, BR)


def janela(m, x, y, z, lado, vidro=VIDRO, aro=CINZA, altura=3):
    dx, dz = (1, 0) if lado in 'SN' else (0, 1)
    m.c(x, y, z, x + dx, y + altura - 1, z + dz, vidro)
    m.laje(x - dx, z - dz, x + 2 * dx, z + 2 * dz, y + altura, aro)


def cruz(m, x, y, z, h=4, material=BAS):
    m.c(x, y, z, x, y + h - 1, z, material)
    m.laje(x - 1, z, x + 1, z, y + h - 2, material)


def arco(m, x, y, z, r=2, h=5, pedra=BAS):
    """Vão atravessável com imposta e fecho, num pano de parede este-oeste."""
    m.c(x - r, y, z, x + r, y + h, z, pedra)
    m.c(x - r + 1, y, z, x + r - 1, y + h - 2, z, AR)
    m.laje(x - r + 2, z, x + r - 2, z, y + h - 1, AR)


def mosaico(m, x, y, z, r=4):
    """Estrela de oito pontas em calçada clara e escura."""
    for i in range(-r, r + 1):
        for j in range(-r, r + 1):
            a, b = sorted((abs(i), abs(j)))
            cor = BAS if a == 0 or (a == b and a < r) or (a + b == r and a > 0) else CAL
            m.p(x + i, y, z + j, cor if (a, b) != (0, 0) else 'gold_block')


def casa(m, x, y, z, u, w, cor=BR, pisos=1, acesso=True):
    m.patamar(x - 1, z - 1, u + 1, w + 1, y, CINZA)
    for k in range(pisos):
        a = y + k * 5
        m.c(x, a, z, u, a + 4, w, cor)
        m.c(x + 1, a, z + 1, u - 1, a + 3, w - 1, AR)
        m.laje(x + 1, z + 1, u - 1, w - 1, a - 1, TABUA)
        m.aro(x, z, u, w, a + 4, CAL)
        for i in range(x + 2, u - 1, 5):
            for j in (z, w):
                janela(m, i, a + 1, j, 'S', altura=2)
        for j in range(z + 2, w - 1, 5):
            for i in (x, u):
                janela(m, i, a + 1, j, 'E', altura=2)
        m.p((x + u) // 2, a + 4, (z + w) // 2, LUZ)
    if acesso:
        for j in (z, w):
            k = (x + u) // 2
            m.c(k, y, j, k + 1, y + 2, j, AR)
            m.laje(k - 1, j, k + 2, j, y + 3, BAS)
        m.banco(x + 1, y, z + 1, n=3)
    else:
        m.c((x + u) // 2, y, w, (x + u) // 2 + 1, y + 2, w, 'dark_oak_planks')
    telhado(m, x, z, u, w, y + 5 * pisos)
    m.c(x + 2, y + 5 * pisos + 1, z + 2, x + 2, y + 5 * pisos + 3, z + 2, BR)
    m.p(x + 2, y + 5 * pisos + 4, z + 2, 'brick_slab')


def povoar(m):
    """Casas de enquadramento nas manchas de telha que não tocam nos monumentos."""
    zona = (
        (m.x < -170)
        | (m.x > 308)
        | (m.z > 244)
        | (m.z < -236)
        | ((m.x > 15) & (m.x < 235) & (m.z < -160))
        | ((m.x > 100) & (m.z > 30))
    )
    mancha = (m.uso == 3) & zona
    grupo, _ = nd.label(nd.binary_dilation(mancha, iterations=2))
    cores = [BR, BR, 'smooth_sandstone', 'yellow_terracotta', 'white_terracotta']
    for ix, iz in nd.find_objects(grupo):
        if mancha[ix, iz].sum() < 21:
            continue
        x, z = (ix.start + ix.stop) // 2 - R, (iz.start + iz.stop) // 2 - R
        a, b = np.clip([(ix.stop - ix.start) // 2, (iz.stop - iz.start) // 2], 4, 9)
        if max(abs(x), abs(z)) > R - 15:
            continue
        area = rect(x - a - 3, z - b - 3, x + a + 3, z + b + 3)
        if m.reserva[area].any() or np.ptp(m.h[area]) > 14:
            continue
        casa(
            m,
            x - a,
            m.y(x, z),
            z - b,
            x + a,
            z + b,
            str(m.rng.choice(cores)),
            int(m.rng.integers(1, 3)),
            False,
        )
