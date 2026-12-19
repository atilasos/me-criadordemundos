"""Desenhar as seis miniaturas do YouTube a partir das cenas 3D, em 16:9."""
from functools import lru_cache
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageColor

from cenarios import BASE, fotografar

W,H = 1280,720
S = 2
TINTA = '#08152e'
# Duas linhas, tons do título, largura das linhas e posição dos brilhos.
TEMAS = {
    'farol': ('FAROL','NA NOITE','#ffe868','#ff952b',525,608,[(787,151,23),(1044,251,13)]),
    'funchal': ('MISTÉRIO','NO FUNCHAL','#ffdb52','#ff9127',613,655,[(1040,195,21),(1110,232,11)]),
    'agua': ('ONDE ESTÁ','A ÁGUA?','#77faff','#20afff',593,615,[(1006,171,24),(1052,213,10)]),
    'cidade': ('SÓ TENS','10 €!','#fff768','#ffb10c',548,593,[(989,182,28),(1042,137,15)]),
    'viagem': ('RUMO À','MADEIRA!','#ffe861','#ff9e2f',523,594,[(1095,111,19),(1141,151,11)]),
    'oficinas': ('O QUE VAIS','CRIAR?','#ffcc67','#ff773e',605,580,[(1001,288,21),(1162,414,13)]),
}


@lru_cache(None)
def tipo(nome,tamanho):
    return ImageFont.truetype(BASE/'tipos'/(nome+'.ttf'),tamanho*S)


def cor(c):
    return np.array(ImageColor.getrgb(c))


def letreiro(titulo,w,h,cima,baixo):
    # Um contorno exterior e uma segunda face deslocada dão volume às letras.
    f=tipo('bungee400',174)
    a,b,u,v=f.getbbox(titulo)
    r=36*S
    caixa=(u-a+2*r,v-b+2*r)
    out=Image.new('RGBA',caixa)
    d=ImageDraw.Draw(out)
    for dy in (16,8,0):
        d.text((r-a,r-b+dy*S),titulo,font=f,fill=TINTA,stroke_width=13*S,stroke_fill=TINTA)
    for dy in (10,6,3):
        d.text((r-a,r-b+dy*S),titulo,font=f,fill=tuple((cor(baixo)*.60).astype(int)))
    m=Image.new('L',caixa)
    ImageDraw.Draw(m).text((r-a,r-b),titulo,font=f,fill=255)
    valores=np.clip((np.arange(caixa[1])-r)/(v-b),0,1)[:,None]
    grad=cor(cima)+(cor(baixo)-cor(cima))*(valores**1.4)
    tinta=Image.fromarray(grad.astype('uint8')[:,None,:]).resize(caixa)
    out.paste(tinta,(0,0),m)
    # Os acentos ocupam espaço acima da altura das maiúsculas.
    altura_ref=f.getbbox('H')
    sx,sy=w*S/(u-a),h*S/(altura_ref[3]-altura_ref[1])
    out=out.resize((round(caixa[0]*sx),round(caixa[1]*sy)),Image.Resampling.LANCZOS)
    return out,round(r*sx),round((r+altura_ref[1]-b)*sy)


def brilho(d,x,y,r):
    pontos=[(0,-1),(.2,-.25),(.92,0),(.2,.25),(0,1),(-.2,.25),(-.92,0),(-.2,-.25)]
    d.polygon([((x+a*r)*S,(y+b*r)*S) for a,b in pontos],fill='#ffffde')


def marca(tela):
    d=ImageDraw.Draw(tela)
    def p(vertices,tom):
        d.polygon([(x*S,y*S) for x,y in vertices],fill=tom)
    # Pequena ilha em perspetiva isométrica, marca da coleção.
    p([(72,64),(416,64),(404,124),(72,124)],TINTA)
    p([(41,69),(81,49),(121,69),(121,115),(81,137),(41,115)],TINTA)
    p([(47,72),(81,56),(115,72),(81,89)],'#c4fa68')
    p([(47,76),(79,92),(79,128),(47,112)],'#d98442')
    p([(83,92),(115,76),(115,112),(83,128)],'#99442a')
    p([(47,76),(79,92),(79,105),(66,99),(66,105),(56,100),(56,94),(47,89)],'#65c046')
    p([(83,92),(115,76),(115,88),(104,94),(104,101),(95,105),(95,99),(83,105)],'#25995c')
    d.text((135*S,93*S),'MINECRAFT EDUCATION',font=tipo('barlow-condensed900',33),
           fill='#ffffff',anchor='lm')


def chave(tela):
    # Pista da oficina do conto. O vazio central acompanha o recorte da chave.
    desenho=[
        '          #####  ',
        '         ####### ',
        '        ###   ###',
        '        ##     ##',
        '        ###   ###',
        '  ##    ######## ',
        '###############  ',
        '######### #####  ',
        '##               ',
    ]
    objeto=Image.new('RGBA',(420*S,260*S))
    d=ImageDraw.Draw(objeto)
    for margem,dy,tom in [(12,10,TINTA),(10,0,TINTA),(0,10,'#b45a12'),(0,0,'#ffb813')]:
        for j,linha in enumerate(desenho):
            for i,bloco in enumerate(linha):
                if bloco!='#':
                    continue
                x,y=27+i*21,25+j*21+dy
                d.rectangle(((x-margem)*S,(y-margem)*S,(x+21+margem)*S,(y+21+margem)*S),fill=tom)
                if dy==margem==0:
                    d.rectangle((x*S,y*S,(x+20)*S,(y+16)*S),fill='#ffe55e')
                    if j==0 or desenho[j-1][i]==' ':
                        d.rectangle((x*S,y*S,(x+20)*S,(y+4)*S),fill='#fffad6')
    tela.alpha_composite(objeto.rotate(18,resample=Image.Resampling.BICUBIC,expand=True),(717*S,260*S))


def capa(tema):
    a,b,cima,baixo,wa,wb,estrelas=TEMAS[tema]
    cena=fotografar(tema,W*S,H*S).convert('RGBA')
    # A faixa escura concentra o contraste na zona reservada à leitura.
    x=np.linspace(0,1,W*S)
    y=np.linspace(0,1,H*S)[:,None]
    alpha=np.clip(.88-1.6*x+.22*np.square(y-.5),0,1)+.10*np.square(2*y-1)
    velatura=Image.new('RGBA',cena.size,TINTA)
    velatura.putalpha(Image.fromarray(np.uint8(255*np.minimum(alpha,.96))))
    cena.alpha_composite(velatura)
    marca(cena)
    faixa=Image.new('RGBA',(786*S,565*S))
    h1=min(137,round(wa/len(a)*1.23))
    h2=min(193,round(wb/len(b)*1.44))
    distancia=43 if 'Á' in b else 19
    base=(570-h1-h2-distancia)//2
    for texto,w,h,c1,c2,topo in (
        (a,wa,h1,'#ffffff','#dce9ff',base),
        (b,wb,h2,cima,baixo,base+h1+distancia)):
        linha,dx,dy=letreiro(texto,w,h,c1,c2)
        faixa.alpha_composite(linha,(round((370-w/2)*S)-dx,topo*S-dy))
    cena.alpha_composite(faixa.rotate(4,resample=Image.Resampling.BICUBIC),(0,92*S))
    if tema=='oficinas':
        chave(cena)
    d=ImageDraw.Draw(cena)
    for coords in estrelas:
        brilho(d,*coords)
    return cena.convert('RGB').resize((W,H),Image.Resampling.LANCZOS)


def gerar(temas):
    pasta=BASE/'miniaturas'
    pasta.mkdir(exist_ok=True)
    for tema in temas:
        arquivo=pasta/(tema+'.png')
        capa(tema).save(arquivo,optimize=True)
        assert arquivo.stat().st_size<2_000_000,arquivo
        print(arquivo.name,arquivo.stat().st_size,flush=True)


if __name__=='__main__':
    gerar(sys.argv[1:] or TEMAS)
