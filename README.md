<img src="assets/icon.svg" width="64" height="64" alt="">

# ME-criadordemundos

Oficina de mundos educativos em português europeu para Minecraft Education. A pesquisa parte de exemplos publicados, documentação técnica, Sebenta e Aprendizagens Essenciais.

## Ponta do Pargo 2.2 · A luz na noite

**[Mundo para Minecraft Education](materiais/pargo-costa/Ponta-do-Pargo.mcworld)** · **[Vigia noturna](materiais/pargo-costa/Vigia-noturna.pdf)** · **[Guia com mapa e soluções](materiais/pargo-costa/Guia-de-visita.pdf)** · **[Caderno dos alunos](materiais/pargo-costa/Caderno-de-campo.pdf)** · **[Resultados dos testes](materiais/pargo-costa/Validacao.md)**

![Maqueta do farol, da praça e da costa da Madeira](materiais/pargo-costa/farol.jpg)

No Mac mini, abrir o mundo **Ponta do Pargo 2.2 | A luz na noite**. Noutro dispositivo, importar o ficheiro `.mcworld` com o Minecraft Education. Para comparar a vista do convés de dia e de noite, escolher **Barco à noite** na Lia e **De dia** no Tomás. O [guião da aula](materiais/pargo-costa/README.md) inclui o ritmo do farol e uma [simulação para projetar](materiais/pargo-costa/Vigia.html). O relevo foi construído a partir de [dados geográficos regionais e fotografias do local](materiais/pargo-costa/Modelo.md). Os alunos observam a arriba do barco, procuram o barco do miradouro e propõem uma varanda para o museu. A investigação liga a altitude da luz à paisagem e a área da varanda ao comprimento da grade.

## Criar uma atividade

| Ponto de partida | Ficheiro |
|---|---|
| Conhecer os modelos publicados e escolher uma aprendizagem | [Pesquisa e exemplos](investigacao/Mundos-educativos.md) |
| Configurar o mundo, NPCs, introduções, permissões e recolha de trabalhos | [Oficina técnica](investigacao/Oficina.md) |
| Planear outro monumento, investigação ou projeto de turma | [Ficha de conceção para copiar](investigacao/Modelo.md) |
| Usar a atividade com a turma | [Guião de 50 minutos e soluções](materiais/pargo-costa/README.md) |

## Protótipo inicial em terreno plano · A varanda do farol

[Guia do docente em PDF](Guia-do-docente.pdf) · [Caderno original](materiais/pargo/Caderno-de-campo.pdf) · [Ensaio original no Mac mini](materiais/pargo/Validacao.md)

No Mac mini, o primeiro exemplo chama-se «Ensaio Farol 7Q5». A construção e a introdução da Lia foram testadas na versão 1.26.33. A cópia original em Descargas no Mac foi preparada a partir do mundo guardado porque a exportação nativa bloqueou.

Inspirado na Ponta do Pargo, na Madeira. Uma encomenda fictícia liga a leitura da paisagem ao cálculo da área do retângulo. O 4.º ano é uma opção de demonstração. Há uma adaptação para o 3.º.

O [pacote de comportamento](materiais/pargo/Varanda-do-Farol.mcpack) destina-se ao professor. **Usar apenas num mundo plano novo e vazio.** Depois da importação, ativar o pacote nesse mundo e seguir o [guião de montagem](materiais/pargo/Guiao.md#antes-da-aula). A preparação substitui blocos e altera o ponto de nascimento. Consultar o registo de validação antes de distribuir.

Para adaptar, começar pelo [texto das personagens](materiais/pargo/pack/dialogue/scene.json) e pela [geometria](materiais/pargo/pack/functions/pargo/paisagem.mcfunction). Manter o manifesto na raiz do pacote. Atualizar a versão do cabeçalho e do módulo ao publicar uma revisão. Recriar e verificar o arquivo com os dois comandos seguintes.

```sh
python3 -B ferramentas/empacotar.py
python3 -B ferramentas/verificar.py
```

A validação em Python verifica o conteúdo do pacote. A verificação como aluno e a reimportação do mundo em Minecraft Education são etapas próprias.
