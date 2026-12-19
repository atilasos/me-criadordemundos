"""Falas, ambiente e música dos excertos filmados. O jogo foi captado sem áudio."""
from functools import lru_cache
import json

import numpy as np
from scipy.signal import butter, sosfilt
import soundfile as sf

from missoes import BASE, TITULOS

SR=44100
# Os cortes estão no silêncio entre frases, revistos na forma de onda.
PAUSAS={
    'funchal':(2.44,4.62,6.52,8.29),
    'agua':(1.69,3.71,5.81,7.26),
    'cidade':(1.32,3.56,6.29,8.11),
    'viagem':(2.12,4.14,6.98,9.12),
    'oficinas':(1.64,4.06,6.64,7.86)
}


@lru_cache(None)
def carregar_fala(k):
    pasta=BASE/k
    guiao=json.loads((pasta/'convite.json').read_text())
    fala,sr=sf.read(pasta/'convite.mp3')
    assert sr==SR and fala.ndim==1
    assert ' '.join(guiao['frases'])==' '.join(p[2] for p in guiao['palavras'])
    partes=np.split(fala,np.rint(np.array(PAUSAS[k])*SR).astype(int))
    ganho=.111/np.sqrt(np.mean(fala**2))
    grupos=[]
    for s,frase in zip(partes,guiao['frases'],strict=True):
        # Preservar consoantes suaves nas duas extremidades.
        ativo=np.flatnonzero(abs(s)>.008)
        a=max(0,ativo[0]-int(.05*SR))
        b=min(len(s),ativo[-1]+int(.10*SR))
        voz=s[a:b]*ganho
        rampa=np.linspace(0,1,132)
        voz[:132]*=rampa
        voz[-132:]*=rampa[::-1]
        grupos.append((frase,voz))
    return grupos


class Banda:
    def __init__(self,total,k=None):
        self.mix=np.zeros((round(total*SR),2))
        self.legendas=[]
        self.rng=np.random.default_rng(42)
        self.total=total
        self.tom=dict(funchal=48,agua=50,cidade=53,viagem=45,oficinas=55).get(k,50)
        self.musica()

    def som(self,inicio,pcm,volume,pan=0):
        i=round(inicio*SR)
        n=min(len(self.mix)-i,len(pcm))
        if n>0:
            self.mix[i:i+n]+=pcm[:n,None]*np.array([1-pan,1+pan])*volume

    def ruido(self,t,limites):
        ruido=self.rng.standard_normal(len(t))
        ruido=sosfilt(butter(2,limites,fs=SR,btype='bandpass',output='sos'),ruido)
        return ruido/np.std(ruido)

    def toque(self,inicio,nota,vol=.029,pan=0):
        t=np.arange(SR*2)/SR
        fase=2*np.pi*440*(2**((self.tom+nota-69)/12))*t
        env=(1-np.exp(-170*t))*np.exp(-3.85*t)
        pcm=(np.sin(fase)+.35*np.sin(2.004*fase)+.08*np.sin(4.038*fase))*env
        self.som(inicio,pcm,vol,pan)

    def musica(self):
        # Cordas dedilhadas, baixo e percussão em quatro compassos.
        arpejo=(0,7,12,16,19,16,12,7)
        pulso=.42
        for j,t0 in enumerate(np.arange(.03,self.total-1.6,pulso)):
            base=[0,5,-3,7][j//8%4]
            if j%8!=5:
                self.toque(t0,base+arpejo[j%8],.023,.28*np.sin(j))
            if j%4==0:
                self.toque(t0,base-12,.034)
            if j%2==1:
                t=np.arange(int(SR*.19))/SR
                self.som(t0,self.ruido(t,[2200,6200])*np.exp(-37*t),.008)
        for i,n in enumerate([0,7,12,16]):
            self.toque(self.total-1.32+i*.12,n,.032)

    def ambiente(self,k,i,inicio,duracao):
        if k in ('agua','funchal','viagem'):
            t=np.arange(round(SR*duracao))/SR
            for lado in (-.6,.6):
                r=self.ruido(t,[140,2900 if k=='agua' else 1300])
                env=(.74+.23*np.sin(2.8*t+lado))*np.clip(np.minimum(t,duracao-t)/.16,0,1)
                self.som(inicio,r*env,.005 if k=='agua' else .003,lado)
        # Breve deslocação de ar na passagem ao plano seguinte.
        t=np.arange(round(SR*.31))/SR
        self.som(max(0,inicio-.12),self.ruido(t,[280,1940])*np.sin(np.pi*t/.31)**2,.012)
        if i==0 or (i in (1,2) and k in ('funchal','cidade','viagem')):
            for j,h in enumerate(np.arange(.21,duracao-.14,.39)):
                t=np.arange(round(.16*SR))/SR
                passo=self.ruido(t,[105,530])*np.exp(-37*t)
                self.som(inicio+h,passo,.014,.26*(-1)**j)

    def batida(self,inicio,material):
        t=np.arange(round(.29*SR))/SR
        f={'agua':118,'cidade':430,'viagem':290,'oficinas':208,'funchal':160}[material]
        pcm=.6*self.ruido(t,[140,1600])+np.sin(2*np.pi*f*t)+.47*np.sin(2*np.pi*f*1.78*t)
        self.som(inicio,pcm*np.exp(-25*t),.042)

    def frase(self,k,i,inicio,limite):
        texto,voz=carregar_fala(k)[i]
        fim=inicio+len(voz)/SR
        assert fim<=limite,(texto,fim,limite)
        self.som(inicio,voz,1)
        self.legendas.append((inicio,min(limite,max(inicio+1.65,fim+.15)),texto))

    def mistura(self):
        n=int(.08*SR)
        self.mix[:n]*=np.linspace(0,1,n)[:,None]
        n=int(.55*SR)
        self.mix[-n:]*=np.linspace(1,0,n)[:,None]
        return self.mix*min(1,.93/abs(self.mix).max())
