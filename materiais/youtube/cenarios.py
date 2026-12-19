"""Renderizar os próprios mundos em perspetiva para as seis capas."""
import math
from pathlib import Path
import sys

import numpy as np

BASE = Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent/'ilhas'))
from missoes import preparar
from cinema import Camara, normal
from atlantico import Atlantico, HORIZONTE, RAIO
from terreno import Cabo, R
from farol import Recinto

# Olho, alvo, campo vertical e posição horizontal do motivo na composição.
VISTAS = {
    'farol': ((-25,118,26), (0,107,0), 46,.70),
    'funchal': ((-21,23,28),(-3,22,-15),48,.70),
    'agua': ((-46,35,3),(-60,31,-7),44,.73),
    'cidade': ((-14,19,3),(-29,11,-14),45,.69),
    'viagem': ((43,19,44),(9,11,1),38,.71),
    'oficinas': ((28,52,68),(0,10,1),44,.64),
}

# O fundo passa do azul ao dourado junto ao horizonte. O reflexo branco na
# vidraça representa um instante da vigia, sem desenhar um feixe sobre o mar.
class Capa(Camara):
    mar_vert = Atlantico.mar_vert
    mar_frag = """#version 330
in vec3 pos;
uniform bool noite;
""" + HORIZONTE + """
void main(){
    vec3 dir=normalize(pos-olho);
    float h=smoothstep(-.095,.4,dir.y);
    vec3 ceu=mix(ar(pos),vec3(.17,.61,.92),h);
    if(noite){
        vec2 p=floor(gl_FragCoord.xy/4.);
        float estrela=fract(sin(dot(p,vec2(12.9898,78.233)))*43758.54);
        ceu=mix(vec3(.29,.335,.65),vec3(.018,.04,.16),smoothstep(-.4,.15,dir.y));
        if(estrela>.998) ceu+=.7;
    }
    final=vec4(ceu,1.);
}"""
    bloco_frag = """#version 330
in vec3 pos;
in vec3 cor;
flat in vec3 normal;
flat in float material;
flat in float sombra;
uniform bool noite;
""" + HORIZONTE + """
void main(){
    float l=max(dot(normal,normalize(vec3(-.68,1.,.41))),0.);
    vec3 luz=vec3(.64,.70,.81)*(.94+.09*normal.y)+vec3(.61,.51,.345)*l;
    vec3 col=cor*luz;
    if(material==4.) col=mar(pos,cor*vec3(.72,1.04,1.12));
    col*=mix(vec3(.84,.94,1.)*sombra,vec3(1.),step(.99,sombra));
    if(material==5.)col=vec3(1.,.97,.78);
    col=bruma(pos,col);
    col=mix(vec3(dot(col,vec3(.21,.72,.07))),col,1.22);
    col=(col-vec3(.35))*1.12+vec3(.378,.378,.385);
    if(!noite){
        float horizonte=smoothstep(125.,157.,max(abs(pos.x),abs(pos.z)));
        col=mix(col,ar(pos),horizonte);
    }else{
        vec3 centro=vec3(.5,112.5,.5);
        float d=distance(centro,pos);
        float halo=exp(-.094*d*d);
        col*=vec3(.28,.40,.65)+vec3(.91,.34,.16)*exp(-.009*d*d);
        col+=vec3(.08,.13,.29)*smoothstep(12.,135.,distance(pos,olho));
        if(abs(pos.y-112.5)<1.501 && length(pos.xz-centro.xz)<2.79 && cor.b>.49)
            col=vec3(1.,.98,.83);
        col+=vec3(.57,.32,.11)*halo;
        if(material==5.)col=vec3(1.,.84,.49);
    }
    final=vec4(col,1.);
}"""


def fotografar(tema,largura,altura):
    if tema=='farol':
        m=Cabo()
        Recinto(m).construir()
        m.v=m.v[R-RAIO:R+RAIO,R-RAIO:R+RAIO]
    else:
        m=preparar(tema).m
    cam=Capa(m,largura,altura)
    try:
        for shader in (cam.mar,cam.shader):
            shader['noite'].value=tema=='farol'
        pos,alvo,angulo,centro=VISTAS[tema]
        olho=np.array(pos)
        frente=normal(np.array(alvo)-olho)
        lado=normal(np.cross(frente,[0.,1.,0.]))
        desvio=(2*centro-1)*math.tan(math.radians(angulo)/2)*largura/altura
        return cam.imagem(olho,olho+frente-lado*desvio,angulo,1.5)
    finally:
        cam.fechar()
