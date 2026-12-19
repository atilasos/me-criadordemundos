"""Fichas A4 frente e verso. Imprimir apenas a primeira página para cada aluno."""
from pathlib import Path
import sys
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from pypdf import PdfReader
from missoes import BASE, TITULOS
from roteiros import ROTEIROS

W,H=A4
M=39
L=W-2*M
FONTS=Path('/usr/share/fonts/truetype/liberation')
for k,f in zip(('r','b','h'),('Sans-Regular','Sans-Bold','Serif-Bold')):
    fm.registerFont(TTFont(k,str(FONTS/f'Liberation{f}.ttf')))
TINTA='#143346'
FIO='#aabec3'
CINZA='#496375'
CORES=['#9B441D','#056858','#815401','#215C98','#8A3652']


def ficha(k):
    pasta=BASE/k
    pdf=pasta/'guia.pdf'
    c=Canvas(str(pdf),pagesize=A4,invariant=1,lang='pt-PT')
    a=ROTEIROS[k]
    titulo,sub=TITULOS[k]
    c.setTitle(titulo+' — '+sub)
    c.setAuthor('Oficina de mundos educativos')
    n=list(TITULOS).index(k)
    cor=CORES[n]

    def texto(x,y,s,f='r',t=12,co=TINTA):
        assert x+fm.stringWidth(s,f,t)<=W-M+1,(k,s)
        c.setFillColor(HexColor(co))
        c.setFont(f,t)
        c.drawString(x,H-y,s)

    def bloco(x,y,s,largura,f='r',t=12,p=16,co=TINTA):
        for linha in simpleSplit(s,f,t,largura):
            texto(x,y,linha,f,t,co)
            y+=p
        return y

    def reta(x,y,l,dy=0,co=FIO,esp=.55):
        c.setLineWidth(esp)
        c.setStrokeColor(HexColor(co))
        c.line(x,H-y,x+l,H-y-dy)

    def topo(tipo,nro):
        reta(M,26,L,co=cor,esp=3)
        texto(M,47,f'MADEIRA     /     {n+1:02}     /     CINCO MUNDOS','b',9.5,cor)
        texto(W-M-fm.stringWidth(tipo,'b',9.5),47,tipo,'b',9.5,CINZA)
        texto(M,85,titulo,'h',30)
        texto(M,106,a['area'],'b',12,cor)
        reta(M,795,L)
        texto(M,814,sub,'b',10,cor)
        texto(W-M-30,814,f'{nro}  /  2','b',10,CINZA)

    topo('CADERNO DE EXPLORAÇÃO',1)
    texto(M,138,'Nome','b',11)
    reta(M+38,140,302)
    texto(M+365,138,'Data','b',11)
    reta(M+397,140,L-397)
    c.drawImage(str(pasta/'capa.jpg'),M,H-264,192,108)
    fim=bloco(M+208,170,a['pergunta'],L-208,'h',16,18)
    fim=bloco(M+208,fim+4,a['pista'],L-208,'r',11.5,14.4)
    assert fim-14.4<=268,(k,fim)
    for i,((nome,t),y,limite) in enumerate(zip(a['etapas'],[299,459,641],[429,611,777]),1):
        texto(M,y,f'0{i}','b',12,cor)
        texto(M+29,y,nome,'h',17)
        j=bloco(M+29,y+21,t,L-29)
        assert j<limite-49,(k,j)
        if k=='cidade' and i==2:
            for x in (M+29,M+272):
                for f in range(7):
                    reta(x,j+2+14*f,8*14)
                for col in range(9):
                    reta(x+14*col,j+2,0,14*6)
                texto(x+123,j+29,'Área','b',10,CINZA)
                reta(x+123,j+48,88)
                texto(x+123,j+67,'Perímetro','b',10,CINZA)
                reta(x+123,j+86,88)
            assert j+86<limite+6,j
        elif (i==1 and k in ('agua','funchal','viagem')) or (i==2 and k=='oficinas'):
            c.setStrokeColor(HexColor(FIO))
            c.roundRect(M+29,H-limite,L-29,limite-j+3,4,fill=0,stroke=1)
        else:
            for ly in range(limite,int(j)+3,-24):
                reta(M+29,ly,L-29)
    c.showPage()
    topo('GUIA DO PROFESSOR     /     4.º ANO',2)
    texto(M,138,'Para observar','h',17,cor)
    y=bloco(M,159,a['alvo'],L,'r',12,15.5)
    y+=12
    texto(M,y,'Percurso','b',11,cor)
    texto(M+76,y,a['percurso'],'b',11)
    y+=23
    reta(M,y-6,L)
    texto(M,y+13,'45 min     /     5 para prever    ·    20 para explorar    ·    10 para rever    ·    10 para partilhar','b',11,cor)
    y=bloco(M,y+34,a['aula'],L,'r',11.5,15)
    y+=20
    for label,campo in [('Para discutir com a turma','discutir'),('Apoio e extensão','apoio'),
                        ('Demonstração de 3 minutos','demo'),('Em família','casa'),('À saída','prova')]:
        texto(M,y,label,'h',16,cor)
        y=bloco(M,y+19,a[campo],L,'r',11.5,15)+15
    assert y-30<709,(k,y)
    reta(M,720,L)
    texto(M,740,'Fontes e Aprendizagens Essenciais','b',10,CINZA)
    x=M
    for label,url in a['fontes']:
        w=fm.stringWidth(label,'b',10.5)
        texto(x,761,label,'b',10.5,cor)
        reta(x,764,w,co=cor)
        c.linkURL(url,(x,H-765,x+w,H-749),relative=0)
        x+=w+20
    texto(M,784,'Regresso do professor no chat     /function '+k+'/inicio','r',10,CINZA)
    c.showPage()
    c.save()
    doc=PdfReader(pdf)
    assert len(doc.pages)==2 and len(doc.pages[1]['/Annots'])==len(a['fontes'])
    assert all(titulo in page.extract_text() for page in doc.pages)
    print(pdf.relative_to(BASE),pdf.stat().st_size)


if __name__=='__main__':
    for tema in sys.argv[1:] or TITULOS:
        ficha(tema)
