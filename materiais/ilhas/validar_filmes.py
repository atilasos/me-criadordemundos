"""Descodifica os filmes completos e verifica o som, as legendas e os planos."""
import json
import re
import sys
import av
import numpy as np
from missoes import BASE, TITULOS


def segundos(t):
    h,m,s,ms=map(int,re.split('[:,]',t))
    return h*3600+m*60+s+ms/1000


def verificar(nome):
    pasta=BASE/nome
    dados=json.loads((pasta/'voz.json').read_text())
    legendas=(pasta/'introducao.srt').read_text().strip().split('\n\n')
    transcricao=[]
    fim=0
    for i,linha in enumerate(legendas,1):
        ind,intervalo,texto=linha.split('\n')
        inicio,saida=map(segundos,intervalo.split(' --> '))
        assert int(ind)==i and fim<=inicio<saida
        transcricao.append(texto)
        fim=saida
    assert ' '.join(transcricao)==dados['texto']
    with av.open(str(pasta/'introducao.mp4')) as c:
        v,s=c.streams.video[0],c.streams.audio[0]
        assert v.codec.name=='h264' and s.codec.name=='aac'
        assert (v.width,v.height,v.average_rate)==(1280,720,25)
        assert s.rate==44100 and s.channels==2
        instantes=[]
        som=[]
        amostras=[]
        for frame in c.decode():
            if isinstance(frame,av.VideoFrame):
                if len(instantes)%25==12:
                    im=frame.reformat(width=160,height=90,format='rgb24').to_ndarray()
                    assert im.std()>12
                    amostras.append(im.astype(float))
                instantes.append(frame.time)
            else:
                som.append(frame.to_ndarray())
        assert len(instantes)==v.frames and np.allclose(np.diff(instantes),1/25)
        assert instantes[-1]>fim and len(amostras)>=23
        assert np.min(np.abs(np.diff(amostras,axis=0)).mean(axis=(1,2,3)))>0.6
        pcm=np.concatenate(som,axis=1)
        assert abs(len(instantes)/25-pcm.shape[1]/s.rate)<.08
        rms=np.sqrt(np.mean(pcm**2))
        assert .025<rms<.20 and abs(pcm).max()<1.05
        print(f'{nome} — {v.frames} fotogramas, {v.frames/25:.2f} s, {len(legendas)} legendas, RMS {rms:.3f}',flush=True)


if __name__=='__main__':
    for tema in sys.argv[1:] or TITULOS:
        verificar(tema)
