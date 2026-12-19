"""Um conjunto de quatro cartões complementares para cada mesa de trabalho."""
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas
from pypdf import PdfReader

from fichas import W,H,M,L,CORES,TINTA,CINZA,FIO,fm
from missoes import BASE,TITULOS
from roteiros import ROTEIROS

SE,FORTE,_=ROTEIROS['funchal']['fontes']
IFCN=ROTEIROS['agua']['fontes'][0]
TUR,CASA,CANA,_=ROTEIROS['viagem']['fontes']
CIDADE=('Cultura Madeira · Dia da Cidade','https://cultura.madeira.gov.pt/index.php/olhares-sobre-o-passado/dia-da-cidade-do-funchal')
OBRA=('Aprender Madeira · Sé do Funchal','https://aprenderamadeira.net/article/se-do-funchal')
CARTAS={
    'funchal':('Um arquivo em quatro mãos',
        'No arquivo da Rosa, juntem as quatro pistas. Que acontecimentos conseguimos ordenar com certeza? Coloquem um fio de tempo no chão. Deixem espaço para o que tem data incerta.',[
        ('A carta de D. Manuel I','Em 21 de agosto de 1508, D. Manuel I decidiu por carta régia que a vila do Funchal passava a cidade.','Aponta o cais. Quando a obra da Sé começou, o Funchal era vila ou cidade?',CIDADE),
        ('Pêro Anes, o mestre','Entre 1514 e 1517 há registos de Pêro Anes à frente das obras. Era mestre de carpintaria. Um dos documentos está na Torre do Tombo, Núcleo Antigo, n.º 764.','Observa a cobertura. Qual é a diferença entre dirigir a obra e estar lá no dia em que começou?',OBRA),
        ('Pedra do Cabo Girão','A construção da Sé começou em 1493. O portal tem cantaria do Cabo Girão, pedra talhada para a construção.','Encontra o arco. Conseguias saber de onde veio a pedra olhando apenas para os blocos?',SE),
        ('Vigiar o porto','São Lourenço começou como uma construção de defesa. A ficha do monumento situa o início da obra na primeira metade do século XVI.','Marca o intervalo de 1501 a 1550. Só com esta pista, sabes se a obra começou antes de 1508?',FORTE)]),
    'agua':('O conselho da rega',
        'Desenhem uma fila por cada traço pedido. Usem doze tampas iguais para representar os turnos. O conselho só aprova a partilha quando cada pessoa consegue explicar a regra.',[
        ('Na nascente','O IFCN descreve a Levada do Norte. A água parte de cerca de 1 025 m de altitude e chega a uma câmara de carga a cerca de 992 m.','Calcula a diferença de altitude. Qual é a extremidade mais alta? Mostra o sentido da água na maqueta.',IFCN),
        ('No primeiro poio','O teu terreno tem duas filas de plantas. Se cada terreno receber quatro turnos, quantos turnos ficam para cada uma das tuas filas?','Desenha dois traços. Mostra as tampas que recebeste e compara com o terceiro poio.',None),
        ('No segundo poio','O teu terreno tem quatro filas. Todas as filas de todos os terrenos precisam do mesmo tempo de rega.','Desenha quatro traços. Experimenta dar um turno por fila. Quantas tampas sobram para os vizinhos?',None),
        ('No terceiro poio','O teu terreno tem seis filas. Depois da primeira partilha, a quantidade de água disponível cai para metade.','Desenha seis traços. Agrupa as filas aos pares. Como podes mostrar que cada fila recebe meio turno?',None)]),
    'cidade':('Uma praça, quatro profissões',
        'Dobrem os cartões para esconder os preços. Comprem duas caixas de fruta, um pão e um sumo. Registem o recibo. Troquem de papéis e repitam a compra com o novo preço da fruta.',[
        ('Na frutaria','Cada caixa custa 2,40 €. O grupo pede duas. Diz o preço de uma caixa e deixa quem compra calcular o total.','Na segunda compra, cada caixa custa mais 0,25 €. Quanto aumentou o preço das duas?',None),
        ('Na padaria','Um pão custa 1,35 €. Descobre quanto custariam o pão e as duas caixas de fruta.','Explica ao colega uma maneira de somar os cêntimos sem te enganares. Verifica a conta na segunda ronda.',None),
        ('Na caixa','O sumo custa 1,90 €. O grupo tem uma nota de 10 €. Ouve os preços e confirma o recibo antes de devolver o troco.','Conta do valor da compra até aos 10 €. No segundo piquenique o troco aumenta ou diminui? Quanto?',None),
        ('Nos jardins','Tens 24 quadrados de relva. Experimenta dispor seis em cada fila e depois oito em cada fila.','O jardineiro trouxe 21 m de rede. Qual dos jardins consegue vedar por inteiro? Quanto sobra ou falta em cada caso?',None)]),
    'viagem':('Que história vai para a exposição?',
        'Cada pessoa lê uma pista em voz alta. Arrumem os cartões por época. No cartão da exposição, separem o que cada fonte propõe, uma observação do cenário e uma dúvida do grupo.',[
        ('O mapa de 1351','A Casa Colombo menciona uma carta de marear de 1351, o Portulano Mediceo Laurenziano. O arquipélago já era conhecido de cartógrafos europeus.','O que pode um mapa ensinar sobre a localização de uma ilha? O que precisaríamos de encontrar para provar que era habitada?',CASA),
        ('A viagem de Zarco','O Turismo da Madeira associa João Gonçalves Zarco à chegada a Porto Santo em 1418. Situa no ano seguinte a chegada à Madeira.','Regista as duas ilhas e os dois anos. Identifica a instituição de onde vem esta versão.',TUR),
        ('A hipótese do museu','A Casa Colombo situa a chegada portuguesa a Porto Santo a partir de junho de 1420. Refere Zarco, Tristão Vaz Teixeira e Bartolomeu Perestrelo.','Compara apenas as datas da mesma ilha. Como podes expor duas hipóteses sem esconder a diferença?',CASA),
        ('O trabalho na cana','Décadas mais tarde, a cana mudou a paisagem. Na produção do açúcar trabalharam pessoas livres e pessoas escravizadas, a quem foi retirada a liberdade.','Localiza a roda do engenho. Que pergunta gostarias de investigar sobre a vida das pessoas que ali trabalhavam?',CANA)]),
    'oficinas':('Escolher, fazer, rever e partilhar',
        'Escolhe uma das três primeiras cartas de acordo com o teu plano. A última fica com o colega que observa. Ao trocar de papéis, preserva a primeira versão num desenho ou numa fotografia.',[
        ('Ponte · Nilo','Quero aprender a prever os materiais de uma construção. Tenho seis blocos de vão. O tabuleiro terá duas filas completas.','Calcula antes de construir. Testa o caminho. Sem aumentar o vão, quantos blocos a mais exigiria uma terceira fila?',None),
        ('Padrão · Eva','Quero descobrir o grupo mais curto que se repete. Vejo azul, azul, amarelo, azul, azul, amarelo…','Sem mostrar a regra, pede a alguém que continue. Qual será a peça 20? E a 50? Procura uma forma de descobrir sem as montar todas.',None),
        ('Conto · Mara','Quero ligar dois acontecimentos na minha história. Uma criança encontrou uma chave coberta de sal. Na praia havia uma porta.','Constrói uma pista. Conta o final e pergunta ao leitor se percebeu a ligação. Revê uma frase com a ajuda dessa pessoa.',None),
        ('Escuta · Duarte','Ouve o objetivo de quem apresenta. Pede para ver a primeira e a última versão. Dá tempo para o autor explicar a mudança.','Completa «Percebi que…». Faz uma pergunta. Propõe uma melhoria concreta. O autor regista a ajuda que vai pedir.',None)]),
}


def criar():
    ficheiro=BASE/'Cartoes.pdf'
    c=Canvas(str(ficheiro),pagesize=(W,H),invariant=1,lang='pt-PT')
    c.setTitle('Madeira · Cartões para as equipas')
    c.setAuthor('Oficina de mundos educativos')

    def linha(x,y,s,f='r',t=12,co=TINTA):
        assert x+fm.stringWidth(s,f,t)<=W-M+1,s
        c.setFont(f,t)
        c.setFillColor(HexColor(co))
        c.drawString(x,H-y,s)

    def bloco(x,y,s,l,t=12,co=TINTA):
        for frase in simpleSplit(s,'r',t,l):
            linha(x,y,frase,'r',t,co)
            y+=t+3
        return y

    for j,k in enumerate(TITULOS):
        cor=CORES[j]
        tema,intro,cartas=CARTAS[k]
        c.bookmarkPage(k)
        c.addOutlineEntry(TITULOS[k][0],k)
        linha(M,42,f'MADEIRA     /     0{j+1}     /     {TITULOS[k][0].upper()}','b',10,cor)
        linha(M,80,tema,'h',27)
        assert bloco(M,105,intro,L)<=158
        for i,(titulo,facto,pedido,fonte) in enumerate(cartas):
            w=L/2-6
            x=M+(i%2)*(w+12)
            y=158+316*(i//2)
            c.setDash(4,3)
            c.setStrokeColor(HexColor(FIO))
            c.rect(x,H-y-304,w,304)
            c.setDash()
            linha(x+15,y+25,f'CARTÃO    /    {chr(65+i)}','b',9,cor)
            assert fm.stringWidth(titulo,'h',17)<w-26,titulo
            linha(x+15,y+53,titulo,'h',17)
            fim=bloco(x+15,y+77,facto,w-30)
            linha(x+15,fim+11,'O TEU DESAFIO','b',9,cor)
            assert bloco(x+15,fim+31,pedido,w-30)<=y+282,titulo
            if fonte:
                lab,url=fonte
                linha(x+15,y+287,lab,'b',9.5,cor)
                c.linkURL(url,(x+14,H-y-292,x+w-14,H-y-275),relative=0)
        linha(M,811,'Recortar pela linha tracejada. Os cartões de fontes são adaptações para leitura em grupo.','r',10,CINZA)
        linha(W-M-26,811,f'{j+1} / 5','b',10,cor)
        c.showPage()
    c.save()
    leitor=PdfReader(ficheiro)
    assert len(leitor.pages)==5
    for p,k in zip(leitor.pages,TITULOS):
        assert p.extract_text().count('O TEU DESAFIO')==4
        assert len(p.get('/Annots',[]))==sum(bool(t[3]) for t in CARTAS[k][2])


if __name__=='__main__':
    criar()
