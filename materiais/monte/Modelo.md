# Como foi construído o Monte

[Mundo para Minecraft Education](Monte-Colegio-Infante-Dom-Henrique.mcworld) · [Percurso](README.md) · [Mapa](Guia-do-Monte.pdf)

## Implantação

A maquete tem **896 × 896 colunas**. O eixo X cresce para nascente e o eixo Z para sul. O centro da célula `0, 0` corresponde, aproximadamente, a E 321650 e N 3616850 no sistema EPSG 5016. Cada bloco cobre cerca de um metro no plano. O limite de visita fica a 356 blocos da origem em cada direção, deixando uma faixa de paisagem à volta.

A [grelha guardada](fonte/monte.npz) contém a altitude interpolada em decímetros e cinco classes de terreno inferidas pela cor da ortofoto. No recorte original, as cotas variam entre aproximadamente 372 e 690 metros. O [gerador da encosta](encosta.py) suaviza esse relevo e usa inicialmente `Y = 0,70 × altitude − 278`. O Y que aparece no jogo é uma coordenada interna. Para dar continuidade às ruas, ajustámos localmente a inclinação, os socalcos e os muros de suporte.

Os [patamares e eixos dos caminhos](tracado.py) foram desenhados por observação. O colégio, a igreja, a estação antiga, o coreto, os jardins, o palácio, o teleférico e as Babosas têm construções próprias. As casas afastadas e as árvores são exemplos distribuídos pelas manchas de cobertura do solo. O traçado, os interiores, as proporções de alguns edifícios e as espécies de plantas são aproximações. O mapa destina-se à visita dentro do jogo. As entradas, os percursos públicos e privados e as condições de acesso reais podem ser diferentes.

## Referências

| Lugar | Elementos observados |
|---|---|
| Colégio Infante Dom Henrique | A [história do colégio](https://escoladigital.madeira.gov.pt/colegioinfante/colegio/) situa a mudança para o antigo Hotel Belmonte em 1958. As [fotografias do conjunto no Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Col%C3%A9gio_do_Infante_D._Henrique) e as [imagens do Funchal Notícias](https://funchalnoticias.net/2024/08/08/colegio-infante-d-henrique-a-necessitar-de-obras-de-reabilitacao/) orientaram as portadas, a varanda, as águas-furtadas, o buxo, as palmeiras e o aviário. As salas são fictícias. |
| Igreja do Monte | A [descrição do Visit Madeira](https://www.visitmadeira.com/pt/o-que-fazer/viver-a-cidade-do-funchal/explorar-a-cidade/igrejas-no-funchal/igreja-do-monte/) e a [visita fotográfica da Madeira Lovers](https://madeiralovers.com/pt-pt/visitar-igreja-nossa-senhora-monte-funchal/) serviram de referência para os três arcos, as torres, o adro, a escadaria e a nave. |
| Jardim do Monte e Largo da Fonte | O [Parque Municipal do Monte](https://visitmadeira.com/pt/o-que-fazer/apaixonados-por-cultura/jardins/parque-municipal-do-monte/) e a [história do parque](https://www.jardinscomhistorias.com/parque-municipal-do-monte/historia) documentam a ilha em pedra, o coreto e a fonte com nicho. O [roteiro do Meet Madeira](https://meetmadeira.pt/pt/descobrir-detalhe.asp?id=88&title=default) identifica o ribeiro. |
| Comboio do Monte | O [Elucidário Madeirense](https://elucidariomadeirense.pt/pt/a/largo-da-fonte/) localiza a estação no largo. A [Madeira Island Magazine](https://madeiraislandmagazine.pt/lp/mim/217-estacao-do-monte) descreve a recuperação e os dois pisos do centro interpretativo. A [vista da fachada](https://www.telefericojardimbotanico.com/templates/yootheme/cache/8d/railway-01-8d405b8c.jpeg) guiou a varanda e o soco vermelho. O comboio em miniatura foi criado para a visita. |
| Monte Palace | A [planta do jardim tropical](https://montepalacemadeira.com/wp-content/uploads/2025/01/QUINTA-MONTE-PALACE_UK.pdf) e a [apresentação do Visit Madeira](https://visitmadeira.com/pt/o-que-fazer/apaixonados-por-cultura/jardins/monte-palace-madeira-jardim-tropical/) orientaram a disposição do palacete, do lago central, da cascata e dos jardins orientais. |
| Babosas | As referências do Visit Madeira mostram a [capela reconstruída em 2022](https://visitmadeira.com/pt/o-que-fazer/viver-a-cidade-do-funchal/explorar-a-cidade/igrejas-no-funchal/capela-das-babosas/) e o [miradouro](https://visitmadeira.com/pt/o-que-fazer/viver-a-cidade-do-funchal/explorar-a-cidade/miradouros-no-funchal/miradouro-das-babosas/). Na maquete, a cabina suspensa funciona como outro miradouro. |

O relevo adapta o [Modelo Digital do Terreno do Arquipélago da Madeira, 2 m](https://snig.dgterritorio.gov.pt/rndg/srv/api/records/abba9a83-cb1c-4d2c-ad1d-ccb592247754/formatters/xml), da Direção Regional do Ordenamento do Território da Região Autónoma da Madeira (DROTe), sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt). A mesma entidade disponibiliza os [ortofotomapas de 2023](https://snig.dgterritorio.gov.pt/rndg/srv/api/records/08c3bd64-ccd2-4bde-a8b2-b915bff64dd9/formatters/xml). A pasta inclui os dados derivados e as imagens criadas a partir dos blocos. As fotografias de referência, a planta e os rasters de origem permanecem nos respetivos serviços. Ver [créditos](../../CREDITOS.md#o-monte).

## Verificações

**Edição local de 19 de dezembro de 2026**, com 3 091 433 bytes e SHA-256 `5e915a002b86ebbb44c7d396d0426647a2543310d1b278c4f76f6622bde60af9`.

Usa a mesma [estrutura de mundo](../pargo-costa/fonte/estrutura.zip) da edição do Farol ensaiada no Minecraft Education 1.26.33. O cliente do jogo não estava disponível para abrir esta edição do Monte. Os resultados seguintes são verificações de ficheiro e simulações locais.

| Teste | Resultado |
|---|---|
| Importação do arquivo pelo leitor local | ZIP íntegro, metadados e manifesto coerentes, ícone de 800 × 450 e ausência de registos de jogador. |
| Mundo gravado | O leitor recompôs 3 136 chunks e 36 151 subchunks. As 308 281 344 posições, incluindo ar, e os mapas de altura coincidiram com a geometria gerada. |
| Materiais e textos | As 136 combinações de blocos e estados coincidiram com o [catálogo Bedrock 1.26.30 do PrismarineJS](https://raw.githubusercontent.com/PrismarineJS/minecraft-data/master/data/bedrock/1.26.30/blockStates.json). Foram verificados apoios de plantas, gravilha e lanternas, os níveis da água e as 66 placas de duas faces. |
| Interação | Nove personagens com identificadores próprios e 47 botões. Os comandos guardados nas entidades e nos diálogos coincidiram. Os pontos de chegada têm apoio, espaço livre e linha de visão para o guia. |
| Passaporte | Simulação das 720 ordens de visita com repetição. As funções dão uma vez cada carimbo e só anunciam uma vez a conclusão por jogador. |
| Circulação | A procura de caminhos ligou 42 pontos em terra e testou 189 troços locais, incluindo a ponte oriental nos dois sentidos. O itinerário desenhado no mapa percorreu 1 881 passos ortogonais e passou pelos seis carimbos na ordem indicada. O teste considera os degraus e a folga para o jogador. A física, a interface e a execução dos comandos no cliente ficam por confirmar. |
| Repetição | A reamostragem das fontes reproduziu as duas matrizes guardadas. Uma segunda geração temporária reproduziu os 55 054 pares chave/valor do LevelDB e os 28 ficheiros exteriores à base. As datas ZIP e a ordenação interna da base podem alterar o SHA-256 do arquivo. |
| Guia e vídeo | Duas páginas A4. As seis caixas do PDF mantiveram as escolhas ao guardar e reabrir. O vídeo de 48 segundos tem 1 152 fotogramas a 24 imagens por segundo, em 1280 × 720, com áudio estéreo a 48 kHz. A descodificação integral confirmou a duração das duas pistas. |
| Coleção | Os verificadores dos cinco mundos de ilhas, do Farol e do protótipo continuaram a passar depois das extensões ao escritor e ao leitor de blocos. |

O [mapa de visita](Guia-do-Monte.pdf) usa as colunas superiores da malha e o itinerário calculado em três dimensões. A linha foi suavizada para impressão. Os [postais](postais.py) e o [passeio](passeio.py) usam câmaras virtuais, materiais e luz próprios. As personagens e o texto das placas só aparecem no jogo. A [música e os efeitos do filme](som.py) foram sintetizados para estes planos.

## Reconstrução

O jogo só precisa do ficheiro `.mcworld`. Para alterar a maquete, trabalhe numa cópia da coleção. Os comandos seguintes substituem os resultados nessa cópia. Usámos Python 3.11 em Linux. A partir da raiz do projeto, prepare um ambiente com as dependências indicadas.

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r materiais/monte/requirements.txt
.venv/bin/python -B materiais/monte/montar.py
.venv/bin/python -B materiais/monte/testar.py
```

A [grelha](fonte/monte.npz) e o ícone já estão incluídos. Se alterar a geometria, gere primeiro as imagens e o ícone, volte a montar o mundo e atualize o guia. O guia usa Barlow Condensed da coleção e Liberation Sans do sistema, com Vera como alternativa. A última linha gera o vídeo e demora mais do que a criação do mundo.

```sh
.venv/bin/python -B materiais/monte/postais.py
.venv/bin/python -B materiais/monte/montar.py
.venv/bin/python -B materiais/monte/testar.py
.venv/bin/python -B materiais/monte/guia.py
NUMBA_NUM_THREADS=6 .venv/bin/python -B materiais/monte/passeio.py
```

### Filmes de abertura

A [introdução](Introducao-ao-Monte.mp4) e a [abertura curta](Abertura-do-Monte.mp4) partilham a primeira vista do colégio. As câmaras usam a malha do mundo. Para repetir a montagem sem pedidos à ElevenLabs, use a gravação guardada em `fonte/Beatriz.mp3`. O primeiro comando calcula os planos e reutiliza os fotogramas existentes em `.venv/dados/intro`. Se alterar a maquete ou as câmaras, mova essa pasta antes de repetir o cálculo.

```sh
NUMBA_NUM_THREADS=6 .venv/bin/python -B materiais/monte/abertura.py
.venv/bin/python -B materiais/monte/banda.py
.venv/bin/python -B materiais/monte/introducao.py
```

O [guião e os tempos das legendas](introducao.py) acompanham os cortes da [locução e da música](banda.py). Os [títulos animados](titulos.py) usam Bungee e Barlow Condensed da coleção.

### Verificação e fontes

O argumento `--repetir` de `testar.py` compara o conteúdo com uma nova geração temporária, sem alterar a cópia entregue. A comparação com o catálogo de blocos é opcional. Para a repetir, descarregue o [catálogo referido acima](https://raw.githubusercontent.com/PrismarineJS/minecraft-data/master/data/bedrock/1.26.30/blockStates.json) e passe `--estados /caminho/blockStates.json` a [testar.py](testar.py).

Só é necessário obter novamente os rasters se quiser repetir a [amostragem](amostrar.py). Use o [GeoTIFF do MDT de 2 m](https://irig-storage.madeira.gov.pt/irig-catalogo/MDT_2m.zip) e o [recorte de 3600 × 3600 do WMS](https://irig-sig.madeira.gov.pt/ows/pg/qwc_config/DIR_orto_mosaico?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=Ortos&STYLES=&CRS=EPSG:5016&BBOX=321050,3616350,322250,3617550&WIDTH=3600&HEIGHT=3600&FORMAT=image%2Fjpeg). Guarde-os fora da coleção. Depois de extrair o GeoTIFF, execute o comando com os dois caminhos locais.

```sh
.venv/bin/python -B materiais/monte/amostrar.py /caminho/MDT_2m.tif /caminho/monte.jpg
```

| Fonte | SHA-256 usado na geração |
|---|---|
| GeoTIFF | `571c078189210a8a4560afdc9cd552cfe69bfaece6871a0fe1fb9e8587a1d27c` |
| JPEG do WMS | `8edf4c5b7d266bc60ae10119f493447d088836f30e90dc3665cc8b3b38bf062f` |
| Estados de blocos | `c0a94f5a32597aff028918e152c76280c1823a7840fdf73cd98d7b44814ea041` |

Para reunir uma cópia local com o mundo, o guia, os três vídeos, as legendas, oito postais e os créditos, use `.venv/bin/python -B materiais/monte/entrega.py`. O [empacotador](entrega.py) grava o ZIP na pasta de entregas e verifica os ficheiros. A distribuição dos outros mundos mantém-se separada.
