"""Lugares de investigação. Cada conjunto usa uma planta e um relevo próprios."""
from math import hypot

from paisagem import (Ilha, AR, BR, CA, CAL, PEDRA, TELHA, TABUA, VIDRO,
                      LUZ, OURO, VERDE, AGUA, CHAO, CERCA)


def se(m):
    # Nave central, laterais, portal ogival e torre sineira com remate em pirâmide.
    c,l,p=m.caixa,m.laje,m.p
    l(-15,-41,7,-9,7,'polished_diorite')
    for x,u,altura in [(-15,-10,8),(2,7,8),(-10,2,13)]:
        for i in range(altura):
            m.aro(x,-41,u,-9,8+i,CA if i in (0,altura-1) else BR)
        m.telhado(x,-41,u,-9,8+altura)
        for z in range(-38,-11,5):
            for i in (x,u):
                c(i,10,z,i,13,z+1,VIDRO)
                if altura==13:
                    c(i,8,z+2,i,12,z+4,AR)
                    c(i,16,z,i,18,z+1,'yellow_stained_glass')
                else:
                    c(i,8,z+2,i,12,z+4,AR)
            p((x+u)//2,7,z,LUZ)
    for k in range(9):
        r=4-max(0,k-4)
        l(-4-r,-9,-4+r,-8,8+k,CA)
        if r>=2:
            l(-3-r,-9,-5+r,-8,8+k,AR)
    for j in (-1,0,1):
        for i in (-1,0,1):
            p(-4+i,18+j,-9,'cyan_stained_glass' if abs(i)+abs(j)<=1 else CA)
    c(-4,24,-9,-4,27,-9,CA)
    l(-5,-9,-3,-9,26,CA)
    for z in range(-33,-12,4):
        for x in (-9,-2):
            l(x,z,x+3,z,8,'dark_oak_planks')
    l(-5,-38,-3,-10,8,'red_carpet')
    for y in range(8,30):
        m.aro(3,-36,10,-29,y,CA if y in (8,16,23,29) else BR)
    for x in (3,10):
        c(x,25,-34,x,27,-31,AR)
    for z in (-36,-29):
        c(5,25,z,8,27,z,AR)
    c(6,25,-33,7,26,-32,OURO)
    for i in range(5):
        c(2+i,30+2*i,-37+i,11-i,31+2*i,-28-i,'dark_prismarine')
    p(7,40,-32,OURO)


def fortaleza(m):
    c,l=m.caixa,m.laje
    l(-52,-8,-21,23,7,'andesite')
    for y in range(8,15):
        for k in (0,1):
            m.aro(-52+k,-8+k,-21-k,23-k,y,BR if y in (12,13) else PEDRA)
    for x in (-51,-22):
        for z in (-7,22):
            for y in range(8,18):
                m.disco(x,y,z,5,BR if y in (15,16) else PEDRA,3.8 if y<17 else -1)
            for i in range(-4,5,2):
                for j in range(-4,5,2):
                    if 3.5<hypot(i,j)<5:
                        m.p(x+i,18,z+j,CA)
    for x in range(-46,-25,2):
        for z in (-8,23):
            m.p(x,15,z,PEDRA)
    c(-22,8,2,-21,12,6,AR)
    c(-22,13,3,-21,13,5,AR)
    m.casa(-45,8,9,15,8,BR)
    for k in range(7):
        l(-45+k,-6,-45+k,-3,8+k,PEDRA)
    l(-38,-7,-37,-3,14,PEDRA)
    for x in (-44,-36,-28):
        c(x,15,21,x,15,25,'black_concrete')
        m.p(x,15,20,TABUA)


def funchal():
    m=Ilha('funchal',1644)
    l,p,c=m.laje,m.p,m.caixa
    m.limpar(-57,-45,60,37,8,'cobblestone')
    c(-58,-10,38,61,7,40,PEDRA)
    l(-58,38,61,40,7,CHAO)
    for i in (-55,-41,-27,28,44):
        for j in (-42,-25):
            m.casa(i,8,j,11,11,BR if i%3 else 'yellow_terracotta',2)
    for x in (-57,27):
        for z in range(41,58,4):
            c(x-1,-11,z,x+1,6,z,'oak_log')
        l(x-2,36,x+2,57,7,TABUA)
    l(-57,27,60,37,7,CHAO)
    l(-19,-8,16,24,7,'polished_diorite')
    for x in range(-18,17):
        for z in range(-7,25):
            if (x+z)%8==0 or (x-z)%8==0:
                p(x,7,z,CA)
    # Ribeira encaixada em muralhas de cantaria e duas pontes.
    c(17,0,-46,24,7,40,PEDRA)
    c(18,1,-46,23,7,40,AR)
    c(18,0,-45,23,1,39,AGUA)
    for z in (4,-24):
        l(15,z-3,26,z+3,7,CHAO)
        for j in (z-3,z+3):
            l(17,j,24,j,8,'iron_bars')
            for x in (16,25):
                m.poste(x,8,j)
        for x in (18,19,22,23):
            l(x,z-3,x,z+3,6,CA)
    # Cor de mel marca o percurso entre o cais e a praça.
    l(-19,4,36,4,7,'yellow_terracotta')
    l(32,-12,32,18,7,'yellow_terracotta')
    l(-4,-8,-4,4,7,'yellow_terracotta')
    se(m)
    fortaleza(m)
    m.casa(38,8,-9,17,11,'yellow_terracotta',2)
    for i in (40,44,48,52):
        c(i,8,2,i,12,2,CAL)
    l(38,2,54,3,13,CA)
    m.banca(3,8,15,'red_wool','melon_block')
    m.banca(46,8,20,'lime_wool','yellow_concrete')
    for x in (-15,12,28,55):
        for z in (25,35):
            m.arvore(x,8,z,7,True)
    for x in range(-48,47,10):
        m.poste(x,8,30)
    for x in (-42,-23,14,45):
        m.embarcacao(x,56 if x!=14 else 67)
    # Dois mosaicos do arquivo recebem as marcas da investigação.
    for x in (40,50):
        l(x,6,x+2,8,7,'gray_concrete')
    m.grelha(33,8,23)
    return m


def agua():
    m=Ilha('agua',1962)
    c,l,p=m.caixa,m.laje,m.p
    # O canal perde um bloco de altura a cada seis de comprimento.
    for x in range(-61,56):
        y=17-x//6
        m.limpar(x,-11,x,-1,y,'mossy_cobblestone',29)
        l(x,-8,x,-6,y-1,'dark_prismarine')
        l(x,-8,x,-6,y,AGUA)
        l(x,-5,x,-2,y-1,'packed_mud')
        for z in (-9,-5):
            p(x,y,z,PEDRA)
        if x%6==0:
            p(x,y-1,-3,'yellow_concrete')
        if x%10==0:
            m.poste(x,y,-1)
    # Nascente, pequena queda de água e boca da galeria.
    c(-63,20,-11,-62,36,-4,'basalt')
    c(-61,28,-8,-61,35,-6,AGUA)
    for x in range(-41,-27):
        y=17-x//6
        for z in (-10,0):
            c(x,y,z,x,y+7,z,PEDRA)
        c(x,y+6,-10,x,y+8,0,PEDRA)
        if x%4==0:
            p(x,y+6,-3,LUZ)
        c(x,y+9,-11,x,y+12,1,'andesite')
        l(x,-11,x,1,y+13,VERDE)
        for j in range(2,10):
            topo=y+13-(j-1)*2
            c(x,y-6,j,x,topo-1,j,'andesite')
            p(x,topo,j,VERDE)
    for x in (-40,-32):
        m.arvore(x,17-x//6+14,-7)
    for x in (-25,-12,4,24):
        y=17-x//6
        c(x,y,-9,x,y+4,-9,'oak_log')
        c(x,y,-5,x,y+4,-5,'oak_log')
        l(x,-9,x,-5,y+5,TABUA)
    # Secção isolada para experimentar a comporta. O canal tem água dos dois lados.
    c(-12,19,-8,-12,22,-6,'dark_oak_planks')
    for x in (-13,-11):
        l(x,-8,x,-6,17-x//6,'dark_prismarine')
    # Patamares de rega. Cada marca de luz vale um turno.
    for k,(x,n) in enumerate([(4,2),(22,4),(40,6)]):
        y=17-x//6
        m.limpar(x,0,x+14,21,y,VERDE)
        l(x,0,x+14,3,y-1,'packed_mud')
        for j in range(22,31):
            topo=y-2-(j-22)//2
            c(x-1,y-18,j,x+15,topo-1,j,'mossy_cobblestone')
            l(x-1,j,x+15,j,topo,VERDE)
        for z in (5,20):
            l(x,z,x+14,z,y-1,PEDRA)
        for i in range(n):
            col=x+2+i*2
            l(col,7,col,18,y-1,'coarse_dirt')
            for j in range(8,19,2):
                p(col,y,j,['azalea','flowering_azalea','oak_leaves'][k])
            p(col,y,5,'gray_concrete')
        for i in (x,x+14):
            l(i,4,i,20,y-1,PEDRA)
        l(x+1,6,x+1,19,y-1,AGUA)
    # Reservatório no extremo a jusante.
    m.limpar(55,-12,67,13,8,PEDRA)
    c(57,6,-10,65,7,5,AGUA)
    l(56,-8,56,-6,7,AGUA)
    for x in (55,67):
        l(x,-12,x,7,8,CERCA)
    l(55,-4,55,-2,8,AR)
    m.limpar(-24,0,-5,17,19,VERDE)
    m.casa(-22,19,5,11,10)
    m.grelha(-10,19,3,5,6)
    for x in range(-5,5):
        y = 17-x//6
        m.limpar(x,0,x,2,y,CHAO)
    return m


def cidade():
    m=Ilha('cidade',1040)
    c,l,p=m.caixa,m.laje,m.p
    m.limpar(-59,-46,59,56,8,VERDE)
    # Eixos pedonais, ciclovia e mosaico da praça.
    l(-58,-6,58,6,7,CHAO)
    l(-7,-44,7,55,7,CHAO)
    for z in (-40,36):
        l(-57,z-2,57,z+2,7,'brick_block')
    l(-55,9,55,11,7,'cyan_terracotta')
    for x in range(-54,56,5):
        l(x,10,x+1,10,7,BR)
    for i,x in enumerate(range(-54,50,14)):
        for z in (-56,43):
            m.limpar(x-1,z-1,x+11,z+10,8,CHAO)
            m.casa(x,8,z,11,10,['yellow_concrete','pink_terracotta','cyan_concrete',BR][i%4],2+i%2)
    for x in (-55,47):
        for j in (-34,-21,15):
            m.casa(x,8,j,10,10,BR,2)
    m.disco(0,7,0,14,'polished_diorite')
    m.disco(0,7,0,12,CA,11)
    m.disco(0,8,0,5,'prismarine_bricks')
    m.disco(0,8,0,4,AGUA)
    c(0,8,0,0,12,0,'dark_prismarine')
    m.disco(0,12,0,2,'prismarine_bricks')
    m.disco(0,13,0,2,'prismarine_bricks',1)
    m.disco(0,13,0,1,AGUA)
    # Torre do relógio e frontão da câmara.
    m.casa(-13,8,-38,27,14,'yellow_terracotta',2)
    for x in range(-12,13,4):
        c(x,8,-23,x,16,-23,CAL)
    l(-14,-24,14,-22,17,CAL)
    c(-4,17,-31,4,30,-23,BR)
    l(-5,-32,5,-22,30,CA)
    for j in range(5):
        c(-5+j,31+j*2,-32+j,5-j,32+j*2,-22-j,'dark_prismarine')
    for dx in range(-3,4):
        for dy in range(-3,4):
            if hypot(dx,dy)<3.35:
                p(dx,25+dy,-22,CA if hypot(dx,dy)>2.35 else CAL)
    c(0,25,-22,0,27,-22,'black_concrete')
    l(0,-22,2,-22,25,'black_concrete')
    for x,z,b,produto in [(-35,-24,'red_wool','melon_block'),(-20,-24,'yellow_wool','yellow_concrete'),
                          (-35,-11,'cyan_wool','orange_concrete'),(-20,-11,'lime_wool','azalea')]:
        m.banca(x,8,z,b,produto)
    # 6 × 4 e 8 × 3. Aro de contraste ao nível do caminho.
    for x,z,w,d in [(18,-26,6,4),(30,-26,8,3)]:
        m.aro(x-1,z-1,x+w,z+d,7,'dark_oak_planks')
        for i in range(w):
            for j in range(d):
                p(x+i,7,z+j,'lime_concrete' if (i+j)%2 else 'green_concrete')
    for x in (-44,-11,12,45):
        for z in (-33,-15,14,31):
            m.arvore(x,8,z,6,True)
    for x in (-40,-24,19,36):
        m.grelha(x,8,19)
        m.poste(x,8,27)
    for x in (-29,23):
        l(x,1,x+6,3,7,'gray_concrete')
    return m


def viagem():
    m=Ilha('viagem',1419)
    c,l,p=m.caixa,m.laje,m.p
    m.embarcacao(9,1,2,True)
    # Mesa cartográfica de bordo com ilhas em relevo.
    l(4,-3,7,4,3,'dark_oak_planks')
    l(4,-3,7,4,4,'cyan_concrete')
    p(6,4,-2,'sandstone')
    l(4,1,5,3,4,'green_concrete')
    # Desembarcadouro no areal de Porto Santo.
    m.limpar(42,-57,75,-39,4,'sand')
    for z in range(-39,-17):
        l(47,z,51,z,3,TABUA)
        if z%4==0:
            for x in (47,51):
                c(x,-17,z,x,4,z,'oak_log')
    for x in (55,63,71):
        m.arvore(x,4,-52,7,True)
    l(53,-46,64,-45,3,'yellow_terracotta')
    for i in (54,59,64):
        p(i,4,-46,'dark_oak_planks')
        p(i,5,-46,'white_wool')
    # Uma segunda paragem, décadas depois. Engenho e poios de cana.
    m.limpar(-81,18,-34,61,8,VERDE,75)
    for x in range(-33,-11):
        l(x,30,x,34,7,TABUA)
        if x%4==0:
            for z in (30,34):
                c(x,-18,z,x,8,z,'oak_log')
    m.casa(-77,8,26,15,15,BR)
    m.casa(-58,8,18,11,10,'yellow_terracotta')
    l(-79,31,-34,33,7,'packed_mud')
    for dx in range(-5,6):
        for dy in range(-5,6):
            if 4.1<hypot(dx,dy)<5.4 or dx==0 or dy==0 or abs(dx)==abs(dy)<=3:
                p(-69+dx,13+dy,42,'dark_oak_planks')
    l(-79,43,-36,44,7,AGUA)
    for x in range(-57,-37,3):
        for z in range(47,59):
            p(x,7,z,'dirt')
            c(x,8,z,x,9+(x+z)%3,z,'lime_terracotta')
            p(x,10+(x+z)%3,z,'jungle_leaves')
    m.grelha(-56,8,35)
    return m


def oficinas():
    m=Ilha('oficinas',2026)
    c,l,p=m.caixa,m.laje,m.p
    m.limpar(-53,-45,53,52,8,VERDE)
    for z in range(-44,48):
        l(-4,z,4,z,7,'packed_mud')
    l(-50,-4,50,4,7,'packed_mud')
    m.disco(0,7,0,13,'birch_planks')
    m.disco(0,7,0,12,'dark_oak_planks',11)
    # Pavilhões abertos. A faixa de cor liga a mesa central a cada oficina.
    for x,z,cor in [(-34,0,'cyan_concrete'),(0,-28,'yellow_concrete'),(34,0,'red_concrete')]:
        for t in range(6,max(abs(x),abs(z))+1):
            p(t*int(x/34),7,t*int(z/28),cor)
        l(x-12,z-10,x+12,z+10,7,'birch_planks')
        for dx in (-12,12):
            for dz in (-10,10):
                c(x+dx,8,z+dz,x+dx,14,z+dz,'stripped_spruce_log')
        for k in range(5):
            m.aro(x-13+k,z-11+k,x+13-k,z+11-k,15+k,cor if k%2==0 else CAL)
        # Aberturas centrais para ver de cima as produções.
        for dx in (-9,9):
            for dz in (-7,7):
                p(x+dx,14,z+dz,LUZ)
    # Ponte com 6 blocos de vão e duas margens.
    l(-39,-5,-34,5,7,AR)
    # Permitir sob uma lâmina de água. O primeiro bloco da ponte apoia-se na margem.
    l(-39,-5,-34,5,5,'allow')
    l(-39,-5,-34,5,6,AGUA)
    m.grelhas.append((-39,8,-5,6,11))
    for j in (-6,6):
        l(-40,j,-33,j,7,'dark_oak_planks')
    m.grelha(-4,8,-32,8,5)
    for i in range(9):
        p(-4+i,8,-34,['blue_concrete','blue_concrete','yellow_concrete'][i%3])
    # Escultura de uma chave e estantes na sala do conto.
    m.aro(36,2,39,5,7,OURO)
    l(32,4,36,4,7,OURO)
    l(32,4,32,5,7,OURO)
    for dx in (25,42):
        for j in range(-7,8,3):
            c(dx,8,j,dx,10,j,'bookshelf')
    m.grelha(30,8,-6,8,6)
    for i in (27,39):
        m.poste(i,8,6)
    # Bancadas concêntricas com corredor central virado para o palco.
    m.disco(0,7,30,19,'smooth_stone')
    m.disco(0,8,25,6,TABUA)
    for i in range(-17,18):
        for j in range(27,50):
            r=round(hypot(i,j-25))
            if 9<=r<=18:
                h=8+(r-9)//2
                c(i,7,j,i,h,j,'birch_planks' if r%2==0 else TABUA)
                if abs(i)<=1:
                    p(i,h,j,CHAO)
    for x in (-50,-21,21,50):
        for z in (-37,-17,17,38):
            m.arvore(x,8,z,6)
    for i in (-1,1):
        m.poste(i*6,8,11)
        m.poste(i*6,8,21)
    return m


LUGARES={f.__name__:f for f in (funchal,agua,cidade,viagem,oficinas)}
