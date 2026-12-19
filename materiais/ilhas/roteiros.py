"""Um desafio por par, um registo por criança e orientações para mediar a conversa."""
BASE_DGE='https://dge.mec.pt/sites/default/files/Curriculo/Aprendizagens_Essenciais/1_ciclo/'
MEIO=('Estudo do Meio',BASE_DGE+'4_estudo_do_meio.pdf#page=9')
MAT=('Matemática',BASE_DGE+'ae_mat_4.o_ano.pdf#page=44')
POR=('Português',BASE_DGE+'portugues_1c_4a_ff.pdf#page=6')
TUR='https://visitmadeira.com/pt/o-que-fazer/apaixonados-por-cultura/'
MON=TUR+'patrimonio/monumentos-e-arquitetura/'

ROTEIROS={
    'funchal':dict(
        guia='Clara', area='Património e tempo histórico',
        pergunta='Qual começou primeiro, a Sé ou a fortaleza de São Lourenço?',
        pista='No cais, fala com a Clara. Vai à ponte e visita os dois monumentos. Leva à Rosa duas legendas corrigidas.',
        etapas=[
            ('Da ponte ao arquivo','Desenha um pormenor de cada edifício. Qual te ajudaria a vigiar a entrada do porto?'),
            ('Duas legendas para o museu','Dá um nome a cada obra. Anota quando começou e onde encontraste essa informação.'),
            ('A pergunta que ficou','O Turismo da Madeira associa a Sé a D. Manuel I. Que pergunta lhe farias? Que documento te ajudaria a investigar a resposta?')],
        alvo='Situar dois acontecimentos em séculos diferentes e separar uma observação do cenário de uma afirmação apoiada numa fonte.',
        percurso='Clara · Ivo · Leonor · Tomé · Rosa',
        aula='Projete o cais e recolha hipóteses. Um aluno desenha e o outro procura datas. Trocam de papéis na segunda visita. No arquivo, cada par lê as legendas antes de revelar os mosaicos.',
        discutir='A Sé começou em 1493, no século XV. A primeira obra defensiva de São Lourenço começou na primeira metade do século XVI, entre 1501 e 1550. A posição junto ao mar ajuda a explicar a defesa do porto. Os blocos por si só não datam os edifícios.',
        apoio='Coloque 1500 e 1501 no chão com cartões. Peça a cada criança que se posicione com a sua data. Para aprofundar, consulte a ficha da Sé e investigue o papel de D. Manuel I. Não atribua ao rei uma fala inventada.',
        demo='Abra a Sé com a Clara. Ouça a Leonor, escolha «Século XIV» e leia a pista. No arquivo, justifique «Sé primeiro» e reponha os mosaicos.',
        casa='Uma pessoa desenha o portal ou a muralha. A outra adivinha o edifício e procura na fonte uma informação que o desenho não dá.',
        prova='Aceite a legenda se indicar o edifício, o período e uma fonte. Peça ao autor que aponte um detalhe imaginado na maqueta de 1650.',
        fontes=[('Sé do Funchal',MON+'se-do-funchal/'),('São Lourenço',MON+'palacio-de-s-lourenco/'),MEIO]),
    'agua':dict(
        guia='Bia',area='Água e partilha proporcional',
        pergunta='Como repartir doze turnos de rega por três poios?',
        pista='Começa com a Bia. Segue a levada, um canal que leva a água até aos poios, os terrenos em degraus na encosta.',
        etapas=[
            ('Uma gota a caminho','Desenha a nascente, o túnel, a comporta e o tanque. Usa setas para mostrar o sentido da água.'),
            ('Antes e depois','Prevê o que vai mudar. Pede à Luz que abra a comporta. O que observaste? Porque desce a água?'),
            ('O acordo dos agricultores','Conta as filas em cada poio. Todas precisam do mesmo tempo de rega. Distribui 12 turnos e depois apenas 6. Como verificaste se a partilha era justa?')],
        alvo='Explicar a função de uma levada a partir do relevo e justificar uma distribuição em que todas as filas recebem o mesmo tempo de rega.',
        percurso='Bia · Dinis · Luz · Nuno · Ana',
        aula='Desenhem o percurso antes de abrir a comporta. Um aluno conta as filas e o colega distribui doze fichas. Invertam os papéis com seis fichas. Comparem com as luzes e expliquem o que cada luz representa.',
        discutir='A água desce por gravidade. Os poios têm 2, 4 e 6 filas. Com 12 turnos, cabe um por fila. Com 6, cada fila recebe meio turno e os poios recebem 1, 2 e 3. Dar quatro turnos a cada poio favoreceria o menor. Admitimos um caudal constante.',
        apoio='Alinhe uma ficha por fila. Para a segunda ronda, junte duas filas por ficha. Compare o modelo com a Levada do Norte, descrita pelo IFCN. O desnível foi exagerado e a comporta é uma demonstração local. As luzes indicam turnos.',
        demo='Com a Bia, escolha «Comporta». Peça uma previsão e abra a passagem com a Luz. Nos poios, teste «4, 4 e 4» e compare com «2, 4 e 6».',
        casa='Façam três hortas de papel com 2, 4 e 6 filas. Distribuam tampas por todas as filas. Retirem metade das tampas e expliquem a nova regra.',
        prova='Peça a cada criança que mostre o sentido da água e explique por que razão dividir pela metade preserva o acordo.',
        fontes=[('IFCN · Levadas','https://ifcn.madeira.gov.pt/images/Doc_Artigos/Divulgacao/publicacoes/livros/Livrete_Levadas_da_Madeira_CPMUNESCO.pdf#page=15'),MEIO,MAT]),
    'cidade':dict(
        guia='Mia',area='Dinheiro, área e perímetro',
        pergunta='Com dez euros, consegues preparar um piquenique para o grupo?',
        pista='Encontra a Mia. Leva duas caixas de fruta, um pão e um sumo. Depois escolhe o jardim que custa menos vedar.',
        etapas=[
            ('O recibo do mercado','Anota os preços da Lia e do Hugo. Estima o total e calcula a despesa e o troco. Confirma o resultado com uma adição.'),
            ('Duas plantas à mesma escala','Desenha os jardins de 6 por 4 e de 8 por 3 em grelhas separadas. Cada quadrícula mede um metro de lado.'),
            ('Uma decisão para a praça','Compara a área e o perímetro de cada jardim. Se o preço por metro for o mesmo, qual escolhes? Quantos metros de vedação poupas?')],
        alvo='Usar euros e cêntimos para verificar o troco. Explicar, com dois retângulos, como uma mesma área pode ter perímetros diferentes.',
        percurso='Mia · Lia · Hugo · Sara · Gui',
        aula='Estimem a despesa antes de abrir a caixa. Um aluno faz a compra e o colega confere o recibo. Troquem de papéis ao desenhar os jardins. Antes de ouvir a Sara, contem os quadrados e percorram as bordas com o dedo.',
        discutir='2 × 2,40 € + 1,35 € = 6,15 €. Com o sumo de 1,90 € gastam 8,05 €. O troco é 1,95 €, pois 8,05 € + 1,95 € = 10 €. As áreas são 24 m². Os perímetros são 6 + 4 + 6 + 4 = 20 m e 8 + 3 + 8 + 3 = 22 m. Poupa-se 2 m no primeiro.',
        apoio='Use moedas de brincar ou faça as contas em cêntimos. Acompanhe o contorno com um fio. Para aprofundar, desenhem em papel um jardim de 12 por 2. Tem 24 m² de área e exige 28 m de vedação.',
        demo='Na Mia, escolha «Sumo e caixa». Discuta a opção 2,05 €. Passe aos jardins e desafie a turma a votar antes de mostrar o mosaico verde.',
        casa='Façam uma loja com embalagens vazias. Quem compra paga com 10 € de papel e quem vende devolve o troco. Invertam os papéis e mudem um preço.',
        prova='Procure uma verificação do recibo e uma explicação que distinga contar quadrados no interior de medir comprimentos na borda.',
        fontes=[MAT,POR]),
    'viagem':dict(
        guia='Eva',area='Cartografia e fontes históricas',
        pergunta='O que quer dizer descobrir uma ilha que já aparecia num mapa?',
        pista='No convés, procura a Eva e o Gil. Usa os botões para desembarcar nas duas ilhas. O engenho mostra uma época posterior.',
        etapas=[
            ('A carta de marear','Desenha um símbolo para cada ilha. O que te permite dizer uma carta náutica antiga? O que fica por saber?'),
            ('Duas fontes sobre Porto Santo','Escreve uma frase que comece por «Segundo o Turismo da Madeira…» e outra que comece por «Segundo a Casa Colombo…». Onde diferem?'),
            ('Quem ficou fora do mapa?','Zarco, Tristão Vaz e Perestrelo surgem nas fontes. No engenho, procura uma mudança na paisagem e faz uma pergunta sobre as pessoas que trabalharam na produção do açúcar.')],
        alvo='Distinguir localização num mapa, chegada e povoamento. Comparar duas cronologias e colocar uma pergunta sobre o trabalho nos engenhos.',
        percurso='Eva · Gil · Joana · Rita · Simão',
        aula='Comece na carta. Um aluno lê a versão do Turismo da Madeira e outro a da Casa Colombo. Troquem de fonte antes de escrever. Ao passar para o engenho, anuncie o salto de várias décadas e peça uma legenda para a exposição.',
        discutir='A Casa Colombo refere cartas do século XIV. Uma carta não prova residência. O Turismo da Madeira indica Porto Santo em 1418 e a Madeira em 1419. A Casa Colombo propõe a chegada portuguesa a Porto Santo a partir de junho de 1420. Registe a divergência com a autoria de cada versão.',
        apoio='Separe três cartões com «mapear», «chegar» e «povoar». As fontes referem João Gonçalves Zarco, Tristão Vaz Teixeira e Bartolomeu Perestrelo. Nos canaviais e engenhos trabalharam pessoas livres e pessoas escravizadas. Aborde a privação de liberdade sem a dramatizar.',
        demo='Abra «A carta» e pergunte se um mapa prova que havia moradores. Vá a Porto Santo. Leia com a Joana as duas versões da chegada e peça um título para a exposição.',
        casa='Uma pessoa desenha uma ilha com símbolos. A outra tenta lê-los sem legenda. Juntas, escrevem o que souberam e o que tiveram de perguntar.',
        prova='Peça uma legenda que identifique as duas fontes, um efeito do cultivo da cana e uma pergunta sobre quem trabalhava no engenho.',
        fontes=[('Turismo da Madeira',TUR+'historia/'),('Casa Colombo','https://cultura.madeira.gov.pt/casa-colombo-museu-do-porto-santo'),('DGADR · Cana','https://www.dgadr.gov.pt/images/docs/val/dop_igp_etg/Valor/2_CE-DO-MelCanaMadeira-22-04-2022.pdf#page=27'),MEIO]),
    'oficinas':dict(
        guia='Inês',area='Trabalho autónomo e cooperação',
        pergunta='O que precisas de treinar e como vais mostrar o que aprendeste?',
        pista='Combina o plano com a Inês. Escolhe uma oficina, pede ajuda se precisares e leva ao anfiteatro algo que tenhas melhorado.',
        etapas=[
            ('O meu plano para hoje','Quero aprender a… Escolho a ponte, o padrão ou o conto porque… Vou pedir ajuda a…'),
            ('A primeira tentativa','Desenha a ponte, continua o padrão ou inventa o final da história da chave. Regista a sugestão de um colega.'),
            ('Depois de experimentar','O que mudei e porquê? Que ajuda dei? Completa «Agora consigo…» com uma prova. Qual é o meu próximo passo?')],
        alvo='Formular um objetivo de aprendizagem, combinar apoios, experimentar, rever uma produção e explicar à turma o que mudou.',
        percurso='Inês · Nilo, Eva ou Mara · Duarte',
        aula='Em conselho, identifiquem dificuldades concretas. Cada aluno negocia uma escolha e uma ajuda. Enquanto os pares trabalham, acompanhe um pequeno grupo. No anfiteatro, cada autor mostra duas versões e escuta uma pergunta.',
        discutir='Ponte de seis blocos por duas filas, 12 blocos. Com três filas, 18, mais 6. No padrão azul, azul, amarelo, a peça 20 é azul, a segunda depois de seis grupos completos. No conto, aceite finais diferentes se uma pista ligar a chave coberta de sal à porta.',
        apoio='Ofereça a primeira fila da ponte, leia as cores em voz alta ou dê o início de uma frase. Para aprofundar, testem outra largura, prevejam a peça 50 ou contem a história pela voz de quem perdeu a chave.',
        demo='Peça a um colega que escolha a oficina de acordo com uma necessidade. Mostre «Apoio» e «Desafio». Na partilha, o Duarte convida a rever a produção.',
        casa='Um familiar conta a história da chave e o outro desenha uma pista. Troquem as folhas. Que mudança ajudaria o leitor a imaginar o final?',
        prova='Na conversa final, cada um mostra uma melhoria ligada ao objetivo e indica a próxima tarefa. Registe os apoios a combinar na sessão seguinte.',
        fontes=[POR,MAT]),
}
