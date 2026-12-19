# Madeira em blocos · Seis aventuras no Minecraft Education

[Imprimir ou projetar a folha com códigos QR](Madeira-YouTube.pdf) · [Canal de Igor Almeida](https://www.youtube.com/@profig0r/videos)

Cada imagem e cada código QR da folha abrem o respetivo vídeo. Os seis teasers incluem voz em português europeu, legendas e uma visita em primeira pessoa a uma cópia do mundo.

| Ver no YouTube | Miniatura | Importar a atividade |
|---|---|---|
| [Farol da Ponta do Pargo](https://youtu.be/ecHHdSjegZw) | [Farol na noite](miniaturas/farol.png) | [A luz na noite](../pargo-costa/Ponta-do-Pargo.mcworld) |
| [O Funchal de outros tempos](https://youtu.be/SrXzAiGXmQQ) | [Mistério no Funchal](miniaturas/funchal.png) | [Arquivo](../ilhas/funchal/funchal.mcworld) |
| [A viagem da água](https://youtu.be/4632WIVrc34) | [Onde está a água?](miniaturas/agua.png) | [Levada](../ilhas/agua/agua.mcworld) |
| [A cidade matemática](https://youtu.be/TW_oEpBJpLE) | [Só tens 10 €!](miniaturas/cidade.png) | [Mercado](../ilhas/cidade/cidade.mcworld) |
| [A Madeira dos Descobrimentos](https://youtu.be/oXiTariaBDE) | [Rumo à Madeira!](miniaturas/viagem.png) | [Duas ilhas](../ilhas/viagem/viagem.mcworld) |
| [A casa das oficinas](https://youtu.be/HAADzHVrnpc) | [O que vais criar?](miniaturas/oficinas.png) | [Oficinas](../ilhas/oficinas/oficinas.mcworld) |

## Publicação no YouTube Studio

A [ficha da publicação](teasers.json) identifica o canal, os vídeos, os títulos, as descrições e os endereços públicos. Os caminhos dos vídeos são relativos a `materiais/`. Cada miniatura corresponde ao identificador do vídeo na ficha. Estes seis filmes estão publicados. Para alterar a descrição ou a miniatura de um deles, editar o vídeo existente no [Studio do canal](https://studio.youtube.com/channel/UC0EE10y6L_g8X1MyU_8Qwsw/videos/upload) para preservar o endereço e o código QR.

O acesso usa a sessão Google do perfil predefinido do navegador T3. Pode ser necessário voltar a validar a identidade na Google. O projeto não guarda credenciais. As opções da ficha registam a decisão tomada para estes seis vídeos. A publicação de outros filmes depende da instrução do titular do canal.

## Recriar as miniaturas e a folha

Usar o [ambiente Python da coleção](../ilhas/README.md#reconstruir-e-verificar). Na pasta deste documento, executar os comandos pela ordem indicada. Para gerar só uma miniatura, indicar o identificador a seguir a `miniaturas.py`.

```sh
python miniaturas.py
python cartaz.py
```

O [gerador das cenas](cenarios.py) usa os mesmos blocos dos mundos e uma luz própria para as capas. As [miniaturas](miniaturas.py) têm 1280 × 720 píxeis. A [folha A4](cartaz.py) lê as ligações da ficha e gera os códigos QR localmente. Os dois programas funcionam sem acesso ao canal.

As fontes latinas [Bungee](tipos/bungee-LICENSE.txt) e [Barlow Condensed](tipos/barlow-condensed-LICENSE.txt) provêm do Fontsource 5.3.1, nos pesos 400 e 900, respetivamente. Os ficheiros TTF foram descomprimidos dos WOFF com FontTools.
