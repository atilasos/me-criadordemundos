"""Superfície costeira e subsolo. Eixos do volume em memória X, Z, Y."""
from pathlib import Path
import numpy as np
from scipy import ndimage as nd

BASE = Path(__file__).parent
R, MAR, PISO = 384, 0, 98  # nível dos pés. O último bloco sólido fica em PISO - 1
N = 2*R
BLOCOS = ['air']


def bloco(nome):
    if nome not in BLOCOS:
        BLOCOS.append(nome)
    assert len(BLOCOS) < 256
    return BLOCOS.index(nome)


def ruido(rng, sigma):
    a = nd.gaussian_filter(rng.standard_normal((N,N)).astype('f'), sigma)
    return a / a.std()


class Cabo:
    def __init__(self):
        self.v = np.zeros((N, N, 384), dtype='u1')
        self.rng = np.random.default_rng(19220605)
        self.x, self.z = np.mgrid[-R:R,-R:R]
        dados = np.load(BASE / 'fonte/cabo.npz')
        self.alt = dados['decimetros'].astype('f') / 10
        self.uso = dados['uso']
        self.costa()

    def caixa(self, a, b, nome):
        x,y,z = a
        u,v,w = b
        assert -R <= x <= u < R and -64 <= y <= v < 320 and -R <= z <= w < R, (a,b)
        self.v[x+R:u+R+1,z+R:w+R+1,y+64:v+65] = bloco(nome)

    def por(self,x,y,z,nome):
        self.v[x+R,z+R,y+64] = bloco(nome)

    def costa(self):
        v, rng = self.v, self.rng
        x,z = self.x, self.z
        a = self.alt
        land = a > 0
        # A malha de origem termina na costa. O fundo do mar é interpretativo.
        dist = nd.distance_transform_edt(~land)
        borda = nd.distance_transform_edt(land)
        r = np.hypot(x,z)
        largo = ruido(rng, 6)
        detalhe = ruido(rng, .9)
        h = np.interp(a, [0, 278, 291, 299, 307, 330, 500],
                       [0, 88, 93, PISO, 102, 110, 169])
        h += np.clip((r-35)/38, 0, 1)*np.clip((a-5)/25,0,1)*detalhe*.67
        # Pequenos ilhéus de basalto e rolos emergem no limite da rebentação.
        h = np.where(land,np.maximum(1,h),-np.minimum(33,dist*.90+2.6*np.log1p(dist/4))
                     + np.minimum(dist/2,1)*(detalhe*1.25+largo*1.45))
        h = np.rint(h).astype('i')
        h[(x>=-7)&(x<=31)&(z>=-18)&(z<=18)] = PISO
        self.h = h
        dy = np.hypot(*np.gradient(nd.gaussian_filter(h.astype('f'),1.1)))
        # Bancadas irregulares em rocha vulcânica com bandas ocres e afloramentos.
        falha = (ruido(rng,14)*3.1 + x*.023 - z*.029 + detalhe*.84 + largo*.85).round().astype('i')
        estrato = np.array([bloco(b) for b in (
            ['basalt']*6+['tuff']*2+['andesite']*5+['stone']*4+['hardened_clay']+
            ['brown_terracotta']*2+['gray_terracotta']*3+['basalt']*9+
            ['blackstone']*2+['stone']*6+['tuff']*2+['granite']+['andesite']*6
        )], dtype='u1')
        v[:,:,0] = bloco('bedrock')
        v[:,:,1:26] = bloco('deepslate')
        for y in range(-38, int(h.max())):
            m = h > y
            camada = v[:,:,y+64]
            if y < 0:
                camada[:] = bloco('water')
            camada[m] = estrato[(y+falha[m]) % len(estrato)]
        # A água e o vento recortam as bancadas. Alternar a rocha de superfície.
        fractura = (ruido(rng,2) + .5*largo)
        for k,b in [(1,'tuff'),(2,'andesite'),(3,'granite'),(4,'basalt')]:
            sel=(h>1) & (dy>.66) & ((np.floor(fractura*1.52).astype(int)%7)==k)
            v[x[sel]+R,z[sel]+R,h[sel]+63]=bloco(b)
        vegetacao = ((dy < 1.42 + .55*largo + .23*detalhe + .25*fractura) & (h>4) & (borda>2))
        seco = (self.uso == 1) | (largo+detalhe*.38 > 1.15)
        for i in [2,3]:
            v[x[vegetacao]+R,z[vegetacao]+R,h[vegetacao]+64-i] = bloco('dirt')
        def topo(mask,nome,offset=-1):
            v[x[mask]+R,z[mask]+R,h[mask]+64+offset] = bloco(nome)
        topo(vegetacao,'grass_block')
        topo(vegetacao & (self.uso==3) & (detalhe>-.5),'moss_block')
        topo(vegetacao & seco & (detalhe>.12),'coarse_dirt')
        topo((h<=3) & (h>-8) & (detalhe<.25),'gravel')
        topo((h<=3) & (h>-12) & (detalhe>=.25),'cobbled_deepslate')
        topo((h<-4) & (h>-22) & (largo>.4),'sand')
        topo((h<-8) & (largo<=.4),'stone')
        topo((h<=2) & (h>=-4) & (detalhe>1.3),'blackstone')
        livre = vegetacao & ((x<-8)|(x>34)|(z<-18)|(z>20))
        prob = rng.random(h.shape)
        topo(livre & ~seco & (prob < .25),'short_grass',0)
        topo(livre & ~seco & (prob < .08),'fern',0)
        topo(livre & ~seco & (prob < .007),'dandelion',0)
        topo(livre & ~seco & (prob > .997),'poppy',0)
        topo(livre & seco & (detalhe>.15) & (prob < .12),'deadbush',0)
        # Vegetação de porte baixo à beira-mar e manchas de árvores no interior.
        mato = livre & ((self.uso==3) | (detalhe>1.48) | ((dy>.87)&(largo>.25))) & (dy<2.4)
        topo(mato & (prob<.40),'oak_leaves',0)
        topo(mato & (prob<.14),'azalea_leaves',1)
        arvores = (livre & (self.uso==3) & (r>72) & (r<R-5) & (dy<.55) &
                   (h>PISO+3) & (prob>.89))
        for i,j in zip(*np.where(arvores)):
            self.arvore(i-R,h[i,j],j-R,rng.integers(3,8))
        # Casas dispersas só nos grupos mais nítidos de telhados. Não inferir moradias individuais.
        manchas,n = nd.label(nd.binary_dilation(self.uso==4))
        for a1,a2 in nd.find_objects(manchas):
            i,j = (a1.start+a1.stop)//2, (a2.start+a2.stop)//2
            if (r[i,j]>100 and r[i,j]<R-8 and dy[i,j]<.6 and h[i,j]>94
                    and (self.uso[a1,a2]==4).sum()>=3):
                self.casa(i-R,h[i,j],j-R)
        # Limite de circulação fora do percurso. O horizonte continua muito além dele.
        for b in [-224,224]:
            self.caixa((-224,-62,b),(224,-62,b),'border_block')
            self.caixa((b,-62,-224),(b,-62,224),'border_block')

    def arvore(self,x,y,z,altura):
        for i in range(-2,3):
            for j in range(-2,3):
                if i*i+j*j<=4:
                    self.caixa((x+i,y+altura-2,z+j),(x+i,y+altura-(abs(i)+abs(j))//2,z+j),'oak_leaves')
        self.caixa((x,y,z),(x,y+altura-1,z),'oak_log')

    def casa(self,x,y,z):
        self.caixa((x-2,y-3,z-1),(x+2,y+2,z+1),'white_concrete')
        self.caixa((x-2,y+3,z-2),(x+2,y+3,z+2),'red_terracotta')
        self.caixa((x-2,y+4,z-1),(x+2,y+4,z+1),'orange_terracotta')
        for dx in [-1,1]:
            self.por(x+dx,y+1,z-1,'gray_stained_glass')
