"""Variação da música da visita, com uma assinatura curta para as atividades."""

import numpy as np
from scipy import signal
from scipy.io import wavfile
from som import HZ, PAUTA, faixa

# Dois compassos por pergunta. O motivo de abertura regressa sobre o colégio.
MOTIVO = (PAUTA[0][0], [(0, 62), (1, 66), (2, 69), (3, 74), (5, 71)])
FECHO = (PAUTA[-1][0], [(0, 62), (0.16, 74)])
PARTITURA = [
    MOTIVO,
    (PAUTA[1][0], [(0, 69), (2, 66), (3, 64)]),
    *PAUTA[2:6],
    *PAUTA[12:15],
    PAUTA[9],
    PAUTA[10],
    PAUTA[11],
    PAUTA[12],
    PAUTA[13],
    MOTIVO,
    PAUTA[16],
    PAUTA[20],
    PAUTA[22],
    FECHO,
]


def musica(curta):
    som = faixa([MOTIVO, FECHO] if curta else PARTITURA, agua=((15.7, 4.7), (19.8, 5.2)))

    def juntar(inicio, onda, pan=0):
        i = round(inicio * HZ)
        som[i : i + len(onda)] += onda[:, None] * np.sqrt([0.5 - 0.5 * pan, 0.5 + 0.5 * pan])

    def nota(inicio, f, intensidade, pan):
        t = np.arange(HZ) / HZ
        y = np.sin(2 * np.pi * f * t) + 0.18 * np.sin(2 * np.pi * 2.01 * f * t)
        juntar(inicio, intensidade * y * np.exp(-6 * t) * (1 - np.exp(-170 * t)), pan)

    for i, f in enumerate((880, 1174.66)):
        nota((0.32 if curta else 2.15) + i * 0.17, f, 0.066, -0.45 + i * 0.35)
    if not curta:
        # Apito distante em dois sopros e ruído de vapor na antiga estação.
        rng = np.random.default_rng(116)
        for inicio, duracao in [(11.18, 0.34), (11.64, 0.86)]:
            t = np.arange(round(duracao * HZ)) / HZ
            fase = np.cumsum(1 - 0.05 * np.exp(-35 * t) - 0.027 * (t / duracao) ** 6) / HZ
            y = sum(
                a * np.sin(f * 2 * np.pi * fase)
                for f, a in [(370, 1), (440, 0.75), (555, 0.38), (740, 0.18)]
            )
            vapor = signal.sosfilt(
                signal.butter(2, [510, 2800], btype='bandpass', fs=HZ, output='sos'),
                rng.standard_normal(len(t)),
            )
            juntar(inicio, 0.075 * (y + 0.44 * vapor) * np.sin(np.pi * t / duracao) ** 0.63, -0.31)
        for j, f in enumerate((740, 880, 1174.66)):
            nota(17.88 + j * 0.42, f, 0.054, -0.52 + j * 0.44)
        for j, f in enumerate((880, 1174.66)):
            nota(34.26 + j * 0.2, f, 0.056, -0.2 + j * 0.4)
    return som


def mistura(pasta):
    import subprocess

    from encosta import BASE
    from imageio_ffmpeg import get_ffmpeg_exe

    # Pausas da leitura original, ajustadas ao movimento de cada câmara.
    leitura = subprocess.check_output(
        [
            get_ffmpeg_exe(),
            '-v',
            'error',
            '-i',
            str(BASE / 'fonte/Beatriz.mp3'),
            '-f',
            'f32le',
            '-ac',
            '1',
            '-ar',
            str(HZ),
            '-',
        ]
    )
    voz = np.frombuffer(leitura, '<f4')
    trechos = [
        (0, 1.50, 0.50),
        (1.50, 2.64, 2.12),
        (2.64, 6.32, 3.98),
        (6.32, 8.75, 8.28),
        (8.75, 11.74, 12.36),
        (11.74, 13.50, 16.08),
        (13.50, 14.85, 18.05),
        (14.85, 18.94, 20.07),
        (18.94, 22.72, 25.22),
        (22.72, 26.67, 30),
        (26.67, 28.40, 34.35),
    ]
    fs, fundo = wavfile.read(pasta / 'abertura.wav')
    assert fs == HZ
    t = np.arange(len(fundo)) / HZ
    locucao = np.zeros(len(fundo))
    tocar = np.zeros(len(fundo))
    for inicio, fim, entrada in trechos:
        i = round(entrada * HZ)
        som = voz[round(inicio * HZ) : round(fim * HZ)].copy()
        som[:120] *= np.linspace(0, 1, 120)
        som[-480:] *= np.linspace(1, 0, 480)
        locucao[i : i + len(som)] = som
        suave = np.interp(
            t,
            [entrada - 0.36, entrada, entrada + fim - inicio, entrada + fim - inicio + 0.55],
            [0, 1, 1, 0],
        )
        tocar = np.maximum(tocar, suave)
    volume = 10 ** ((-7.5 - 9.5 * tocar) / 20)
    mix = fundo / 32768 * volume[:, None] + np.tanh(locucao * 1.35)[:, None] * 0.815
    assert np.max(np.abs(mix)) < 0.88
    wavfile.write(pasta / 'mistura.wav', HZ, np.int16(mix * 32767))


if __name__ == '__main__':
    from abertura import PASTA

    PASTA.mkdir(exist_ok=True, parents=True)
    for curta, nome in [(True, 'curta'), (False, 'abertura')]:
        som = musica(curta)
        assert np.max(np.abs(som)) < 1
        wavfile.write(PASTA / (nome + '.wav'), HZ, np.int16(som * 32767))
    mistura(PASTA)
