"""Planos aéreos do cabo, com a mesma malha de blocos da visita."""
from pathlib import Path
import sys
import numpy as np

from farol import Recinto
from terreno import Cabo, R
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ilhas'))
from cinema import Camara

# Recortar a malha distante e prolongar o mar até à névoa.
RAIO = 268
HORIZONTE = """
uniform vec3 olho;
uniform float segundos;
out vec4 final;
vec3 ar(vec3 p){
    vec3 dir=normalize(p-olho);
    float luz=clamp(dot(dir,normalize(vec3(-.72,.1,.61))),0.,1.);
    return vec3(.785,.895,.95)+vec3(.21,.045,-.1)*pow(luz,5.);
}
vec3 mar(vec3 p,vec3 agua){
    vec2 q=p.xz;
    float t=segundos;
    q+=vec2(sin(.68*q.y+.38*t)+.46*cos(1.43*q.x),.65*sin(.52*q.x+.71*t));
    float onda=.48*sin(dot(q,vec2(.53,.71))+1.47*t)
               +.35*sin(dot(q,vec2(-.04,1.34))-1.22*t)
               +.22*sin(dot(q,vec2(1.7,2.77))+.93*t);
    float perto=1.-smoothstep(42.,172.,distance(olho,p));
    onda+=.19*perto*sin(7.*q.x-3.*q.y+2.7*t);
    float sol=pow(max(0.,dot(normalize(p-olho),normalize(vec3(-.72,-.34,.61)))),10.);
    vec3 espuma=vec3(.3,.55,.57)*smoothstep(.527,.647,agua.g);
    return agua*(1.+.14*onda)+espuma+vec3(.16,.21,.23)*smoothstep(.55,1.,onda)
           +vec3(.93,.68,.39)*sol*(.11+.68*smoothstep(.43,.98,onda));
}
vec3 bruma(vec3 p, vec3 c){
    float d=distance(olho,p);
    float fim=smoothstep(216.,267.,max(abs(p.x),abs(p.z)));
    return mix(c,ar(p),mix(1.-exp(-.000009*d*d),1.,fim));
}
"""


class Atlantico(Camara):
    mar_vert = """#version 330
uniform mat4 vp;
out vec3 pos;
void main(){
    vec2 uv=2.*vec2(gl_VertexID%2,gl_VertexID/2)-1.;
    gl_Position=vec4(uv,.99999,1.);
    vec4 junto=inverse(vp)*vec4(uv,.95,1.);
    pos=junto.xyz/junto.w;
}"""
    mar_frag = """#version 330
in vec3 pos;
""" + HORIZONTE + """
void main(){
    vec3 dir=normalize(pos-olho);
    vec3 ceu=mix(ar(pos),vec3(.16,.56,.83),smoothstep(.0,.48,dir.y));
    final=vec4(ceu,1.);
}"""
    bloco_frag = """#version 330
in vec3 pos;
in vec3 cor;
in vec2 uv;
flat in vec3 normal;
flat in float material;
flat in float sombra;
""" + HORIZONTE + """
float grao(vec3 p){
    vec3 q=fract(p*vec3(.1031,.1030,.0973));
    q+=dot(q,q.yxz+33.33);
    return fract((q.x+q.y)*q.z);
}
void main(){
    float l=max(dot(normal,normalize(vec3(-.68,1.,.41))),0.);
    vec3 luz=vec3(.59,.664,.765)*(.94+.09*normal.y)+vec3(.62,.50,.345)*l;
    float g=grao(floor((pos-normal*.002)*8.))-.5;
    vec3 col=cor*luz*(1.+g*.10);
    if(material==4.) col=mar(pos,cor*vec3(.8,1.07,1.06));
    col*=mix(vec3(.84,.94,1.)*sombra,vec3(1.),step(.99,sombra));
    if(material==5.)col=vec3(1.,.97,.78);
    final=vec4(bruma(pos,col),1.);
}"""

    def __init__(self,w=1280,h=720):
        m=Cabo()
        Recinto(m).construir()
        m.v=m.v[R-RAIO:R+RAIO,R-RAIO:R+RAIO]
        super().__init__(m,w,h)

    def vista(self,i,u,t):
        a,b=CAMARAS[i]
        u=.64*u+.36*u*u*(3-2*u)
        olho,alvo,angulo=[(1-u)*np.array(p)+u*np.array(q) for p,q in zip(a,b)]
        return self.imagem(olho,alvo,angulo,t)


# Posição dos olhos, ponto de interesse e ângulo vertical inicial e final.
CAMARAS = [
    (((-69,130,81),(0,96,0),35), ((-44,124,73),(0,99,0),34)),
    (((-159,13,-66),(-128,2,-47),39), ((-152,10,-49),(-127,3,-45),39)),
    (((-25,124,27),(2,107,0),45), ((-29,115,11),(0,108,0),46)),
    (((18,118,-13),(0,112,0),46), ((18,117,8),(0,112,0),46)),
    (((-167,66,117),(-10,57,0),45), ((-188,76,76),(-10,57,0),45)),
]
