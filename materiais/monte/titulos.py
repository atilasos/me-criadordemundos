"""Letras, marcadores de lugar e animações para a abertura do Monte."""

import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from abertura import CENAS, LARGURA, camara
from encosta import BASE
from PIL import Image, ImageDraw, ImageFont

W, H = LARGURA, LARGURA * 9 // 16
OURO, CREME, TINTA = '#FFD258', '#FFFCED', '#092E2D'
FONTES = BASE.parent / 'youtube/tipos'
LETRA = Path('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf')
if not LETRA.exists():
    import reportlab

    LETRA = Path(reportlab.__file__).parent / 'fonts/VeraBd.ttf'


def suave(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


@lru_cache(None)
def fonte(tam, estilo='cartaz'):
    nome = {
        'cartaz': FONTES / 'barlow-condensed900.ttf',
        'bloco': FONTES / 'bungee400.ttf',
        'texto': LETRA,
    }[estilo]
    return ImageFont.truetype(nome, tam)


def por(im, camada, x, y, intensidade=1):
    if intensidade <= 0:
        return
    alfa = camada.getchannel('A')
    if intensidade < 1:
        alfa = alfa.point(lambda n: round(n * intensidade))
    im.paste(camada, (round(x), round(y)), alfa)


@lru_cache(None)
def sombra(altura, opacidade):
    g = Image.new('RGBA', (W, altura), '#041E21')
    a = np.linspace(0, 1, altura)[:, None]
    g.putalpha(Image.fromarray(np.uint8(opacidade * a**1.3)).resize(g.size))
    return g


def brilho(im, x, y, tamanho):
    k = round(tamanho)
    if k <= 0:
        return
    d = ImageDraw.Draw(im)
    for i, j in [(0, -1), (-1, 0), (1, 0), (0, 1), (0, 0)]:
        a, b = round(x + i * k - k / 2), round(y + j * k - k / 2)
        d.rectangle((a, b, a + k - 1, b + k - 1), fill=CREME if not i and not j else OURO)


@lru_cache(None)
def lugar(nome):
    f = fonte(30)
    w = round(f.getlength(nome)) + 79
    im = Image.new('RGBA', (w + 4, 62))
    d = ImageDraw.Draw(im)
    d.rectangle((4, 5, w + 3, 60), (0, 22, 23, 96))
    d.rectangle((0, 0, w - 1, 55), (9, 46, 45, 237))
    d.rectangle((0, 0, 4, 55), OURO)
    for j, linha in enumerate(('01110', '11111', '11011', '11111', '01110', '00100')):
        for i, p in enumerate(linha):
            if p == '1':
                d.rectangle((20 + i * 5, 13 + j * 5, 24 + i * 5, 17 + j * 5), OURO)
    d.text((58, 38), nome, font=f, anchor='ls', fill=CREME)
    return im


@lru_cache(None)
def letras(texto, tam, cor, espessura):
    f = fonte(tam, 'bloco')
    x0, y0, x1, y1 = f.getbbox(texto)
    im = Image.new('RGBA', (x1 - x0 + 20, y1 - y0 + 20 + espessura))
    d = ImageDraw.Draw(im)
    for j in range(espessura, -1, -1):
        d.text(
            (10 - x0, 10 - y0 + j),
            texto,
            font=f,
            fill='#137265' if j else cor,
            stroke_width=5 if j else 3,
            stroke_fill=TINTA,
        )
    return im


def marca(im, x, y):
    d = ImageDraw.Draw(im)
    for j, (a, b) in enumerate(((0, 12), (12, 0), (24, 12))):
        d.rectangle((x + a, y + b, x + a + 9, y + b + 9), OURO)
        d.rectangle((x + a, y + b + 10, x + a + 9, y + b + 13), '#00836E')
    d.text(
        (x + 49, y + 24),
        'MADEIRA EM BLOCOS',
        fill=CREME,
        font=fonte(34),
        anchor='ls',
        stroke_width=2,
        stroke_fill=TINTA,
    )


def cartaz(im, t, fim=False):
    if fim:
        linhas = [('O QUE VAMOS', 57, CREME, 4), ('DESCOBRIR HOJE?', 76, OURO, 7)]
        x, y, passo = 60, 423, 74
    else:
        linhas = [('O MONTE', 122, OURO, 10)]
        x, y, passo = 60, 423, 0
    por(im, sombra(535, 249), 0, H - 535, suave(t * 3))
    if t >= 0.1:
        marca(im, x + 10, y - 36 + round(22 * (1 - suave((t - 0.1) * 4))))
    for j, linha in enumerate(linhas):
        a = suave((t - 0.21 - j * 0.21) * 2.65)
        camada = letras(*linha)
        por(im, camada, x, y + passo * j + 42 * (1 - a), a)
        u = t - 0.45 - j * 0.24
        if 0 < u < 0.8:
            brilho(
                im, x + camada.width + 15, y + passo * j + 24 - u * 38, 10 * math.sin(math.pi * u / 0.8)
            )


def legenda(im, texto):
    linhas = texto.splitlines()
    tam = 45
    while max(fonte(tam, 'texto').getlength(l) for l in linhas) > W - 128:
        tam -= 1
    f = fonte(tam, 'texto')
    for j, linha in enumerate(reversed(linhas)):
        y = H - 59 - j * 53
        d = ImageDraw.Draw(im)
        d.text((W // 2, y + 3), linha, font=f, anchor='ms', fill='#001C1D', stroke_width=3)
        d.text(
            (W // 2, y), linha, font=f, anchor='ms', fill='white', stroke_width=2, stroke_fill='#031D20'
        )


def projetar(cena, s, xyz):
    # Mesma câmara de postais.foto, para fixar os brilhos à maqueta em movimento.
    olho, alvo, angulo = camara(cena, s)
    frente = alvo - olho
    frente /= np.linalg.norm(frente)
    direita = np.cross(frente, (0, 1, 0))
    direita /= np.linalg.norm(direita)
    cima = np.cross(direita, frente)
    p = xyz - olho
    k = H / (2 * math.tan(math.radians(angulo / 2)) * np.dot(p, frente))
    return W / 2 + k * np.dot(p, direita), H / 2 - k * np.dot(p, cima)


@lru_cache(None)
def comboio():
    # Silhueta desenhada a partir das cores da miniatura da estação.
    desenho = [
        '.......................kkkk.',
        '.kkkkkkkkkk...kkkkkk...kkk..',
        '.rrrrrrrrrr...gggggg....k...',
        '.rwwrwwrwwr...gwwwwg....k...',
        '.rwwrwwrwwr...gwwwwgkkkkkk..',
        '.rrrrrrrrrr...ggggggkkkkkky.',
        '.rrrrrrrrrr...ggggggkkkkkky.',
        'kkkkkkkkkkkkkkkkkkkkkkkkkkkk',
        '..kk....kk.....kk...kk..kk..',
        '..yy....yy.....yy...yy..yy..',
    ]
    pecas = {'k': TINTA, 'r': '#D95632', 'g': '#0A826A', 'y': OURO, 'w': CREME}
    im = Image.new('RGBA', (112, 40))
    d = ImageDraw.Draw(im)
    for j, l in enumerate(desenho):
        for i, k in enumerate(l):
            if k != '.':
                d.rectangle((4 * i, 4 * j, 4 * i + 3, 4 * j + 3), pecas[k])
    return im


def animar_comboio(im, t):
    via = Image.new('RGBA', (355, 95))
    d = ImageDraw.Draw(via)
    x = round(-112 + t * 125)
    for i in range(0, 346, 15):
        d.rectangle((i, 78, i + 9, 82), TINTA)
        d.rectangle((i, 78, i + 9, 80), OURO)
    via.alpha_composite(comboio(), (x, 38))
    for j in range(3):
        q = (t * 1.6 + j / 3) % 1
        a, b = round(x + 93 - 42 * q), round(32 - 31 * q)
        k = round(4 + 6 * q)
        d.rectangle((a, b, a + k, b + k), (255, 252, 238, round(244 * (1 - q))))
    por(im, via, 53, 92, min(suave(t * 3), suave((4 - t) * 3)))


def grafismo(im, i, s, tempo, texto, curta=False):
    if i == 0:
        if curta:
            cartaz(im, tempo)
            a = suave((tempo - 0.48) * 3)
            if a > 0:
                linha = Image.new('RGBA', (820, 85))
                ImageDraw.Draw(linha).text(
                    (4, 54),
                    'Colégio Infante Dom Henrique',
                    font=fonte(48),
                    fill=CREME,
                    anchor='ls',
                    stroke_width=2,
                    stroke_fill=TINTA,
                )
                por(im, linha, 69, 557 + 15 * (1 - a), a)
        elif tempo < 2:
            por(im, sombra(244, 215), 0, H - 244, suave((2 - tempo) * 5))
        else:
            cartaz(im, tempo - 2)
    elif i == 9 and tempo >= 4:
        cartaz(im, tempo - 4, True)
    else:
        a = suave((4 - tempo) * 5) if i == 9 else 1
        por(im, sombra(235, 217), 0, H - 235, a)
        if i != 9:
            a = suave(tempo * 4) if i != 6 else 1
            por(im, lugar(CENAS[i][1]), 53 - 18 * (1 - a), 43, a)
        if i == 3:
            animar_comboio(im, tempo)
        if i in (2, 4):
            if i == 2:
                pontos = [(-38.5, 121.8, -72), (-38.5, 126.8, -81), (-38.5, 130.8, -88)]
            else:
                pontos = [(-90, 119, -98), (-85, 120, -97), (-78, 119, -95)]
            for j, ponto in enumerate(pontos):
                u = tempo - (1.6 if i == 4 else 0.6) - 0.42 * j
                if 0 < u < 1:
                    brilho(im, *projetar(CENAS[i], s, ponto), 12 * math.sin(math.pi * u))
    if texto:
        legenda(im, texto)
    return im
