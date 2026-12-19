"""Edifício e exteriores. Coordenadas Y locais medidas a partir da soleira."""
from math import hypot
from terreno import PISO, R

BRANCO = 'white_concrete'
PEDRA = 'polished_andesite'
VIDRO = 'gray_stained_glass_pane'
BASE = 'polished_basalt'


class Recinto:
    def __init__(self, mundo):
        self.m = mundo

    def c(self,x,y,z,u,v,w,b):
        self.m.caixa((x,y+PISO,z),(u,v+PISO,w),b)

    def p(self,x,y,z,b):
        self.m.por(x,y+PISO,z,b)

    def laje(self,x,z,u,w,y,b):
        self.c(x,y,z,u,y,w,b)

    def volume(self,x,z,u,w):
        c, l = self.c, self.laje
        l(x,z,u,w,0,BASE)
        c(x,1,z,u,4,w,BRANCO)
        c(x+1,0,z+1,u-1,4,w-1,'air')
        l(x+1,z+1,u-1,w-1,-1,'birch_planks')
        l(x,z,u,w,5,PEDRA)
        for i,j in [(x,z),(x,w),(u,z),(u,w)]:
            c(i,0,j,i,4,j,PEDRA)
        for j in [z,w]:
            l(x,j,u,j,6,'smooth_quartz_slab')
        for i in [x,u]:
            l(i,z,i,w,6,'smooth_quartz_slab')
        for i in range(x+2,u-1,5):
            self.p(i,5,(z+w)//2,'sea_lantern')

    def alas(self):
        c, p, l = self.c,self.p,self.laje
        l(-7,-17,29,17,-1,'andesite')
        l(4,-4,30,4,-1,'smooth_stone')
        self.volume(0,-14,7,14)
        # Dois terraços paralelos ao eixo de acesso. Janelas e portas nos topos.
        for sinal in (-1,1):
            z,w = sorted([sinal*5,sinal*15])
            self.volume(6,z,26,w)
            c(5,0,z+3,8,3,z+5,'air')
            for j in [z,w]:
                for i in [12,16,20]:
                    c(i,1,j,i+1,3,j,VIDRO)
                    c(i,0,j,i+1,0,j,PEDRA)
                for i in [8,24]:
                    c(i,0,j,i,2,j,'air')
                    c(i-1,3,j,i+1,3,j,'smooth_quartz')
            for j in [z+2,z+5,z+8]:
                c(26,1,j,26,3,j,VIDRO)
                p(26,0,j,PEDRA)
            for i in [10,23]:
                c(i,6,z+2,i,7,z+2,'smooth_quartz')
                p(i,8,z+2,'smooth_quartz_slab')
            # Exposição de rochas numa ala, sala de registos na outra.
            for i,b in enumerate(['basalt','tuff','granite','blackstone']):
                t = 10+4*i
                p(t,0,z+6,'polished_diorite')
                p(t,1,z+6,b if sinal<0 else 'bookshelf')
            l(9,z+4,23,z+4,0,'cyan_carpet' if sinal<0 else 'red_carpet')
            for i in [11,21]:
                l(i,-3 if sinal<0 else 3,i+3,-3 if sinal<0 else 3,-1,'grass_block')
                for dx,b in enumerate(['azalea','poppy','dandelion','flowering_azalea']):
                    p(i+dx,0,3*sinal,b)
        for j in [-11,-7,5,7,10,12]:
            c(0,1,j,0,3,j,VIDRO)
            p(0,0,j,PEDRA)
        for j in [-3,3]:
            c(7,1,j,7,3,j,VIDRO)
        c(7,0,-1,7,3,1,'air')
        # Murete do jardim e entrada do pátio.
        for j in [-17,17]:
            c(-7,0,j,31,0,j,'smooth_quartz')
            c(29,0,j,29,2,j,BRANCO)
        for i in [-7,29]:
            for j in range(-16,17):
                if (i<0 and abs(j-9)>1) or (i>0 and abs(j)>2):
                    p(i,0,j,'iron_bars')
        for j in [-3,3]:
            c(29,0,j,29,2,j,'smooth_quartz')
            p(29,3,j,'lantern')
        for j in [-17,17]:
            c(27,0,j,28,2,j,'air')
        self.torre()

    def torre(self):
        c,p,l = self.c,self.p,self.laje
        # Torre quadrangular saliente a poente. A janela dá para o oceano.
        c(-3,0,-3,3,9,3,BRANCO)
        l(-3,-3,3,3,0,BASE)
        l(-3,-3,3,3,9,'smooth_quartz')
        c(-2,0,-2,2,9,2,'air')
        l(-2,-2,2,2,-1,'smooth_quartz')
        c(3,0,-1,3,2,1,'air')
        c(3,6,0,3,8,0,'air')
        c(-3,3,0,-3,5,0,VIDRO)
        for j in [-3,3]:
            c(0,7,j,0,8,j,VIDRO)
        for j in [-3,3]:
            l(-3,j,3,j,10,'smooth_quartz_slab')
        for i in [-3,3]:
            l(i,-3,i,3,10,'smooth_quartz_slab')
        # Escada em torno de um pilar. O segundo lanço desemboca no terraço das alas.
        caminho = [(2,2),(1,2),(0,2),(-1,2),(-2,2),(-2,1),(-2,0),(-2,-1),
                   (-2,-2),(-1,-2),(0,-2),(1,-2),(2,-2),(2,-1),(2,0)]
        c(0,0,0,0,9,0,'polished_diorite')
        for h,(x,z) in enumerate(caminho):
            y=h//2-1
            if h%2:
                p(x,y+1,z,'polished_andesite_slab')
            else:
                p(x,y,z,PEDRA)
        # A porta do piso superior fica a +6, sem degrau alto.
        for j in [-1,0,1]:
            c(2,6,j,2,8,j,'air')
        l(2,-2,2,1,5,PEDRA)
        l(-2,-2,2,2,9,'smooth_quartz')
        for h in (2,7):
            p(0,h,0,'sea_lantern')
        # Tambor, varandim de guarda, óptica com centro na cota +14 e cúpula.
        for i in range(-3,4):
            for j in range(-3,4):
                d = hypot(i,j)
                if d<=2.25:
                    c(i,10,j,i,11,j,'red_concrete')
                    c(i,13,j,i,15,j,'white_stained_glass')
                if d<3.45:
                    p(i,12,j,'red_concrete')
                    if d>=2.7:
                        p(i,13,j,'mangrove_fence')
                if d<=2.85:
                    p(i,16,j,'red_concrete')
                if d<=1.5:
                    p(i,17,j,'red_concrete')
        for i,j in [(-2,-1),(1,-2),(2,1),(-1,2)]:
            c(i,13,j,i,15,j,'red_concrete')
        l(-1,-1,1,1,14,'sea_lantern')
        p(0,18,0,'mangrove_fence')
        p(0,19,0,'red_concrete')
        c(0,20,0,0,21,0,'iron_bars')
        # Porta para o terraço panorâmico a nascente da torre.
        c(4,6,-1,5,8,1,'air')

    def estrada(self):
        c,p,l = self.c,self.p,self.laje
        # Praça junto ao miradouro. A aproximação acompanha a subida da estrada.
        for x in range(-5,41):
            norte = -35-min(3,(x+5)//4)+max(0,4-x)//2+max(0,x-23)*2//3
            sul = -16 if x<=30 else -18
            for z in range(norte,sul+1):
                c(x,-14,z,x,-2,z,'stone_bricks')
                c(x,0,z,x,7,z,'air')
                b = 'gray_concrete'
                if z in (norte,sul) or x==-5:
                    b = 'smooth_stone'
                    if z==norte or (x==-5 and z<-20):
                        p(x,0,z,'iron_bars')
                if 2.2<hypot(x-14,z+28)<3.15:
                    b='white_concrete'
                if hypot(x-14,z+28)<=2.2:
                    b='grass_block'
                    if hypot(x-14,z+28)>1:
                        p(x,0,z,'azalea_leaves')
                if z<norte+6 and 2<=x<=26 and x%4==0:
                    b='white_concrete'
                p(x,-1,z,b)
        # Dois automóveis para dar escala ao estacionamento.
        for x,cor in [(10,'red_concrete'),(22,BRANCO)]:
            for i in (-1,1):
                for z in (-36,-33):
                    p(x+i,0,z,'black_concrete')
            l(x,-36,x,-33,0,BASE)
            l(x-1,-37,x+1,-32,1,cor)
            l(x-1,-36,x+1,-34,2,'gray_stained_glass')
            l(x-1,-36,x+1,-34,3,'smooth_quartz_slab')
            for i in (-1,1):
                p(x+i,1,-32,'sea_lantern')
        # Ligação à estrada e boca poente do túnel.
        for x in range(25,122):
            sub = max(0,(x-38)//8) + max(0,(x-101)//3)
            centro = -22 - max(0,x-40)//7
            for z in range(centro-5,centro+6):
                lateral = abs(z-centro)
                if x < 56 or x > 105:
                    c(x,min(-5,sub-8),z,x,sub-2,z,'stone_bricks')
                    c(x,sub,z,x,sub+18,z,'air')
                else:
                    c(x,sub-3,z,x,sub+6,z,'stone_bricks')
                    if lateral<5:
                        alto = sub+5-max(0,lateral-2)
                        c(x,sub,z,x,alto,z,'air')
                        if x%7==0 and lateral==0:
                            p(x,alto,z,'sea_lantern')
                b = 'gray_concrete' if lateral<4 else 'smooth_stone'
                if z==centro and x%5<2:
                    b='white_concrete'
                p(x,sub-1,z,b)
                if (34<x<56 or x>105) and lateral==5:
                    p(x,sub,z,'polished_andesite_slab')
        for x,z in [(14,-28),(38,-17),(53,-29)]:
            c(x,-1,z,x,5,z,'iron_bars')
            l(x-1,z,x,z,6,BASE)
            p(x-1,5,z,'sea_lantern')
        # Passeio que contorna o edifício e oferece vista livre da encosta oeste.
        for z in range(-23,17):
            for x in range(-12,-7):
                c(x,-6,z,x,-2,z,'cobblestone')
                p(x,-1,z,'coarse_dirt' if x in (-12,-8) else 'packed_mud')
                c(x,0,z,x,3,z,'air')
        for x in range(-12,1):
            l(x,-22,x,-18,-1,'packed_mud')
            c(x,0,-22,x,3,-18,'air')
        # Marcas de posição para facilitar o reencontro.
        for x,z in [(5,-31),(-10,1),(24,0)]:
            p(x,-1,z,'chiseled_quartz_block')

    def jardim(self):
        c,p,l = self.c,self.p,self.laje
        # A palmeira e o pequeno anexo do lado de terra.
        c(31,0,-13,36,4,-7,BRANCO)
        l(31,-13,36,-7,5,PEDRA)
        c(31,1,-11,31,3,-10,VIDRO)
        # Patamar didático reversível a nascente, sem bloquear a frente de mar.
        c(32,-5,2,56,1,23,'stone_bricks')
        c(32,2,2,56,12,23,'air')
        l(32,2,56,23,1,'grass_block')
        l(33,3,55,22,1,'birch_planks')
        for j in (2,23):
            l(32,j,56,j,2,'spruce_fence')
        l(56,2,56,23,2,'spruce_fence')
        for x in range(28,46):
            y=min(2,max(0,(x-29)//2))
            c(x,-1,-1,x,y-1,1,'smooth_stone')
            c(x,y,-1,x,y+3,1,'air')
        c(42,1,-1,46,1,5,'birch_planks')
        c(42,2,-1,46,10,5,'air')
        # Um patamar no terreno a norte permite ver os dois pisos ao chegar.
        c(35,2,-6,53,7,-2,'air')
        l(35,-6,53,-2,1,'grass_block')
        c(47,2,-1,53,7,1,'air')
        l(47,-1,53,1,1,'grass_block')
        for z in range(-9,0):
            y=max(2,min(6,1-z))
            c(42,-2,z,46,y-1,z,'stone_bricks')
            l(42,z,46,z,y-1,'birch_planks')
            c(42,y,z,46,12,z,'air')
            if z<-5:
                for x in (42,46):
                    p(x,y,z,'spruce_fence')
        for x in (35,47):
            l(x,2,x+6,2,2,'polished_andesite_slab')
        l(36,5,39,7,1,'gold_block')
        l(47,5,52,6,1,'diamond_block')
        for x in [35,46]:
            l(x-1,12,x+8,19,1,'dark_oak_planks')
            l(x,13,x+7,18,0,'allow')
            for i in range(x,x+8):
                for j in range(13,19):
                    p(i,1,j,'quartz_block' if (i+j)%2 else 'iron_block')
        for i in (34,54):
            for j in (4,21):
                c(i,2,j,i,3,j,'spruce_fence')
                p(i,4,j,'lantern')

        for x,z,y in [(33,-5,2),(31,12,2)]:
            c(x,y-2,z,x,y+6,z,'jungle_log')
            for dx,dz in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
                for t in range(1,5 if dx*dz==0 else 4):
                    p(x+dx*t,y+7-max(0,t-2),z+dz*t,'jungle_leaves')
            p(x,y+8,z,'jungle_leaves')

    def miradouro(self):
        # Caminho de terra com patamares, desde o passeio até à plataforma de observação.
        for x in range(-23,-11):
            y = min(0,max(-6,(x+11)*2//3))
            self.c(x,-11,-4,x,y-2,-2,'andesite')
            self.laje(x,-4,x,-2,y-1,'packed_mud')
            self.c(x,y,-4,x,4,-2,'air')
        self.c(-27,-17,-6,-22,-8,0,'andesite')
        self.laje(-27,-6,-22,0,-7,'cobblestone')
        self.laje(-26,-5,-22,-1,-7,'packed_mud')
        self.c(-27,-6,-6,-22,3,0,'air')
        self.laje(-27,-6,-27,0,-6,'glass_pane')
        for z in (-6,0):
            self.laje(-27,z,-22,z,-6,'iron_bars')
        self.laje(-26,-5,-24,-1,-6,'packed_mud')
        self.p(-26,-6,-3,'chiseled_quartz_block')

    def barco(self):
        # Embarcação de observação fictícia. O convés fica dois blocos acima do mar.
        m = self.m
        for dz in range(-8,9):
            largura = 3-max(0,abs(dz)-5)
            for dx in range(-largura,largura+1):
                x,z=-128+dx,-46+dz
                m.caixa((x,-2,z),(x,0,z),'dark_prismarine')
                m.por(x,1,z,'spruce_planks')
                if abs(dx)==largura or abs(dz)==8:
                    m.por(x,2,z,'oak_fence')
                    m.por(x,1,z,'white_concrete')
        for y,b in [(2,BRANCO),(3,'light_blue_stained_glass'),(4,BRANCO),(5,'red_concrete')]:
            m.caixa((-130,y,-44),(-126,y,-42),b)
        m.caixa((-128,6,-43),(-128,9,-43),'oak_fence')
        m.por(-128,10,-43,'sea_lantern')
        for z in [-51,-45]:
            m.por(-131,3,z,'lantern')

    def construir(self):
        self.estrada()
        self.alas()
        self.jardim()
        self.miradouro()
        self.barco()
