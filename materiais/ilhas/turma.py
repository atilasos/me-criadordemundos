"""Um filme para votar no próximo mundo a visitar, com excertos das cinco sessões."""
import json
from pathlib import Path
import sys

from PIL import Image, ImageDraw

from teaser import BASE, Banda, FPS, H, W, TINTA, ACENTOS, TITULOS
from teaser import cartela, fonte, gravar, imprimir, recorte, segmento, selo, texto

# Identificador do mundo, número de cena (a partir de zero) e número de fotogramas.
SEQUENCIA=[
    ('funchal',0,83),('funchal',2,75),
    ('agua',0,73),('agua',1,86),
    ('cidade',1,82),('cidade',3,87),
    ('viagem',1,76),('viagem',2,88),
    ('oficinas',1,89),('oficinas',2,86),('oficinas',3,131),
]
ABRIR=76
SAIR=68


def capa(final):
    img=Image.new('RGBA',(W,H))
    d=ImageDraw.Draw(img)
    for y in range(H):
        d.line((0,y,W-1,y),fill=TINTA+(int(42+166*(y/H)**1.4),))
    for j,c in enumerate(ACENTOS):
        x=W//2-67+j*28
        d.rectangle((x,269,x+21,274),fill=c)
    texto(img,W//2,318,'MADEIRA   /   CINCO MUNDOS' if final else 'MADEIRA',
          fonte('Sans-Bold',25),'#ffe3b2','mm')
    texto(img,W//2,391,'Por onde vamos começar?' if final else 'Cinco mundos',
          fonte('Serif-Bold',72 if final else 92),'white','mm')
    return img


def turma(video,cortes):
    total=ABRIR+sum(n for _,_,n in SEQUENCIA)+SAIR
    banda=Banda(total/FPS)

    def imagens():
        # Plano sem legendas a partir da primeira tomada da viagem.
        a,b=cortes['viagem'][0]
        inicio=capa(False)
        for j,im in enumerate(recorte(video,cortes['janela'],a,b,ABRIR)):
            imprimir(im,inicio,0,0,min(1,j/6,(ABRIR-j)/6))
            yield im
        cursor=ABRIR
        for k,i,n in SEQUENCIA:
            t=cursor/FPS
            a,b=cortes[k][i]
            cor=ACENTOS[list(TITULOS).index(k)]
            placa=selo(k,i,True)
            banda.ambiente(k,i,t,n/FPS)
            for s in cortes.get('sons',{}).get(k,{}).get(str(i),[]):
                banda.batida(t+(s-a)*n/FPS/(b-a),k)
            banda.frase(k,i,t+.21,t+min(2.42 if n>100 else 4,n/FPS-.10))
            if n>100:
                banda.frase(k,4,t+2.52,t+n/FPS-.32)
            falas=[(en,ex,cartela(txt,cor)) for en,ex,txt in banda.legendas if en>=t]
            for j,im in enumerate(segmento(video,cortes,k,i,n)):
                imprimir(im,placa,46,38)
                for en,ex,sub in falas:
                    if en<=t+j/FPS<ex:
                        imprimir(im,sub,(W-sub.width)//2,H-118)
                yield im
            cursor+=n
        fim=capa(True)
        a,b=cortes['funchal'][2]
        for j,im in enumerate(recorte(video,cortes['janela'],a,b,SAIR)):
            imprimir(im,fim,0,0,min(1,j/5))
            yield Image.blend(Image.new('RGB',(W,H),TINTA),im,min(1.,(SAIR-j)/11))

    gravar(BASE/'Cinco-mundos.mp4',total,'Madeira · Cinco mundos',imagens(),banda)


if __name__=='__main__':
    turma(Path(sys.argv[1]),json.loads(Path(sys.argv[2]).read_text()))
