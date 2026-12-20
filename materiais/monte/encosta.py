"""Terraços, calçadas e vegetação num recorte da encosta do Funchal."""

import math
import sys
from functools import lru_cache
from itertools import pairwise
from pathlib import Path

import numpy as np
from amostrar import GRELHA, R
from numba import njit
from scipy import ndimage as nd
from tracado import ESCADARIA, ESTRADAS, ESTRADAS_VISITA, PASSEIOS, PATAMARES, PONTE

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent / 'pargo-costa'))
from terreno import BLOCOS, bloco

BR = 'white_concrete'
CAL = 'smooth_quartz'
CINZA = 'polished_andesite'
BAS = 'polished_basalt'
PEDRA = 'stone_bricks'
VIDRO = 'light_blue_stained_glass'
LUZ = 'sea_lantern'
TABUA = 'spruce_planks'
TELHA = 'red_terracotta'
GRADE = 'iron_bars'
RELVA = 'grass_block'
AGUA = 'water'
AR = 'air'
FLOR = (
    'cornflower',
    'allium',
    'white_tulip',
    'oxeye_daisy',
    'poppy',
    'blue_orchid',
    'dandelion',
    'red_tulip',
    'pink_tulip',
    'orange_tulip',
    'lily_of_the_valley',
)
FOLHAS = (
    'oak_leaves',
    'azalea_leaves',
    'jungle_leaves',
    'birch_leaves',
    'dark_oak_leaves',
    'azalea_leaves_flowered',
    'spruce_leaves',
)
LIMITE = 356


@njit(cache=True)
def subsolo(v, h, piso, ids, muro):
    base, rocha, terra, cantaria, tufo = ids
    for i in range(len(h)):
        for j in range(len(h)):
            k = h[i, j] + 64
            v[i, j, 0] = base
            v[i, j, 1 : k - 3] = rocha
            v[i, j, k - 3 : k - 1] = terra
            if muro[i, j]:
                v[i, j, max(1, k - 24) : k - 1] = cantaria
                for a in range(k - 3, k - 24, -6):
                    v[i, j, a] = tufo
            v[i, j, k - 1] = piso[i, j]


def rect(x, z, u, w):
    return np.s_[R + x : R + u + 1, R + z : R + w + 1]


def segmento(x, z, u, w):
    n = max(abs(u - x), abs(w - z))
    return zip(
        np.rint(np.linspace(x, u, n + 1)).astype(int),
        np.rint(np.linspace(z, w, n + 1)).astype(int),
        strict=True,
    )


@lru_cache(None)
def copa(r, ry):
    """Um volume reutilizável de folhas, com cantos recortados."""
    i, j, k = np.mgrid[-r : r + 1, -r : r + 1, -ry : ry + 1]
    sel = (i * i + j * j) / (r + 0.33) ** 2 + (k / (ry + 0.28)) ** 2 <= 1
    return i[sel], j[sel], k[sel]


class Monte:
    def __init__(self):
        self.rng = np.random.default_rng(1958)
        self.v = np.zeros((2 * R, 2 * R, 384), dtype='u1')
        self.placas = {}
        self.x, self.z = np.mgrid[-R:R, -R:R].astype('i2')
        with np.load(GRELHA) as f:
            self.uso = f['uso']
            self.alt = f['decimetros'].astype('f') / 10
        self.modelar()

    def modelar(self):
        x, z = self.x, self.z
        h = nd.gaussian_filter(self.alt, 1.15) * 0.70 - 278
        obras = np.zeros_like(h, dtype=bool)
        piso = np.full(h.shape, bloco(RELVA), dtype='u1')
        pisos = {
            'patio': 'smooth_stone',
            'adro': 'polished_diorite',
            'largo': 'cobblestone',
            'relva': RELVA,
        }
        for a, b, c, d, y, tipo in PATAMARES:
            area = rect(a, b, c, d)
            obras[area] = True
            piso[area] = bloco(pisos[tipo])
            h[area] = y
        # A posição transversal vem da projeção no eixo de cada segmento.
        # Em cruzamentos vence o eixo mais próximo (um único nível por coluna).
        dist = np.full(h.shape, np.inf, dtype='f')
        direcao = np.zeros_like(piso)
        pontos = []
        principais = {
            (a, b, c, d) for linha in ESTRADAS_VISITA for (a, b, _), (c, d, _) in pairwise(linha)
        }
        for passeio, linhas in ((False, ESTRADAS), (True, PASSEIOS + [PONTE])):
            for linha in linhas:
                escada = linha is ESCADARIA
                r = 5 if escada else (2.35 if passeio else 4)
                for (a, b, y), (c, d, t) in pairwise(linha):
                    dx, dz = c - a, d - b
                    k = math.ceil(r)
                    area = rect(
                        max(-R, min(a, c) - k),
                        max(-R, min(b, d) - k),
                        min(R - 1, max(a, c) + k),
                        min(R - 1, max(b, d) + k),
                    )
                    i, j = x[area].astype(float) - a, z[area].astype(float) - b
                    frac = np.clip((i * dx + j * dz) / (dx * dx + dz * dz), 0, 1)
                    delta = np.hypot(i - frac * dx, j - frac * dz)
                    sel = (delta <= r + 0.1) & (delta <= dist[area])
                    # Ao tocar num patamar, manter o sentido do último degrau da rampa.
                    if y == t:
                        sel &= (delta < dist[area]) | (direcao[area] == 0)
                    dist[area][sel] = delta[sel]
                    h[area][sel] = y + frac[sel] * (t - y)
                    if abs(dx) > abs(dz):
                        sentido = 1 if dx * (t - y) > 0 else 2
                    else:
                        sentido = 3 if dz * (t - y) > 0 else 4
                    direcao[area][sel] = sentido if t != y else 0
                    piso[area][sel] = np.where(
                        delta[sel] > r - 0.72,
                        bloco(BAS if passeio else 'smooth_stone'),
                        bloco(CINZA if passeio else 'andesite'),
                    )
                    if (passeio and not escada) or (a, b, c, d) in principais:
                        pontos.extend(list(segmento(a, b, c, d))[4::10])
        self.via = np.isfinite(dist)
        obras |= self.via
        # Acompanhar os socalcos junto à borda, deixando à vista a cantaria.
        delta, indices = nd.distance_transform_edt(~obras, return_indices=True)
        vizinho = h[tuple(indices)]
        h += np.clip(vizinho - h, -12, 12) * 0.69 * np.clip(1.0 - delta / 10, 0.0, 1.0)
        self.h = h = np.rint(h).astype('i2')
        declive = np.hypot(*np.gradient(h.astype('f')))
        mato = self.rng.random(h.shape)
        piso[(self.uso == 2) & ~obras & (mato > 0.24)] = bloco('moss_block')
        piso[(declive > 1.3) & ~obras] = bloco('tuff')
        piso[(declive > 2) & ~obras] = bloco('basalt')
        piso[(self.uso == 4) & ~obras & (delta > 9) & (mato > 0.32)] = bloco('gravel')
        # Degrau real de meio bloco no bordo de cada subida.
        esc = np.zeros_like(obras)
        for k, (i, j) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1)), 1):
            baixo = np.roll(h, (i, j), axis=(0, 1))
            s = (direcao == k) & (baixo == h - 1) & np.roll(self.via, (i, j), axis=(0, 1))
            piso[s] = bloco('polished_andesite_stairs@' + 'EOSN'[k - 1])
            esc |= s
        for a, b in pontos:
            if not esc[a + R, b + R]:
                piso[a + R, b + R] = bloco('gold_block')
        self.reserva = obras.copy()
        self.piso = piso
        subsolo(self.v, h, piso, tuple(map(bloco, ('bedrock', 'stone', 'dirt', PEDRA, 'tuff'))), obras)
        for k in (-LIMITE, LIMITE):
            self.c(-LIMITE, -62, k, LIMITE, -62, k, 'border_block')
            self.c(k, -62, -LIMITE, k, -62, LIMITE, 'border_block')

    def y(self, x, z):
        return int(self.h[R + x, R + z])

    def b(self, x, y, z):
        return BLOCOS[self.v[x + R, z + R, y + 64]]

    def c(self, x, y, z, u, v, w, nome):
        assert -R <= x <= u < R and -64 <= y <= v < 320 and -R <= z <= w < R, (x, y, z, u, v, w, nome)
        self.v[x + R : u + R + 1, z + R : w + R + 1, y + 64 : v + 65] = bloco(nome)

    def p(self, x, y, z, nome):
        self.c(x, y, z, x, y, z, nome)

    def laje(self, x, z, u, w, y, b):
        self.c(x, y, z, u, y, w, b)

    def aro(self, x, z, u, w, y, b):
        for j in (z, w):
            self.laje(x, j, u, j, y, b)
        for i in (x, u):
            self.laje(i, z, i, w, y, b)

    def disco(self, x, y, z, r, b, r0=-1):
        for i in range(-r, r + 1):
            for j in range(-r, r + 1):
                if r0 < math.hypot(i, j) <= r + 0.35:
                    self.p(x + i, y, z + j, b)

    def patamar(self, x, z, u, w, y, b):
        """Substituir a cota de um retângulo e reservar a área."""
        area = rect(x, z, u, w)
        self.reserva[area] = True
        self.h[area] = y
        self.c(x, y - 30, z, u, y - 2, w, PEDRA)
        self.laje(x, z, u, w, y - 1, b)
        self.c(x, y, z, u, y + 36, w, AR)

    def placa(self, x, y, z, lado, frente, verso=None):
        def texto(s):
            linhas = s.split('|')
            assert len(linhas) <= 4 and max(map(len, linhas)) <= 15, s
            return '\n'.join(linhas)

        self.p(x, y, z, 'birch_standing_sign@' + lado)
        self.placas[x, y, z] = (texto(frente), texto(verso or frente))

    def poste(self, x, y, z):
        self.p(x, y, z, BAS)
        self.c(x, y + 1, z, x, y + 3, z, 'nether_brick_fence')
        self.p(x, y + 4, z, LUZ)
        self.p(x, y + 5, z, 'polished_blackstone_slab')

    def banco(self, x, y, z, olhar='S', n=5):
        dx, dz = (1, 0) if olhar in 'SN' else (0, 1)
        madeira = 'spruce_stairs@' + {'S': 'N', 'E': 'O', 'N': 'S', 'O': 'E'}[olhar]
        for i in range(n):
            self.p(x + i * dx, y, z + i * dz, madeira if 0 < i < n - 1 else 'spruce_slab')

    def canteiro(self, x, z, u, w, y, paleta=('cornflower', 'allium', 'white_tulip')):
        self.laje(x, z, u, w, y - 1, RELVA)
        for a in range(x, u + 1):
            for b in range(z, w + 1):
                self.p(a, y, b, paleta[(a * 7 + b * 13 + a * b) % len(paleta)])

    def palmeira(self, x, y, z, h=9):
        self.c(x, y, z, x, y + h, z, 'jungle_log')
        for dx, dz in ((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 1), (1, 0), (0, -1), (-1, 0)):
            r = 3 if dx * dz else 4
            for i in range(1, r + 1):
                self.p(x + dx * i, y + h + 1 - max(i - 2, 0), z + dz * i, 'jungle_leaves')
                if i == 1:
                    self.p(x + dx, y + h, z + dz, 'azalea_leaves')
        self.c(x, y + h + 1, z, x, y + h + 2, z, 'jungle_leaves')

    def arvore(self, x, y, z, h=9, r=4, tipo=0):
        """Bifurcação, copas em lóbulos, coníferas e árvores em flor."""
        folha = bloco(FOLHAS[tipo])

        def moita(a, b, c, l, v):
            i, j, k = copa(l, v)
            ind = (x + a + R + i, z + c + R + j, y + h + b + 64 + k)
            atual = self.v[ind]
            self.v[ind] = np.where(atual, atual, folha)

        if tipo == 6:
            for a in range(0, h // 2 + 1, 2):
                moita(0, 2 - a, 0, 1 + round(a * r / h * 1.6), 2)
        else:
            moita(0, 0, 0, r, max(2, r - 1))
            for a, b in ((1, 0), (-1, 0), (0, -1), (0, 1)):
                d = max(1, r - 2)
                moita(a * d, -1, b * d, max(1, r - 1), max(2, r - 2))
        tronco = 'spruce_log' if tipo == 6 else 'birch_log' if tipo == 3 else 'oak_log'
        self.c(x, y, z, x, y + h - 1, z, tronco)

    def vegetacao(self):
        """Deixar as ruas e as vistas livres. A mata continua além da área de visita."""
        h, x, z, rng = self.h, self.x, self.z, self.rng
        livre = ~self.reserva & (abs(x) < R - 10) & (abs(z) < R - 10)
        distancia = nd.distance_transform_edt(livre)
        fundo = (x < -182) | (x > 305) | (z < -230) | (z > 240)
        declive = np.hypot(*np.gradient(h.astype('f')))
        solo = livre & (declive < 1.6) & (self.piso != bloco('gravel'))
        prob = rng.random(h.shape)
        sitio = solo & (distancia > 1) & np.isin(self.piso, [bloco(RELVA), bloco('moss_block')])
        for especie, t in (
            ('short_grass', 0.24),
            ('fern', 0.096),
            ('azalea', 0.038),
            ('flowering_azalea', 0.012),
            ('poppy', 0.004),
            ('dandelion', 0.002),
        ):
            i, j = np.where(sitio & (prob < t))
            self.v[i, j, h[i, j] + 64] = bloco(especie)
        # Menor densidade nas zonas cultivadas e em frente das fachadas.
        grupos = nd.gaussian_filter(rng.normal(size=h.shape), 5) > -0.036
        peso = np.where(self.uso == 2, 0.018, np.where(self.uso == 1, 0.012, 0.004))
        peso *= np.where(fundo, 1.0, 0.72) * np.where(grupos, 1.0, 0.34)
        arvores = solo & (distancia > 4) & (rng.random(h.shape) < peso)
        for i, j in zip(*np.where(arvores), strict=True):
            r = int(rng.integers(2, 5))
            tipo = int(rng.choice([0, 1, 2, 3, 4, 5, 6], p=[0.34, 0.14, 0.12, 0.08, 0.19, 0.04, 0.09]))
            alt = int(rng.integers(7, 14)) + (5 if tipo == 6 else 0)
            self.arvore(i - R, int(h[i, j]), j - R, alt, r, tipo)
