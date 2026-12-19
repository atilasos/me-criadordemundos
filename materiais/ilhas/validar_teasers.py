"""Ler os MP4 completos, verificar a montagem, as legendas e a continuidade."""
from contextlib import ExitStack
import json
from pathlib import Path
import sys
import av
import numpy as np
from missoes import BASE,TITULOS
from validar_filmes import segundos
from teaser import PLANOS,FPS,SR
from turma import SEQUENCIA,ABRIR,SAIR


def ler_legendas(path):
    itens=[]
    for j,item in enumerate(path.read_text().strip().split('\n\n'),1):
        ind,tempo,txt=item.split('\n')
        assert int(ind)==j
        inicio,fim=map(segundos,tempo.split(' --> '))
        assert txt.strip() and inicio<fim
        assert not itens or inicio>=itens[-1][1]
        itens.append((inicio,fim,txt))
    return itens


def validar(nome,pasta=BASE):
    geral=nome=='turma'
    p=pasta/'Cinco-mundos.mp4' if geral else pasta/nome/'teaser.mp4'
    srt=ler_legendas(p.with_suffix('.srt'))
    def falas(k):
        return json.loads((BASE/k/'convite.json').read_text())['frases']
    if geral:
        assert [x[2] for x in srt]==[falas(k)[i] for k,i,_ in SEQUENCIA]+[falas('oficinas')[4]]
        cortes=[ABRIR]+[n for _,_,n in SEQUENCIA]+[SAIR]
    else:
        intro=BASE/nome/'introducao.mp4'
        inicial=ler_legendas(intro.with_suffix('.srt'))
        assert srt[:len(inicial)]==inicial and [x[2] for x in srt[len(inicial):]]==falas(nome)
        cortes=PLANOS
    with ExitStack() as stack:
        n=0
        if not geral:
            a=stack.enter_context(av.open(str(intro)))
            a.streams.video[0].thread_type='AUTO'
            n=a.streams.video[0].frames
            anterior=a.decode(video=0)
        c=stack.enter_context(av.open(str(p)))
        v,s=c.streams.video[0],c.streams.audio[0]
        v.thread_type='AUTO'
        assert (v.frames,v.width,v.height,v.average_rate)==(n+sum(cortes),1280,720,FPS)
        assert v.codec.name=='h264' and s.codec.name=='aac' and s.channels==2 and s.rate==SR
        assert srt[-1][1]<v.frames/FPS and srt[-1][2].endswith('?')
        som=[]
        amostras=[]
        i=0
        for f in c.decode():
            if isinstance(f,av.VideoFrame):
                assert abs(f.time-i/FPS)<.001,(i,f.time)
                if i<n:
                    assert np.array_equal(f.to_ndarray(),next(anterior).to_ndarray()),i
                elif (i-n)%5==0:
                    im=f.reformat(width=160,height=90,format='rgb24').to_ndarray()
                    amostras.append(im[14:62,20:140].astype(float))
                i+=1
            else:
                som.append(f.to_ndarray())
        assert i==v.frames
        pcm=np.concatenate(som,axis=1)
        assert abs(len(pcm[0])/SR-i/FPS)<.06
        assert np.isfinite(pcm).all() and np.abs(pcm).max()<1.04
        def nivel(x):
            return float(np.mean(x*x)**.5)
        for t1,t2,_ in srt:
            assert nivel(pcm[:,int(t1*SR):int(t2*SR)])>.025,(t1,t2)
        inicio=0
        for n_corte in cortes:
            troco=amostras[(inicio+4)//5:(inicio+n_corte)//5]
            movimento=np.abs(np.diff(troco,axis=0)).mean(axis=(1,2,3))
            assert np.median(movimento)>.22,(nome,inicio,movimento)
            inicio+=n_corte
        print(f'{nome} — {i/FPS:.2f} s, {i} fotogramas ({n} originais), '
              f'{len(srt)} legendas, RMS da montagem {nivel(pcm[:,n*SR//FPS:]):.3f}',flush=True)


if __name__=='__main__':
    for tema in sys.argv[1:] or [*TITULOS,'turma']:
        validar(tema)
