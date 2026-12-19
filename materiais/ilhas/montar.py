"""Faz uma edição independente de cada mundo e a respetiva imagem de capa."""
import sys
from missoes import preparar, TITULOS
from paisagem import gerar
from planos import CENAS


def montar(nome, capa=True):
    atividade=preparar(nome)
    ed=atividade.construir()
    if capa:
        from cinema import Camara
        c=Camara(atividade.m,1280,720)
        try:
            c.imagem(*CENAS[nome][0][:3]).save(ed.icone,quality=93,subsampling=0)
        finally:
            c.fechar()
    assert ed.icone.is_file()
    gerar(atividade.m,ed)


if __name__=='__main__':
    args=sys.argv[1:]
    for k in [x for x in args if x!='--sem-render'] or TITULOS:
        montar(k,'--sem-render' not in args)
