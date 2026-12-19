"""Primitivas em blocos. X aponta a nascente, Z a sul e Y para cima.
A altura de um caminho é a dos pés de quem o percorre.
"""
import math
from pathlib import Path
import sys

import numpy as np
from scipy import ndimage as nd

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent / 'pargo-costa'))
from terreno import BLOCOS, bloco
from mundo import Edicao, gerar

R = 160
BR = 'white_concrete'
CA = 'polished_basalt'
TELHA = 'red_terracotta'
PEDRA = 'stone_bricks'
TABUA = 'spruce_planks'
VIDRO = 'light_blue_stained_glass'
LUZ = 'sea_lantern'
OURO = 'gold_block'
AR = 'air'
VERDE = 'grass_block'
AGUA = 'water'
CHAO = 'smooth_stone'
CAL = 'smooth_quartz'
CERCA = 'spruce_fence'


def ruido(rng, sigma):
    g = nd.gaussian_filter(rng.normal(size=(R*2,R*2)),sigma)
    return g/g.std()


class Ilha:
    def __init__(self, tema, semente):
        self.tema = tema
        self.v = np.zeros((2*R,2*R,384),dtype='u1')
        self.rng = rng = np.random.default_rng(semente)
        self.x,self.z = x,z = np.mgrid[-R:R,-R:R]
        self.grelhas = []
        self.visitas = {}
        # Relevo interpretativo. A frente da vila mantém um cais caminhável.
        a,b,c = ruido(rng,12),ruido(rng,4),ruido(rng,1)
        interior = np.maximum(0, -z-43) + np.maximum(0,abs(x)-60)*.25
        if tema=='viagem':
            d = np.hypot((x+74)*.83,z-47)
            leste = np.hypot((x-73)*1.12,(z+57)*.88)
            h = np.maximum((64-d)*1.42+5*a+2*b,(38-leste)*.46+1.6*a+1.2*b)
            h = np.where(d<60,h+np.minimum(14,(60-d)*.5)*np.sin(x/11),h)
            # Enseada abrigada. O engenho assenta num terraço aberto para leste.
            dist=np.maximum(0,np.maximum.reduce((-81-x,z-61,18-z)))
            baia=8+dist*.86+np.clip(dist/14,0,1)*(a*4+b*1.6)+np.minimum(0,-x-34)*.94
            h=np.where(x<8,np.minimum(h,baia),h)
            h=np.where((x>=41)&(x<82)&(z<=-36)&(z>=-65),4,h)
        elif tema=='agua':
            h=17-x/6+np.maximum(0,-z-7)*.78-np.maximum(0,z)*.14
            h-=np.maximum(0,z-24)*.46
            h+=np.clip((abs(z)-10)/30,0,1)*(a*5+b*1.6+c*.42)
            h+=np.maximum(0,abs(x)-70)*.27
            h+=np.clip(1-abs(x+34)/16,0,1)*np.clip(1-abs(z+9)/24,0,1)*19
        else:
            costa = {'funchal':42, 'cidade':67, 'oficinas':92}[tema]
            d = np.maximum(np.abs(x)-55,np.maximum(-z-45,z-costa+8))
            t = np.clip(d/22,0,1)
            h = 8+t*(interior*.86+a*6+b*2+c*.54)
            h -= np.maximum(0,z-costa+4)*1.55
            if tema=='oficinas':
                h += np.maximum(0,np.abs(x)-56)*.56
                h += np.maximum(0,-z-54)*.25
            h = np.where(z>costa+20,h-np.maximum(0,z-costa-20),h)
        h = self.h = np.clip(np.round(h),-18,140).astype('i')
        self.v[:,:,0] = bloco('bedrock')
        self.v[:,:,1:46] = bloco('deepslate')
        declive = np.hypot(*np.gradient(h.astype(float)))
        mata = (h>3)&(declive<1.6)
        if tema=='viagem':
            mata &= ((x<0)|(h>8))
        solo = np.where(mata,bloco(VERDE),bloco('andesite'))
        solo[(h<4)&(h>-5)] = bloco('gravel')
        solo[(~mata)&(a+.35*c<-.25)] = bloco('basalt')
        if tema=='viagem':
            solo[(x>9)&(h>-6)&(h<9)]=bloco('sand')
        if tema=='agua':
            solo[(z>15)&(h>0)&(declive<1.5)] = bloco(VERDE)
        faixa = (3*a+b+.6*c-x/17).round().astype(int)
        for y in range(-18,int(h.max())):
            plano=self.v[:,:,y+64]
            if y<0:
                plano[:]=bloco(AGUA)
            sel=h>y
            plano[sel]=np.where((faixa[sel]+y)%14<4,bloco('basalt'),bloco('stone'))
            plano[(h==y+2)&mata]=bloco('dirt')
            topo=h==y+1
            plano[topo]=solo[topo]
        if tema=='agua':
            livre=(z<-20)|(z>25)|(abs(x)>64)
        elif tema=='viagem':
            livre=~(((x>-87)&(x<-23)&(z>7)&(z<69))|((x>25)&(x<92)&(z<-27)&(z>-74)))
        else:
            livre=(abs(x)>60)|(z<-49)|(z>59)
        floresta=livre & mata & (abs(x)<R-6)&(abs(z)<R-6)&(h>=6)
        for i,j in zip(*np.where(floresta & (rng.random(h.shape)<.031)&(b>-.42))):
            self.arvore(i-R,h[i,j],j-R,altura=int(rng.integers(4,9)))
        for v in (-118,118):
            self.caixa(-118,-61,v,118,-61,v,'border_block')
            self.caixa(v,-61,-118,v,-61,118,'border_block')

    def caixa(self,x,y,z,u,v,w,nome):
        assert -R<=x<=u<R and -64<=y<=v<320 and -R<=z<=w<R, (x,y,z,u,v,w,nome)
        self.v[x+R:u+R+1,z+R:w+R+1,y+64:v+65]=bloco(nome)

    def p(self,x,y,z,nome):
        self.caixa(x,y,z,x,y,z,nome)

    def laje(self,x,z,u,w,y,nome):
        self.caixa(x,y,z,u,y,w,nome)

    def limpar(self,x,z,u,w,y,nome,altura=22):
        self.caixa(x,y-25,z,u,y-2,w,'andesite')
        self.laje(x,z,u,w,y-1,nome)
        self.caixa(x,y,z,u,y+altura,w,AR)

    def aro(self,x,z,u,w,y,b):
        for j in (z,w):
            self.laje(x,j,u,j,y,b)
        for i in (x,u):
            self.laje(i,z,i,w,y,b)

    def disco(self,x,y,z,r,b,r0=-1):
        for i in range(-r,r+1):
            for j in range(-r,r+1):
                if r0<math.hypot(i,j)<=r+.35:
                    self.p(x+i,y,z+j,b)

    def arvore(self,x,y,z,altura=5,palmeira=False):
        if palmeira:
            self.caixa(x,y,z,x,y+altura,z,'jungle_log')
            for i,j in ((1,1),(1,-1),(-1,1),(-1,-1),(0,1),(1,0),(0,-1),(-1,0)):
                for t in range(1,4+int(i*j==0)):
                    self.p(x+i*t,y+altura+1-max(t-2,0),z+j*t,'jungle_leaves')
            self.p(x,y+altura+2,z,'jungle_leaves')
            return
        folha=self.rng.choice(['oak_leaves','azalea_leaves','birch_leaves'])
        for dy,raio in ((-2,2),(-1,2),(0,2),(1,1)):
            self.disco(x,y+altura+dy,z,raio,str(folha))
        self.caixa(x,y,z,x,y+altura-1,z,'oak_log')

    def poste(self,x,y,z):
        self.caixa(x,y,z,x,y+2,z,CERCA)
        self.p(x,y+3,z,LUZ)
        self.p(x,y+4,z,'polished_andesite_slab')

    def telhado(self,x,z,u,w,y,b=TELHA):
        # Duas águas e cumeeira. Os beirais avançam um bloco sobre cada fachada.
        for k in range((u-x+2)//2+1):
            for i in set((x-1+k,u+1-k)):
                self.laje(i,z-1,i,w+1,y+k//2,b)
                if k%2==1:
                    self.laje(i,z-1,i,w+1,y+k//2+1,'brick_slab')
        for k in range(1,(u-x)//2+1):
            for j in (z,w):
                self.laje(x+k,j,u-k,j,y+(k-1)//2,BR)

    def casa(self,x,y,z,largura=9,fundo=9,cor=BR,pisos=1,telha=TELHA):
        u,w=x+largura-1,z+fundo-1
        self.laje(x,z,u,w,y-1,TABUA)
        for andar in range(pisos):
            n=y+andar*5
            for k in range(5):
                self.aro(x,z,u,w,n+k,cor if 0<k<4 else CA)
            for i in range(x+2,u-1,4):
                for j in (z,w):
                    self.caixa(i,n+1,j,i+1,n+2,j,VIDRO)
                    self.laje(i-1,j,i+2,j,n+3,'polished_andesite')
            for j in range(z+2,w,4):
                for i in (x,u):
                    self.caixa(i,n+1,j,i,n+2,j,VIDRO)
            self.laje(x+1,z+1,u-1,w-1,n+4,TABUA)
            self.p((x+u)//2,n+4,(z+w)//2,LUZ)
        for j in (z,w):
            self.caixa((x+u)//2,y,j,(x+u)//2+1,y+2,j,AR)
        self.telhado(x,z,u,w,y+5*pisos,telha)
        self.caixa(u-2,y+5*pisos,z+2,u-2,y+5*pisos+3,z+2,BR)

    def grelha(self,x,y,z,l=8,f=6):
        self.grelhas.append((x,y,z,l,f))
        self.laje(x,z,x+l-1,z+f-1,y-2,'allow')
        for i in range(x,x+l):
            for j in range(z,z+f):
                self.p(i,y-1,j,'quartz_block' if (i+j)%2 else 'iron_block')
        self.aro(x-1,z-1,x+l,z+f,y-1,'dark_oak_planks')

    def embarcacao(self,x,z,escala=1,cruz=False):
        # O convés e os dois mastros estão alinhados com o eixo comprido do casco.
        a=escala
        for dz in range(-10*a,10*a+1):
            r=4*a-max(0,(abs(dz)-6*a))
            for dx in range(-r,r+1):
                i,j=x+dx,z+dz
                self.caixa(i,-2,j,i,1,j,'dark_oak_planks')
                self.p(i,2,j,TABUA)
                if abs(dx)==r:
                    self.p(i,1,j,'yellow_terracotta')
                    self.p(i,3,j,CERCA)
        for k in (-4,5):
            n=3+(10 if k<0 else 8)*a
            self.caixa(x,3,z+k*a,x,n+1,z+k*a,'spruce_log')
            self.caixa(x-4*a,n,z+k*a,x+4*a,n,z+k*a,'dark_oak_log')
            for i in range(-3*a,3*a+1):
                for h in range(6*a):
                    out=int((1-(i/(3*a))**2)*math.sin(math.pi*h/(6*a))*1.6*a)
                    b='white_wool'
                    if cruz and ((abs(i)<a and a<=h<=5*a) or (abs(i)<2*a and 2*a<=h<3*a)):
                        b='red_wool'
                    self.p(x+i,n-h-1,z+k*a-1-out,b)
            self.laje(x+1,z+k*a,x+2*a,z+k*a,n+1,'red_wool')
        self.p(x+3*a,4,z,LUZ)
        if escala==2:
            for j in (z+12,z+13,z+14,z+15):
                self.laje(x-7,j,x+7,j,3,'dark_oak_planks')
            for i,j in [(-6,8),(-5,8),(-6,9),(5,-9),(6,-9),(-5,-12)]:
                self.p(x+i,3,z+j,'oak_planks')
                self.p(x+i,4,z+j,'dark_oak_planks')
            for i in (-6,6):
                self.caixa(x+i,4,z+14,x+i,6,z+14,CERCA)
                self.p(x+i,7,z+14,LUZ)

    def banca(self,x,y,z,cor,produto):
        for i in (x-4,x+4):
            for j in (z-2,z+2):
                self.caixa(i,y,j,i,y+4,j,CERCA)
        for i in range(-5,6):
            for j in range(-3,4):
                self.p(x+i,y+4-abs(j)//2,z+j,BR if (i+5)%4<2 else cor)
        self.laje(x-4,z+1,x+4,z+1,y,TABUA)
        for dx in (-3,-2,0,2,3):
            self.p(x+dx,y+1,z+1,produto)
        self.p(x,y+3,z,LUZ)
