# Como foi construída a Ponta do Pargo

[Voltar à atividade](README.md) · [Abrir o registo de testes](Validacao.md)

## O que veio do lugar real

O centro da lanterna foi marcado aproximadamente em **32,813896° N, 17,263089° O**. No sistema de coordenadas EPSG 5016, o centro usado é E 288126, N 3632924. Uma rotação de 13,4° alinha o edifício com as filas de blocos. O norte do jogo fica por isso desviado do norte geográfico. A posição é uma leitura da ortofoto, sem levantamento de campo.

| Elemento | Base da reconstrução | Decisão de construção |
|---|---|---|
| Contorno costeiro e relevo | [Catálogo do MDT da Madeira](https://dados.gov.pt/en/datasets/modelo-digital-do-terreno-mdt-do-arquipelago-da-madeira-5-m), [recursos do catálogo](https://dados.gov.pt/api/1/datasets/modelo-digital-do-terreno-mdt-do-arquipelago-da-madeira-5-m/) e [ficheiro da DROTe com resolução de 2 m](https://irig-storage.madeira.gov.pt/irig-catalogo/MDT_2m.zip) | A ficha principal diz 5 m e lista também uma descarga de 2 m. Confirmámos a resolução de 2 × 2 m no GeoTIFF utilizado. A interpolação junto à lanterna deu cerca de 299 m. |
| Implantação e ocupação do terreno | [Ortofotomapas regionais de 2023](https://dados.gov.pt/pt/datasets/ortofotomapas-da-regiao-autonoma-da-madeira-2023) e [serviço WMS](https://irig-sig.madeira.gov.pt/ows/pg/qwc_config/DIR_orto_mosaico?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetCapabilities) | Desenhámos as alas, o pátio, a praça, o acesso e a entrada do túnel por observação. Fora do recinto, o algoritmo usa a cor para estimar áreas secas, vegetação e possíveis telhados. Não identifica espécies nem cada casa. |
| Arquitetura | [Descrição do conjunto](https://www.municipiosefreguesias.pt/ponto-de-interesse/8811/farol-da-ponta-do-pargo), [vista da frente marítima](https://www.thelighthousespotter.de/images/800/A012904_02_P01.jpg) e [vista da praça](https://api.ondasrentacarmadeira.com/uploads/ponta_do_pargo_lighthouse_2_e7567be43a.jpg) | Torre branca de secção quadrada, base e cantarias cinzentas, alas baixas em U, coberturas planas, acesso pelo pátio, tambor vermelho, varandim, vidros e cúpula. O interior, os vãos e a circulação foram adaptados aos blocos. |
| História e navegação | [Direção de Faróis](https://www.amn.pt/DF/Paginas/FaroldaPontadoPargo.aspx), [Turismo da Madeira](https://visitmadeira.com/pt/onde-ir/madeira/costa-oeste/calheta/miradouro-do-farol-da-ponta-do-pargo/) e [IFCN](https://ifcn.madeira.gov.pt/pt/areas-protegidas/ponta-do-pargo/valores-culturais.html) | Entrada em serviço a 5 de junho de 1922, 14 m de altura da torre e 312 m de altitude do foco. O cenário representa o local contemporâneo. A luz tem um modo noturno e a altura até ao topo da antena difere da altura do foco. |

A Região Autónoma da Madeira, Direção Regional do Ordenamento do Território, produziu o relevo e a ortofotografia. Embora o portal dados.gov.pt não preencha o campo da licença, o [registo completo do MDT no SNIG](https://snig.dgterritorio.gov.pt/rndg/srv/api/records/abba9a83-cb1c-4d2c-ad1d-ccb592247754/formatters/xml) identifica [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt) e inclui a descarga de 2 m. O [registo dos ortofotomapas](https://snig.dgterritorio.gov.pt/rndg/srv/api/records/08c3bd64-ccd2-4bde-a8b2-b915bff64dd9/formatters/xml) indica acesso e uso sem condições. A grelha derivada contém altitudes reamostradas e classes de solo. As fotografias de referência e os rasters originais ficam nas fontes. Ao reutilizar a maquete, conserve os [créditos do terreno](../../CREDITOS.md#ponta-do-pargo).

## Ler a escala com a turma

A área preparada tem **768 × 768 blocos**, com o nível do oceano em Y = 0 e a soleira em Y = 98. A malha conserva aproximadamente 1 m por bloco em planta junto ao edifício. Fora do recinto, o espaçamento aumenta gradualmente até cerca de 5 m por bloco na direção radial. A altura do terreno é comprimida separadamente. A luz fica na camada 14 acima da soleira, com a cúpula e o remate acima dela. O vento, a refração, a curvatura da Terra e o alcance náutico não estão simulados.

Um corte em direção ao mar, ao longo de Z = 0, ajuda a explicar o efeito desta escolha. A última coluna representa o terreno antes do acabamento das construções. Os valores do MDT estão arredondados ao metro.

| X no jogo | Cota do MDT | Nível da superfície no jogo |
|---|---:|---:|
| 0, torre | 299 m | 98 |
| −18 | 293 m | 94 |
| −30 | 272 m | 86 |
| −40 | 206 m | 65 |
| −55 | 131 m | 41 |
| −64 | 12 m | 4 |
| −75 | Oceano | 0 à superfície, fundo a −9 |

A costa conserva a sequência de patamares, escarpas e recortes, com pequenos ajustes para os caminhos e para distinguir a lanterna do farol a partir do barco. A disposição das camadas de rocha, o fundo submarino, as árvores e as casas dispersas são aproximações. O mar é água do jogo até ao fundo. A trajetória exterior da estrada e a saída do túnel foram simplificadas. As personagens, a embarcação, a encomenda da varanda e a oficina são ficção pedagógica. Só nas grelhas de Matemática é que cada quadrado deve ser usado como unidade exata de 1 m².

## Como a luz é vista do mar

A [característica luminosa da Direção de Faróis](https://www.amn.pt/DF/Paginas/FaroldaPontadoPargo.aspx) é Fl(3) W 20s. O observador vê três clarões brancos por período. O [gerador do sinal](luz.py) usa uma sequência de 10, 56, 10, 56, 10 e 258 passos, alternando luz e eclipse. A [função de jogo tick.json](https://learn.microsoft.com/en-us/minecraft/creator/documents/tickjsonintroduction?view=minecraft-bedrock-stable) corre normalmente a 20 passos por segundo. Um cliente lento pode alongar o tempo medido num relógio real.

As funções noturnas mudam o horário comum, mantêm os quatro setores da torre [ativos à distância](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/tickingarea?view=minecraft-bedrock-stable) e usam um [contador](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/scoreboard?view=minecraft-bedrock-stable) para emitir os clarões. Durante o clarão, os nove blocos centrais e 24 blocos das quatro faces da lanterna emitem luz. No eclipse, o vidro volta a ocupar as faces e o centro apaga-se. O modo diurno repõe os blocos originais e retira o contador e a área ativa temporária. A área ativa mantém o mecanismo a funcionar, mas o cliente precisa de desenhar a torre para o aluno a distinguir.

A [simulação de sala](Vigia.html) apresenta duas projeções do volume, com e sem luz. O cálculo da luz, das estrelas e das cores é aproximado. Usa o relógio do dispositivo e pode ser pausada. Para a abrir fora desta pasta, copiar também as imagens JPEG ao lado do HTML.

## Reproduzir ou adaptar

O ficheiro [Ponta-do-Pargo.mcworld](Ponta-do-Pargo.mcworld) já está pronto para importar. Para reconstruir, trabalhar numa cópia desta pasta. Os comandos seguintes substituem os resultados nessa cópia. Usámos Python 3.11 em Linux. O gerador do caderno usa as fontes Liberation Sans e Liberation Serif instaladas em `/usr/share/fonts/truetype/liberation`.

```sh
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B vistas.py 1440 farol costa barco aerea miradouro percurso oficina clarao eclipse
.venv/bin/python -B mundo.py
.venv/bin/python -B verificar.py
.venv/bin/python -B caderno.py
```

- [amostrar.py](amostrar.py) transforma as coordenadas e produz [a grelha do cabo](fonte/cabo.npz). A grelha incluída permite reconstruir o mundo sem descarregar dados geográficos.
- [terreno.py](terreno.py) gera costa, vegetação, rocha, oceano e o limite de circulação em X e Z de −224 a 224. A paisagem estende-se para além desse limite. A geração plana da configuração original só serve de fundo oceânico fora da malha preparada.
- [farol.py](farol.py) desenha o complexo e os percursos. [roteiro.py](roteiro.py) contém as falas, destinos e perguntas. Ao adaptar outro monumento, rever também a orientação e a primeira posição do jogador.
- [mundo.py](mundo.py) monta a base LevelDB e os diálogos incorporados. Usa [metadados e modelos de NPC](fonte/estrutura.zip) do primeiro ensaio local no Education 1.26.33. O mundo é reconstruído sem inventário nem registo de jogador. A escrita direta segue a [organização do mundo Bedrock](https://minecraft.wiki/w/Bedrock_Edition_level_format) e a [documentação de entidades](https://learn.microsoft.com/en-us/minecraft/creator/documents/actorstorage?view=minecraft-bedrock-stable). É importante voltar a testar depois de atualizações do cliente.
- [verificar.py](verificar.py) descodifica a cópia final, verifica as personagens e testa acessos e linhas de visão. [vistas.py](vistas.py) calcula vistas do volume por projeção de raios com cores próprias, sem personagens nem texturas do cliente. [caderno.py](caderno.py) cria a ficha do aluno, o guia do professor e a ficha de observação noturna.

Para repetir a amostragem opcional, extrair `MDT_2m.tif` do arquivo da DROTe e pedir ao WMS regional a mesma área em JPEG. A mudança do mosaico servido pode alterar as classes de vegetação.

```sh
curl -fSL 'https://irig-sig.madeira.gov.pt/ows/pg/qwc_config/DIR_orto_mosaico?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=Ortos&STYLES=&CRS=EPSG:5016&BBOX=285726,3630524,290526,3635324&WIDTH=2400&HEIGHT=2400&FORMAT=image%2Fjpeg' -o usos.jpg
.venv/bin/python -B amostrar.py MDT_2m.tif usos.jpg
```

O GeoTIFF usado tem SHA-256 `571c078189210a8a4560afdc9cd552cfe69bfaece6871a0fe1fb9e8587a1d27c`. A ordem e as datas dos ficheiros LevelDB podem mudar entre gerações. A comparação integral dos blocos é feita sobre os dados descodificados.
