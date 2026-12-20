"""Fotografias virtuais da malha final, com materiais próprios e luz do fim da manhã."""

import argparse
import math
from pathlib import Path

import numpy as np
from encosta import BASE, BLOCOS, FLOR, R
from numba import njit, prange
from PIL import Image
from vistas import CORES, random01

POSTAIS = ('colegio', 'igreja', 'largo', 'jardim', 'lago', 'ponte', 'babosas', 'teleferico')

# Posição, alvo e ângulo vertical da objetiva, em graus.
VISTAS = {
    'encosta': ((-107, 242, 178), (-47, 110, -58), 53),
    'babosas': ((264.5, 125, -144), (264, 130, -179), 45),
    'teleferico': ((153, 133, 2), (177, 121, -40), 43),
    'cabina': ((150, 132, 52), (171, 118, 35), 50),
    'palacio': ((-23, 95, 172), (-72, 82, 143), 45),
    'lago': ((29, 85, 110), (-23, 75, 105), 47),
    'ponte': ((55, 100, 21), (76, 96, 10), 53),
    'pagode': ((-29, 95, 68), (-50, 90, 70), 57),
    'largo': ((-96, 123, -190), (-67, 123, -201), 47),
    'estacao': ((-93, 123.5, -185), (-103, 122, -207), 47),
    'fonte': ((-50, 121, -189), (-50, 122, -208), 53),
    'jardim': ((-92, 142, -71), (-80, 116, -95), 49),
    'igreja': ((-29, 131, -54), (-39, 139, -101), 47),
    'escadaria': ((-39, 117.62, -57), (-39, 138, -103), 49),
    'nave': ((-38.5, 132, -109), (-38.5, 133, -140), 58),
    'colegio': ((-63, 127, 45), (-109, 106, 14), 42),
    'jardim-colegio': ((-93, 103, 14.5), (-116, 108, 14.5), 56),
    'recreio': ((-64, 135, -43), (-102, 105, 4), 50),
    'biblioteca': ((-120, 102.4, 22), (-130, 101.5, 26), 66),
    'campo': ((47, 130, -73), (2, 112, -44), 44),
}
CORES_MONTE = dict(
    l.split()
    for l in (
        CORES
        + """
pink_terracotta c07a6e
lapis_block 2151ac
emerald_block 2fd880
amethyst_block 9e6ece
oak_stairs cb9558
mossy_stone_bricks 7d805e
stone_brick_slab 80817d
stone_brick_stairs 85817e
dark_prismarine_slab 236560
mossy_cobblestone 727e55
quartz_bricks ece4d9
quartz_slab ece4d9
light_blue_concrete 70bddc
bamboo_mosaic d8b762
bamboo_planks e2c779
red_wool d32b2e
dark_oak_stairs 523822
smooth_sandstone f5e5bb
white_terracotta e9c6af
yellow_terracotta e6ab59
light_blue_stained_glass 6596a4
light_blue_stained_glass_pane 6596a4
cyan_stained_glass 458595
blue_stained_glass 31547f
gray_stained_glass 344953
red_stained_glass a2332e
yellow_stained_glass eabb3c
green_stained_glass 408072
glass 96c0cb
iron_chain 575054
iron_bars 444744
white_concrete f5f2e7
birch_standing_sign e6bc72
spruce_slab 875938
spruce_stairs 875938
spruce_log 674933
birch_log d3caba
birch_fence dcc598
dark_oak_log 513a22
dark_oak_fence 584634
dark_oak_slab 5b3821
nether_brick_fence 423139
cherry_leaves f1a4b9
spruce_leaves 265341
azalea_leaves 709933
azalea_leaves_flowered 8aa742
birch_leaves 729832
jungle_leaves 448434
dark_oak_leaves 34592b
oak_leaves 527b2b
brick_block ad4d34
brick_slab c05839
brick_stairs b45134
polished_blackstone_slab 393740
polished_blackstone 393740
polished_andesite_stairs 999693
white_tulip f4efe1
pink_tulip f383a1
red_tulip dc2520
orange_tulip f98526
lily_of_the_valley fffcef
allium c582f5
cornflower 688adf
blue_orchid 569be9
oxeye_daisy f2ede3
quartz_stairs f1eee5
quartz_pillar ece3d6
green_concrete 527632
lime_terracotta 829b44
cyan_terracotta 49636b
blue_concrete 295496
blue_carpet 1d5393
cyan_concrete 148291
yellow_concrete f1b832
oxidized_copper 428379
iron_block cdd1cd
oak_planks c7935c
oak_slab cb9558
smooth_stone_slab bcbcba
gray_concrete 43424a
bamboo_block 6b873e
"""
    )
    .strip()
    .splitlines()
    if l.strip()
)


def materiais():
    tipos = np.zeros(256, 'i')
    cores = np.zeros((256, 3), 'f')
    desconhecidos = []
    for i, bloco in enumerate(BLOCOS):
        b, _, s = bloco.partition('@')
        if b not in CORES_MONTE:
            desconhecidos.append(b)
        cores[i] = list(bytes.fromhex(CORES_MONTE.get(b, 'ff00ff')))
        if b.endswith('_slab'):
            tipos[i] = 1
        elif b.endswith('_stairs'):
            tipos[i] = 2 + 'EOSN'.index(s)
        elif b.endswith('_fence'):
            tipos[i] = 6
        elif b == 'iron_bars' or b.endswith('_pane'):
            tipos[i] = 7
        elif b in FLOR or b in ('short_grass', 'fern', 'azalea', 'flowering_azalea'):
            tipos[i] = 8
        elif b == 'iron_chain':
            tipos[i] = 9 + 'xyz'.index(s)
        elif b.endswith('_carpet'):
            tipos[i] = 12
        elif b == 'lantern':
            tipos[i] = 23 if s == 'suspensa' else 13
        elif b.endswith('_sign'):
            tipos[i] = 14 + (s in 'EO')
        elif 'leaves' in b:
            tipos[i] = 16 + (b == 'azalea_leaves_flowered')
        elif b == 'water':
            tipos[i] = 18
        elif b in ('sea_lantern', 'shroomlight'):
            tipos[i] = 19
        elif b == 'grass_block':
            tipos[i] = 20
        elif b in ('stone_bricks', 'mossy_stone_bricks', 'brick_block'):
            tipos[i] = 21
        elif b.endswith('_planks'):
            tipos[i] = 22
        elif b.endswith('glass'):
            tipos[i] = 24
        elif b == 'bookshelf':
            tipos[i] = 25
        elif b == 'red_terracotta':
            tipos[i] = 26
    if desconhecidos:
        raise ValueError(sorted(set(desconhecidos)))
    return cores, tipos


@njit(cache=True)
def raio(v, tipos, ox, oy, oz, dx, dy, dz, limite, reflexo=False):
    """Percurso de grelha 3D. Testar também faces internas de meios blocos e varões."""
    x, y, z = math.floor(ox), math.floor(oy), math.floor(oz)
    a, b, c = 1 if dx > 0 else -1, 1 if dy > 0 else -1, 1 if dz > 0 else -1
    rx, ry, rz = 1 / (abs(dx) + 1e-12), 1 / (abs(dy) + 1e-12), 1 / (abs(dz) + 1e-12)
    tx, ty, tz = (
        (0.5 + a * (x + 0.5 - ox)) * rx,
        (0.5 + b * (y + 0.5 - oy)) * ry,
        (0.5 + c * (z + 0.5 - oz)) * rz,
    )
    t = 0.0
    nx, ny, nz = 0, 0, 0
    while t < limite and -R + 1 <= x < R - 1 and -R + 1 <= z < R - 1 and -64 <= y < 320:
        m = v[x + R, z + R, y + 64]
        if m != 0:
            s = tipos[m]
            f, g, h = ox + dx * t - x, oy + dy * t - y, oz + dz * t - z
            if s == 0 or (s >= 18 and s != 23):
                if not (reflexo and s in (18, 24)):
                    return m, x, y, z, nx, ny, nz, t
            elif s in (16, 17):
                if (
                    random01(
                        math.floor((ox + t * dx) * 8),
                        math.floor((oy + t * dy) * 8),
                        math.floor((oz + t * dz) * 8),
                    )
                    > 0.11
                ):
                    return m, x, y, z, nx, ny, nz, t
            elif s <= 5 or s == 12:
                top = 0.0625 if s == 12 else 0.5
                t2 = min(tx, ty, tz)
                if (
                    g <= top
                    or (s == 2 and f > 0.5)
                    or (s == 3 and f < 0.5)
                    or (s == 4 and h > 0.5)
                    or (s == 5 and h < 0.5)
                ):
                    return m, x, y, z, nx, ny, nz, t
                u = t + ry * (g - top) if b < 0 else t2 + 1
                e = t + rx * abs(f - 0.5) if (s == 2 and a > 0) or (s == 3 and a < 0) else t2 + 1
                k = t + rz * abs(h - 0.5) if (s == 4 and c > 0) or (s == 5 and c < 0) else t2 + 1
                if min(u, e, k) < t2:
                    if u <= e and u <= k:
                        return m, x, y, z, 0, 1, 0, u
                    if e <= k:
                        return m, x, y, z, -a, 0, 0, e
                    return m, x, y, z, 0, 0, -c, k
            else:
                # Acessórios finos. A distância é inferior a um bloco.
                d = t + 0.009
                j = x + R
                l = z + R
                while d < min(tx, ty, tz):
                    u, w = ox + d * dx - x - 0.5, oz + d * dz - z - 0.5
                    f, h = abs(u), abs(w)
                    g = oy + d * dy - y
                    ok = False
                    if s in (6, 7):
                        r = 0.112 if s == 6 else 0.056
                        ok = f < r and h < r
                        barra = s == 7 or 0.36 < g < 0.50 or 0.74 < g < 0.88
                        if barra:
                            ok |= h < r and v[j + (1 if u > 0 else -1), l, y + 64] > 0
                            ok |= f < r and v[j, l + (1 if w > 0 else -1), y + 64] > 0
                    elif s == 8:
                        ok = (f < 0.095 and h < 0.095 and g < 0.55) or (
                            max(f, h) < 0.29 and 0.43 < g < 0.77
                        )
                    elif s == 9:
                        ok = abs(g - 0.5) < 0.065 and h < 0.065
                    elif s == 10:
                        ok = f < 0.065 and h < 0.065
                    elif s == 11:
                        ok = f < 0.065 and abs(g - 0.5) < 0.065
                    elif s == 13:
                        ok = max(f, h) < 0.24 and g < 0.58
                    elif s == 23:
                        ok = max(f, h) < 0.24 and g > 0.42
                    elif s in (14, 15):
                        ok = max(f, h) < 0.065 or (g > 0.44 and (f if s == 15 else h) < 0.06)
                    if ok:
                        return m, x, y, z, nx, ny, nz, d
                    d += 0.052
        if tx <= ty and tx <= tz:
            t = tx
            tx += rx
            x += a
            nx, ny, nz = -a, 0, 0
        elif ty <= tz:
            t = ty
            ty += ry
            y += b
            nx, ny, nz = 0, -b, 0
        else:
            t = tz
            tz += rz
            z += c
            nx, ny, nz = 0, 0, -c
    return 0, x, y, z, 0, 0, 0, t


@njit(cache=True, parallel=True)
def luz(v, cores, tipos, o, vetor, esq, cima, sol, w, h):
    img = np.empty((h, w, 3), dtype='u1')
    for j in prange(h):
        for i in range(w):
            a, b = i + 0.5 - w / 2, h / 2 - j - 0.5
            dx, dy, dz = (
                vetor[0] + a * esq[0] + b * cima[0],
                vetor[1] + a * esq[1] + b * cima[1],
                vetor[2] + a * esq[2] + b * cima[2],
            )
            d = math.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx / d, dy / d, dz / d
            m, x, y, z, nx, ny, nz, t = raio(v, tipos, o[0], o[1], o[2], dx, dy, dz, 750.0)
            if not m:
                f = min(1.0, max(0.0, dy * 1.72)) ** 0.61
                for k in range(3):
                    img[j, i, k] = (212.0, 235.0, 244.0)[k] * (1.0 - f) + (81.0, 166.0, 218.0)[k] * f
                continue
            px, py, pz = o[0] + dx * t, o[1] + dy * t, o[2] + dz * t
            s = tipos[m]
            sal = random01(x, y, z)
            grao = random01(math.floor(px * 9), math.floor(py * 9), math.floor(pz * 9))
            luz_direta = max(0.0, sol[0] * nx + sol[1] * ny + sol[2] * nz)
            q, r, l = px + nx * 0.003, py + ny * 0.003, pz + nz * 0.003
            sombra = 0
            if luz_direta > 0:
                sombra = raio(v, tipos, q, r, l, sol[0], sol[1], sol[2], 83.0)[0]
                if sombra:
                    luz_direta *= 0.23 if tipos[sombra] in (16, 17) else 0.055
            ao = 1.0
            for k in range(3):
                ax = random01(i, j, k * 19) * 1.8 - 0.9 + nx
                ay = random01(i + 5, j, k * 13) * 1.8 - 0.9 + ny
                az = random01(i + 27, j, k * 23) * 1.8 - 0.9 + nz
                hit = raio(v, tipos, q, r, l, ax, ay, az, 2.4)
                if hit[0] > 0:
                    ao -= 0.135 * (1.0 - hit[-1] / 2.4)
            textura = 0.936 + 0.072 * sal + 0.062 * grao
            if s == 21:
                u = px if nx == 0 else pz
                if (py * 2) % 1 < 0.065 or (u + math.floor(py * 2) * 0.5) % 1 < 0.041:
                    textura *= 0.77
            if s == 22 and (pz * 4) % 1 < 0.1:
                textura *= 0.82
            if s in (16, 17):
                textura *= 0.78 + 0.40 * grao
            nevoa = 1 - math.exp(-max(t - 18, 0) * 0.00125)
            espelho = 0
            if s == 18:
                onda = 0.032 * math.sin(3.2 * pz + 1.6 * px) + 0.022 * (grao - 0.5)
                espelho = raio(v, tipos, px, py + 0.02, pz, dx + onda, -dy + onda, dz, 120.0, True)[0]
            if s == 24:
                # O vidro deixa ver o interior e retém um reflexo frio junto às arestas.
                fundo = raio(
                    v, tipos, px + 0.001 * dx, py + 0.001 * dy, pz + 0.001 * dz, dx, dy, dz, 100.0, True
                )
                u = px if nx == 0 else pz
                borda = min(abs(u - round(u)), abs(py - round(py))) < 0.038
            if s == 26 and ny:
                textura *= 0.90 + 0.10 * math.cos(25.133 * px)
                if (pz * 2) % 1 < 0.055:
                    textura *= 0.80
            for k in range(3):
                cor = cores[m, k]
                if s == 25 and ny == 0:
                    # Lombadas, em duas prateleiras. Texturas originais da maquete.
                    u = px if not nx else pz
                    p = (py * 2) % 1
                    if 0.13 < p < 0.93:
                        tomo = int(6 * random01(math.floor(u * 6), math.floor(py * 2), x + z))
                        cor = (
                            (142, 52, 36),
                            (213, 144, 61),
                            (77, 103, 114),
                            (64, 119, 63),
                            (145, 92, 60),
                            (194, 173, 118),
                        )[tomo][k]
                        if p < 0.2 or 0.69 < p < 0.76:
                            cor *= 1.35
                if s == 17 and grao > 0.8:
                    cor = (224.0, 127.0, 191.0)[k]
                if s == 8 and py - y < 0.43:
                    cor = (62.0, 120.0, 36.0)[k]
                if s == 20 and not ny and py - y < 0.76:
                    cor = (121.0, 88.0, 62.0)[k]
                indireta = (0.55, 0.635, 0.726)[k] * (0.94 + 0.14 * ny + 0.09 * nx - 0.055 * nz)
                val = cor * textura * ao * (indireta + luz_direta * (0.62, 0.49, 0.33)[k])
                if s in (13, 19, 23):
                    val = cor * (0.92 + grao * 0.1)
                if s == 24:
                    atr = (
                        cores[fundo[0], k] * (0.54 + 0.25 * fundo[5])
                        if fundo[0]
                        else (160.0, 210.0, 239.0)[k]
                    )
                    val = 0.56 * val + 0.35 * atr + (0.18 if borda else 0.09) * (164.0, 201.0, 232.0)[k]
                if s == 18:
                    reflexo = cores[espelho, k] * 0.8 if espelho else (177.0, 227.0, 240.0)[k]
                    f = 0.16 + 0.5 * (1.0 - abs(dy)) ** 3
                    val = (
                        (23.0, 144.0, 156.0)[k] * (0.62 + luz_direta * 0.39) * ao * (1.0 - f)
                        + f * reflexo
                    ) * textura
                val = val * (1.0 - nevoa) + nevoa * (186.0, 212.0, 228.0)[k]
                img[j, i, k] = min(255, max(0, val))
    return img


def foto(m, origem, alvo, angulo, largura, amostras=2, sol=(0.63, 0.88, 0.52)):
    cores, tipos = materiais()
    olho = np.array(origem, dtype=float)
    v = np.subtract(alvo, olho)
    v /= np.linalg.norm(v)
    e = np.cross(v, [0, 1, 0])
    e /= np.linalg.norm(e)
    u = np.cross(e, v)
    w, h = largura, round(largura * 9 / 16)
    d = 2 * math.tan(math.radians(angulo / 2)) / (h * amostras)
    img = luz(
        m.v,
        cores,
        tipos,
        olho,
        v,
        e * d,
        u * d,
        np.array(sol) / np.linalg.norm(sol),
        w * amostras,
        h * amostras,
    )
    return Image.fromarray(img).resize((w, h), Image.Resampling.LANCZOS)


def gravar(m, nomes, largura, pasta=BASE, amostras=2):
    pasta.mkdir(exist_ok=True, parents=True)
    for nome in nomes:
        print(nome, flush=True)
        im = foto(m, *VISTAS[nome], largura, amostras)
        im.save(pasta / (nome + '.jpg'), quality=94, subsampling=0)
        if nome == 'colegio' and pasta == BASE:
            im.resize((800, 450), Image.Resampling.LANCZOS).save(
                BASE / 'fonte' / 'world_icon.jpeg', quality=92
            )


if __name__ == '__main__':
    from montar import construir

    op = argparse.ArgumentParser()
    op.add_argument('nomes', nargs='*')
    op.add_argument('--largura', type=int, default=1440)
    op.add_argument('--amostras', type=int, default=2)
    op.add_argument('--pasta', type=Path, default=BASE)
    args = op.parse_args()
    gravar(construir(), args.nomes or POSTAIS, args.largura, args.pasta, args.amostras)
