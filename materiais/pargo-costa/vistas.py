"""Vistas do volume do modelo. Projeção em perspetiva com raios por voxel, sem texturas do jogo."""
import math
import sys
import numpy as np
from numba import njit, prange
from PIL import Image
from scipy.ndimage import distance_transform_edt, generate_binary_structure, maximum_filter
from luz import funcoes
from terreno import Cabo, R, BLOCOS, BASE
from farol import Recinto
from roteiro import MAR, VISTA, OFICINA

CORES = """
air caf0ff
black_concrete 22212a
glass_pane aaddff
basalt 56525b
tuff 77786b
andesite 857f79
stone 827872
hardened_clay b5714e
brown_terracotta 714732
gray_terracotta 523d38
blackstone 413842
granite 96675a
bedrock 313238
deepslate 49454c
water 136f9c
dirt 875936
grass_block 86ae46
moss_block 67862d
coarse_dirt 9c6f4a
gravel 87817c
cobbled_deepslate 544e4c
sand e8c995
short_grass 86ab39
fern 607b22
dandelion ffcd26
poppy f33218
deadbush 996027
oak_leaves 457622
azalea_leaves 709736
oak_log 715135
white_concrete f7f7f1
red_terracotta b44628
orange_terracotta cf5c28
gray_stained_glass 223247
border_block 843224
stone_bricks 85817e
iron_bars 4a5057
smooth_stone c1bdb9
gray_concrete 444850
polished_andesite_slab a7a6a3
sea_lantern fff9ca
polished_basalt 54515b
cobblestone 736e6a
packed_mud b58355
chiseled_quartz_block e9e4dd
birch_planks eac77f
polished_andesite 92928d
smooth_quartz_slab f8f4ef
gray_stained_glass_pane 293341
smooth_quartz f4f2e9
polished_diorite babdbb
cyan_carpet 258987
azalea 5d852c
flowering_azalea c881b3
bookshelf a4723b
red_carpet a53020
lantern ffd258
red_concrete d82025
mangrove_fence a82425
white_stained_glass d0e9fa
jungle_log 70482d
jungle_leaves 416932
spruce_fence 76502e
gold_block ffe247
diamond_block 43ebdc
dark_oak_planks 5b3821
allow 95653b
iron_block cbcbd1
quartz_block f4f2e9
dark_prismarine 1b655d
spruce_planks 906438
oak_fence ad874d
light_blue_stained_glass 689cb0
"""


@njit(cache=True)
def trace(v, shapes, origin, ray, limit):
    ox,oy,oz = origin
    dx,dy,dz = ray
    x,y,z = math.floor(ox),math.floor(oy),math.floor(oz)
    a,b,c = 1 if dx>0 else -1, 1 if dy>0 else -1, 1 if dz>0 else -1
    rx,ry,rz = 1/(abs(dx)+1e-12),1/(abs(dy)+1e-12),1/(abs(dz)+1e-12)
    tx,ty,tz = (.5+a*(x+.5-ox))*rx,(.5+b*(y+.5-oy))*ry,(.5+c*(z+.5-oz))*rz
    t=0.
    nx,ny,nz=0,0,0
    while t<limit and -R<=x<R and -R<=z<R and -64<=y<320:
        m = v[x+R,z+R,y+64]
        if m:
            shape=shapes[m]
            f,g,h = ox+dx*t-x,oy+dy*t-y,oz+dz*t-z
            if (shape==0 or (shape==1 and g<=.5) or
                (shape==2 and (abs(f-.5)<.097 or abs(h-.5)<.097 or
                             abs(g-.65)<.065 or abs(g-.2)<.065)) or
                (shape==3 and g<.44 and .15<f<.85 and .15<h<.85)):
                return m,x,y,z,nx,ny,nz,t
            if shape in (1,3) and b==-1 and (g-.46)*ry+t<min(tx,ty) and (g-.46)*ry+t<tz:
                return m,x,y,z,0,1,0,t+(g-.46)*ry
        if tx<=ty and tx<=tz:
            t=tx
            tx+=rx
            x+=a
            nx,ny,nz=-a,0,0
        elif ty<=tz:
            t=ty
            ty+=ry
            y+=b
            nx,ny,nz=0,-b,0
        else:
            t=tz
            tz+=rz
            z+=c
            nx,ny,nz=0,0,-c
    return 0,x,y,z,0,0,0,t


@njit(cache=True)
def random01(x,y,z):
    k = (x*48271 + y*25214903917 + z*747796405) & 4294967295
    k = ((k^(k>>16))*2246822519) & 4294967295
    return ((k ^ (k>>13)) & 65535) / 65536.


def aplicar_luz(m,estado):
    # Reproduzir no volume os comandos emitidos pelo farol, incluindo as quatro faces.
    for cmd in funcoes()[estado]:
        if cmd.startswith('fill '):
            _,x,y,z,u,v,w,b=cmd.split()
            m.caixa((int(x),int(y),int(z)),(int(u),int(v),int(w)),b)


def iluminacao(m,estado):
    aplicar_luz(m,estado)
    corte=m.v[R-150:R+84,R-75:R+50,62:194]
    emissor=np.isin(corte,[BLOCOS.index(b) for b in ['lantern','sea_lantern']])
    atravessa=np.isin(corte,[i for i,b in enumerate(BLOCOS)
                        if b=='air' or 'glass' in b or b.endswith('_fence') or b=='iron_bars'])
    energia=emissor.astype('i1')*15
    for _ in range(14):
        prox=maximum_filter(energia,footprint=generate_binary_structure(3,1),mode='constant')-1
        energia[atravessa]=np.maximum(energia,prox)[atravessa]
    return energia


@njit(cache=True)
def noite(out,i,j,energia,cor,agua,hit,r):
    m,x,y,z,nx,ny,nz,t=hit
    if not m:
        nivel=max(.0,min(1.,r[1]*1.3))**.45
        sx,sy=math.floor(530*math.atan2(r[0],r[2])),math.floor(530*math.asin(r[1]))
        star=random01(sx,sy,7)
        for k in range(3):
            fundo=(50.,70.,103.)[k]*(1-nivel)+nivel*(3.,10.,25.)[k]
            if star>.998 and r[1]>.08:
                fundo+=150*(star-.998)*500
            out[j,i,k]=fundo
        return
    nivel=0.
    emite=False
    if -149<=x<83 and -74<=z<49 and -1<=y<129:
        emite=energia[x+150,z+75,y+2]==15
        nivel=energia[x+150+nx,z+75+nz,y+2+ny]/15.
    b=(nivel**2.15)*.85
    nevoa=1-math.exp(-max(t-5.,0)*.00115)
    grao=.89+.11*random01(x,y,z)+.04*random01(i,j,17)
    for k in range(3):
        brilho=(.105,.171,.29)[k]*(1+.31*ny-.13*nx+.12*nz)
        if m==agua:
            brilho+=.09+.11*(math.sin(.79*x+.40*z+random01(x,y,z))**8)
        valor=cor[m,k]*grao*(brilho+b*(1.15,.99,.73)[k])
        valor=valor*(1-nevoa)+nevoa*(42.,56.,84.)[k]
        out[j,i,k]=min(255.,valor) if not emite else (255,255,249)[k]



@njit(parallel=True,cache=True)
def desenhar(v,cor,shapes,agua,dist,olho,fwd,right,up,fov,w,h,energia):
    out = np.empty((h,w,3),dtype=np.uint8)
    d = 2*math.tan(fov*math.pi/360)/h
    luz=(-.651,.86,.436)
    for j in prange(h):
        for i in range(w):
            r=fwd+(i+.5-w/2)*d*right+(h/2-j-.5)*d*up
            r=r/math.sqrt(r[0]**2+r[1]**2+r[2]**2)
            hit=trace(v,shapes,olho,r,630.)
            if energia.size>1:
                noite(out,i,j,energia,cor,agua,hit,r)
                continue
            m,x,y,z,nx,ny,nz,t=hit
            haze=(200.,226.,241.)
            if m==0 and r[1]<0:
                # Continuar o plano de mar previsto no gerador exterior do mundo.
                t=-olho[1]/r[1]
                for l in range(3):
                    out[j,i,l]=haze[l]+((12.,85.,145.)[l]-haze[l])*math.exp(-(t-33)*.00132)
                continue
            if m==0:
                t1=min(1.,max(0.,r[1]*1.8))**.45
                for l in range(3):
                    out[j,i,l]=(1-t1)*haze[l]+t1*(82.,161.,217.)[l]
                continue
            px,py,pz = olho[0]+r[0]*t,olho[1]+r[1]*t,olho[2]+r[2]*t
            bi=random01(x,y,z)
            grain=random01(int(math.floor(px*6)),int(math.floor(py*6)),int(math.floor(pz*6)))
            fog=1-math.exp(-max(t-33,0)*.00132)
            if m==agua:
                fundo=dist[x+R,z+R]
                shelf=math.exp(-fundo/11.)
                wave=math.sin(.73*pz+.32*px+.65*math.sin(pz*.34+.58*px)+.28*bi)
                foam=max(0.,min(1.,(2.6+wave*1.6+grain-fundo)*.50))
                glint=.8*max(0,wave-.87)*grain*grain+(bi-.5)*.021
                deep=(12.,85.,145.)
                coast=(19.,178.,176.)
                for l in range(3):
                    val=deep[l]*(1-shelf)+coast[l]*shelf+glint*197+wave*3
                    val=val*(1-foam)+foam*220
                    out[j,i,l]=min(255,val*(1-fog)+haze[l]*fog)
                continue
            ndotl=nx*luz[0]+ny*luz[1]+nz*luz[2]
            origin=(px+nx*.003,py+ny*.003,pz+nz*.003)
            shadow = (ndotl<=0 or trace(v,shapes,origin,luz,70.)[0]!=0)
            ao=0.
            for k in range(3):
                a=random01(i,j,k*17)*2-1
                b=random01(i+5,j,k*19)*2-1
                c=random01(i+11,j,k*11)*2-1
                u=(a+nx,b+ny,c+nz)
                obj=trace(v,shapes,origin,u,2.1)
                if obj[0]>0:
                    ao+=.12*(1-obj[-1]/2.1)
            dim=.63+.103*ny+.034*nx+.02*nz
            if not shadow:
                dim+=.39*ndotl+.08
            dim*=1-ao
            dim*=.943+.085*bi+.055*grain
            for l in range(3):
                rgb=cor[m,l]*dim
                if shadow:
                    rgb=rgb*(.84,.93,1.)[l]+(4.,8.,12.)[l]
                else:
                    rgb*=(1.03,1.,.945)[l]
                out[j,i,l]=min(255.,rgb*(1.-fog)+haze[l]*fog)
    return out


def chegada(cmd):
    x,y,z,yaw,pitch=map(float,cmd.split()[2:])
    a,b=np.radians([yaw,pitch])
    origem=np.array([x,y+1.62,z])
    frente=np.array([-np.sin(a)*np.cos(b),-np.sin(b),np.cos(a)*np.cos(b)])
    return origem,origem+frente,65


VISTAS = {
    'farol': ((-34,126,37),(6,101,-6),39),
    'costa': ((-176,123,72),(3,56,-4),50),
    'aerea': ((52,134,-49),(9,98,-2),43),
    'percurso': ((74,179,-56),(12,97,-7),47),
    'barco': chegada(MAR),
    'clarao': chegada(MAR),
    'eclipse': chegada(MAR),
    'oficina': chegada(OFICINA),
    'miradouro': chegada(VISTA),
    'chegada': ((5.5,99.62,-30.5),(1,104,0),57),
}


def criar(nomes,largura,amostras=2):
    m=Cabo()
    Recinto(m).construir()
    cores=dict(linha.split() for linha in CORES.strip().splitlines())
    paleta=np.array([list(bytes.fromhex(cores[b])) for b in BLOCOS],dtype='f')
    shapes = np.array([4 if b=='glass_pane' else 1 if b.endswith('_slab') else 2 if b.endswith('_fence') or b=='iron_bars'
                       else 3 if b in ('short_grass','fern','dandelion','poppy','deadbush') else 0
                       for b in BLOCOS])
    agua=BLOCOS.index('water')
    dist=distance_transform_edt(m.v[:,:,63]==agua)
    for nome in nomes:
        origem,destino,ang=VISTAS[nome]
        fwd=np.subtract(destino,origem,dtype=float)
        fwd/=np.linalg.norm(fwd)
        right=np.cross(fwd,[0,1,0])
        right/=np.linalg.norm(right)
        up=np.cross(right,fwd)
        w,h=largura,round(largura*9/16)
        escuro=nome in ('clarao','eclipse')
        energia=iluminacao(m,nome) if escuro else np.zeros((1,1,1),dtype='i1')
        raw=desenhar(m.v,paleta,shapes,agua,dist,np.array(origem,dtype=float),
                     fwd,right,up,ang,w*amostras,h*amostras,energia)
        if escuro:
            aplicar_luz(m,'repor')
        img=Image.fromarray(raw).resize((w,h),Image.Resampling.LANCZOS)
        img.save(BASE/(nome+'.jpg'),quality=94,subsampling=0)
        if nome=='farol':
            img.resize((800,450),Image.Resampling.LANCZOS).save(BASE/'fonte/world_icon.jpeg',quality=90)
        print(nome,flush=True)


if __name__ == '__main__':
    criar(sys.argv[2:] or VISTAS,int(sys.argv[1]) if len(sys.argv)>1 else 1440)
