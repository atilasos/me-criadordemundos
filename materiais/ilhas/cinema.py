"""Câmara 3D sobre as faces expostas dos blocos. Sem capturas nem texturas do cliente."""
import math
import os

import moderngl as gl
import numpy as np
from numba import njit
from PIL import Image

from paisagem import BLOCOS
from vistas import CORES


PALETA=dict(linha.split() for linha in (CORES+"""
prismarine_bricks 58ada3
mossy_cobblestone 777f65
cyan_terracotta 49636b
stripped_spruce_log 966032
lime_concrete 88b92f
cyan_concrete 0d8c96
melon_block 8ead3c
lime_wool 8db933
cyan_stained_glass 368999
birch_leaves 649239
blue_concrete 2550aa
sandstone dbbb7c
yellow_concrete ffc632
pink_terracotta be655a
spruce_log 633a26
red_wool d32b2e
yellow_terracotta e8a242
green_concrete 56782a
yellow_wool ffce47
cyan_wool 007e90
yellow_stained_glass f7c45e
brick_slab b5543b
orange_concrete ef8423
brick_block b05337
white_wool fff4de
lime_terracotta 82943c
dark_oak_log 442e1c
oak_planks c8975c
""").strip().splitlines() if linha.strip())
PALETA.update(light_blue_stained_glass='36576b',grass_block='95b956',water='177f9d',
              red_terracotta='b95536',polished_diorite='d9d4c6',smooth_stone='b9b5b0')


@njit(cache=True)
def faces(v,cores,formas,agua):
    # Cada instância descreve uma face, quatro valores de oclusão e a sombra solar.
    raio=(len(v)-2)//2
    saida=np.empty((max(1200000,16*raio**2),13),dtype=np.float32)
    n=0
    eixos=((1,0,0),(0,1,0),(0,0,1))
    for ix in range(1,len(v)-1):
        for iz in range(1,len(v)-1):
            for iy in range(43,256):
                i=v[ix,iz,iy]
                if not i:
                    continue
                tipo=formas[i]
                for lado in range(6):
                    eixo=lado//2
                    s=1 if lado%2 else -1
                    dx,dy,dz=eixos[eixo]
                    x,y,z=ix+s*dx,iy+s*dy,iz+s*dz
                    viz=v[x,z,y]
                    if viz and (i==agua or formas[viz]==0 or viz==i):
                        continue
                    assert n<len(saida)
                    q=saida[n]
                    q[0]=ix-raio-1
                    q[1]=iy-64
                    q[2]=iz-raio-1
                    q[3]=lado
                    # O fundo de baixa profundidade ilumina a água junto à costa.
                    prof=0
                    if i==agua:
                        while prof<16 and v[ix,iz,iy-prof]==agua:
                            prof+=1
                    for k in range(3):
                        q[4+k]=cores[i,k]*(.96+.06*((ix*547+iz*103+iy*37)%233)/233.)
                        if i==agua:
                            q[4+k]+=(.018,.115,.077)[k]-(.025,.255,.12)[k]*prof/16.
                    q[7]=tipo
                    ax,ay,az=eixos[(eixo+1)%3]
                    bx,by,bz=eixos[(eixo+2)%3]
                    for canto in range(4):
                        u=(canto%2)*2-1
                        w=(canto//2)*2-1
                        a=v[x+ax*u,z+az*u,y+ay*u]!=0
                        b=v[x+bx*w,z+bz*w,y+by*w]!=0
                        d=v[x+ax*u+bx*w,z+az*u+bz*w,y+ay*u+by*w]!=0
                        q[8+canto]=1.-.096*(3 if a and b else a+b+d)
                    q[12]=1.
                    for k in range(1,42):
                        xx=x-int(k*.68)
                        zz=z+int(k*.41)
                        yy=y+k
                        if xx<1 or zz>=len(v) or yy>=384:
                            break
                        elem=v[xx,zz,yy]
                        if elem and elem!=agua and formas[elem]!=2:
                            q[12]=.72
                            break
                    n+=1
    return saida[:n].copy()


MAR_VERT="""#version 330
uniform mat4 vp;
out vec3 pos;
void main(){
    pos=vec3(float(gl_VertexID%2)*800.-400.,-.05,float(gl_VertexID/2)*800.-400.);
    gl_Position=vp*vec4(pos,1.);
}"""
MAR_FRAG="""#version 330
in vec3 pos;
uniform vec3 olho;
out vec4 final;
void main(){
    if(max(abs(pos.x),abs(pos.z))<159.99)discard;
    float d=distance(pos,olho);
    vec3 azul=vec3(.075,.35,.51);
    final=vec4(mix(azul,vec3(.805,.896,.967),1.-exp(-.000017*d*d)),1.);
}"""


VERTEX="""#version 330
uniform mat4 vp;
in vec3 origem;
in float lado;
in vec3 tinta;
in float tipo;
in vec4 ambiente;
in float sol;
out vec3 pos;
out vec3 cor;
out vec2 uv;
flat out float material;
flat out vec3 normal;
flat out float sombra;
void main(){
    int k=gl_VertexID;
    int a=int(lado)/2;
    vec3 n=vec3(0); n[a]=mod(lado,2.)*2.-1.;
    vec3 u=vec3(0); u[(a+1)%3]=1.;
    vec3 w=vec3(0); w[(a+2)%3]=1.;
    uv=vec2(k%2,k/2);
    vec3 local=vec3(.5)+n*.5+u*(uv.x-.5)+w*(uv.y-.5);
    if(tipo==1.)local.y*=.5;
    if(tipo==2.)local.xz=.5+(local.xz-.5)*.24;
    if(tipo==3.)local.y*=.10;
    pos=origem+local;
    cor=tinta*ambiente[k];
    material=tipo; normal=n; sombra=sol;
    gl_Position=vp*vec4(pos,1.);
}"""

FRAGMENT="""#version 330
in vec3 pos;
in vec3 cor;
in vec2 uv;
flat in vec3 normal;
flat in float material;
flat in float sombra;
uniform vec3 olho;
uniform float segundos;
out vec4 final;
float h(vec3 q){
    q=fract(q*vec3(.1031,.1030,.0973));
    q+=dot(q,q.yxz+33.33);
    return fract((q.x+q.y)*q.z);
}
void main(){
    vec3 sol=normalize(vec3(-.68,1.,.41));
    float l=max(dot(normal,sol),0.);
    vec3 ambiente=vec3(.61,.675,.76)*(.94+.09*normal.y);
    vec3 luz=ambiente+vec3(.55,.465,.355)*l;
    float d=distance(olho,pos);
    float grao=h(floor((pos-normal*.002)*8.))-.5;
    vec3 col=cor*luz*(1.+grao*.088);
    if(material==4.){
        float t=segundos;
        float onda=cos(pos.x*.8+pos.z*1.04+t)+.53*sin(pos.z*2.7-t*.85+pos.x);
        float brilho=smoothstep(.90,1.52,onda);
        col=cor*(.92+.10*onda)+brilho*vec3(.085,.12,.14);
    }
    col*=mix(vec3(.86,.939,1.)*sombra,vec3(1.),step(.99,sombra));
    if(material==5.)col=vec3(1.,.97,.78);
    float neblina=1.-exp(-.000017*d*d);
    col=mix(col,vec3(.805,.896,.967),neblina);
    final=vec4(col,1.);
}"""


def normal(v):
    return v/np.linalg.norm(v)


def matriz(olho,alvo,angulo,razao):
    frente=normal(alvo-olho)
    lado=normal(np.cross(frente,[0.,1.,0.]))
    cima=np.cross(lado,frente)
    view=np.eye(4)
    view[:3,:3]=np.stack((lado,cima,-frente))
    view[:3,3]=-view[:3,:3]@olho
    f=1/math.tan(math.radians(angulo)*.5)
    proj=np.array([[f/razao,0,0,0],[0,f,0,0],[0,0,-1.0008,-.4],[0,0,-1,0]])
    return (proj@view).T.astype('f').tobytes()


class Camara:
    mar_vert=MAR_VERT
    mar_frag=MAR_FRAG
    bloco_frag=FRAGMENT

    def __init__(self,m,w=1280,h=720):
        self.w,self.h=w,h
        ctx=self.ctx=gl.create_standalone_context(backend=os.getenv('ILHAS_GL','egl'))
        ctx.enable(gl.DEPTH_TEST)
        self.alvo=ctx.simple_framebuffer((w,h),components=4,samples=4)
        self.frame=ctx.simple_framebuffer((w,h),components=4)
        self.mar=ctx.program(vertex_shader=self.mar_vert,fragment_shader=self.mar_frag)
        self.plano=ctx.vertex_array(self.mar,[])
        self.shader=ctx.program(vertex_shader=VERTEX,fragment_shader=self.bloco_frag)
        cores=np.array([list(bytes.fromhex(PALETA[b])) for b in BLOCOS],dtype='f')/255.
        formas=np.array([1 if b.endswith('_slab') else 2 if b.endswith('_fence') or b=='iron_bars'
                          else 3 if b.endswith('_carpet') else 4 if b=='water'
                          else 5 if b=='sea_lantern' else 0 for b in BLOCOS],dtype='u1')
        malha=faces(np.pad(m.v,((1,1),(1,1),(0,0))),cores,formas,BLOCOS.index('water'))
        self.total=len(malha)
        self.buf=ctx.buffer(malha)
        self.vao=ctx.vertex_array(self.shader,[(self.buf,'3f 1f 3f 1f 4f 1f /i',
            'origem','lado','tinta','tipo','ambiente','sol')])
        self.alvo.use()

    def imagem(self,olho,alvo,fov=46,tempo=0.):
        self.alvo.clear(.746,.867,.966,1.)
        vp=matriz(np.array(olho),np.array(alvo),fov,self.w/self.h)
        self.mar['vp'].write(vp)
        self.mar['olho'].value=tuple(olho)
        self.plano.render(gl.TRIANGLE_STRIP,vertices=4)
        self.shader['vp'].write(vp)
        self.shader['olho'].value=tuple(olho)
        self.shader['segundos'].value=float(tempo)
        self.vao.render(gl.TRIANGLE_STRIP,vertices=4,instances=self.total)
        self.ctx.copy_framebuffer(self.frame,self.alvo)
        pixels=self.frame.read(components=3,alignment=1)
        return Image.frombytes('RGB',(self.w,self.h),pixels,'raw','RGB',0,-1)

    def fechar(self):
        for o in (self.plano,self.mar,self.vao,self.buf,self.shader,self.alvo,self.frame,self.ctx):
            o.release()
