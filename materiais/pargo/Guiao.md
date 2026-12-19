# A varanda do farol

**4.º ano proposto · 50 minutos · Matemática, Estudo do Meio e Português · pares**

> O museu imaginou uma varanda para observar o mar. Há 14 metros de grade para cercar os quatro lados. O piso de ouro e o de diamante têm o mesmo número de quadrados. Servem os dois? Conseguimos uma varanda maior?

**Material.** [Caderno de campo](Caderno-de-campo.pdf), lápis, grelha, [pacote de construção](Varanda-do-Farol.mcpack) e [estado dos testes](Validacao.md). Imprimir a página 1 por par, projetar a página 2 e imprimir a página 3 por cada quatro alunos. Se necessário, usar só o caderno. A planta do jogo está orientada para quem chega de frente para a torre, com o sul em cima.

**Meta.** Cada aluno consegue explicar por que a área de um retângulo é o produto do número de filas pelo número de quadrados de cada fila. Deve distinguir contorno e superfície, relacionar o farol com a paisagem e apresentar uma decisão baseada numa fonte. [Fundamentação e páginas das AE](../../investigacao/Mundos-educativos.md)

## Antes da aula

No Mac mini, o Minecraft Education 1.26.33 executou a construção e o botão inicial da Lia. O teste abriu o diálogo por comando. O ficheiro `.mcpack` destina-se à preparação pelo professor. **Usar só num mundo plano novo e vazio.** A preparação substitui blocos, define o ponto de nascimento e introduz personagens. A caixa de intervenção tem 31 × 32 colunas, de X −15 a +15 e Z −3 a +28, entre Y −3 e +13 relativamente aos pés do autor. Evitar mundos da turma e mundos com outras construções. Conservar uma exportação limpa antes de qualquer ensaio.

1. Abrir o pacote com **Minecraft Education**. Aguardar o resultado da importação. Em **Criar mundo**, escolher plano, Criativo e comandos ligados. Em **Pacotes de comportamento → Os meus pacotes**, ativar *Ponta do Pargo | A varanda do farol*. Os nomes dos botões variam com o idioma. [Guia oficial de pacotes, pp. 4–5](https://education.minecraft.net/content/dam/education-edition/learning-experiences/add-ons/Teachers%20Guide%20to%20Add-Ons.pdf)
2. Entrar sozinho. Mostrar coordenadas, ficar de pé no solo plano, sem voar, e apontar X, Y, Z. Abrir o chat com **T**. Introduzir uma linha de cada vez. A regra de raio zero concentra o nascimento na entrada.

   ```mcfunction
   /ability @s worldbuilder true
   /gamerule spawnradius 0
   /function pargo/preparar
   ```

3. Virar para sul, no sentido de Z crescente. Confirmar o mosaico preto sob os pés, o caminho claro, o piso de ouro à direita, o de diamante à esquerda, dois tabuleiros claros com moldura escura, o farol e os três guias. A etiqueta `pargo_autor` tenta evitar a repetição acidental pela mesma pessoa. Não impede outro operador nem as funções internas. A mensagem final não certifica que todas as instruções funcionaram.
4. Ainda como autor, confirmar a presença das colunas `Allow` sob os dois tabuleiros. Experimentar `/immutableworld true` numa cópia, depois `/ability @s worldbuilder false`. Confirmar que os alunos conseguem colocar e retirar peças nas grelhas e que não podem destruir o farol. Há uma camada de piso sobre `Allow` que também pode ser removida. A tarefa é construir **sobre** a grelha. A proteção não separa as duas equipas entre si.
5. Clicar com o botão direito na Lia e escolher **Começar**. Confirmar título, instrução e pistas. Testar com outro jogador sem permissões de autor. Garantir que o Rui e a Eva respondem. Se uma janela não apresentar o texto, usar as falas da página 2. A atividade não depende de clicar num botão para avançar.
6. Antes de exportar, regressar ao mosaico e olhar para o farol. Retirar construções de teste, guardar uma base intacta, exportar em `.mcworld` e reimportar. Ensaiar a entrada com outro perfil. A distribuição só faz sentido depois destas verificações. [Oficina de montagem](../../investigacao/Oficina.md)

**Organização.** O exemplo tem duas oficinas de 8 × 6 blocos. Para uma turma maior, preferir uma cópia por par ou uma demonstração projetada com as outras equipas a trabalhar nas grelhas. Uma sessão com todos os pares na mesma cópia exigiria mais oficinas. A área exterior não está fechada. Combinar o limite do trabalho com os alunos.

## Percurso e intervenções

| Tempo | Alunos | Docente |
|---|---|---|
| 0–5 min | Observam a torre e ouvem a encomenda. Cada um prevê qual o piso adequado. | Apresentar os critérios antes de medir. Perguntar se ter a mesma área obriga a ter o mesmo contorno. |
| 5–13 min | Com a Lia, comparam as superfícies dourada e azul. Um aponta arestas, outro regista. | Se alguém contar blocos de borda, apontar o canto e perguntar quantas arestas ficam expostas. |
| 13–28 min | Junto do Rui, constroem uma planta por cima do tabuleiro. Trocam de papéis. Desenham as três possibilidades, guardam uma fotografia e explicam uma delas. | Perguntar como reproduzir a área sem contar um a um. Se faltar uma possibilidade, sugerir ordenar as larguras. |
| 28–36 min | Entram na torre e encontram a Eva. Consultam o cartão de fontes. Separam facto, simplificação e invenção. | Pedir um gesto que mostre de onde se mede a altura da torre e de onde se mede a altitude da luz. |
| 36–45 min | Cada par explica a outro, em 45 segundos, a planta, os cálculos e o que preservaria. Trocam observações e revêm uma legenda ou decisão. | Procurar uma alteração justificada. Aceitar resposta oral apoiada num desenho. |
| 45–50 min | Resolvem individualmente o bilhete de saída com novas medidas. | Separar dúvidas de contagem, escolha de operação e unidade. Usar o resultado para constituir apoios na aula seguinte. |

**Recolha.** Pedir uma fotografia ou planta legível, o cálculo com unidades e uma frase sobre a revisão. No Livro e Pena, manter o rascunho editável até depois da discussão. Se a função de chat estiver limitada, deixar as pistas impressas à vista.

## O que cada personagem faz

| Guia e posição relativa | Função | Botões |
|---|---|---|
| Lia, (0, 0, 3) | Apresenta a encomenda e distingue lados e quadrados. | Começar · Uma pista |
| Rui, (−3, 0, 8) | Pede que se procurem todos os retângulos de lados inteiros. | Uma pista · Verificar |
| Eva, (0, 0, 17) | Relaciona a torre com a arriba e pede que se apresente a proposta. | Fonte · Apresentar |

As três [conversas editáveis](pack/dialogue/scene.json) são independentes. As pistas enviam mensagens só ao jogador que clicou. O protótipo não classifica a resposta nem fecha portas. **Verificar** ajuda a rever o raciocínio. O professor ouve a explicação e decide que apoio dar.

## Alternativa manual de cinco minutos

Num mundo plano vazio e com comandos permitidos, manter os pés no mesmo ponto. Executar no chat as quatro linhas seguintes. As primeiras duas superfícies ficam ao nível do terreno. A terceira é o espaço de ensaio. A quarta representa apenas a altura da torre. O resultado é uma bancada simplificada. Pode usar a área livre para colocar um NPC com o ovo do inventário e dar-lhe a fala da Lia.

```mcfunction
/fill ~-10 ~-1 ~1 ~-7 ~-1 ~3 minecraft:gold_block
/fill ~5 ~-1 ~1 ~10 ~-1 ~2 minecraft:diamond_block
/fill ~-4 ~-1 ~6 ~3 ~-1 ~11 minecraft:quartz_block
/fill ~-1 ~ ~15 ~1 ~13 ~17 minecraft:white_concrete
```

Para demonstrar a conversa sem clicar na personagem, o professor pode usar `/dialogue open @e[type=npc,tag=pargo_lia,c=1] @s` perto da entrada. O NPC tem de estar carregado. Trocar a etiqueta por `pargo_rui` ou `pargo_eva` nas outras estações. Se o pacote falhar, conservar a mensagem de erro e usar esta bancada numa cópia nova. Se só falharem os diálogos, usar a página 2 e manter a geometria existente. Se faltarem dispositivos, recortar quadrados de papel ou desenhar nas grelhas e contar os segmentos do contorno.

## Soluções reservadas ao docente

Cada lado de um quadrado unitário mede 1 m. Cada face superior representa 1 m². O comprimento da grade mede-se nas **arestas exteriores**. A soma de blocos na margem dá um valor errado nos cantos.

| Piso | Área | Grade | Conclusão |
|---|---:|---:|---|
| Ouro, 4 × 3 | 12 m² | 14 m | Serve à justa. |
| Diamante, 6 × 2 | 12 m² | 16 m | Faltam 2 m. |
| Outra proposta, 1 × 6 | 6 m² | 14 m | Cabe, mas tem menos área. |
| Outra proposta, 2 × 5 | 10 m² | 14 m | Cabe, mas tem menos área. |

Com 14 m de contorno, a soma de dois lados consecutivos é 7 m. Para comprimentos inteiros positivos na grelha, as únicas decomposições, ignorando rotações, são 1 + 6, 2 + 5 e 3 + 4. A maior área possível é **12 m²**. Exigir blocos inteiros é decisivo. Com medidas fracionárias, um quadrado de 3,5 m de lado teria 12,25 m².

**Bilhete de saída.** Cinco filas de três quadrados dão 15 m². Os quatro lados exigem 5 + 3 + 5 + 3 = 16 m. Quem troca 15 e 16 pode pintar uma fila e depois percorrer a borda com um fio. Quem acerta sem explicar pode desenhar a multiplicação.

**Património.** A [Direção de Faróis](https://www.amn.pt/DF/Paginas/FaroldaPontadoPargo.aspx) indica a entrada em funcionamento a 5 de junho de 1922. A [descrição regional](https://visitmadeira.com/pt/onde-ir/madeira/costa-oeste/calheta/miradouro-do-farol-da-ponta-do-pargo/) distingue altura da torre e altitude do foco. O [IFCN](https://ifcn.madeira.gov.pt/pt/areas-protegidas/ponta-do-pargo/valores-culturais.html) documenta a importância da zona elevada para a navegação. Os 14 m de grade são uma escolha didática. A coincidência com a altura da torre pode ser debatida. Não deduzir a cota exata do terreno subtraindo as duas medidas sem conhecer a posição precisa do foco.

## Observação formativa

| Observar | Conseguido quando… | Se ainda houver dúvida… |
|---|---|---|
| Área | Mostra filas e quadrados por fila e usa m². | Cobrir uma fila e pedir que antecipe o que falta. |
| Contorno | Justifica os quatro lados e usa m. | Contornar com o dedo e marcar cada segmento uma vez. |
| Uso da fonte | Distingue torre, arriba e varanda inventada. | Pedir que aponte no cartão o que sustenta a afirmação. |
| Cooperação | Ambos explicam e identificam uma revisão. | Trocar quem controla o jogo e pedir ao colega que verifique. |

**Extensões.** Para o 3.º ano, usar só os dois pisos de 12 peças e pedir uma terceira forma equivalente. Para um projeto mais longo, propor que os alunos documentem um lugar da sua freguesia, façam um percurso para outra turma e o melhorem depois dessa visita.
