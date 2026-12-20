"""Peça original em ré maior e ambiente sonoro para as doze vistas da maquete."""

import math
import sys
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io import wavfile

HZ = 48000
TEMPO = 1 / 3  # colcheia, dois compassos de 6/8 por plano

# Baixo, cordas do acompanhamento e melodia (colcheia, nota MIDI).
PAUTA = [
    ((50, 57, 62, 64, 69), [(0, 66), (3, 69), (5, 71)]),
    ((49, 52, 57, 61, 64), [(0, 69), (3, 64), (5, 61)]),
    ((47, 54, 57, 62, 66), [(0, 62), (2, 66), (3, 69), (5, 71)]),
    ((43, 50, 55, 59, 62), [(0, 67), (3, 62), (5, 69)]),
    ((42, 50, 57, 62, 66), [(0, 74), (4, 69)]),
    ((43, 50, 55, 59, 62), [(0, 71), (3, 69), (4, 67)]),
    ((40, 47, 55, 59, 62), [(0, 67), (2, 66), (3, 64)]),
    ((45, 52, 57, 61, 64), [(0, 64), (3, 61), (5, 64)]),
    ((50, 57, 62, 64, 69), [(0, 66), (2, 69), (3, 74)]),
    ((43, 50, 55, 59, 64), [(0, 76), (3, 74), (5, 71)]),
    ((42, 49, 57, 61, 64), [(0, 69), (2, 73), (3, 76), (5, 78)]),
    ((47, 54, 57, 62, 66), [(0, 74), (2, 73), (3, 71), (5, 66)]),
    ((40, 47, 55, 59, 62), [(0, 71), (3, 67), (4, 64)]),
    ((45, 52, 57, 61, 64), [(0, 66), (1, 64), (3, 61), (5, 57)]),
    ((50, 57, 62, 64, 69), [(0, 66), (2, 64), (3, 62), (5, 64)]),
    ((50, 54, 57, 60, 66), [(0, 69), (2, 67), (3, 66), (5, 72)]),
    ((43, 50, 55, 59, 66), [(0, 71), (2, 74), (3, 78), (5, 76)]),
    ((43, 52, 57, 61, 64), [(0, 76), (2, 73), (3, 71), (4, 69)]),
    ((42, 49, 57, 61, 64), [(0, 73), (3, 69), (5, 64)]),
    ((47, 54, 57, 62, 66), [(0, 66), (2, 62), (3, 66), (5, 69)]),
    ((40, 47, 55, 59, 62), [(0, 71), (1, 69), (3, 64), (5, 67)]),
    ((45, 52, 55, 61, 64), [(0, 64), (2, 61), (3, 64), (5, 69)]),
    ((45, 50, 55, 59, 62), [(0, 67), (1, 69), (2, 71), (3, 69), (5, 64)]),
    ((38, 50, 57, 62, 66), [(0, 62), (0.16, 74)]),
]


def hz(nota):
    return 440 * 2 ** ((nota - 69) / 12)


def faixa(pauta=PAUTA, agua=((15.7, 4.7), (31.4, 6.8))):
    """Sintetizar cordas dedilhadas, sinos, vento na copa, pássaros e água."""
    rng = np.random.default_rng(550)
    som = np.zeros((round(len(pauta) * 6 * TEMPO * HZ), 2), 'f')

    def misturar(tempo, onda, nivel, lado=0):
        i = max(0, round(tempo * HZ))
        n = min(len(som) - i, len(onda))
        if n > 0:
            s = nivel * onda[:n]
            som[i : i + n, 0] += s * math.sqrt(0.5 - 0.5 * lado)
            som[i : i + n, 1] += s * math.sqrt(0.5 + 0.5 * lado)

    def instantes(duracao):
        return np.arange(round(HZ * duracao)) / HZ

    def corda(inicio, nota, forca, lado, sustenta, solo=False):
        f = hz(nota) * (1 + rng.normal(0, 0.00048))
        t = instantes(sustenta + 0.45)
        deflexao = 0.00042 + 0.0012 * solo
        p = (
            2
            * np.pi
            * f
            * (t + 0.00011 * (1 - np.exp(-19 * t)) + deflexao * np.sin(29 * t) * np.minimum(0.5, t) / 29)
        )
        timbre = (1, 0.44, 0.28, 0.09, 0.08, 0.063, 0.05, 0.024, 0.016)
        voz = np.zeros_like(t)
        posicao = rng.uniform(0.16, 0.27)
        for k, magnitude in enumerate(timbre, 1):
            brilho = math.sin(math.pi * k * posicao) / math.sin(math.pi * posicao)
            frequencia = k * math.sqrt(1 + 0.000052 * k * k)
            queda = (1.03 if solo else 1.53) + 0.43 * (k - 1) + f * 0.00054
            voz += magnitude * brilho * np.sin(p * frequencia) * np.exp(-queda * t)
        if solo:
            # Segunda corda, com ligeira diferença de afinação e de ataque.
            voz += 0.38 * np.sin(p * 1.002 - 0.68) * np.exp(-1.6 * t)
        # Pequeno ruído do toque, limitado à zona média do espectro.
        n = round(HZ * 0.055)
        toque = signal.sosfilt(
            signal.butter(2, [490, 3100], fs=HZ, btype='bandpass', output='sos'), rng.normal(size=n)
        )
        voz[:n] += 0.14 * toque * np.exp(-t[:n] * 135)
        env = (1 - np.exp(-t * (118 if solo else 218))) * np.exp(-np.maximum(t - sustenta, 0) * 15)
        misturar(inicio, voz * env, forca, lado)

    for i, (acorde, frase) in enumerate(pauta):
        t = i * 6 * TEMPO
        padrao = (0, 2, 3, 1, 4, 2) if i % 2 == 0 else (0, 1, 3, 2, 4, 3)
        if i in (4, 5, 6, 7):
            padrao = (0, 1, 2, 4, 3, 2)
        if i == len(pauta) - 1:
            padrao = (0, 1, 2, 3, 4)
        for j, k in enumerate(padrao):
            atraso = j * (0.034 if i == len(pauta) - 1 else TEMPO) + rng.uniform(0, 0.012)
            intensidade = (0.40, 0.17, 0.135, 0.21, 0.15, 0.105)[j] * rng.uniform(0.91, 1.08)
            corda(
                t + atraso,
                acorde[k],
                intensidade,
                -0.33 if j else -0.04,
                1.9 if j == 0 or i == len(pauta) - 1 else 0.79,
            )
        for j, (p, nota) in enumerate(frase):
            limite = frase[j + 1][0] if j + 1 < len(frase) else 6
            duracao = (limite - p) * TEMPO
            if i == len(pauta) - 1:
                duracao = 2
            corda(
                t + p * TEMPO + 0.033,
                nota,
                (0.39 if j == 0 else 0.31) * rng.uniform(0.93, 1.08),
                0.23,
                duracao + 0.09,
                True,
            )

    def sino(inicio, nota, nivel):
        t = instantes(5.8)
        f = hz(nota)
        bronze = np.zeros_like(t)
        for r, a in (
            (0.5, 0.57),
            (1, 1),
            (1.2, 0.19),
            (1.5, 0.21),
            (2.01, 0.36),
            (2.72, 0.13),
            (4.13, 0.052),
        ):
            bronze += a * np.exp(-t * (0.68 + 0.21 * r)) * np.sin(2 * np.pi * f * r * t)
        misturar(inicio, bronze * (1 - np.exp(-160 * t)), nivel, -0.22)

    sino(8.06, 62, 0.104)
    sino(10.08, 55, 0.078)
    sino(46, 62, 0.068)

    def ambiente(inicio, duracao, banda, nivel):
        t = instantes(duracao)
        env = np.sin(np.pi * t / duracao) ** 1.35
        sos = signal.butter(2, banda, fs=HZ, btype='bandpass', output='sos')
        for pan in (-0.91, 0.91):
            ruido = signal.sosfilt(sos, rng.normal(size=len(t)))
            misturar(inicio, ruido * env, nivel, pan)

    for inicio, duracao in ((0, 9), (15, 10), (27, 14), (39, 9)):
        ambiente(inicio, duracao, (190, 1430), 0.017)
    for inicio, duracao in agua:
        ambiente(inicio, duracao, (690, 4600), 0.021)
    for inicio, pan in (
        (1.85, -0.7),
        (5.2, 0.7),
        (17.2, -0.54),
        (28.92, -0.62),
        (37.6, 0.68),
        (44.66, 0.57),
    ):
        for j in range(int(rng.integers(2, 5))):
            duracao = rng.uniform(0.082, 0.156)
            t = instantes(duracao)
            p = t / duracao
            f = rng.uniform(1710, 2420) + 470 * np.sin(p * 3.41 + j * 0.72)
            canto = np.sin(2 * np.pi * np.cumsum(f) / HZ) * np.sin(np.pi * p) ** 2
            misturar(inicio + 0.19 * j, canto, 0.012, pan)

    # Primeiras reflexões e cauda curta, diferentes à esquerda e à direita.
    for canal in range(2):
        t = instantes(1.7)
        ir = signal.sosfilt(signal.butter(2, 4100, fs=HZ, output='sos'), rng.normal(size=len(t)))
        ir *= np.exp(-4.75 * t) * np.minimum(t / 0.04, 1)
        ir *= 0.18 / np.linalg.norm(ir)
        for ms, nivel in ((31, 0.15), (67, 0.089), (113, 0.052)):
            ir[int(HZ * (ms + canal * 6) * 0.001)] += nivel
        som[:, canal] += signal.fftconvolve(som[:, canal], ir.astype('f'))[: len(som)]
    som = signal.sosfilt(signal.butter(2, 56, fs=HZ, btype='highpass', output='sos'), som, axis=0)
    som[:1200] *= np.linspace(0, 1, 1200)[:, None]
    som[-HZ:] *= (np.cos(np.linspace(0, np.pi / 2, HZ)) ** 2)[:, None]
    som = np.tanh(som * 0.9)
    som *= 0.74 / np.max(np.abs(som))
    assert np.isfinite(som).all()
    return som


def gravar(destino):
    dados = faixa()
    wavfile.write(destino, HZ, np.int16(dados * 32767))
    print(destino, len(dados) / HZ, 'segundos. Pico', np.max(np.abs(dados)))


if __name__ == '__main__':
    gravar(Path(sys.argv[1]))
