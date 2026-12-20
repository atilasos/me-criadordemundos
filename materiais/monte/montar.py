"""Gera o cenário do Monte e empacota a edição para Minecraft Education."""

import babosas
import colegio
import igreja
import palacio
import parque
import ruas
from arquitetura import povoar
from encosta import Monte


def construir():
    m = Monte()
    povoar(m)
    m.vegetacao()
    colegio.construir(m)
    igreja.construir(m)
    parque.construir(m)
    palacio.construir(m)
    babosas.construir(m)
    ruas.construir(m)
    return m


if __name__ == '__main__':
    from mundo import gerar
    from visita import edicao

    ed = edicao()
    m = construir()
    if not ed.icone.exists():
        from postais import gravar

        gravar(m, ['colegio'], 1440)
    gerar(m, ed)
