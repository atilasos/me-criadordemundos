"""Planos de câmara da introdução comum às atividades do Monte."""

import argparse

import numpy as np
from encosta import AR, BASE
from montar import construir
from passeio import FPS, LARGURA, PLANOS, camara
from PIL import Image
from postais import foto

# Duração, lugar, percurso da câmara, percurso do alvo, campo vertical.
CENAS = [
    (4, 'Monte', (-57, 127, -10), (-68, 120, -2), (-106, 104, 13), (-108, 104, 14), 50),
    (
        4,
        'Colégio Infante Dom Henrique',
        (-86, 102.2, 14.5),
        (-93, 102, 14.5),
        (-116, 107, 14.5),
        (-116, 107, 14.5),
        60,
    ),
    (4, 'Igreja do Monte', (-39, 118, -56), (-36, 128, -60), (-39, 135, -100), (-39, 136, -100), 52),
    (4, 'Largo da Fonte', (-90, 124, -181), (-98, 122, -184), (-102, 121, -207), (-103, 120.5, -207), 49),
    (4, 'Jardim do Monte', (-97, 139, -71), (-83, 148, -79), (-81, 116, -95), (-81, 116, -96), 49),
    (2, 'Monte Palace', *PLANOS[8][2:]),
    (3, 'Monte Palace', *PLANOS[9][2:]),
    (2, 'Teleférico do Funchal', (146, 133, 50), (153, 130, 42), (171, 118, 35), (171, 118, 35), 50),
    (3, 'Largo das Babosas', *PLANOS[11][2:]),
    (
        6,
        'Colégio Infante Dom Henrique',
        (-70, 120, 32),
        (-53, 141, 57),
        (-110, 106, 14),
        (-105, 104, 14),
        45,
    ),
]
PASTA = BASE.parents[1] / '.venv/dados/intro'


def rodar(pasta, cenas, ensaio=False):
    pasta.mkdir(exist_ok=True, parents=True)
    m = construir()
    for i in cenas:
        cena = CENAS[i]
        n = cena[0] * FPS
        vistas = [camara(cena, f / (n - 1)) for f in range(n)]
        for o, _, _ in vistas:
            assert m.b(*np.floor(o).astype(int)) == AR, (i, o)
        if ensaio:
            tira = Image.new('RGB', (1600, 180))
            for j in range(5):
                tira.paste(foto(m, *vistas[round(j * (n - 1) / 4)], 320, 1), (j * 320, 0))
            tira.save(pasta / f'ensaio{i}.jpg', quality=92)
        else:
            for j, vista in enumerate(vistas):
                ficheiro = pasta / f'{i}-{j:03}.jpg'
                if not ficheiro.exists():
                    im = foto(m, *vista, 1920, 1)
                    im = im.resize((LARGURA, LARGURA * 9 // 16), Image.Resampling.LANCZOS)
                    im.save(ficheiro, quality=97, subsampling=0)
        print(i, cena[1], flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--ensaio', action='store_true')
    p.add_argument('cenas', nargs='*', type=int)
    args = p.parse_args()
    rodar(PASTA, args.cenas or range(len(CENAS)), args.ensaio)
