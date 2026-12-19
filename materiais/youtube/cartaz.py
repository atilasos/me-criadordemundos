"""Folha A4 para projetar ou imprimir. Um QR e uma ligação por teaser."""
from pathlib import Path
import json
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

BASE = Path(__file__).resolve().parent
W,H = A4
AZUL = '#0a1c30'
TURQUESA = '#047668'
LINHAS = {
    'farol': ('Farol da Ponta do Pargo','A luz na noite'),
    'funchal': ('O Funchal de outros tempos','O mistério do arquivo'),
    'agua': ('A viagem da água','O desafio da levada'),
    'cidade': ('A cidade matemática','Um piquenique com 10 euros'),
    'viagem': ('A Madeira dos Descobrimentos','Duas ilhas, várias histórias'),
    'oficinas': ('A casa das oficinas','O que vais criar?'),
}


def cartaz():
    pdfmetrics.registerFont(TTFont('Barlow',BASE/'tipos/barlow-condensed900.ttf'))
    pdfmetrics.registerFont(TTFont('Bungee',BASE/'tipos/bungee400.ttf'))
    c=Canvas(str(BASE/'Madeira-YouTube.pdf'),pagesize=A4,invariant=True)
    c.setTitle('Madeira em blocos | Seis aventuras no Minecraft Education')
    ficha=json.loads((BASE/'teasers.json').read_text())
    canal=ficha['channel']
    c.setAuthor(canal['name'])
    def texto(x,y,frase,tamanho,fonte='Helvetica',cor=AZUL):
        c.setFillColor(HexColor(cor))
        c.setFont(fonte,tamanho)
        c.drawString(x,H-y,frase)

    c.setFillColor(HexColor(AZUL))
    c.rect(0,H-104,W,104,fill=1,stroke=0)
    texto(28,26,'MINECRAFT EDUCATION     /     1.º CICLO',12,'Barlow','#70ead2')
    texto(27,61,'Madeira em blocos',30,'Bungee','#ffffff')
    texto(28,86,'Escolhe uma aventura. Clica na imagem ou lê o código QR para veres o vídeo.',11,'Helvetica','#ffffff')
    videos=ficha['videos']
    assert len(videos)==6 and set(v['id'] for v in videos)==set(LINHAS)
    w=(W-74)/2
    for i,v in enumerate(videos):
        x=28+(i%2)*(w+18)
        y=123+(i//2)*222
        h=w*9/16
        capa=str(BASE/'miniaturas'/(v['id']+'.png'))
        c.drawImage(capa,x,H-y-h,width=w,height=h)
        link=v['url']
        titulo,tema=LINHAS[v['id']]
        tamanho=min(15,192/pdfmetrics.stringWidth(titulo,'Barlow',1))
        texto(x,y+h+17,titulo,tamanho,'Barlow')
        texto(x,y+h+33,tema,10)
        texto(x,y+h+49,link.removeprefix('https://'),9,'Helvetica-Bold',TURQUESA)
        qr=QrCodeWidget(link,barLevel='M',barWidth=62,barHeight=62,barBorder=4)
        renderPDF.draw(Drawing(62,62,qr),c,x+w-62,H-y-h-62)
        c.linkURL(link,(x,H-y-h-62,x+w,H-y),relative=0,thickness=0)
    c.setStrokeColor(HexColor('#a4b9ba'))
    c.line(28,47,W-28,47)
    texto(28,H-25,canal['name'].upper()+'    /    '+canal['handle'],11,'Barlow',TURQUESA)
    texto(W-202,H-25,'Seis vídeos em português europeu',10)
    c.save()


if __name__=='__main__':
    cartaz()
