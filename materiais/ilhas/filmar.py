"""Filma cada volume em cinco planos, com locução, música original e legendas."""
from functools import lru_cache
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfilt
import soundfile as sf

from cinema import Camara
from missoes import preparar, TITULOS
from planos import CENAS

W,H,FPS,SR=1280,720,25,44100
ENTRADA=2.24
# Cortes medidos em segundos a partir da primeira palavra da locução.
CORTES={'funchal':[4.65,7.44,10.5,16.22], 'agua':[1.45,5.25,8.55,12.41],
        'cidade':[3.0,8.36,11.44,17.1], 'viagem':[3.,5.72,9.44,17.75],
        'oficinas':[5.50,8.76,10.85,15.78]}
ENCERRAR={'funchal':'Encontra a Clara no cais.', 'agua':'Procura a Bia junto à nascente.',
          'cidade':'Procura a Mia na praça.', 'viagem':'Fala com a Eva a bordo.',
          'oficinas':'Partilha o teu plano com a Inês.'}
ACENTOS=['#ffbd68','#7ee5d8','#ffe06f','#aadcff','#ffb693']


def banda_sonora(a,duracao,fala):
    """Pequeno tema para cordas dedilhadas e sinos. A fala fica ao centro."""
    k=list(TITULOS).index(a.tema)
    rng=np.random.default_rng(20260+k)
    frames=round(SR*duracao)
    t=np.arange(frames)/SR
    mix=np.zeros((frames,2))
    base=[48,50,53,45,55][k]
    motivo=[[0,7,12,16,14,7],[0,9,7,4,12,7],[0,4,7,9,12,16],
            [0,7,12,15,14,10],[0,4,9,7,16,12]][k]
    andamento=[.46,.57,.37,.60,.44][k]
    for j in range(int(duracao/andamento)):
        if j%6==5:
            continue
        i=round(j*SR*andamento)
        nt=np.arange(min(frames-i,2*SR))/SR
        f=440*2**((base+motivo[j%6]+[0,5,0,-5][j//6%4]-69)/12)
        fase=2*np.pi*f*nt
        env=(1-np.exp(-170*nt))*np.exp(-3.0*nt)
        tom=env*(np.sin(fase)+.32*np.sin(2.003*fase)+.12*np.sin(3.01*fase))
        if j%6==0:
            tom+=.55*np.exp(-1.6*nt)*np.sin(.5*fase)*(1-np.exp(-15*nt))
        pan=.28*np.sin(j*1.1)
        mix[i:i+len(nt)]+=tom[:,None]*np.array([.92-pan,.92+pan])*.026
    if a.tema in ('viagem','agua','funchal'):
        for ch in range(2):
            ruido=sosfilt(butter(2,[140,2400 if a.tema=='agua' else 780],fs=SR,btype='bandpass',output='sos'),
                          rng.standard_normal(frames))
            mix[:,ch]+=.007*(.66+.23*np.sin(t*1.21+ch*.1))*ruido/ruido.std()
    mix*=np.interp(t,[0,.24,ENTRADA-.4,ENTRADA,duracao-3,duracao-2,duracao-.8,duracao],
                   [0,1.25,1.25,.42,.42,1.2,1.2,0])[:,None]
    inicio=round(ENTRADA*SR)
    mix[inicio:inicio+len(fala)]+=fala[:,None]*(.105/np.sqrt(np.mean(fala**2)))
    return mix*(.94/max(.94,abs(mix).max()))


def tempo_srt(s):
    ms=round(s*1000)
    return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'


def legendar(dados,pasta):
    # Cortes de leitura revistos para que cada segmento seja uma unidade de sentido.
    cortes={
        'funchal':['mistério.', 'arquivo!', 'ponte.', 'da Sé', 'mar.', 'primeiro?', 'duas pistas', 'arquivista.'],
        'agua':['correr.', 'levada.', 'seca.', 'comporta', 'água.', 'de rega', 'diferentes.', 'justa?'],
        'cidade':['cidade.', 'sumo.', 'sobrar?', 'a praça', 'jardins.', 'área,', 'vedação?', 'ti.'],
        'viagem':['ilhas.', 'dourada.', 'nuvens.', 'mais antigas', 'livros.', 'mapa?', 'desembarca', 'Madeira.'],
        'oficinas':['portas.', 'caminho,', 'treinar.', 'ponte,', 'nas cores', 'história.', 'precisas.', 'anfiteatro.', 'mostrar?']}
    palavras=dados['palavras']
    grupos=[]
    i=0
    for fim in cortes[pasta.name]:
        j=i+1
        while j<=len(palavras):
            frase=' '.join(t[2] for t in palavras[i:j])
            if frase.endswith(fim):
                break
            j+=1
        assert j<=len(palavras),fim
        grupos.append((palavras[i][0],palavras[j-1][1],frase))
        i=j
    assert i==len(palavras)
    linhas=[]
    for i,(inicio,fim,frase) in enumerate(grupos):
        limite=grupos[i+1][0] if i+1<len(grupos) else fim+.32
        linhas.append((ENTRADA+inicio,ENTRADA+min(fim+.22,limite),frase))
    ficheiro='\n\n'.join(f'{i}\n{tempo_srt(s)} --> {tempo_srt(e)}\n{txt}'
                     for i,(s,e,txt) in enumerate(linhas,1))
    (pasta/'introducao.srt').write_text(ficheiro+'\n')
    return linhas


@lru_cache(None)
def fonte(tipo,tam):
    return ImageFont.truetype('/usr/share/fonts/truetype/liberation/Liberation'+tipo+'.ttf',tam)


def texto(img,x,y,t,f,cor='white',anc='lm'):
    ImageDraw.Draw(img).text((x,y),t,font=f,anchor=anc,fill=cor)


def faixa(a,final=False):
    k=list(TITULOS).index(a.tema)
    painel=Image.new('RGBA',(W,276))
    d=ImageDraw.Draw(painel)
    for y in range(painel.height):
        d.line((0,y,W,y),fill=(6,22,32,int(233*min(1,y/145))))
    d.rectangle((72,87,120,93),fill=ACENTOS[k])
    etiqueta=(f'MADEIRA     /     {k+1:02}     /     CINCO MUNDOS' if not final else 'A TUA MISSÃO')
    texto(painel,72,120,etiqueta,fonte('Sans-Bold',21),ACENTOS[k])
    titulo=ENCERRAR[a.tema] if final else a.titulo
    f=fonte('Serif-Bold',64 if not final else 56)
    assert f.getlength(titulo)<W-120
    texto(painel,70,181,titulo,f)
    return painel


@lru_cache(None)
def legenda(txt):
    f=fonte('Sans-Bold',31)
    w=math.ceil(f.getlength(txt))+46
    assert w<W-70,txt
    p=Image.new('RGBA',(w,62))
    ImageDraw.Draw(p).rounded_rectangle((0,0,w-1,61),radius=10,fill=(4,19,30,223))
    texto(p,w//2,30,txt,f,anc='mm')
    return p


def produzir(nome):
    a=preparar(nome)
    dados=json.loads((a.pasta/'voz.json').read_text())
    fala,sr=sf.read(a.pasta/'voz.mp3')
    assert sr==SR and fala.ndim==1
    n=math.ceil((len(fala)/SR+ENTRADA+2.68)*FPS)
    duracao=n/FPS
    subs=legendar(dados,a.pasta)
    cortes=[0]+[ENTRADA+t for t in CORTES[nome]]+[duracao]
    cam=Camara(a.m,W,H)
    intro,fim=faixa(a),faixa(a,True)
    with tempfile.TemporaryDirectory() as work:
        wav=Path(work)/'mistura.wav'
        sf.write(wav,banda_sonora(a,duracao,fala),SR)
        destino=a.pasta/'introducao.mp4'
        cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24',
             '-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-i',str(wav),
             '-c:v','libx264','-threads','6','-pix_fmt','yuv420p','-preset','fast','-crf','22',
             '-c:a','aac','-b:a','160k','-movflags','+faststart','-metadata','title='+a.titulo,
             '-metadata:s:a:0','language=por',str(destino)]
        proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        try:
            for i in range(n):
                t=i/FPS
                k=next(j for j in range(5) if t<cortes[j+1])
                ini,alvo,ang,ini2,alvo2,ang2=CENAS[nome][k]
                r=(t-cortes[k])/(cortes[k+1]-cortes[k])
                u=.5*r+.5*r*r*(3-2*r)
                pos=lambda p,q: (1-u)*np.array(p)+u*np.array(q)
                im=cam.imagem(pos(ini,ini2),pos(alvo,alvo2),pos(ang,ang2),t)
                if t<ENTRADA-.04 or t>=duracao-2.20:
                    p=intro if t<ENTRADA else fim
                    alpha=min(1.,t/.32,(ENTRADA-t)/.32) if t<ENTRADA else min(1.,(t-duracao+2.2)/.25)
                    im.paste(p,(0,H-p.height+round((1-alpha)*24)),p.getchannel('A').point(lambda v:v*alpha))
                for start,end,frase in subs:
                    if start<=t<end:
                        p=legenda(frase)
                        im.paste(p,((W-p.width)//2,H-110),p)
                        break
                if duracao-t<.42:
                    im=Image.blend(Image.new('RGB',im.size,(6,22,32)),im,(duracao-t)/.42)
                proc.stdin.write(im.tobytes())
        finally:
            proc.stdin.close()
            cam.fechar()
            codigo=proc.wait()
        if codigo:
            raise RuntimeError(f'Codificador terminou com {codigo}')
    print(nome,n,round(duracao,2),destino.stat().st_size,flush=True)


if __name__=='__main__':
    for k in sys.argv[1:] or TITULOS:
        produzir(k)
