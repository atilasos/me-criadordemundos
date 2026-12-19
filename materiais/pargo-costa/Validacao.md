# Registo de testes · Da arriba ao Atlântico

[Mundo 2.2.0](Ponta-do-Pargo.mcworld) · [Guião de 50 minutos](README.md) · [Método de construção](Modelo.md)

## Ficheiro entregue

- Nome no jogo **Ponta do Pargo 2.2 | A luz na noite**
- Base de compatibilidade **Minecraft Education 1.26.33 para macOS**
- Tamanho de 3 280 443 bytes
- SHA-256 `6946fa97c351875070aa3877990addc6c549d1d0fba588659ff9f55648835fb3`

## Verificações locais de 19 de dezembro de 2026

O programa [verificar.py](verificar.py) abre uma cópia temporária do arquivo, lê o LevelDB, descodifica a paleta e recompõe cada subvolume. Confirma igualmente a correspondência entre as ações das personagens e os ficheiros de diálogo.

| Verificação | Resultado local |
|---|---|
| Integridade | ZIP válido, cabeçalho de mundo, pacote de comportamento e manifesto coerentes. Sem registos de jogador. |
| Geometria | 2 304 chunks e 14 744 subchunks. As 226 492 416 posições da malha, incluindo ar, coincidem com o volume gerado. Os mapas de altura correspondem ao topo de cada coluna. |
| Blocos | Os identificadores e estados dos 73 tipos de bloco, incluindo o ar, foram comparados com a [listagem de estados de blocos Bedrock do projeto Prismarine](https://raw.githubusercontent.com/PrismarineJS/minecraft-data/master/data/bedrock/1.26.30/blockStates.json). As colunas de água foram gravadas como blocos fonte. |
| Guias | Cinco entidades com identificadores próprios. O índice de cada uma aponta para o chunk da sua posição. As ações dos 23 botões coincidem com os diálogos incorporados. |
| Caminhos | O teste encontrou ligações a pé entre praça, miradouro, oficina, pátio, torre, terraço e túnel. Os destinos de teletransporte têm apoio e espaço livre. O convés e o Tomás estão ligados entre si. |
| O que se vê | Há linha de visão geométrica entre os olhos de quem chega ao convés e a vidraça e a cúpula vermelha. Do patamar de observação, a linha até à luz do barco passa acima da proteção de vidro. O teste não simula a neblina do cliente. |
| Oficina | Os centros das 24 peças dos dois modelos têm linha de visão a partir do patamar. Os modelos de 4 × 3 e 6 × 2, as duas grelhas de 8 × 6 e os 96 blocos de permissão foram encontrados nas posições previstas. |
| Luz | O teste interpreta os comandos programados durante três ciclos de 400 passos, verifica os instantes dos clarões e das pausas e aplica as mudanças aos blocos. Confirma 33 blocos luminosos nos clarões, zero na ótica durante as pausas e a reposição exata da lanterna diurna. |
| Repetição | Numa pasta separada, a amostragem do GeoTIFF e do WMS reproduziu a grelha. Uma segunda construção produziu as mesmas chaves e valores no LevelDB e os mesmos ficheiros de conteúdo fora da base de dados. |
| Materiais | O caderno A4 tem três páginas. O guia A4 tem duas páginas com mapa, vistas e soluções. A vigia noturna ocupa uma página. As páginas foram inspecionadas depois de gerar os PDF. |

O cálculo dos percursos aproxima o jogador por uma coluna com dois blocos livres e admite desníveis de um bloco. As vistas em JPEG são projeções da geometria com cores próprias. A colisão fina, a iluminação do cliente, o carregamento a distância e a interação dos alunos exigem ensaio no jogo.

## Ensaio no Mac mini


### Versão 2.0 · Percurso completo

O Mac recebeu o mundo de 3 277 780 bytes com SHA-256 `82750838cec7ade7be6645d7901734da146892024a46e30e9495a6354214552e`. O Minecraft Education abriu-o junto da torre e da Lia, com o pacote de comportamento ativo. A gravação na nuvem estava desligada. O cliente guardou e voltou a abrir o mundo. Os cinco diálogos foram observados. Capturas da versão 2.0 no Mac

- **Praça e barco.** A conversa com a Lia foi aberta por comando. Os botões «Começar» e «No barco» funcionaram. A primeira vista mostrava a lanterna mas deixava o mar quase de fora. A inclinação de −18° foi experimentada no jogo e mostrou oceano, arriba e lanterna em simultâneo.
- **Regresso a terra.** Foi possível passar do barco para o miradouro, seguir para a oficina e chegar ao museu. Na primeira chegada ao miradouro, o vidro coincidia com o barco. Com o desenho do cenário a 41 chunks (656 blocos), havia um limite angular no oceano distante, sem faixa de terra plana visível. A causa não ficou determinada. À entrada da oficina os dois pisos ficavam parcialmente fora do campo de visão.

### Versão 2.1 · Ajustes

A revisão integra a inclinação do barco verificada no cliente. No miradouro sobe-se um bloco e olha-se mais para baixo. Na oficina chega-se a um novo patamar com degraus, a partir do qual se veem os dois pisos e as duas grelhas. Os destinos são definidos nas [falas e ações](roteiro.py). No Mac, a versão 2.1 foi verificada em disco, incluindo os dois PDF, sem abertura no jogo. A versão 2.2 mantém estas três alterações e acrescenta a vigia noturna.

### Versão 2.2 · Sinal luminoso no convés

O Mac mini recebeu o mundo da versão 2.2. O Minecraft Education abriu-o numa pasta própria, com a Lia à entrada e o novo pacote de comportamento ativo. O cenário e as viagens da parte diurna foram mantidos. Os pontos de chegada revistos da oficina e do miradouro foram verificados por geometria, sem repetir no cliente todo o percurso da versão 2.0.

A observação no convés produziu 77 capturas em 28,6 s. O grupo observado teve três clarões, com aproximadamente 3,3 s entre inícios sucessivos. O início do grupo seguinte ocorreu cerca de 20 s depois do primeiro. O ponto luminoso branco distinguiu-se no alto do rochedo. O jogo não mostrou um feixe de luz a atravessar o oceano. As capturas demonstram a visibilidade e a cadência geral. A duração exata de 0,5 s de cada clarão vem da programação e da [característica indicada pela Direção de Faróis](https://www.amn.pt/DF/Paginas/FaroldaPontadoPargo.aspx).

As contas de alunos, a interação direta com o botão direito e o trabalho com vários jogadores em simultâneo continuam por verificar. A mudança entre noite e dia afeta todos os participantes da mesma sessão. O alcance visual pode variar noutros computadores.

O comando de diálogo abriu a conversa com a Lia e o botão **Barco à noite** levou ao convés. A reposição do dia e o regresso à Lia foram confirmados. O jogo ficou em pausa. A sessão de controlo do ecrã foi libertada e o Mac confirmou zero sessões ativas.

[Captura durante o clarão](ensaio/clarao.png) · [Captura durante a pausa](ensaio/pausa.png) · Regresso ao dia no Mac mini

Os dois PNG noturnos são capturas do jogo no Mac, transferidas sem alterações. A ficha e a simulação de sala usam separadamente as vistas calculadas da maqueta. As três fichas PDF e a simulação com as imagens incorporadas foram guardadas na pasta da atividade no Mac.

## Filmagem do teaser

A [introdução](introducao.mp4) tem cinco planos calculados sobre os blocos da paisagem com a [câmara 3D](atlantico.py). Aos 18,20 s, o [teaser](teaser.mp4) passa para sete planos em primeira pessoa gravados no Minecraft Education no Mac mini. A aproximação à Lia, o percurso junto à torre, a procura do barco, os primeiros blocos da varanda e a observação da luz foram programados numa cópia de filmagem. A gravação inclui apenas a janela do jogo, sem áudio. A voz da Lia é a Beatriz da ElevenLabs. A música, o mar, os passos e a colocação dos blocos foram sonorizados na montagem.

O estúdio conserva os ficheiros da base de dados e as funções da lanterna da versão 2.2. A filmagem terminou no título «Fim». O ficheiro da turma manteve o SHA-256 registado acima. O original de trabalho, com 2 128 fotogramas a 30 fps em 1920 × 1080, fica fora da distribuição.

Nos dois planos noturnos, a montagem conserva a velocidade do jogo, aproxima a imagem e clareia as sombras. A luz vem do próprio jogo. A passagem do convés para junto da torre liga observações distintas. Os clarões começam aos 38,84 e 42,16 s no MP4. O intervalo de 3,32 s corresponde à separação curta da atividade com a precisão de um fotograma. O filme termina antes de mostrar um ciclo completo.

O [teste dos filmes](validar_filme.py) descodifica a imagem e o som, compara os primeiros 455 fotogramas com os da introdução e verifica a ordem das 14 legendas, o movimento nos planos e os dois clarões. O resultado tem 1 126 fotogramas, 45,04 s, vídeo H.264 a 1280 × 720 e 25 fps e áudio AAC estéreo a 44,1 kHz.

### Refazer os filmes

Usar o [ambiente Python da coleção](../ilhas/README.md#reconstruir-e-verificar) e executar nesta pasta. A locução já está incluída. A primeira linha gera apenas uma cópia para filmar.

```sh
python rodar.py Estudio-Pargo.mcworld
python filme.py
python filme.py ../../entregas/rodagem/farol.mp4 cortes.json
python validar_filme.py
```

Para fazer uma nova gravação, importar a cópia **Pargo | Estúdio de filmagem**, selecionar o primeiro espaço da barra e executar `/function rodar` em sessão individual. O percurso altera esse espaço, a posição, a hora e três peças da grelha. Há 5,5 segundos de preparação e sete planos de oito segundos. Usar `/function parar` para interromper. Na terceira linha, indicar o novo vídeo e adaptar numa cópia de [cortes.json](cortes.json) os tempos em segundos e os recortes na ordem largura, altura, margem esquerda e margem superior. O teste de luz pressupõe a lanterna no centro superior do enquadramento.
