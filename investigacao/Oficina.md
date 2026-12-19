# Oficina de construção no Minecraft Education

**Referência para o docente · 19 de dezembro de 2026**

Usar um mundo novo para os ensaios. Os exemplos da documentação **Education** descrevem a edição escolar. Os exemplos **Creator** usam a referência técnica de Bedrock e precisam de verificação na versão Education instalada. Consultar o [registo do Mac mini](../materiais/pargo/Validacao.md) antes de preparar a turma.

## 1. Escolher o formato

| Entrega | Como se usa | Quando escolher |
|---|---|---|
| Mundo `.mcworld` | Importar para criar uma cópia jogável, com os dados do mundo e os pacotes que tenham sido incorporados | Distribuição aos alunos, depois de reimportar e testar noutro perfil |
| Modelo `.mctemplate` | Criar mundos a partir da mesma base | Visitas que se repetem em várias turmas |
| Pacote `.mcpack` | Importar e ativar nas definições do mundo. Pode ser de comportamento ou de recursos | Reutilizar funções e diálogos ou adicionar sons e texturas |
| Conjunto `.mcaddon` | Distribuir pacotes relacionados | Uma atividade em que mecânicas e recursos dependem uns dos outros |
| Projeto MakeCode | Abrir o Code Builder com **C**, importar ou escrever o projeto e executá-lo | Construções programáveis, padrões, repetição e depuração pelos alunos |

O [guia de add-ons do Minecraft Education, pp. 2–5](https://education.minecraft.net/content/dam/education-edition/learning-experiences/add-ons/Teachers%20Guide%20to%20Add-Ons.pdf) descreve estes formatos e a ativação dos pacotes. A base tecnológica é Bedrock. Um mod Java, um plugin de servidor Java ou um mapa Java não constituem uma entrega direta para a escola. Mesmo um pacote Bedrock deve ser ensaiado. Uma pasta só com funções não contém o estado de um mundo.

Guardar o [projeto MakeCode separadamente](https://edusupport.minecraft.net/hc/en-us/articles/360046777911-Managing-Projects-in-Code-Builder-for-MakeCode). As construções já executadas ficam no mundo, mas o código em cache pode perder-se. As [notas de versão](https://edusupport.minecraft.net/hc/en-us/articles/360047556451-Minecraft-Education-Change-Log) registam a retirada dos antigos Python Notebooks e a transição da numeração 1.21 para 26.x. Não escolher tutoriais antigos por semelhança do número.

## 2. Preparar o espaço e os perfis

1. **Criar.** Para um monumento, começar em plano, modo Criativo, dificuldade Pacífica e comandos permitidos. Em **Sala de aula**, ponderar dia permanente, tempo limpo, dano entre jogadores desligado, objetos destrutivos desligados e geração natural de criaturas desligada. Ativar Code Builder só quando fizer parte da atividade. [Opções da sala](https://edusupport.minecraft.net/hc/en-us/articles/360061369132-Classroom-Settings)
2. **Marcar.** Mostrar coordenadas, colocar uma peça distintiva no chão e anotar X, Y, Z dos pés. X crescente é leste, Z crescente é sul, Y é altura. `~` usa a posição de execução. Os extremos de `fill` são inclusivos. De `~2` a `~5` há quatro blocos. Guardar as coordenadas da entrada e evitar nascer dentro da parede.
3. **Construir.** Começar pelo contorno e testar a passagem com dois blocos livres em altura. Usar `/fill` para superfícies e `/clone` para repetir módulos. No chat, experimentar numa cópia vazia. As coordenadas relativas de um bloco de comandos partem do próprio bloco. [Comandos de construção](https://learn.microsoft.com/en-us/minecraft/creator/documents/commandspopularcommands?view=minecraft-bedrock-stable) · [fill](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/fill?view=minecraft-bedrock-stable)
4. **Proteger.** `Deny` impede construir e destruir acima da coluna. `Allow` delimita as colunas de construção num mundo imutável. `Border` bloqueia a passagem verticalmente, incluindo por baixo e por cima. Submergir no terreno quando convém ocultar a marcação. Portas, arcas e alavancas podem continuar utilizáveis junto de `Deny`. Testar com alguém sem World Builder. [Blocos especiais](https://edusupport.minecraft.net/hc/en-us/articles/360047116852-Specialty-Blocks-Allow-Deny-Border-Structure)
5. **Distribuir poderes.** Operador para a preparação. Membro sem World Builder para quem vai construir. Visitante para observação, depois de verificar que as interações exigidas funcionam. Num mundo de construção, ativar imutabilidade apenas depois de marcar todas as zonas `Allow` e verificar a colocação e remoção de blocos. [Comandos Education](https://edusupport.minecraft.net/hc/en-us/articles/360047555451-Essential-Commands) · [Permissões](https://edusupport.minecraft.net/hc/en-us/articles/360047117072-Profile-Types-and-Permissions)

Exemplo de bancada. Introduzir uma linha de cada vez no chat. A primeira ativa a capacidade de autoria e as duas seguintes alteram o ponto de chegada do mundo de ensaio.

```mcfunction
/ability @s worldbuilder true
/setworldspawn ~ ~ ~
/gamerule spawnradius 0
/fill ~2 ~ ~2 ~5 ~ ~4 minecraft:gold_block
```

O piso fica um bloco acima do terreno. Experimentar outro material e comparar as dimensões antes de repetir o módulo. Se a regra de nascimento não estiver disponível, aumentar a praça e colocar sinalização visível de todos os lados. [Regras](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/gamerule?view=minecraft-bedrock-stable)

## 3. Criar e testar um NPC à mão

**O NPC é uma personagem com diálogo e ações configuradas.** Uma pergunta, uma pista e uma forma de voltar costumam bastar para uma estação. O nome vê-se à distância, por isso uma sucessão de personagens atrás da mesma parede pode tornar as etiquetas ilegíveis.

1. Com World Builder ativo, procurar o ovo de NPC no inventário criativo e usar no chão. Também se pode experimentar `/summon npc ~ ~ ~3`. Um aldeão comum tem outro comportamento.
2. Clicar com o botão direito na personagem. Escolher nome, aparência disponível e texto. Em **Definições avançadas**, adicionar um comando. Selecionar o botão opcional e escrever uma etiqueta curta. A ajuda Education indica até 12 caracteres. Verificar no cliente quais os eventos de abertura e fecho disponíveis.
3. No chat, testar o efeito com `/title @s title A varanda do farol`. No **botão do NPC**, usar `/title @initiator title A varanda do farol`. O primeiro refere-se a quem executa o comando. No diálogo, o segundo dirige-se a quem interagiu. `@p` pode atingir outro colega que esteja mais perto e `@a` atinge todos. O seletor `@initiator` pertence ao contexto de diálogo.
4. Usar `/ability @s worldbuilder false` e voltar a interagir. `/wb` alterna a capacidade e por isso só se usa conhecendo o estado inicial. Voltar a `true` para editar. A alternância testa a apresentação, mas mantém outros privilégios de uma conta de professor.
5. Pedir a dois jogadores que alternem o clique, com um terceiro mais próximo. Confirmar que só o autor da escolha recebe o efeito. Evitar recompensas ilimitadas por reabrir uma janela. Um botão de pista pode ser repetível.

[Editor oficial de NPCs](https://edusupport.minecraft.net/hc/en-us/articles/360047555651-Adding-Non-Player-Characters-NPCs) · [Guia prático de World Builder](https://education.minecraft.net/lessonsupportfiles/23135609654034184-Minecraft%20Education%20Live%20Lesson%20Series%20World%20Builder%20Mode%20Student%20Guide.pdf) · [Seletores Creator](https://learn.microsoft.com/en-us/minecraft/creator/documents/targetselectors?view=minecraft-bedrock-stable)

**Um tutorial que ensina a jogar.** No [Tutorial II do Visionarium](https://education.minecraft.net/lessonsupportfiles/5120909943857523-Tutorial%20II%20-%20Resumo.pdf), uma personagem recebe o aluno. Três botões e a reconstrução de um edifício assinalam quatro desafios. Cada conclusão muda um indicador cinzento para verde e o conjunto abre a saída. Para uma turma com leitores iniciantes, combinar cor, número e símbolo. Numa sessão partilhada, decidir se a abertura da porta vale para todos ou se cada aluno ainda precisa de demonstrar a sua aprendizagem.

## 4. Construir uma introdução temática

| Momento | O que o jogador encontra | Exemplo |
|---|---|---|
| Chegada | Um ponto de referência reconhecível e uma direção | O caminho claro termina na torre iluminada. |
| Convite | Uma voz com uma necessidade que se compreende numa frase | «O museu quer abrir uma varanda. Só temos 14 metros de grade.» |
| Primeira escolha | Dois objetos que convidam à comparação | «Que piso conseguimos cercar sem sobras? Faz uma previsão.» |
| Recuperação | Uma pista opcional, instrução persistente e caminho de regresso | «Conta as arestas de fora. Se te perderes, volta ao mosaico preto.» |

**Versão sem programação.** Quadro na entrada, NPC e dois objetos. Colocar o enunciado por escrito mesmo quando houver som ou título. O [Leitor Imersivo](https://edusupport.minecraft.net/hc/en-us/articles/360061503031-Accessibility-Features) pode ser acionado pelo ícone ou com a tecla **I** nos contextos suportados. Verificar a leitura no idioma escolhido.

**Versão por escolha.** No NPC, associar ao mesmo botão, pela ordem indicada, os comandos seguintes. Na interface que só aceite um comando por botão, usar apenas o título e deixar o enunciado no diálogo. No [exemplo em JSON](../materiais/pargo/pack/dialogue/scene.json) o botão executa a sequência completa. A missão pode ser relida.

```mcfunction
/title @initiator times 10 65 15
/title @initiator subtitle 14 metros para quatro lados
/title @initiator title A varanda do farol
```

**Versão automática opcional, sem interferir com quem já entrou.** Em laboratório, colocar um bloco de comandos de repetição e três em cadeia, com as setas na mesma direção. Todos incondicionais e sempre ativos. A primeira linha vai no primeiro bloco. As restantes seguem a ordem da cadeia. Cada bloco executa a partir das coordenadas **absolutas da entrada**. Exemplo para uma entrada nos pés em `100 65 200`. Substituir estes três valores nas quatro linhas. Instalar a cadeia junto da chegada, num local protegido e carregado.

```mcfunction
execute positioned 100 65 200 run title @a[r=5,tag=!viu_inicio] times 10 65 15
execute positioned 100 65 200 run title @a[r=5,tag=!viu_inicio] subtitle Procura a faroleira
execute positioned 100 65 200 run title @a[r=5,tag=!viu_inicio] title A varanda do farol
execute positioned 100 65 200 run tag @a[r=5,tag=!viu_inicio] add viu_inicio
```

Validar as três mensagens antes de ligar o último bloco. A etiqueta é individual. Para repetir o ensaio, sair do raio, executar `/tag @s remove viu_inicio` e voltar. Desligar a cadeia se a entrada ficar lenta ou se os títulos se repetirem. Esta opção não vem ativada no protótipo. [Blocos de comandos](https://learn.microsoft.com/en-us/minecraft/creator/documents/commandblocks?view=minecraft-bedrock-stable) · [execute](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/execute?view=minecraft-bedrock-stable) · [title](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/title?view=minecraft-bedrock-stable) · [tag](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/tag?view=minecraft-bedrock-stable)

**O comando de câmara controla o ponto de vista. O item Câmara tira fotografias.** Para uma abertura cinematográfica, testar `/camera` num mundo descartável e preparar `/camera @s clear` para retomar o controlo. Evitar movimento obrigatório, escuridão longa e dependência de uma cena que um aluno atrasado pode perder. A [referência da câmara de Bedrock](https://learn.microsoft.com/en-us/minecraft/creator/documents/cameracommandintroduction?view=minecraft-bedrock-stable) não garante disponibilidade na instalação escolar. O protótipo usa um botão.

## 5. Automatizar só as partes que compensa repetir

- **Construção pelos alunos.** No [Code Builder](https://edusupport.minecraft.net/hc/en-us/articles/360047116992-Code-Builder-in-Minecraft-Education), uma função de chat pode receber largura e comprimento. Começar com a [atividade de retângulos](https://minecraft.makecode.com/reference/player/on-chat-command) e a operação [fill](https://minecraft.makecode.com/reference/blocks/fill). Perguntar por que motivo o último índice de uma fila de seis quadrados a começar em zero é cinco.
- **Construção pelo autor.** Um pacote de comportamento tem `manifest.json` na raiz. As [funções](https://learn.microsoft.com/en-us/minecraft/creator/documents/functionsintroduction?view=minecraft-bedrock-stable) ficam em `functions/`, uma instrução por linha, sem barra inicial. O chat chama `/function pargo/preparar`. Uma rotina executada uma vez é suficiente para uma construção estática. Uma rotina por ciclo pode degradar o desempenho ou destruir o trabalho acabado de fazer.
- **Diálogo com ramos.** Guardar as cenas em `dialogue/scene.json`. Cada `scene_tag` identifica texto e botões. Atribuir uma etiqueta ao NPC. `/dialogue change` estabelece a cena para a interação seguinte. `/dialogue open` abre-a de imediato. O NPC deve estar carregado. Ao mudar uma cena só para uma pessoa, incluir o jogador como último argumento de `change`. Sem esse argumento a mudança é comum. [Diálogos Creator](https://learn.microsoft.com/en-us/minecraft/creator/documents/npcdialogue?view=minecraft-bedrock-stable)
- **Exemplo de extensão.** Criar uma cena `pargo_revisao`. No botão da Lia, usar `/dialogue change @e[type=npc,tag=pargo_lia,c=1] pargo_revisao @initiator`. Ao voltar, só esse aluno recebe a nova questão. A cena extra é uma proposta e precisa de ser criada antes do teste.
- **Progresso.** Uma etiqueta pode registar uma visita ou desbloquear uma pista. Não prova que o aluno compreendeu o conceito. Reservar uma explicação, imagem comentada ou defesa oral para essa decisão.

### Como recuperar de uma tentativa falhada
No [Peddy Paper da Flora da Madeira, pp. 3–9](https://education.minecraft.net/lessonsupportfiles/3347955620947952-Peddy%20Paper%20-%20Resumo.pdf), estandartes orientam a procura de 12 espécies. As flores reaparecem se forem perdidas. O aluno leva cada exemplar ao herbário e testa a identificação. Uma colocação correta produz um sinal e um foguete. A errada exige retirar a flor e tentar de novo. O manual descreve o efeito observado e não revela os comandos internos.

Para uma nova estação, prever reposição, uma confirmação visível e uma pista que explique o erro. Num desafio de restauro, por exemplo, se faltar a pedra indicada na planta, pedir que se compare a terceira fila com o documento de referência. Testar também a repetição depois de acertar e o que acontece quando outro grupo já usou o objeto.

## 6. Dar a aula e guardar o trabalho

**Preparação do professor.** Guardar uma cópia original fechada. Exportar a versão de teste em `.mcworld` e voltar a importá-la. Procurar os diálogos, testar uma entrada nova e verificar se os pacotes necessários viajaram com o mundo. Um pacote instalado localmente pode disfarçar uma dependência em falta. Repetir num segundo dispositivo ou perfil limpo antes de distribuir.

**Sessão normal com anfitrião.** Contas da mesma organização Microsoft 365, mesma versão do cliente e código de quatro imagens. A documentação indica até 40 participantes, condicionado pelos recursos da máquina e da rede. Fazer primeiro um ensaio com dois jogadores e depois com um grupo. Quando o anfitrião sai, a sessão termina. Para várias equipas, preparar pelo menos uma oficina por grupo ou dar uma cópia por par. [Configuração multijogador](https://edusupport.minecraft.net/hc/en-us/articles/360047555531-How-To-Set-Up-A-Multiplayer-Game)

**Servidor dedicado.** A ajuda antiga sobre alojamento contém uma passagem desatualizada que exclui servidores. A [FAQ atual](https://edusupport.minecraft.net/hc/en-us/articles/360047117692-FAQ-Game-Features) e o [histórico de versões](https://edusupport.minecraft.net/hc/en-us/articles/360047556451-Minecraft-Education-Change-Log) já distinguem servidor dedicado e sessão com anfitrião. A opção entre organizações depende da configuração do servidor. O projeto do farol dispensa essa infraestrutura.

**Evidência.** Com Câmara, fotografar de cima e de lado. No Portefólio, legendar e verificar os ficheiros exportados. No Livro e Pena, combinar fotografia, raciocínio e revisão. Adiar a assinatura até ao fim porque bloqueia a edição. Ensaiar a exportação em PDF do livro. Conservar também a produção individual em papel se faltar acesso à exportação. [Ferramentas de avaliação](https://edusupport.minecraft.net/hc/en-us/articles/360047555551-Assessment-Tools-Cameras-Portfolio-Book-Quill)

**Arquivo.** Exportar antes de atualizar a aplicação e no fim de cada sessão. Distinguir `base-v1.mcworld`, `ensaio-v1.mcworld` e `turma-grupo-data.mcworld`. Usar identificadores de grupo e o espaço de armazenamento da escola. O armazenamento [na nuvem](https://edusupport.minecraft.net/hc/en-us/articles/19632132361748-Cloud-Upload-and-Download) depende da versão e da conta. Consultar a [localização dos dados](https://edusupport.minecraft.net/hc/en-us/articles/4404785703316-Location-of-World-Files) apenas em recuperação. Preferir as funções nativas de cópia, importação e exportação.

| Sintoma | Primeiro diagnóstico | Recuperação |
|---|---|---|
| Pacote importado e função desconhecida | Confirmar ativação em Comportamento e nome exato | Reabrir uma cópia nova, testar a alternativa manual e registar o erro |
| A personagem abre o editor | World Builder continua ativo | Desativar a capacidade para o próprio utilizador |
| Um colega recebe a pista | Seletor de proximidade ou cenário alterado globalmente | Usar o iniciador no botão e atribuir a cena individualmente |
| Ninguém consegue construir | Verificar modo, permissão, imutabilidade e coluna | Ensaiar dentro e fora da oficina sem privilégios de autoria |
| A área ficou danificada | Confirmar se alguém era operador ou World Builder | Guardar evidências e recuperar a última cópia limpa |
| Há falhas na importação | Confirmar versão, extensão, espaço livre e integridade | Seguir a [resolução de problemas oficial](https://edusupport.minecraft.net/hc/en-us/articles/4404970263572-Troubleshoot-Issue-Importing-Worlds-and-Templates) e guardar o original |
