"""Mapa da visita e folha de observação para imprimir em A4 horizontal."""

from pathlib import Path

import numpy as np
from encosta import BASE, BLOCOS, FLOR, rect
from montar import construir
from percursos import circuito
from PIL import Image
from postais import materiais
from pypdf import PdfReader
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from scipy import ndimage as nd
from visita import CARIMBOS, LOCAIS

FICHEIRO = BASE / 'Guia-do-Monte.pdf'
W, H = landscape(A4)
TINTA = '#143B36'
VERDE = '#006452'
MUSGO = '#426356'
PAPEL = '#FFFCF2'
LINHA = '#C9D9CB'
OURO = '#FFCE51'
TIJOLO = '#AE3E28'
BRANCO = '#FFFFFF'

# Canto NO do recorte, dimensões em blocos e posição na folha.
X0, Z0, NX, NZ = -184, -244, 512, 466
ESQ, TOPO, ESCALA = 24, 88, 0.958
TITULOS = ('Colégio', 'Igreja', 'Jardim do Monte', 'Largo da Fonte', 'Monte Palace', 'Babosas')
VISTAS = ('colegio', 'igreja', 'jardim', 'largo', 'lago', 'babosas')


def fontes():
    for nome, estilo in [('Texto', 'Regular'), ('Negrito', 'Bold')]:
        arq = Path('/usr/share/fonts/truetype/liberation') / f'LiberationSans-{estilo}.ttf'
        if not arq.exists():
            arq = 'VeraBd.ttf' if nome == 'Negrito' else 'Vera.ttf'
        pdfmetrics.registerFont(TTFont(nome, str(arq)))
    pdfmetrics.registerFont(TTFont('Cartaz', str(BASE.parent / 'youtube/tipos/barlow-condensed900.ttf')))


def paisagem(m):
    """Vista ortográfica dos blocos de topo, com paleta própria e luz de noroeste."""
    area = rect(X0, Z0, X0 + NX - 1, Z0 + NZ - 1)
    v = m.v[area]
    topo = 383 - (v[:, :, ::-1] != 0).argmax(axis=2)
    ids = np.take_along_axis(v, topo[..., None], axis=2)[..., 0]
    cores, _ = materiais()
    coberto = np.zeros(len(BLOCOS), bool)
    for i, bloco in enumerate(BLOCOS):
        b = bloco.split('@')[0]
        if 'leaves' in b:
            coberto[i] = True
            cores[i] = 0.46 * cores[i] + 0.54 * np.array((91, 157, 101))
        elif b in (
            'grass_block',
            'moss_block',
            'short_grass',
            'fern',
            'azalea',
            'flowering_azalea',
            *FLOR,
        ):
            cores[i] = (172, 201, 131) if b == 'grass_block' else (161, 195, 126)
        elif b == 'water':
            cores[i] = (43, 161, 185)
        elif b in ('red_terracotta', 'brick_slab', 'brick_stairs'):
            cores[i] = (211, 92, 55)
        elif b in ('andesite', 'smooth_stone', 'polished_andesite', 'polished_andesite_stairs'):
            cores[i] = (225, 214, 186)
        elif b in ('polished_basalt', 'basalt', 'tuff', 'cobblestone', 'gravel'):
            cores[i] = (166, 171, 153)
        elif b in ('iron_bars', 'iron_chain'):
            cores[i] = (69, 96, 103)
    h = nd.gaussian_filter(topo.astype('f'), 0.85)
    i, j = np.gradient(h)
    sombra = 1 + 0.088 * np.tanh((i + j) * 0.9)
    for d in (1, 3, 7):
        sombra -= 0.047 * (np.roll(h, (d, d), axis=(0, 1)) > h + 1.35 * d)
    sombra *= 1 + 0.04 * coberto[ids] * np.cos(topo * 2.0)
    rgb = cores[ids] * sombra[..., None] * 0.86 + np.array((245, 250, 222)) * 0.14
    img = Image.fromarray(np.uint8(np.clip(rgb.transpose(1, 0, 2), 0, 255)))
    return img.resize((NX * 3, NZ * 3), Image.Resampling.NEAREST)


def texto(c, x, t, s, tam=10, f='Texto', cor=TINTA, alinha='esq', halo=False, limite=None):
    n = pdfmetrics.stringWidth(s, f, tam)
    if limite and n > limite:
        # A fonte alternativa é ligeiramente mais larga.
        tam *= limite / n
        n = limite
        assert tam >= 9, (s, tam)
    if alinha == 'centro':
        x -= n / 2
    if alinha == 'dir':
        x -= n
    assert x > 0 and x + n < W and 0 < t < H, (x + n, t, s)
    c.saveState()
    if halo:
        c.setLineJoin(1)
        c.setLineWidth(3.2)
        c.setStrokeColor(HexColor(PAPEL))
        obj = c.beginText(x, H - t)
        obj.setFont(f, tam)
        obj.setTextRenderMode(1)
        obj.textOut(s)
        obj.setTextRenderMode(0)
        c.drawText(obj)
    c.setFillColor(HexColor(cor))
    c.setFont(f, tam)
    c.drawString(x, H - t, s)
    c.restoreState()


def caixa(c, x, t, w, h, cor):
    c.setFillColor(HexColor(cor))
    c.rect(x, H - t - h, w, h, fill=1, stroke=0)


def linha(c, pontos, cor, l=1):
    c.setStrokeColor(HexColor(cor))
    c.setLineWidth(l)
    c.setLineCap(1)
    c.setLineJoin(1)
    p = c.beginPath()
    p.moveTo(pontos[0][0], H - pontos[0][1])
    for x, t in pontos[1:]:
        p.lineTo(x, H - t)
    c.drawPath(p)


def numero(c, x, t, n, r=10):
    c.setFillColor(HexColor(TIJOLO))
    c.setStrokeColor(HexColor(PAPEL))
    c.setLineWidth(1.7)
    c.circle(x, H - t, r, stroke=1, fill=1)
    texto(c, x, t + 0.39 * r, str(n), 1.2 * r, 'Negrito', BRANCO, 'centro')


def topo(c, i, titulo, sub):
    c.bookmarkPage('mapa' if i == 1 else 'pistas')
    c.addOutlineEntry(titulo, 'mapa' if i == 1 else 'pistas')
    caixa(c, 0, 0, W, H, PAPEL)
    caixa(c, 0, 0, W, 74, TINTA)
    for j in range(3):
        for k in range(3 - j):
            caixa(c, 25 + 7 * j, 22 + 7 * (k + j), 6, 6, OURO if k == 0 else '#74BB86')
    texto(c, 58, 27, 'MADEIRA EM BLOCOS   /   FUNCHAL', 9.4, 'Negrito', OURO)
    texto(c, 57, 59, titulo, 33, 'Cartaz', BRANCO)
    texto(c, W - 26, 29, 'MINECRAFT EDUCATION', 10, 'Negrito', BRANCO, 'dir')
    texto(c, W - 26, 55, sub + '    /    0' + str(i), 15, 'Cartaz', OURO, 'dir')
    linha(c, [(24, H - 33), (W - 24, H - 33)], LINHA)
    texto(c, 24, H - 16, 'Madeira em blocos  ·  Igor Almeida  ·  CC BY-SA 4.0', 8.4, 'Negrito', MUSGO)
    texto(
        c,
        W - 24,
        H - 16,
        'Relevo adaptado do MDT da Madeira, DROTe, CC BY 4.0  ·  Ortofotomapas de 2023, DROTe',
        8.4,
        'Texto',
        MUSGO,
        'dir',
    )
    c.linkURL('https://creativecommons.org/licenses/by-sa/4.0/deed.pt', (24, 10, 224, 29), relative=0)
    c.linkURL(
        'https://creativecommons.org/licenses/by/4.0/deed.pt', (W - 360, 10, W - 24, 29), relative=0
    )


def mapa(c, m):
    def xy(x, z):
        return ESQ + (x - X0 + 0.5) * ESCALA, TOPO + (z - Z0 + 0.5) * ESCALA

    c.drawImage(ImageReader(paisagem(m)), ESQ, H - TOPO - NZ * ESCALA, NX * ESCALA, NZ * ESCALA)
    # O caminho é calculado em 3D. Suavizar apenas a projeção da linha na folha.
    pontos = np.array([xy(x, z) for x, _, z in circuito(m)])
    pontos = nd.gaussian_filter1d(pontos, 1.9, axis=0, mode='nearest')
    linha(c, pontos, TINTA, 5)
    linha(c, pontos, OURO, 2.9)
    for j in range(40, len(pontos) - 25, 77):
        centro = pontos[j]
        v = pontos[j + 4] - pontos[j - 4]
        v /= np.linalg.norm(v)
        normal = np.array((-v[1], v[0]))
        linha(
            c,
            [centro - 2.6 * v - 2.4 * normal, centro + 1.5 * v, centro - 2.6 * v + 2.4 * normal],
            TINTA,
            1.4,
        )
    for nome, x, z, dx, dz in [
        ('Antiga estação', -103, -206, -8, -8),
        ('Ribeiro', -111, -132, -7, -7),
        ('Capela', 264, -185, -7, 3),
        ('Miradouro', 298, -150, -3, 19),
        ('Adro', -39, -103, 8, 2),
        ('Campo', 17, -47, 0, 13),
        ('Teleférico', 175, -61, 9, 7),
        ('Entrada norte', 96, -111, -7, 2),
        ('Cabina no ar', 171, 41, 9, 3),
        ('Ponte oriental', 72, 10, 12, 17),
        ('Pagode', -50, 70, 7, -5),
        ('Palacete', -71, 143, 17, 5),
        ('Belvedere', -132, 45, 2, 16),
        ('Casa de Santana', -70, 185, 10, 3),
    ]:
        a, b = xy(x, z)
        titulo = 'dir' if dx < 0 else 'centro' if dx == 0 else 'esq'
        caixa(c, a - 3.1, b - 3.1, 6.2, 6.2, PAPEL)
        caixa(c, a - 2.2, b - 2.2, 4.4, 4.4, VERDE)
        texto(c, a + dx, b + dz, nome, 8.7, 'Negrito', TINTA, titulo, halo=True)
    for n, (k, nome) in enumerate(zip(CARIMBOS, TITULOS, strict=True), start=1):
        x, _, z = LOCAIS[k].pos
        a, b = xy(x, z)
        dx, dz = (13, 4) if n < 6 else (-13, 4)
        texto(c, a + dx, b + dz, nome, 11, 'Negrito', TINTA, 'dir' if dx < 0 else 'esq', halo=True)
        numero(c, a, b, n, 9.5)
    # Norte e escala referem-se ao mundo.
    x, t = ESQ + NX * ESCALA - 23, TOPO + 17
    texto(c, x, t, 'N', 11, 'Negrito', TINTA, 'centro', halo=True)
    linha(c, [(x, t + 6), (x, t + 24)], PAPEL, 4)
    linha(c, [(x - 5, t + 16), (x, t + 6), (x + 5, t + 16)], PAPEL, 4)
    linha(c, [(x, t + 6), (x, t + 24)], TINTA, 1.9)
    linha(c, [(x - 5, t + 16), (x, t + 6), (x + 5, t + 16)], TINTA, 1.9)
    x, t = ESQ + NX * ESCALA - 73, TOPO + NZ * ESCALA - 14
    texto(c, x + 25 * ESCALA, t - 7, '50 blocos', 9, 'Negrito', TINTA, 'centro', halo=True)
    caixa(c, x - 1, t - 1, 50 * ESCALA + 2, 6, PAPEL)
    for k in range(5):
        caixa(c, x + 10 * k * ESCALA, t, 10 * ESCALA, 4, TINTA if k % 2 == 0 else PAPEL)
    linha(c, [(25, 547), (50, 547)], TINTA, 5)
    linha(c, [(25, 547), (50, 547)], OURO, 2.9)
    texto(c, 58, 550, 'Percurso a pé', 9, 'Negrito')
    caixa(c, 155, 544, 6, 6, VERDE)
    texto(c, 168, 550, 'Lugar de interesse', 9, 'Negrito')
    texto(c, ESQ + NX * ESCALA, 550, 'Mapa da maquete para usar no jogo', 9, 'Texto', MUSGO, 'dir')


def pagina_mapa(c, m):
    topo(c, 1, 'Do colégio às Babosas', 'MAPA DE VISITA')
    mapa(c, m)
    x = 536
    texto(c, x, 105, 'Seis carimbos no passaporte', 20, 'Cartaz')
    intro = (
        'Em Jogar, escolhe Importar e abre o .mcworld.',
        'Fala com a Lia e escolhe Começar. Cada carimbo',
        'aparece quando te aproximas do guia. Segue os',
        'pontos dourados ou usa os atalhos dos guias.',
    )
    for i, s in enumerate(intro):
        texto(c, x, 123 + 13 * i, s, 10.4, limite=282)
    pistas = (
        'Sobe as escadas do jardim e sai pelo portão.',
        'Junto aos cestos, segue para o lago do jardim.',
        'Contorna o lago e sobe até ao coreto.',
        'Desce pelo lado da estação até ao Belvedere.',
        'Do lago, sobe à ponte oriental e sai a norte.',
        'Vai ao miradouro. A Eva leva-te ao colégio.',
    )
    for i, (k, pista) in enumerate(zip(CARIMBOS, pistas, strict=True)):
        p = LOCAIS[k]
        a, b, d = p.chegada[:3]
        t = 175 + 54 * i
        linha(c, [(x, t), (W - 24, t)], LINHA, 0.8)
        numero(c, x + 10, t + 17, i + 1, 10)
        texto(c, x + 29, t + 16, p.lugar, 12.6, 'Negrito', TINTA, limite=245)
        texto(
            c, x + 29, t + 30, f'{p.pessoa}     /     X {a}     Y {b}     Z {d}', 9.7, 'Negrito', VERDE
        )
        texto(c, x + 29, t + 44, pista, 10.3, limite=250)
    caixa(c, x, 505, W - 24 - x, 47, '#E0ECD9')
    texto(c, x + 10, 522, 'Uma vista do alto', 11.4, 'Negrito')
    texto(c, x + 10, 535, 'No teleférico, pede à Clara a opção Cabina no ar.', 9.8, limite=260)
    texto(c, x + 10, 547, 'Para voltar ao cais, fala com o Tomás.', 9.8, limite=260)
    c.showPage()


def pagina_postais(c):
    topo(c, 2, 'O que descobriste no Monte?', 'CADERNO DE VISITA')
    w = (W - 48 - 28) / 3
    h = w * 9 / 16
    pistas = (
        ('De frente para a fachada do jardim,', 'quantas águas-furtadas vês no telhado?'),
        ('Fica de frente para a igreja. Em qual das', 'torres vês um relógio com ponteiros?'),
        ('Observa o lago a partir do adro.', 'Que ilha reconheces na miniatura de pedra?'),
        ('Procura o lugar onde pode tocar uma banda.', 'Quantos pilares sustentam o telhado?'),
        ('Segue a água desde os arcos até ao lago.', 'Que diferenças vês em relação ao outro lago?'),
        ('Procura os dois sinos da capela. O que muda', 'em relação às torres da Igreja do Monte?'),
    )
    for i, (k, v, perguntas) in enumerate(zip(CARIMBOS, VISTAS, pistas, strict=True)):
        x = 24 + (i % 3) * (w + 14)
        t = 91 + (i // 3) * 217
        c.drawImage(str(BASE / (v + '.jpg')), x, H - t - h, w, h)
        numero(c, x + 16, t + 16, i + 1)
        texto(c, x, t + h + 17, LOCAIS[k].lugar, 12.1, 'Negrito', limite=w - 20)
        c.acroForm.checkbox(
            name=k,
            tooltip=LOCAIS[k].lugar,
            checked=False,
            x=x + w - 13,
            y=H - t - h - 17,
            size=11,
            buttonStyle='check',
            fillColor=HexColor(BRANCO),
            borderColor=HexColor(VERDE),
            textColor=HexColor(TIJOLO),
            borderWidth=1,
            annotationFlags='print',
            fieldFlags='',
        )
        for j, s in enumerate(perguntas):
            texto(c, x, t + h + 32 + 13 * j, s, 10.7, limite=w - 1)
    caixa(c, 24, 513, W - 48, 39, '#E0ECD9')
    texto(c, 34, 529, 'Em pares', 12, 'Negrito')
    texto(
        c,
        99,
        529,
        'Escolhe dois lugares e dá pistas para o caminho entre eles. O teu par consegue seguir-te sem usar os atalhos?',
        10.5,
    )
    texto(
        c,
        34,
        544,
        'Assinala cada lugar visitado. As imagens mostram a maquete em blocos. O relevo foi ajustado e os interiores são interpretações.',
        9.8,
        'Texto',
        MUSGO,
    )
    c.showPage()


def gerar():
    fontes()
    c = Canvas(str(FICHEIRO), pagesize=(W, H), pageCompression=1, invariant=True)
    c.setTitle('O Monte | Mapa e caderno de visita')
    c.setAuthor('Madeira em blocos')
    c.setCreator('Madeira em blocos | O Monte')
    c.setSubject('Colégio Infante Dom Henrique e arredores, no Funchal')
    pagina_mapa(c, construir())
    pagina_postais(c)
    c.save()
    doc = PdfReader(FICHEIRO, strict=True)
    assert len(doc.pages) == 2
    assert set(doc.get_fields()) == set(CARIMBOS)
    for pagina in doc.pages:
        assert (
            abs(float(pagina.mediabox.width) - W) < 0.01
            and abs(float(pagina.mediabox.height) - H) < 0.01
        )
        nomes = pagina.extract_text()
        assert all(LOCAIS[k].lugar in nomes for k in CARIMBOS)
    print(FICHEIRO, FICHEIRO.stat().st_size)


if __name__ == '__main__':
    gerar()
