"""Montar os convites a partir de uma gravação da cópia de filmagem.

Os primeiros fotogramas são copiados da introdução publicada sem os recomprimir.
A gravação de trabalho fica fora da distribuição e do repositório.
"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import av
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw
import soundfile as sf

from filmar import ACENTOS, H, W, FPS, fonte, tempo_srt, texto
from missoes import BASE, TITULOS
from som_teaser import Banda, SR
from validar_filmes import segundos

FF=imageio_ffmpeg.get_ffmpeg_exe()
PLANOS=(83,91,92,133)
LOCAIS={
    'funchal':['A ponte','Portal da Sé','Na muralha','Uma pista'],
    'agua':['O túnel','A comporta','Os poios','O tanque'],
    'cidade':['O mercado','As bancas','Os jardins','O teu projeto'],
    'viagem':['A bordo','Porto Santo','O engenho','O teu mapa'],
    'oficinas':['As oficinas','A ponte','A chave','O anfiteatro'],
}
TINTA=(8,27,37)


def executar(args):
    subprocess.run([FF,'-v','error','-y',*map(str,args)],check=True)


def recorte(fonte_video,janela,inicio,fim,n):
    """Converter a cadência variável do cliente sem apanhar os planos vizinhos."""
    assert 0<inicio<fim and 0<n and fim-inicio>=1
    dur=n/FPS
    filtros=[f'crop={janela}'] if janela else []
    filtros+=['scale=1280:720:flags=lanczos','setsar=1',
              f'setpts=(PTS-STARTPTS)*{dur/(fim-inicio):.8f}',f'fps={FPS}',
              'tpad=stop_mode=clone:stop_duration=0.16']
    cmd=[FF,'-v','error','-nostdin','-threads','4','-ss',str(inicio),'-i',str(fonte_video),
         '-t',str(dur),'-an','-vf',','.join(filtros),'-pix_fmt','rgb24','-f','rawvideo','pipe:1']
    with subprocess.Popen(cmd,stdout=subprocess.PIPE) as p:
        for i in range(n):
            pixels=p.stdout.read(W*H*3)
            assert len(pixels)==W*H*3,(fonte_video,inicio,fim,i)
            yield Image.frombytes('RGB',(W,H),pixels)
        assert not p.stdout.read() and p.wait()==0


def segmento(video,cortes,k,i,n):
    # No tanque, passar da aproximação à vista desimpedida sobre a água.
    a,b=cortes[k][i]
    retoma=cortes.get('retoma',{}).get(k,{}).get(str(i))
    if retoma:
        j,c,d=retoma
        yield from recorte(video,cortes['janela'],a,b,j)
        yield from recorte(video,cortes['janela'],c,d,n-j)
    else:
        yield from recorte(video,cortes['janela'],a,b,n)


def imprimir(im,imagem,x,y,alpha=1.):
    mask=imagem.getchannel('A')
    if alpha<1.:
        mask=mask.point(lambda p:p*max(0,alpha))
    im.paste(imagem,(int(x),int(y)),mask)


def selo(k,i,geral):
    cor=ACENTOS[list(TITULOS).index(k)]
    t=(TITULOS[k][0] if geral else LOCAIS[k][i])
    f=fonte('Sans-Bold',23)
    largura=round(f.getlength(t))+68
    a=Image.new('RGBA',(largura,52))
    d=ImageDraw.Draw(a)
    d.rounded_rectangle((0,0,largura-1,51),radius=10,fill=TINTA+(222,))
    d.rectangle((19,21,29,31),fill=cor)
    d.rectangle((19,13,24,18),fill=cor)
    d.rectangle((32,26,37,31),fill=cor)
    texto(a,48,25,t,f)
    return a


def cartela(txt,cor,pergunta=False):
    f=fonte('Serif-Bold' if pergunta else 'Sans-Bold',46 if pergunta else 32)
    w=round(f.getlength(txt))+56
    assert w<W-85
    h=84 if pergunta else 63
    a=Image.new('RGBA',(w,h))
    d=ImageDraw.Draw(a)
    d.rounded_rectangle((0,0,w-1,h-1),radius=12,fill=TINTA+(235,))
    if pergunta:
        d.rectangle((w//2-36,0,w//2+36,4),fill=cor)
    texto(a,w//2,h//2-1,txt,f,cor if pergunta else 'white','mm')
    return a


def gravar(ficheiro,n,titulo,frames,banda,intro=None):
    """Codificar só a nova montagem. Concatenar o fluxo H.264 com o original."""
    with tempfile.TemporaryDirectory() as d:
        work=Path(d)
        corte=work/'corte.mp4'
        cmd=[FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720',
             '-r',str(FPS),'-i','pipe:0','-an','-c:v','libx264','-preset','fast',
             '-crf','20','-threads','6','-pix_fmt','yuv420p','-video_track_timescale','12800',str(corte)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
            for j,im in enumerate(frames,1):
                p.stdin.write(im.tobytes())
            p.stdin.close()
            assert j==n and p.wait()==0
        mistura=banda.mistura()
        original=0
        partes=[]
        if intro:
            with av.open(str(intro)) as c:
                original=c.streams.video[0].frames
                som=np.concatenate([f.to_ndarray() for f in c.decode(audio=0)],axis=1).T
                mistura=np.vstack((som[:original*SR//FPS],mistura))
            # O descritor usa caminhos relativos, seguros mesmo numa pasta com apóstrofos.
            (work/'intro.mp4').write_bytes(intro.read_bytes())
            partes+=['file intro.mp4',f'duration {original/FPS:.3f}']
        partes.append('file corte.mp4')
        (work/'lista').write_text('\n'.join(partes)+'\n')
        sf.write(work/'voz.wav',mistura,SR)
        # A primeira pista AAC começa com um pacote de preparação.
        # Compensar o avanço que o concat introduz na pista de imagem.
        inicio=['-itsoffset',str(-1024/SR)] if intro else []
        executar([*inicio,'-f','concat','-safe','0','-i',work/'lista','-i',work/'voz.wav',
                  '-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k',
                  '-metadata:s:a:0','language=por','-metadata','title='+titulo,
                  '-movflags','+faststart',work/'final.mp4'])
        with av.open(str(work/'final.mp4')) as c:
            assert c.streams.video[0].frames==n+original
        ficheiro.write_bytes((work/'final.mp4').read_bytes())
    legendas=[]
    if intro:
        for par in intro.with_suffix('.srt').read_text().strip().split('\n\n'):
            _,linha,txt=par.split('\n')
            a,b=map(segundos,linha.split(' --> '))
            legendas.append((a,b,txt))
    legendas.extend((a+original/FPS,b+original/FPS,t) for a,b,t in banda.legendas)
    blocos=[f'{i}\n{tempo_srt(a)} --> {tempo_srt(b)}\n{txt}'
            for i,(a,b,txt) in enumerate(legendas,1)]
    ficheiro.with_suffix('.srt').write_text('\n\n'.join(blocos)+'\n')
    print(ficheiro.name,titulo,(n+original)/FPS,'s',ficheiro.stat().st_size,flush=True)


def montar(video,cortes,k):
    total=sum(PLANOS)
    banda=Banda(total/FPS,k)
    cor=ACENTOS[list(TITULOS).index(k)]
    def imagens():
        for i,n in enumerate(PLANOS):
            a,b=cortes[k][i]
            inicio=sum(PLANOS[:i])/FPS
            dur=n/FPS
            banda.ambiente(k,i,inicio,dur)
            for t in cortes.get('sons',{}).get(k,{}).get(str(i),[]):
                banda.batida(inicio+(t-a)*dur/(b-a),k)
            banda.frase(k,i,inicio+.26,inicio+(2.39 if i==3 else dur-.08))
            if i==3:
                banda.frase(k,4,inicio+2.49,inicio+dur-.44)
            placa=selo(k,i,False)
            falas=[(a1,b1,cartela(txt,cor,j==4),j==4) for j,(a1,b1,txt)
                   in enumerate(banda.legendas) if a1>=inicio]
            for j,im in enumerate(segmento(video,cortes,k,i,n)):
                t=j/FPS
                if i==0 and t<.24:
                    im=Image.blend(Image.new('RGB',(W,H),TINTA),im,t/.24)
                r=min(1.,t/.18,(dur-t)/.16)
                imprimir(im,placa,46-14*(1-r)**2,38,r)
                for ent,sai,bloco,final in falas:
                    if ent<=inicio+t<sai:
                        y=H-(149 if final else 118)
                        imprimir(im,bloco,(W-bloco.width)//2,y)
                if i==3 and dur-t<.58:
                    im=Image.blend(Image.new('RGB',(W,H),TINTA),im,(dur-t)/.58)
                yield im
    pasta=BASE/k
    gravar(pasta/'teaser.mp4',total,TITULOS[k][0]+' · A tua vez',imagens(),banda,pasta/'introducao.mp4')


if __name__=='__main__':
    fonte_video=Path(sys.argv[1])
    cortes=json.loads(Path(sys.argv[2]).read_text())
    for nome in sys.argv[3:] or TITULOS:
        montar(fonte_video,cortes,nome)
