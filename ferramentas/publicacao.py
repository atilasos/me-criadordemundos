"""Reúne os seis mundos e os materiais de aula sem publicar nem contactar serviços."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from urllib.parse import urlparse
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

RAIZ = Path(__file__).resolve().parents[1]
MATERIAIS = RAIZ / 'materiais'
YOUTUBE = MATERIAIS / 'youtube'
FAROL = MATERIAIS / 'pargo-costa'
SAIDA = RAIZ / 'entregas' / 'publicacao'
sys.path.insert(0, str(YOUTUBE))
from cartaz import LINHAS, cartaz

INSTRUCOES = """Madeira em blocos · Igor Almeida
https://github.com/atilasos/me-criadordemundos

1. Extraia a pasta completa. Escolha um ficheiro da pasta Mundos.
2. No Minecraft Education, escolha Jogar, depois Importar e abra o .mcworld.
3. Fale com a personagem à chegada e escolha Começar.
   Guarde uma cópia limpa para o grupo seguinte.

Nas fichas dos cinco percursos com cartões de equipa, distribua a primeira
página e reserve a segunda para o professor. O Farol tem um caderno, uma
ficha de vigia e um guia separados. Para projetar a simulação do farol,
abra Vigia/Vigia.html com as imagens na mesma pasta.

A folha Madeira-YouTube.pdf abre os vídeos. Madeira-Mundos.pdf descarrega
os mundos. Os códigos QR exigem acesso à Internet.

Conteúdos educativos originais de Igor Almeida sob CC BY-SA 4.0.
https://creativecommons.org/licenses/by-sa/4.0/
Relevo adaptado do MDT da Madeira, DROTe, CC BY 4.0.
Consulte CREDITOS.md e LICENSE para atribuição, fontes e limites da licença.

Projeto educativo independente. Não é um produto oficial do Minecraft.
Não foi aprovado pela Mojang ou pela Microsoft nem está associado a estas empresas.
"""


def preparar():
    videos = json.loads((YOUTUBE / 'teasers.json').read_text())['videos']
    if len(videos) != 6 or {v['id'] for v in videos} != set(LINHAS):
        raise ValueError('A coleção deve ter seis mundos distintos.')
    SAIDA.mkdir(parents=True, exist_ok=True)
    folha = SAIDA / 'Madeira-Mundos.pdf'
    folha_videos = SAIDA / 'Madeira-YouTube.pdf'
    pacote = SAIDA / 'Madeira-em-blocos.zip'
    ficheiros = {
        'LICENSE': RAIZ / 'LICENSE',
        'CREDITOS.md': RAIZ / 'CREDITOS.md',
        folha.name: folha,
        folha_videos.name: folha_videos,
        'Fichas/Cartoes.pdf': MATERIAIS / 'ilhas' / 'Cartoes.pdf',
        'Fichas/Farol-Caderno-de-campo.pdf': FAROL / 'Caderno-de-campo.pdf',
        'Fichas/Farol-Vigia-noturna.pdf': FAROL / 'Vigia-noturna.pdf',
        'Vigia/Vigia.html': FAROL / 'Vigia.html',
    }
    for imagem in ('clarao', 'eclipse', 'barco', 'costa', 'farol', 'percurso', 'oficina'):
        ficheiros[f'Vigia/{imagem}.jpg'] = FAROL / f'{imagem}.jpg'
    descargas = [pacote, folha, folha_videos]
    pagina = (RAIZ / 'README.md').read_text()
    for v in videos:
        tema = v['id']
        fonte = (FAROL / 'Ponta-do-Pargo.mcworld' if tema == 'farol' else
                 MATERIAIS / 'ilhas' / tema / f'{tema}.mcworld')
        link = v['download']
        destino = SAIDA / Path(urlparse(link).path).name
        if (fonte != MATERIAIS / v['world'] or destino in descargas
                or destino.suffix != '.mcworld' or link not in pagina
                or v['description'].splitlines()[1] != link):
            raise ValueError(f'Verifique o mundo e a ligação de {tema}.')
        with ZipFile(fonte) as mundo:
            if mundo.testzip() or 'level.dat' not in mundo.namelist():
                raise ValueError(f'Mundo inválido em {fonte}.')
        shutil.copyfile(fonte, destino)
        descargas.append(destino)
        ficheiros[f'Mundos/{destino.name}'] = destino
        guia = 'Guia-de-visita.pdf' if tema == 'farol' else 'guia.pdf'
        ficheiros[f'Fichas/{destino.stem}.pdf'] = fonte.with_name(guia)

    cartaz(folha, mundos=True)
    cartaz(folha_videos)
    with ZipFile(pacote, 'w') as arquivo:
        # Datas fixas para que a mesma coleção dê a mesma soma de verificação.
        arquivo.writestr(ZipInfo('Comecar.txt'), INSTRUCOES)
        for nome, origem in ficheiros.items():
            arquivo.writestr(ZipInfo(nome), origem.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(pacote) as arquivo:
        if arquivo.testzip():
            raise ValueError('Erro de leitura do pacote final.')
    somas = ''.join(f'{sha256(f.read_bytes()).hexdigest()}  {f.name}\n' for f in descargas)
    (SAIDA / 'SHA256SUMS.txt').write_text(somas)
    print(f'{len(videos)} mundos, duas folhas A4, ZIP e somas SHA-256 em {SAIDA}')


if __name__ == '__main__':
    preparar()
