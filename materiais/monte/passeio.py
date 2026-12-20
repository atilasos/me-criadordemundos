"""Visita filmada a partir da geometria do mundo, sem capturas do cliente."""

import argparse
import math
import subprocess
import time
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from encosta import AR, BASE
from imageio_ffmpeg import get_ffmpeg_exe
from montar import construir
from PIL import Image, ImageDraw, ImageFont
from postais import foto

FILME = BASE / 'Passeio-pelo-Monte.mp4'
FPS = 24
PLANO = 4
LARGURA = 1280
# Cada plano ocupa dois compassos. Posições, alvos e ângulo vertical da objetiva.
PLANOS = [
    (
        'MONTE   /   FUNCHAL',
        'Colégio Infante Dom Henrique',
        (-56, 132, 48),
        (-72, 122, 40),
        (-103, 105, 14),
        (-112, 108.7, 14),
        42,
    ),
    (
        'COLÉGIO INFANTE DOM HENRIQUE',
        'Os canteiros de buxo e o aviário',
        (-66, 120, -8),
        (-71, 116, -16),
        (-94, 101, 15),
        (-91, 101, 15),
        48,
    ),
    (
        'ESCADARIA E ADRO',
        'Igreja de Nossa Senhora do Monte',
        (-26, 128, -51),
        (-38, 135, -58),
        (-39, 138, -101),
        (-39, 139, -102),
        48,
    ),
    (
        'IGREJA DO MONTE',
        'A nave e a capela-mor',
        (-38.5, 132.5, -109),
        (-38.5, 132, -118),
        (-38.5, 133.7, -140),
        (-38.5, 134, -140),
        61,
    ),
    (
        'PARQUE LEITE MONTEIRO',
        'Jardim do Monte',
        (-98, 140, -70),
        (-84, 145, -72),
        (-81, 116, -95),
        (-84, 116, -97),
        48,
    ),
    (
        'LARGO DA FONTE',
        'O coreto do jardim',
        (-97, 122.5, -193),
        (-91, 124, -186),
        (-67, 123.5, -201),
        (-69, 123, -200),
        50,
    ),
    (
        'LARGO DA FONTE',
        'A antiga estação do comboio',
        (-91, 124, -182),
        (-99, 122, -184),
        (-103, 122, -207),
        (-103, 122.5, -207),
        47,
    ),
    (
        'MONTE PALACE',
        'O palacete entre palmeiras',
        (-23, 96, 164),
        (-31, 92, 181),
        (-70, 83, 143),
        (-72, 83, 143),
        46,
    ),
    (
        'MONTE PALACE',
        'O lago central e a cascata',
        (30, 87, 117),
        (27, 81, 104),
        (-20, 75, 105),
        (-23, 74, 101),
        49,
    ),
    (
        'MONTE PALACE',
        'A ponte do jardim oriental',
        (55, 100.5, 23),
        (61, 99.5, 16),
        (74, 96, 10),
        (76, 97, 10),
        55,
    ),
    (
        'CAMINHO DAS BABOSAS',
        'Teleférico do Funchal',
        (148, 135, 8),
        (158, 130, -4),
        (176, 121, -39),
        (178, 121, -44),
        44,
    ),
    (
        'LARGO DAS BABOSAS',
        'Capela de Nossa Senhora da Conceição',
        (266.5, 125, -140),
        (263.5, 127, -148),
        (264.5, 130, -180),
        (264.5, 131, -180),
        47,
    ),
]


def camara(plano, s):
    _, _, a, b, u, v, angulo = plano
    f = s - 0.24 * math.sin(2 * math.pi * s) / (2 * math.pi)

    def interpolar(p, q):
        return np.multiply(p, 1 - f) + np.multiply(q, f)

    return interpolar(a, b), interpolar(u, v), angulo


def legenda(i, w):
    """Faixa gráfica transparente para sobrepor ao rodapé de cada plano."""
    h = round(w * 9 / 16)
    d = w / 1280
    tipo = BASE.parent / 'youtube/tipos/barlow-condensed900.ttf'
    a = ImageFont.truetype(tipo, round(25 * d))
    b = ImageFont.truetype(tipo, round(53 * d))
    local, titulo, *_ = PLANOS[i]
    altura = round(h * 0.34)
    luz = np.zeros((altura, w, 4), 'u1')
    luz[:, :, :3] = (8, 30, 28)
    luz[:, :, 3] = np.uint8(210 * np.sin(np.linspace(0, math.pi / 2, altura))[:, None] ** 1.55)
    im = Image.fromarray(luz)
    t = ImageDraw.Draw(im)
    x = round(53 * d)
    t.text((x, altura - 100 * d), local, font=a, anchor='ls', fill='#FFDA68')
    t.text((x, altura - 40 * d), titulo, font=b, anchor='ls', fill='#FFFDF0')
    t.text((w - x, altura - 45 * d), 'MADEIRA EM BLOCOS', font=a, anchor='rs', fill='#FFFDF0')
    for j in range(len(PLANOS)):
        x0 = w - x - (len(PLANOS) - j) * 15 * d
        t.rectangle(
            (x0, altura - 32 * d, x0 + 11 * d, altura - 28 * d), fill='#FFDA68' if j <= i else '#678E88'
        )
    return im


def fotografar(m, i, s, largura, amostras, faixa):
    pos, alvo, angulo = camara(PLANOS[i], s)
    bloco = m.b(*np.floor(pos).astype(int))
    assert bloco == AR, (i, pos, bloco)
    im = foto(m, pos, alvo, angulo, largura, amostras)
    im.paste(faixa, (0, im.height - faixa.height), faixa.getchannel('A'))
    return im


def ensaio(m, pasta):
    pasta.mkdir(exist_ok=True, parents=True)
    t = time.monotonic()
    for i, plano in enumerate(PLANOS):
        faixa = legenda(i, 480)
        for j, s in enumerate((0, 0.25, 0.5, 0.75, 1)):
            im = fotografar(m, i, s, 480, 1, faixa)
            im.save(pasta / f'p{i:02}-{j}.jpg', quality=92)
        print(i, plano[1], round(time.monotonic() - t, 2), flush=True)
    for amostras in (1, 2):
        t = time.monotonic()
        faixa = legenda(0, LARGURA)
        for i in range(3):
            im = fotografar(m, 0, 0.4 + 0.05 * i, LARGURA, amostras, faixa)
        im.save(pasta / f'prova{amostras}.jpg', quality=94)
        print(amostras, 'amostras por eixo, segundos por imagem', (time.monotonic() - t) / 3, flush=True)


def renderizar(m, destino, amostras=2, inicio=0, fim=None):
    n = FPS * PLANO
    fim = fim if fim is not None else len(PLANOS) * n
    assert 0 <= inicio < fim <= len(PLANOS) * n
    altura = round(LARGURA * 9 / 16)
    filtro = 'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p'
    if inicio == 0:
        filtro += ',fade=in:0:12'
    if fim == len(PLANOS) * n:
        filtro += f',fade=out:{fim - inicio - 20}:19'
    cmd = [
        get_ffmpeg_exe(),
        '-v',
        'error',
        '-y',
        '-f',
        'rawvideo',
        '-pix_fmt',
        'rgb24',
        '-s',
        f'{LARGURA}x{altura}',
        '-r',
        str(FPS),
        '-i',
        'pipe:0',
        '-an',
        '-vf',
        filtro,
        '-c:v',
        'libx264',
        '-preset',
        'slow',
        '-threads',
        '3',
        '-crf',
        '19',
        '-maxrate',
        '6200k',
        '-bufsize',
        '10400k',
        '-color_primaries',
        'bt709',
        '-color_trc',
        'bt709',
        '-colorspace',
        'bt709',
        '-g',
        str(n),
        str(destino),
    ]
    # Verificar todas as posições antes da gravação mais demorada.
    for k in range(inicio, fim):
        i, j = divmod(k, n)
        pos, _, _ = camara(PLANOS[i], j / (n - 1))
        assert m.b(*np.floor(pos).astype(int)) == AR, (i, pos)
    t = time.monotonic()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as video:
        for k in range(inicio, fim):
            i, j = divmod(k, n)
            if j == 0 or k == inicio:
                faixa = legenda(i, LARGURA)
            im = fotografar(m, i, j / (n - 1), LARGURA, amostras, faixa)
            video.stdin.write(im.tobytes())
            if (k + 1) % FPS == 0:
                print(k + 1, PLANOS[i][1], f'{time.monotonic() - t:.1f} s', flush=True)
        video.stdin.close()
        if video.wait():
            raise RuntimeError('Erro na composição de vídeo')


def juntar(video, som, destino):
    credito = (
        'Maquete do Monte no Funchal. Vistas calculadas a partir dos blocos. '
        'Relevo adaptado do MDT da Madeira, DROTe, CC BY 4.0 '
        '(https://creativecommons.org/licenses/by/4.0/). '
        'Ocupação do solo adaptada dos ortofotomapas de 2023 da DROTe.'
    )
    subprocess.run(
        [
            get_ffmpeg_exe(),
            '-v',
            'error',
            '-y',
            '-i',
            str(video),
            '-i',
            str(som),
            '-map',
            '0:v:0',
            '-map',
            '1:a:0',
            '-c:v',
            'copy',
            '-c:a',
            'aac',
            '-b:a',
            '192k',
            '-af',
            'volume=-4.8dB',
            '-metadata',
            'title=Passeio pelo Monte',
            '-metadata',
            'artist=Madeira em blocos',
            '-metadata',
            'comment=' + credito,
            '-movflags',
            '+faststart',
            str(destino),
        ],
        check=True,
    )
    print(destino, destino.stat().st_size)


def criar():
    from som import PAUTA, TEMPO, gravar

    assert len(PLANOS) * PLANO == len(PAUTA) * 6 * TEMPO
    with TemporaryDirectory() as pasta:
        video = Path(pasta) / 'vistas.mp4'
        som = Path(pasta) / 'musica.wav'
        gravar(som)
        renderizar(construir(), video)
        juntar(video, som, FILME)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--ensaio', type=Path, help='Guardar cinco enquadramentos por plano nesta pasta')
    args = parser.parse_args()
    if args.ensaio:
        ensaio(construir(), args.ensaio)
    else:
        criar()
