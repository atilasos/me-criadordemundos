"""Confirmar a reprodução dos dois filmes e os cortes da visita."""
from contextlib import ExitStack
from itertools import accumulate
import json

import av
import numpy as np

from filme import AEREOS, BASE, FPS, INTRO, JOGO, SR
from validar_teasers import ler_legendas
from luz import FASES


def verificar_luz(luz):
    # O retângulo da lanterna exclui o selo, a mira e a legenda.
    trocas = np.diff(np.array([False,*luz,False],dtype=int))
    acende,apaga = np.flatnonzero(trocas == 1),np.flatnonzero(trocas == -1)
    assert len(acende) == 2 and acende[0] < JOGO[-2] < acende[1]
    assert np.all(np.abs((apaga-acende)/FPS-FASES[0]/20) < .09)
    assert abs((acende[1]-acende[0])/FPS-sum(FASES[:2])/20) <= 1/FPS
    print('Clarões no filme, em segundos', (acende+sum(AEREOS+JOGO[:-2]))/FPS)


def verificar(ficheiro,planos,frases):
    legendas = ler_legendas(ficheiro.with_suffix('.srt'))
    assert [linha[2] for linha in legendas] == frases
    assert legendas[-1][1] < sum(planos)/FPS and frases[-1].endswith('?')
    amostras = []
    som = []
    luz = []
    with ExitStack() as stack:
        if ficheiro != INTRO:
            anterior = stack.enter_context(av.open(str(INTRO)))
            anterior.streams.video[0].thread_type = 'AUTO'
            referencia = anterior.decode(video=0)
            assert legendas[:5] == ler_legendas(INTRO.with_suffix('.srt'))
        c = stack.enter_context(av.open(str(ficheiro)))
        assert len(c.streams) == 2
        video,audio = c.streams.video[0],c.streams.audio[0]
        assert (video.codec.name,video.width,video.height,video.average_rate) == ('h264',1280,720,FPS)
        assert (audio.codec.name,audio.channels,audio.rate) == ('aac',2,SR)
        video.thread_type = 'AUTO'
        for f in c.decode():
            if isinstance(f,av.AudioFrame):
                som.append(f.to_ndarray())
                continue
            j = len(amostras)
            assert abs(f.time-j/FPS) < .001
            if ficheiro != INTRO and j < sum(AEREOS):
                assert np.array_equal(f.to_ndarray(),next(referencia).to_ndarray()), j
            if j >= sum(AEREOS+JOGO[:-2]):
                rgb = f.reformat(width=640,height=360,format='rgb24').to_ndarray()
                luz.append((rgb[30:205,195:445].min(axis=2) > 144).sum() > 15)
            amostras.append(f.reformat(width=160,height=90,format='gray').to_ndarray())
        assert len(amostras) == video.frames == sum(planos)
    if ficheiro != INTRO:
        verificar_luz(luz)
    pcm = np.concatenate(som,axis=1)
    assert abs(pcm.shape[1]/SR-sum(planos)/FPS) < .06
    assert np.isfinite(pcm).all() and np.abs(pcm).max() < 1.
    for a,b,frase in legendas:
        assert pcm[:,round(a*SR):round(b*SR)].std() > .025,frase
    imagens = np.asarray(amostras,dtype=float)
    for i,fim in enumerate(accumulate(planos)):
        # Ignorar os selos e as legendas ao verificar o movimento.
        trecho = imagens[fim-planos[i]+6:fim-7:4,15:68,14:146]
        assert np.mean(np.abs(np.diff(trecho,axis=0))) > .2,i
    print(ficheiro.name,len(imagens),'fotogramas,',len(legendas),'legendas,',
          round(len(imagens)/FPS,2),'segundos, pico',round(float(np.abs(pcm).max()),3))


if __name__ == '__main__':
    falas = json.loads((BASE/'locucao.json').read_text())['frases']
    verificar(INTRO,AEREOS,falas[:5])
    verificar(BASE/'teaser.mp4',AEREOS+JOGO,falas)
