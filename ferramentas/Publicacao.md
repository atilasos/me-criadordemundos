# Preparar a coleção para descarga

Para jogar, use a [tabela dos seis mundos](../README.md#escolha-um-mundo). Estas instruções destinam-se a quem mantém a coleção.

A [ficha de publicação](../materiais/youtube/teasers.json) liga cada vídeo ao original de jogo em `world` e à cópia pública em `download`. As duas pastas de origem são [ilhas](../materiais/ilhas/README.md) e [pargo-costa](../materiais/pargo-costa/README.md). O estúdio de filmagem e o protótipo plano ficam fora do pacote escolar.

## Preparação local

Use o [ambiente Python da coleção](../materiais/ilhas/README.md#reconstruir-e-verificar). Na raiz do projeto, execute os comandos seguintes.

```sh
(cd materiais/ilhas && python -B testar.py)
(cd materiais/pargo-costa && python -B verificar.py)
python -B ferramentas/publicacao.py
(cd entregas/publicacao && sha256sum -c SHA256SUMS.txt)
```

O [programa](publicacao.py) prepara em `entregas/publicacao/` seis ficheiros de jogo, duas folhas A4, o ZIP de sala de aula e as somas SHA-256. Uma folha abre os vídeos no canal escolar e a outra descarrega os mundos. Ambas vão também dentro do ZIP. Os originais de jogo ficam intactos. A geração é local e não altera o GitHub nem o YouTube.

## Publicar uma nova edição

1. Escolha uma nova versão para a coleção e atualize as ligações da ficha, das descrições e da página inicial em conjunto. Preserve as versões anteriores para manter válidos os QR já impressos. Se só mudar o canal, mantenha os endereços dos mundos e atualize as ligações dos vídeos e das folhas. Execute `python -B materiais/youtube/cartaz.py` para atualizar a cópia da folha dos vídeos no repositório.
2. Confira a autoria, os [créditos](../CREDITOS.md), as fichas e a versão do jogo usada no ensaio. Se o conteúdo dos mundos mudou, teste a importação no Minecraft Education.
3. Gere os ficheiros. Na versão correspondente do GitHub, anexe apenas os ficheiros enumerados em `SHA256SUMS.txt` e o próprio ficheiro de somas.
4. Descarregue cada ficheiro sem autenticação e compare as somas. Abra a folha A4 e confirme que cada QR aponta para o mundo da imagem. Só depois atualize as descrições nos vídeos existentes.
