# Registo de testes · Madeira, cinco mundos

**19 de dezembro de 2026** · [Guia de utilização](README.md) · [Galeria](index.html)

## Filmagem e teasers

A gravação de uma [cópia de filmagem](Estudio.mcworld) no Minecraft Education do Mac mini captou os 20 planos programados, em primeira pessoa. O vídeo de trabalho tem 167,867 s, 1920 × 1080 a 30 imagens por segundo, sem áudio. O estúdio foi guardado separadamente e o controlo foi libertado. O [guião de filmagem](Rodagem.md) distingue a demonstração programada da exploração livre dos alunos.

O corte usa apenas a ação no jogo. Exclui o chat, os saltos entre cenários e a aproximação excessiva à Ana no tanque. A imagem da introdução de cada mundo foi conservada integralmente. As vozes, música e efeitos acompanham os excertos do cliente. Para escolher uma atividade em conjunto há um [filme de 44 segundos](Cinco-mundos.mp4) com excertos dos cinco mundos.

| Filme | Duração | Fotogramas originais + novos | Legendas |
|---|---:|---:|---:|
| [Funchal](funchal/teaser.mp4) | 41,04 s | 627 + 399 | 13 |
| [Água](agua/teaser.mp4) | 40,00 s | 601 + 399 | 13 |
| [Cidade](cidade/teaser.mp4) | 41,04 s | 627 + 399 | 13 |
| [Descobrimentos](viagem/teaser.mp4) | 43,44 s | 687 + 399 | 13 |
| [Oficinas](oficinas/teaser.mp4) | 43,28 s | 683 + 399 | 14 |
| [Conjunto](Cinco-mundos.mp4) | 44,00 s | 1 100 novos | 12 |

O [teste de montagem](validar_teasers.py) descodificou os 6 320 fotogramas e o áudio integral dos seis filmes. Comparou os 3 225 fotogramas das introduções com os originais, verificou as 78 legendas e os intervalos de fala, o movimento, a duração do som e a cadência de 25 imagens por segundo. Foram revistas amostras de cada cena e dos títulos. O [teste do estúdio](validar_estudio.py) confirmou os 2 000 chunks e 2 040 posições do percurso programado.

No Mac mini, os seis vídeos finais foram reconhecidos a 1280 × 720, a 25 imagens por segundo, e o áudio foi descodificado integralmente. Verificaram-se as 27 referências da galeria, incluindo as duas escolhas de vídeo em cada mundo.

Na edição com teasers, o ZIP inclui a galeria e 27 ficheiros locais. O teste de navegação em jsdom verificou a seleção de cada mundo, a pausa ao sair, a troca entre as duas versões do filme e a atualização da transcrição e do acesso direto ao MP4. Os cinco ficheiros de jogo, os cinco filmes iniciais, as capas e os seis PDF permanecem iguais aos da primeira entrega.

## O que foi observado no jogo

No Mac mini, o **Minecraft Education 1.26.33** importou, abriu e guardou cada mundo separadamente. A primeira personagem ficou visível nos cinco. Em *A viagem da água* abriu-se o diálogo da Bia e o botão **Começar** apresentou o título e o subtítulo **Doze turnos de rega**. Os mundos anteriores e as definições da aplicação foram preservados. A sessão de controlo do ecrã foi libertada.

| Mundo | Primeira personagem no Mac | Botões conferidos em ficheiro | Vídeo | Fotogramas |
|---|---|---:|---:|---:|
| Funchal | Clara, arquivista | 23 | 25,08 s | 627 |
| Água | Bia, guia da nascente | 24 | 24,04 s | 601 |
| Cidade | Mia, organizadora | 23 | 25,08 s | 627 |
| Descobrimentos | Eva, cartógrafa | 22 | 27,48 s | 687 |
| Oficinas | Inês, conselho de turma | 22 | 27,32 s | 683 |

O Mac reconheceu as pistas de vídeo e som e as durações dos cinco MP4 iniciais. Foram verificados os cinco guias de duas páginas, as cinco páginas A4 dos cartões e os 21 ficheiros referenciados na versão inicial da galeria portátil. A duração integral do vídeo e do áudio foi verificada por descodificação no Ubuntu.

**Por testar no cliente** ficam os percursos completos, os restantes botões, a evolução da água ao atualizar blocos, as permissões de uma conta de aluno nas zonas de construção e o trabalho em multijogador. A visibilidade à distância depende do equipamento. A abertura dos mundos não comprova todas as interações. As introduções curtas usam as maquetas, com câmaras e materiais próprios. Os excertos acrescentados nos teasers foram gravados no cliente.

## Verificação inicial no Ubuntu

O [cliente oficial não suporta distribuições Linux](https://edusupport.minecraft.net/hc/en-us/articles/360047556591-System-Requirements). Aqui a verificação foi feita sobre as edições publicadas, em Ubuntu 26.04.1 LTS, com Python 3.11.

- [Teste dos mundos](testar.py). A leitura independente reconstruiu 2 000 chunks de cinco volumes de 320 × 320 × 384. As 196 608 000 posições, incluindo ar, e os mapas de altura correspondem aos projetos. A comparação dos estados de 76 tipos de bloco com a [listagem Bedrock 1.26.30 de Prismarine](https://raw.githubusercontent.com/PrismarineJS/minecraft-data/master/data/bedrock/1.26.30/blockStates.json) não encontrou divergências.
- **Personagens e deslocação.** Os registos das 25 entidades coincidem com os diálogos e as ações dos 114 botões. Há um caminho de diálogo de ida e volta entre cada par de guias do mesmo mundo. As personagens e os destinos têm apoio e espaço livre. A pesquisa de percursos admite uma coluna de dois blocos, um desnível de um bloco e movimentos ortogonais. Na viagem marítima há três zonas separadas, o navio e as duas ilhas. Nos outros mundos o teste ligou os cinco destinos a pé.
- **Experiências.** O teste confere os dois mosaicos do arquivo, as filas reais de cada poio e as posições das 12 luzes, as duas plantas de 24 quadrados com perímetros de 20 e 22, o vão de seis blocos, o padrão de três peças (azul, azul, amarelo) e os blocos de permissão. Compara os comandos de reposição com o estado inicial e confirma que não atingem as grelhas. Esta leitura não simula a física do motor.
- **Compatibilidade.** Foram conferidos os cinco pares de identificadores dos pacotes, as posições iniciais e a ausência de registos de jogador. A reconstrução em pastas temporárias, por mundo e em conjunto, reproduziu a geometria, as entidades e os ficheiros externos ao LevelDB. A ordem de registo dos tipos de bloco pode mudar os índices internos das paletas. Nos subvolumes com bytes diferentes, a descodificação voltou a dar exatamente os mesmos blocos. Os metadados do ZIP também podem variar. Os [testes do farol](../pargo-costa/verificar.py) e os [seis testes do protótipo](../../ferramentas/verificar.py) também passaram.
- [Teste dos filmes](validar_filmes.py). Foram descodificados 3 225 fotogramas H.264, 1280 × 720, a 25 imagens por segundo, e o som AAC estéreo a 44,1 kHz. Os tempos mantêm uma cadência regular, o som e a imagem diferem menos de 80 ms na duração, as 41 legendas estão por ordem e recompõem as cinco narrações. Foram observadas amostras dos planos e corrigidas duas trajetórias de câmara durante a produção.
- **Distribuição.** O [gerador da galeria](galeria.py) verifica a integridade de cada ficheiro local e do ZIP portátil. Num ensaio de DOM com jsdom, o índice do projeto e a galeria extraída do ZIP alternaram entre as cinco atividades, selecionando em cada uma o filme, a capa e os documentos correspondentes. A pausa dos filmes ocultos foi testada com um substituto do leitor multimédia. A leitura dos PDF verificou 15 páginas no conjunto e as ligações às fontes.

## Identificar os originais ensaiados

SHA-256 dos ficheiros de importação. Uma cópia que o Minecraft já tenha guardado terá dados próprios.

| Ficheiro | SHA-256 |
|---|---|
| [funchal.mcworld](funchal/funchal.mcworld) | `54e58df209de2bc9371a9d0ac339b5b5abfa0b36cd5e01fff482b4b115d9bb72` |
| [agua.mcworld](agua/agua.mcworld) | `22f8da94801698667abb104956d5eab3fb45dd2457dd01ad982ebab36f9e4efa` |
| [cidade.mcworld](cidade/cidade.mcworld) | `b319f7ef7ceed761635dfd0ff550d6394dbaefec79fdd5672a8bc2ebb2dc370f` |
| [viagem.mcworld](viagem/viagem.mcworld) | `f85e12d887472eed025abe3e6e1af0810603791ab29093efd338832c690893f0` |
| [oficinas.mcworld](oficinas/oficinas.mcworld) | `9dec131b6c651b64f0bc6023615c76a1045302bdd954646ad77e7987a0b7ade9` |
