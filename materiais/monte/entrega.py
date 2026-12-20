"""Reúne uma cópia local da visita, sem alterar a coleção publicada."""

import re
import subprocess
from hashlib import sha256
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from encosta import BASE
from guia import FICHEIRO as GUIA
from imageio_ffmpeg import get_ffmpeg_exe
from introducao import CURTA, INTRO, SRT
from passeio import FILME, FPS, PLANO, PLANOS
from PIL import Image
from postais import POSTAIS
from pypdf import PdfReader
from visita import CARIMBOS, FICHEIRO

RAIZ = BASE.parents[1]
PACOTE = RAIZ / 'entregas' / (FICHEIRO.stem + '.zip')
INSTRUCOES = f"""O Monte | Colégio Infante Dom Henrique
Madeira em blocos

1. Extrai a pasta deste ZIP. Mantém o ficheiro .mcworld intacto.
2. Em Minecraft Education, escolhe Jogar e depois Importar.
   Abre {FICHEIRO.name} e entra no mundo.
3. No jardim do colégio, fala com a Lia e escolhe Começar.
   Aproxima-te dos seis guias indicados no mapa para receberes os carimbos.
   Podes caminhar pelos pontos dourados ou escolher os atalhos dos guias.

O guia tem um mapa e uma página para assinalar as visitas.
Na estação do teleférico, pede à Clara a vista da cabina parada.
O Tomás ajuda-te a voltar ao cais. Para regressares à Lia, escolhe Colégio.

Para o docente
Apresente Introducao-ao-Monte.mp4 (38 s) na primeira visita. As legendas já
estão na imagem. O SRT é uma cópia para edição. Nas atividades seguintes,
pode usar Abertura-do-Monte.mp4 (4 s) antes do título da atividade.
Passeio-pelo-Monte.mp4 (48 s) permite observar os locais sem locução.

Guarde o original para criar uma cópia nova por turma. Com permissões de
comando, /function monte/inicio regressa ao colégio e
/function monte/passaporte consulta os carimbos de quem escreve.

O mundo foi verificado por programa. A importação no cliente do Minecraft
Education fica por confirmar. A aplicação e a conta são necessárias à parte.
Os vídeos e os postais mostram vistas da maquete calculadas a partir dos blocos.
As escalas, os caminhos e os interiores foram adaptados à visita virtual.

Consulte CREDITOS.md, Fontes.md e LICENSE para a atribuição e as condições.
Projeto educativo independente. Não é um produto oficial do Minecraft.
Não foi aprovado pela Mojang ou pela Microsoft nem está associado a estas empresas.
"""


def verificar_filme(filme, segundos):
    resultado = subprocess.run(
        [
            get_ffmpeg_exe(),
            '-hide_banner',
            '-nostats',
            '-xerror',
            '-i',
            str(filme),
            '-map',
            '0:v:0',
            '-map',
            '0:a:0',
            '-af',
            'ebur128=peak=true',
            '-f',
            'null',
            '-',
        ],
        capture_output=True,
        check=True,
        text=True,
    )
    relatorio = resultado.stderr
    assert '1280x720' in relatorio and '48000 Hz, stereo' in relatorio
    assert f'{FPS} fps' in relatorio and 'Audio: aac' in relatorio
    n = int(re.search(r'frame=\s*(\d+)', relatorio)[1])
    assert n == segundos * FPS, n
    resumo = relatorio.split('Summary:')[-1]
    volume = float(re.search(r'I:\s+(-?[\d.]+) LUFS', resumo)[1])
    pico = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', resumo)[1])
    assert -20 <= volume <= -16 and pico < -1, (volume, pico)
    print(filme.name, n, 'fotogramas,', volume, 'LUFS, pico real', pico, 'dBTP.')


def entregar():
    verificar_filme(FILME, len(PLANOS) * PLANO)
    verificar_filme(INTRO, 38)
    verificar_filme(CURTA, 4)
    with ZipFile(FICHEIRO) as mundo:
        assert mundo.testzip() is None and 'level.dat' in mundo.namelist()
    doc = PdfReader(GUIA, strict=True)
    assert len(doc.pages) == 2 and set(doc.get_fields()) == set(CARIMBOS)
    creditos = (RAIZ / 'CREDITOS.md').read_text(encoding='utf-8')
    creditos = creditos.replace('(materiais/monte/Modelo.md)', '(Fontes.md)')
    modelo = (BASE / 'Modelo.md').read_text(encoding='utf-8')
    fontes = '# Fontes do Monte\n' + modelo.split('## Referências')[1].split('## Verificações')[0]
    fontes = fontes.replace('../../CREDITOS.md', 'CREDITOS.md')
    ficheiros = {
        'Comecar.txt': INSTRUCOES.encode(),
        'CREDITOS.md': creditos.encode(),
        'Fontes.md': fontes.encode(),
        'LICENSE': (RAIZ / 'LICENSE').read_bytes(),
    }
    for p in (FICHEIRO, GUIA, FILME, INTRO, SRT, CURTA):
        ficheiros[p.name] = p.read_bytes()
    for nome in POSTAIS:
        p = BASE / (nome + '.jpg')
        with Image.open(p) as im:
            assert im.size == (1440, 810)
            im.verify()
        ficheiros['Postais/' + p.name] = p.read_bytes()
    ficheiros['SHA256SUMS.txt'] = ''.join(
        f'{sha256(d).hexdigest()}  {n}\n' for n, d in ficheiros.items()
    ).encode()
    PACOTE.parent.mkdir(exist_ok=True, parents=True)
    with ZipFile(PACOTE, 'w') as z:
        for nome, dados in ficheiros.items():
            z.writestr(ZipInfo(nome), dados, compress_type=ZIP_DEFLATED)
    with ZipFile(PACOTE) as z:
        assert z.testzip() is None
        assert all(z.read(k) == v for k, v in ficheiros.items())
    print(PACOTE, PACOTE.stat().st_size, sha256(PACOTE.read_bytes()).hexdigest())


if __name__ == '__main__':
    entregar()
