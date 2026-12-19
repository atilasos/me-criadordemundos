# Registo de validação da Varanda do Farol

**Versão 1.0.0 · 19 de dezembro de 2026 · [Guia da aula](Guiao.md)**

## Onde ficou o exemplo

No Minecraft Education do Mac mini, o mundo local chama-se **Ensaio Farol 7Q5**. Para o explorar, abrir a cópia já criada. A construção não precisa de ser repetida. Se o diálogo nativo «Guardar» ainda estiver aberto, fechar com «Cancelar» antes de voltar ao jogo.

Os originais do ensaio ficaram no Mac mini. O projeto de autoria no Ubuntu contém o pacote, o código, os guiões e os PDF.

- Cópia do mundo em Descargas
- Pacote importado
- Vista aérea · Diálogo da Lia · Introdução


## O que foi observado

| Verificação | Estado | Evidência |
|---|---|---|
| Instalação | Confirmada | Minecraft Education 1.26.33 no Mac mini. O [histórico público](https://edusupport.minecraft.net/hc/en-us/articles/360047556451-Minecraft-Education-Change-Log) usa a designação 26.33. A correção 26.34 indicada em dezembro é específica de Windows. |
| Importação do pacote | Confirmada | O cliente importou o pacote e os oito ficheiros instalados coincidiram com os do arquivo. |
| Materiais | Confirmados | Os 19 identificadores de blocos foram encontrados nos recursos da aplicação. Também foram conferidos na [lista Bedrock](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/vanillalistingsreference/blocks?view=minecraft-bedrock-stable). |
| Ativação no mundo | Confirmada | Pacote ativo em «Ensaio Farol 7Q5», plano clássico, Criativo e Pacífico. A gravação no OneDrive foi desligada só para o ensaio. |
| Construção | Confirmada | A execução de `/function pargo/preparar` devolveu «Entradas de função 163 executadas com êxito». A vista aérea confirmou a torre, as duas grelhas, o piso de ouro de 4 × 3 e o piso de diamante de 6 × 2. |
| Personagens | Confirmadas | O jogo encontrou Lia, Rui e Eva. |
| Abertura temática | Confirmada pelo diálogo | Com World Builder desligado, o comando `/dialogue open` apresentou a janela da Lia. O botão «Começar» mostrou o título, o subtítulo e a instrução para comparar os pisos. |
| Interação de um aluno | ⚠️ A verificar | O controlo remoto só disponibilizou o clique esquerdo. A interação direta por botão direito, os efeitos com dois jogadores e o perfil de aluno precisam de ensaio. |

**Como foi feita a cópia.** A janela de exportação do macOS deixou de responder e permaneceu aberta. A sessão de controlo foi libertada. A partir de uma cópia dos dados locais do mundo guardado, criou-se o arquivo `.mcworld` por [compactação da pasta de mundo](https://edusupport.minecraft.net/hc/en-us/articles/4404785703316-Location-of-World-Files), retirando o identificador `EducationOid` na cópia. A verificação do arquivo encontrou 17 ficheiros íntegros, o pacote incluído e os três NPCs persistidos. Não se confirmou a reimportação no cliente.

**Comandos testados.** No início do ensaio, `/wb` ativou o Construtor de Mundos. Após a função de preparação, usou-se novamente `/wb` para o desligar. A chamada `/dialogue open @e[type=npc,tag=pargo_lia,c=1] @s` abriu a conversa. As variantes com `/ability`, o raio de nascimento, a imutabilidade do mundo e o acesso com dois perfis não fazem parte do resultado confirmado.

O pacote usado no ensaio tem SHA-256 `ce0226058865c26ed54588eace9c60ef05440d4ac23a04a22a3225cd8140ffb3`.

## O que os testes locais medem

Executar a partir da raiz do projeto com Python 3. Sem bibliotecas adicionais.

```sh
python3 -B ferramentas/empacotar.py
python3 -B ferramentas/verificar.py
```

1. **Pacote.** Estrutura ZIP, integridade, manifesto, identificadores distintos, versões e igualdade entre o arquivo e o código.
2. **Funções.** Percurso desde `pargo/preparar`, chamadas válidas no projeto, ausência de ciclos e verificação da etiqueta de preparação.
3. **Medição.** Reconstrução das operações `fill`, contagem das faces superiores e das arestas exteriores de cada piso, cota da cobertura e luz.
4. **Proteção.** Posições dos blocos de autorização e de interdição e área dos dois tabuleiros. As permissões reais dependem da sessão.
5. **Circulação.** Percursos contínuos com dois blocos livres desde o mosaico até às oficinas, às duas alas, ao parapeito e à vizinhança das personagens.
6. **Diálogos.** Três cenas, duas escolhas por cena, etiquetas, comprimento dos botões, análise do JSON das mensagens e seleção individual por `@initiator`.

Os testes interpretam apenas o subconjunto de comandos de construção do projeto. Não executam o motor, os seletores, a interface de diálogo ou a rede.

## Ensaio para distribuição

- [x] Ativar o pacote num plano clássico vazio. Confirmar que `/function pargo/preparar` existe e produz o cenário.
- [x] Desligar World Builder e testar a abertura e o botão inicial da Lia por comando.
- [ ] Abrir os NPCs por interação direta. Testar as pistas, a leitura do Rui e a apresentação da Eva.
- [ ] Tentar destruir uma parede e depois colocar e retirar um bloco sobre cada grelha como membro.
- [ ] Reabrir e voltar à entrada. Confirmar que não aparecem personagens duplicadas.
- [ ] Entrar com uma segunda conta da mesma organização. A pista da Lia deve chegar apenas a quem carregou no botão.
- [x] Preparar uma cópia a partir do mundo local e confirmar a integridade dos ficheiros.
- [ ] Importar o `.mcworld` num perfil que não tenha o pacote pré-instalado. Repetir a interação e a construção.
- [ ] Concluir uma fotografia legendada ou o livro e recuperar a produção depois de sair.

Se uma verificação falhar, registar versão, comando, resultado esperado, texto do erro e alteração feita. Recuperar a aula com a [bancada manual](Guiao.md#alternativa-manual-de-cinco-minutos) ou com o [caderno](Caderno-de-campo.pdf).
