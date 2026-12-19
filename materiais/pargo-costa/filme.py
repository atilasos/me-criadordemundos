"""Introdução 3D e montagem de planos do Minecraft Education, em português europeu."""
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw
import soundfile as sf

from atlantico import Atlantico
from teaser import FPS, H, SR, W, Banda, cartela, fonte, gravar, imprimir, recorte, texto

BASE = Path(__file__).resolve().parent
TITULO = 'Farol da Ponta do Pargo'
NOITE = (5,22,36)
AMBAR = '#ffdb84'
ESPUMA = '#91f5e1'
AEREOS = (72, 54, 91, 85, 153)
# Silêncios medidos no áudio da Lia. As duas partes da frase da varanda são contínuas.
PAUSAS = (0, 1.06, 4.07, 6.72, 9.99, 11.6, 13.18, 15.03, 17.0, 20.31, 22.1, 23.99, 25.17, 27.44)
INTRO = BASE/'introducao.mp4'


class Som(Banda):
    def musica(self):
        # O tema regressa em andamento mais vivo depois da pergunta da Lia.
        mar = np.arange(len(self.mix))/SR
        for lado in (-.72,.72):
            vento = self.ruido(mar,[85,640])
            espuma = self.ruido(mar,[610,3400])
            vaga = (.5+.5*np.cos(1.54*mar+lado*.42+.52*np.cos(.93*mar)))**2
            textura = vento*(.003+.0038*vaga)+espuma*(.0008+.004*vaga)
            self.som(0,textura,1,lado)
        self.tom = 50
        notas = (0,7,14,16,19,14,7,12)
        passo = .49 if self.intro else .39
        limite = self.total-1.6 if self.intro else self.total-8.0
        for j,h in enumerate(np.arange(.03,limite,passo)):
            grau = (0,-3,5,0,7)[(j//8)%5]
            if j%8 != 6:
                self.toque(h,grau+notas[j%8],.021,.28*np.sin(j*1.3))
            if j%8 == 0:
                t = np.arange(SR*4)/SR
                f = 440*2**((self.tom+grau-81)/12)
                acorde = np.sin(2*np.pi*f*t)+.47*np.sin(2*np.pi*1.5*f*t)
                self.som(h,acorde*(1-np.exp(-6*t))*np.exp(-.86*t),.028)
        if self.intro:
            # Breve abertura do rádio de bordo antes de a Lia falar.
            t = np.arange(round(.24*SR))/SR
            self.som(2.84,self.ruido(t,[840,3800])*np.sin(np.pi*t/.24)**2,.014)
        for i,n in enumerate([0,7,14,19]):
            self.toque(self.total-1.58+i*.145,n,.034,.22*(i-1))

    def __init__(self,total,intro=False):
        self.intro = intro
        super().__init__(total)
        guiao = json.loads((BASE/'locucao.json').read_text())
        self.frases = guiao['frases']
        self.fala,sr = sf.read(BASE/'locucao.mp3')
        assert sr == SR and self.fala.ndim == 1
        self.fala *= .106/np.std(self.fala)
        assert abs(len(self.fala)/SR-PAUSAS[-1]) < .02
        assert ' '.join(self.frases) == ' '.join(p[2] for p in guiao['palavras'])

    def lia(self,i,inicio,fim):
        # Décima fala do áudio = «Agora, sobe a bordo.»
        k = i if i <= 8 else i-1
        a,b = PAUSAS[k:k+2]
        voz = self.fala[round(a*SR):round(b*SR)].copy()
        assert inicio+len(voz)/SR <= fim+.001,(i,inicio,b-a,fim)
        rampa = np.linspace(0,1,160)
        voz[:160] *= rampa
        voz[-160:] *= rampa[::-1]
        self.som(inicio,voz,1)
        if i == 8:
            corte = inicio+1.98
            self.legendas.append((inicio,corte,self.frases[i]))
            inicio,i = corte,9
        self.legendas.append((inicio,fim,self.frases[i]))


def titulo():
    painel = Image.new('RGBA',(W,305))
    d = ImageDraw.Draw(painel)
    for y in range(painel.height):
        d.line((0,y,W-1,y),fill=NOITE+(int(236*min(1,y/202)**1.25),))
    for j in range(3):
        x,y = 74+13*j,127-6*j
        d.rectangle((x,y,x+10,y+10),fill=ESPUMA)
    texto(painel,135,125,'MADEIRA    /    A LUZ NA NOITE',fonte('Sans-Bold',22),ESPUMA)
    texto(painel,71,198,TITULO,fonte('Serif-Bold',73))
    return painel


def subtitulos(banda):
    return [(inicio,fim,cartela(frase,AMBAR,frase.endswith('?') and (fim>banda.total-1)))
            for inicio,fim,frase in banda.legendas]


def legendar(im,t,placas):
    for inicio,fim,placa in placas:
        if inicio <= t < fim:
            imprimir(im,placa,(W-placa.width)//2,H-placa.height-52)
            return


def introducao():
    total = sum(AEREOS)
    som = Som(total/FPS,True)
    for i,(a,b) in enumerate([(3.12,4.87),(5.04,8.48),(8.68,11.58),(11.81,15.39),(15.6,17.92)]):
        som.lia(i,a,b)
    placas = subtitulos(som)
    capa = titulo()
    def imagens():
        cam = Atlantico(W,H)
        quadro = 0
        try:
            for i,n in enumerate(AEREOS):
                for j in range(n):
                    t = quadro/FPS
                    im = cam.vista(i,j/(n-1),t)
                    if i == 0:
                        r = min(1.,.52+t/.28,(n-j)/7)
                        imprimir(im,capa,0,H-capa.height+18*(1-r),r)
                    legendar(im,t,placas)
                    if total-quadro <= 9:
                        im = Image.blend(Image.new('RGB',(W,H),NOITE),im,(total-quadro)/9)
                    yield im
                    quadro += 1
        finally:
            cam.fechar()
    gravar(INTRO,total,TITULO+' · Barco à escuta?',imagens(),som)


if __name__ == '__main__':
    introducao()
