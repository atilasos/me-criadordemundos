# Madeira em blocos · Seis aventuras no Minecraft Education

[Folha A4 para ver os vídeos](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.1/Madeira-YouTube.pdf) · [Folha A4 para descarregar os mundos](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.1/Madeira-Mundos.pdf) · [Canal escolar de Igor Almeida](https://www.youtube.com/@igoralmeida6897/videos)

Na primeira folha, cada imagem e cada código QR abrem o respetivo vídeo. Na segunda, descarregam o mundo correspondente. Os seis teasers incluem voz em português europeu, legendas e uma visita em primeira pessoa a uma cópia do mundo.

| Ver no YouTube | Miniatura | Importar a atividade |
|---|---|---|
| [Farol da Ponta do Pargo](https://youtu.be/h-cm1OzmdzA) | [Farol na noite](miniaturas/farol.png) | [A luz na noite](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.0/Ponta-do-Pargo.mcworld) |
| [O Funchal de outros tempos](https://youtu.be/VzFcABplEj8) | [Mistério no Funchal](miniaturas/funchal.png) | [Arquivo](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.0/O-Funchal-de-outros-tempos.mcworld) |
| [A viagem da água](https://youtu.be/PV1pltfUFXc) | [Onde está a água?](miniaturas/agua.png) | [Levada](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.0/A-viagem-da-agua.mcworld) |
| [A cidade matemática](https://youtu.be/SImNM90v_8c) | [Só tens 10 €!](miniaturas/cidade.png) | [Mercado](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.0/A-cidade-matematica.mcworld) |
| [A Madeira dos Descobrimentos](https://youtu.be/L3g_yotgbDQ) | [Rumo à Madeira!](miniaturas/viagem.png) | [Duas ilhas](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.0/A-Madeira-dos-Descobrimentos.mcworld) |
| [A casa das oficinas](https://youtu.be/5VG_uPiq6hU) | [O que vais criar?](miniaturas/oficinas.png) | [Oficinas](https://github.com/atilasos/me-criadordemundos/releases/download/v1.0.0/A-casa-das-oficinas.mcworld) |

## Publicação no YouTube Studio

A [ficha da publicação](teasers.json) identifica o canal, os vídeos, os títulos, as descrições e os endereços públicos. Os caminhos dos vídeos são relativos a `materiais/`. Cada miniatura corresponde ao identificador do vídeo na ficha. Estes seis filmes estão publicados no canal escolar **@igoralmeida6897**. As folhas anteriores da [primeira edição](https://github.com/atilasos/me-criadordemundos/releases/tag/v1.0.0) conservam os endereços originais. Para alterar a descrição ou a miniatura de um deles, editar o vídeo existente no [Studio do canal](https://studio.youtube.com/channel/UCIrVEWJXqeHsGtPQarhPdxw/videos/upload) para preservar o endereço e o código QR.

Cada descrição começa com a ligação direta para o mundo. O [YouTube requer funcionalidades avançadas](https://support.google.com/youtube/answer/13748639?hl=pt-PT) para ativar ligações externas clicáveis. Se o endereço aparecer cortado, expanda a descrição, copie a linha `github.com/atilasos/me-criadordemundos` para o navegador e escolha o título indicado na tabela. No Minecraft Education, use **Jogar → Importar**.

A [preparação das descargas](../../ferramentas/Publicacao.md) também gera a folha A4 dos mundos. As alterações à ficha local não modificam automaticamente o canal.

## Recriar as miniaturas e a folha

Usar o [ambiente Python da coleção](../ilhas/README.md#reconstruir-e-verificar). Na pasta deste documento, executar os comandos pela ordem indicada. Para gerar só uma miniatura, indicar o identificador a seguir a `miniaturas.py`.

```sh
python miniaturas.py
python cartaz.py
```

O [gerador das cenas](cenarios.py) usa os mesmos blocos dos mundos e uma luz própria para as capas. As [miniaturas](miniaturas.py) têm 1280 × 720 píxeis. A [folha A4](cartaz.py) lê as ligações da ficha e gera os códigos QR localmente. Os dois programas funcionam sem acesso ao canal.

As fontes latinas [Bungee](tipos/bungee-LICENSE.txt) e [Barlow Condensed](tipos/barlow-condensed-LICENSE.txt) provêm do Fontsource 5.3.1, nos pesos 400 e 900, respetivamente. Os ficheiros TTF foram descomprimidos dos WOFF com FontTools.
