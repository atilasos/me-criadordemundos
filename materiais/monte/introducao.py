"""Monta os dois filmes a partir dos planos de abertura.py e da locução local."""

import subprocess

from abertura import CENAS, FPS, PASTA
from encosta import BASE
from imageio_ffmpeg import get_ffmpeg_exe
from PIL import Image
from titulos import H, W, grafismo

INTRO = BASE / 'Introducao-ao-Monte.mp4'
CURTA = BASE / 'Abertura-do-Monte.mp4'
SRT = INTRO.with_suffix('.srt')
CREDITO = (
    'Maquete do Monte no Funchal. Vistas calculadas a partir dos blocos. '
    'Relevo adaptado do MDT da Madeira, DROTe, CC BY 4.0 '
    '(https://creativecommons.org/licenses/by/4.0/). '
    'Ocupação do solo adaptada dos ortofotomapas de 2023 da DROTe.'
)
FRASES = [
    (0.36, 1.96, 'Reconheces este lugar?'),
    (2.12, 3.90, 'É o Monte!'),
    (4.12, 7.88, 'A nossa aventura começa\nno Colégio Infante Dom Henrique.'),
    (8.25, 11.67, 'Quantos degraus sobes até à igreja?'),
    (12.25, 15.87, 'E se o velho comboio voltasse\nao Largo da Fonte?'),
    (16.12, 18.00, 'Olha para o lago do jardim…'),
    (18.08, 19.92, 'Que ilha é aquela?'),
    (20.12, 24.83, 'No Monte Palace, como construirias\numa ponte até ao outro lado?'),
    (25.17, 26.96, 'Daqui até às Babosas,'),
    (27.00, 29.83, 'há mil histórias para inventar.'),
    (30.04, 31.48, 'O mapa é o mesmo.'),
    (31.50, 33.96, 'O desafio muda a cada visita.'),
    (34.25, 38.00, 'O que vamos descobrir hoje?'),
]


def escrever_srt():
    def tempo(t):
        segundos, ms = divmod(round(t * 1000), 1000)
        return f'00:00:{segundos:02},{ms:03}'

    SRT.write_text(
        '\n'.join(
            f'{j + 1}\n{tempo(a)} --> {tempo(b)}\n{frase}\n' for j, (a, b, frase) in enumerate(FRASES)
        ),
        encoding='utf-8',
    )


def montar_quadro(i, j, curta=False):
    duracao = CENAS[i][0]
    t = j / FPS
    segundo = sum(c[0] for c in CENAS[:i]) + t
    # Dois segundos para ler a pergunta mesmo depois da câmara parar.
    j = min(j, duracao * FPS - 1)
    with Image.open(PASTA / f'{i}-{j:03}.jpg') as fonte:
        im = fonte.convert('RGB')
    # A resposta e a pergunta final já aparecem em letras de título.
    texto = None
    if not curta and not (2 <= segundo < 4 or segundo >= 34):
        texto = next((frase for a, b, frase in FRASES if a <= segundo < b), None)
    return grafismo(im, i, j / (duracao * FPS - 1), t, texto, curta)


def filme(curta=False):
    destino = CURTA if curta else INTRO
    som = PASTA / ('curta.wav' if curta else 'mistura.wav')
    titulo = (
        'O Monte · Colégio Infante Dom Henrique' if curta else 'O Monte · O que vamos descobrir hoje?'
    )
    comentario = (
        CREDITO if curta else CREDITO + ' Locução em português europeu com a voz Beatriz da ElevenLabs.'
    )
    temporario = PASTA / destino.name
    args = [
        get_ffmpeg_exe(),
        '-hide_banner',
        '-v',
        'error',
        '-y',
        '-f',
        'rawvideo',
        '-pix_fmt',
        'rgb24',
        '-s',
        f'{W}x{H}',
        '-r',
        str(FPS),
        '-i',
        'pipe:0',
        '-i',
        str(som),
        '-vf',
        'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
        '-c:v',
        'libx264',
        '-preset',
        'medium',
        '-threads',
        '4',
        '-crf',
        '18',
        '-maxrate',
        '7500k',
        '-bufsize',
        '12000k',
        '-color_primaries',
        'bt709',
        '-color_trc',
        'bt709',
        '-colorspace',
        'bt709',
        '-g',
        str(2 * FPS),
        '-c:a',
        'aac',
        '-b:a',
        '192k',
        '-af',
        'volume=-5.8dB' if curta else 'anull',
        '-metadata',
        'title=' + titulo,
        '-metadata',
        'artist=Madeira em blocos',
        '-metadata',
        'comment=' + comentario,
        '-metadata:s:a:0',
        'language=por',
        '-movflags',
        '+faststart',
        str(temporario),
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as p:
        for i, cena in enumerate(CENAS[:1] if curta else CENAS):
            segundos = cena[0] + (2 if i == len(CENAS) - 1 else 0)
            for j in range(segundos * FPS):
                p.stdin.write(montar_quadro(i, j, curta).tobytes())
            print(cena[1], flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError('Falhou a montagem')
    temporario.replace(destino)


if __name__ == '__main__':
    escrever_srt()
    filme(True)
    filme()
