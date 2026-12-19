# Madeira · Filmar uma visita

[Estúdio para o professor](Estudio.mcworld) · [Guião de utilização com a turma](README.md) · [Galeria local](index.html)

## O que se pode mostrar sem dar a resposta

Os cinco filmes individuais começam com a introdução completa. A seguir, a câmara passa para a perspetiva de quem explora. As frases curtas deixam tempo para olhar, antecipar o movimento seguinte e fazer uma previsão. Para parar antes da primeira ação, use os tempos indicados.

| Atividade | Pausa | Quatro momentos | Pergunta para a conversa |
|---|---:|---|---|
| [Funchal](funchal/teaser.mp4) | 25,08 s | Ponte, portal, muralha e pista em blocos | Que pormenor escolherias para identificar o edifício? |
| [Água](agua/teaser.mp4) | 24,04 s | Túnel, comporta, poios e tanque | Que informação precisas de recolher antes de repartir a água? |
| [Cidade](cidade/teaser.mp4) | 25,08 s | Chegada ao mercado, compras, jardim e grelha | Como mostrarias a tua escolha a um colega? |
| [Descobrimentos](viagem/teaser.mp4) | 27,48 s | Carta, desembarque, roda do engenho e símbolo | O que fica por contar num mapa? |
| [Oficinas](oficinas/teaser.mp4) | 27,32 s | Escolha, primeiros blocos da ponte, chave e palco | Quem poderia ajudar-te a rever a tua primeira tentativa? |

Para decidir em conjunto, projete [o filme dos cinco mundos](Cinco-mundos.mp4). Dê dez segundos para pensar. Cada aluno completa «Escolho… porque quero descobrir…». Registe as perguntas e voltem a elas no fim da aula.

## Voltar a executar os planos

O [estúdio](Estudio.mcworld) destina-se a uma sessão individual de filmagem. Importe-o no Minecraft Education e confirme que entrou em **Madeira | Estúdio de filmagem**. Esta cópia junta os cenários em cinco regiões separadas. A ação decorre com comandos programados. Os guias ficam sem diálogos para impedir que surjam respostas no ecrã.

1. Deixe o terreno carregar e selecione o primeiro espaço da barra de inventário. O percurso substitui o objeto desse espaço e move o jogador. Para as aulas, use sempre os mundos individuais.
2. Execute `/function rodar` no chat. Há cerca de 5,5 segundos de preparação. A visita percorre quatro planos por mundo. A duração prevista é de cerca de dois minutos e meio a 20 passos de jogo por segundo.
3. Para começar diretamente num mundo use `/function funchal`, `/function agua`, `/function cidade`, `/function viagem` ou `/function oficinas`. O percurso continua para os mundos seguintes. Use `/function parar` para interromper.
4. Ao gravar para a turma, selecione apenas a janela do jogo. Deixe de fora o microfone, os menus, as contas e o chat de comandos. O início de cada sequência dá tempo ao cliente para carregar os blocos.

A comporta é acionada por comandos que alteram o trecho local do canal. Na banca, muda o objeto da mão. Nas grelhas são colocadas só as primeiras peças. As construções ficam incompletas e o percurso não mostra datas, o resultado da distribuição da água, o troco ou as respostas dos diálogos.

## Refazer os vídeos

O [gerador do estúdio](rodagem.py) parte das cópias publicadas. O [teste do estúdio](validar_estudio.py) compara os blocos com cada projeto, verifica as funções, procura obstáculos em cada posição e confirma que a construção decorre nas áreas de trabalho. Para gerar outra cópia, execute os comandos seguintes a partir desta pasta, no [ambiente Python do projeto](README.md#reconstruir-e-verificar).

```sh
python -B rodagem.py Nova-rodagem.mcworld
python -B validar_estudio.py Nova-rodagem.mcworld
```

O filme bruto é material de trabalho e fica fora da distribuição. A cópia local de produção está em `entregas/rodagem/gravacao.mp4`, a partir da raiz do projeto. Noutro computador, use a sua própria gravação. Para montar uma nova gravação, faça uma cópia de [cortes.json](cortes.json). O campo `janela` usa a ordem largura, altura, margem esquerda e margem superior do filtro de recorte do FFmpeg. Use uma cadeia vazia para uma janela já em 16 por 9 e sem moldura. Cada par de números delimita um intervalo em segundos no original. A retoma opcional identifica em que fotograma se salta para um segundo intervalo da mesma cena. O campo `sons` assinala o instante de cada ação na gravação, por plano, começando no plano zero.

```sh
python -B teaser.py ../../entregas/rodagem/gravacao.mp4 cortes.json
python -B turma.py ../../entregas/rodagem/gravacao.mp4 cortes.json
python -B validar_teasers.py
python -B galeria.py
```

A montagem individual copia a imagem da introdução sem nova compressão, acrescenta os excertos legendados e mistura a nova banda sonora em estéreo. Os [sons dos passos, da água e das ações](som_teaser.py) são sintetizados na edição. Cada pasta inclui a locução adicional, as frases e os tempos das palavras. A gravação das vozes usa a Beatriz e o George Goodriver, em português europeu, com ElevenLabs. A nova montagem reutiliza os ficheiros locais e dispensa credenciais.
