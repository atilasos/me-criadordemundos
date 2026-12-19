from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
BASE = Path(__file__).resolve().parent
w,h=A4
for name,f in [('L','LiberationSans-Regular'),('B','LiberationSans-Bold'),('S','LiberationSerif-Bold')]:
    pdfmetrics.registerFont(TTFont(name, '/usr/share/fonts/truetype/liberation/'+f+'.ttf'))
C = Canvas(str(BASE/'Caderno-de-campo.pdf'),pagesize=A4,invariant=True)
C.setTitle('A varanda do farol   /   Caderno de campo')
C.setAuthor('Oficina de mundos educativos')
C.setCreator('Ponta do Pargo')
C.setSubject('Visita à arriba e oficina de Matemática')
ink='#142F3A'; green='#086258'; light='#E9F4EF'; red='#A53222'; grey='#536870'; mustard='#E5A62F'; blue='#62CAD9'
def box(x,y,a,b,c):
    C.setFillColor(HexColor(c))
    C.rect(x,h-y-b,a,b,stroke=0,fill=1)
def line(x,y,a,b,c='#9EAFAE',s=.7):
    C.setLineWidth(s);C.setStrokeColor(HexColor(c)); C.line(x,h-y,a,h-b)
def tx(x,y,t,k=11,f='L',c=ink,align='left'):
    width=pdfmetrics.stringWidth(t,f,k)
    if align=='right':x-=width
    if align=='mid':x-=width/2
    assert x>1 and x+width<w-4,(x,t,width)
    C.setFillColor(HexColor(c));C.setFont(f,k);C.drawString(x,h-y,t)
def lighthouse(x,y,d):
    for i,r in enumerate(['...r...','..rrr..','..iyi..','.iiiii.','..www..','..wiw..','..www..','..www..','..wiw..','..www..','..www..','..wiw..','iiiiiii']):
        for j,a in enumerate(r):
            if a!='.': box(x+j*d,y+i*d,d+.05,d+.05,dict(r=red,w='#CADDD9',y=mustard,i=ink)[a])
def head(n,kind,title,total='03'):
    box(40,30,31,3,red);tx(40,51,'PONTA DO PARGO    /    MADEIRA',9,'B',green)
    tx(40,88,title,29,'S')
    lighthouse(518,32,4.6)
    tx(40,813,kind,9,'B',green);tx(555,813,n+'   /   '+total,9,'B',grey,'right')
    line(40,794,555,794)
def label(y,n,t):
    tx(40,y,n,12,'B',red);tx(69,y,t,15,'B')
def grid(x,y,a,b,d,fill=None):
    if fill:box(x,y,a*d,b*d,fill)
    for i in range(a+1):line(x+i*d,y,x+i*d,y+b*d,'#668684',.65)
    for j in range(b+1):line(x,y+j*d,x+a*d,y+j*d,'#668684',.65)
def row(y,txt):
    tx(40,y,txt,11,'L')
    line(40+pdfmetrics.stringWidth(txt,'L',11)+8,y+2,554,y+2)
head('01','CADERNO DE CAMPO     /     UMA CÓPIA POR PAR','Da arriba ao Atlântico')
tx(40,115,'Equipa',10,'B',grey)
line(82,116,369,116)
tx(400,115,'Data',10,'B',grey)
line(433,116,555,116)
tx(40,147,'Se a torre é tão pequena, como pode a luz ficar tão alta?',15,'B')
for i,(img,leg) in enumerate([('costa','A    /    A PONTA VISTA DO MAR'),('farol','B    /    A TORRE E AS DUAS ALAS')]):
    x=40+263*i
    C.drawImage(str(BASE/(img+'.jpg')),x,h-164-141.75,width=252,height=141.75)
    tx(x,322,leg,9,'B',green)
tx(40,342,'Duas vistas da maqueta. As distâncias e a altura da arriba foram reduzidas.',10,'L',grey)
label(376,'01','Encontra a Lia na praça e escolhe «No barco».')
tx(40,398,'Procura a lanterna vermelha lá em cima. O que ocupa mais espaço na tua vista?',11)
tx(40,419,'(     )  A torre              (     )  A parede de rocha              (     )  Parecem iguais',11)
row(445,'Uma coisa que vi do barco')
label(481,'02','Pede ao Tomás para te levar «No alto».')
tx(40,503,'Encontra o barco lá em baixo. Vira-te e procura o farol. Conversa com a Inês.',11)
tx(40,522,'Se a torre ficasse junto às ondas, o que mudaria para quem navega? Explica.',11)
line(40,549,554,549)
line(40,574,554,574)
box(40,593,515,108,light)
tx(54,615,'O farol verdadeiro',16,'S')
for i,(n,txt) in enumerate([('1922','O farol entrou em serviço a 5 de junho, na Ponta da Vigia.'),('14 m','Altura da torre, medida a partir da base.'),('312 m','Altitude da luz, medida a partir do nível médio do mar.')]):
    tx(55,636+19*i,n,11.5,'B',green)
    tx(115,636+19*i,txt,11)
tx(54,692,'Fontes     /     Direção de Faróis  ·  Turismo da Madeira',9,'B',grey)
tx(40,727,'Mostra ao teu colega, na vista A, onde começa cada uma das duas medidas.',11,'B')
tx(40,748,'Os guias, o barco e o projeto da varanda foram inventados para esta missão.',11)
tx(40,770,'Escolhe «Oficina» para conheceres o Rui. Leva a tua proposta à Eva no museu.',11)
C.showPage()

head('02','OFICINA DE MATEMÁTICA     /     UMA CÓPIA POR PAR','A varanda do farol')
tx(40,115,'Equipa',10,'B',grey);line(82,116,369,116);tx(400,115,'Data',10,'B',grey);line(433,116,555,116)
box(40,134,515,65,light)
tx(54,154,'O museu tem 14 m de grade para os quatro lados de uma varanda.',12,'B')
tx(54,172,'Qual dos pisos consegue cercar sem sobras? Cada quadrado representa 1 m².',11)
tx(54,188,'Cada lado desse quadrado mede 1 m. Conta só as arestas de fora para a grade.',11)
label(226,'01','Faz uma previsão e depois mede.')
tx(40,248,'Antes de contar, assinala a tua escolha.       (    )  Ouro       (    )  Diamante       (    )  Ambos',11)
for x,t,a,b,c in [(42,'A    /    OURO',4,3,'#FAE3AD'),(303,'B    /    DIAMANTE',6,2,'#C9EEF3')]:
    tx(x,274,t,10,'B',green)
    grid(x,286,a,b,17,c)
    tx(x+117,300,'Contorno  ______ m',10.5)
    tx(x+117,326,'Área         ______ m²',10.5)
row(363,'Como explicas a diferença entre os pisos?')
line(40,390,554,390)
label(421,'02','Haverá uma varanda maior com a mesma grade?')
tx(40,443,'Desenha três retângulos diferentes com lados inteiros e 14 m de contorno. Cada par',11)
tx(40,459,'constrói um deles na oficina. Um colega conta as filas e o outro verifica o contorno.',11)
for i in range(3):
    x=40+178*i
    grid(x,475,8,6,18)
    tx(x,604,'_____ × _____ = _____ m²',11)
row(634,'Escolhemos a planta')
row(660,'Sabemos que é a maior porque')
label(694,'03','Prepara a apresentação ao museu.')
row(718,'Um elemento da paisagem que vamos preservar')
row(743,'Escolhemos este lugar porque')
row(768,'Depois de ouvir outro par, melhorámos')
C.showPage()
for n in range(4):
    y=30+194*n
    tx(40,y+15,'PONTA DO PARGO     /     SAÍDA INDIVIDUAL',9,'B',green)
    tx(366,y+15,'Nome',10,'B',grey);line(401,y+16,554,y+16)
    tx(40,y+44,'Outra varanda, outras medidas',18,'S')
    tx(40,y+66,'Um novo piso tem 5 filas de 3 quadrados de 1 m². Que área tem? Explica como pensaste.',11)
    line(40,y+91,554,y+91);line(40,y+115,554,y+115)
    tx(40,y+138,'Quantos metros de grade são precisos para cercar os quatro lados? Mostra os cálculos.',11)
    line(40,y+163,554,y+163)
    if n<3:
        C.setDash(3,3);line(24,y+186,571,y+186);C.setDash()
tx(40,816,'RECORTAR     /     UM BILHETE POR ALUNO',9,'B',green);tx(555,816,'03   /   03',9,'B',grey,'right')
C.showPage();C.save()

# Folha de sala e mapa de orientação do docente.
C=Canvas(str(BASE/'Guia-de-visita.pdf'),pagesize=A4,invariant=True)
C.setTitle('Da arriba ao Atlântico   /   Guia do professor')
C.setAuthor('Oficina de mundos educativos')
C.setCreator('Ponta do Pargo')
C.setSubject('Visita com a turma e soluções')
head('01','GUIA DO PROFESSOR     /     MINECRAFT EDUCATION','Cinco paragens na ponta','02')
tx(40,115,'4.º ANO      /      50 MIN      /      PARES',10,'B',green)
tx(555,115,'Estudo do Meio, Matemática e Português',10,'B',grey,'right')
C.drawImage(str(BASE/'percurso.jpg'),40,h-132-515*9/16,width=515,height=515*9/16)
def marca(x,y,sx,sy,t):
    X,Y=x+40,y+132
    a,b=X+sx,Y+sy
    line(a,b,X,Y,'#FFFFFF',1.8)
    C.setLineWidth(1.2)
    C.setStrokeColor(HexColor('#FFFFFF'))
    C.setFillColor(HexColor(ink))
    C.circle(a,h-b,10,stroke=1,fill=1)
    tx(a,b+3.6,str(t),10.5,'B','#FFFFFF','mid')
    C.setFillColor(HexColor('#FFFFFF'))
    C.circle(X,h-Y,2.1,stroke=0,fill=1)
for dados in [(321,156,20,-21,1),(418,149,14,-24,2),(306,103,7,-24,3),
              (149,172,-14,31,4),(236,136,-20,-16,5)]:
    marca(*dados)
tx(40,438,'Vista oblíqua da maqueta. As marcas indicam onde encontrar as personagens.',9.5,'L',grey)
def passo(n,y,tempo,titulo,pista):
    tx(40,y,n,12,'B',red)
    tx(65,y,titulo,12,'B',ink)
    tx(554,y,tempo,10,'B',green,'right')
    tx(65,y+16,pista,10.5)
for i,(tempo,titulo,pista) in enumerate([
    ('0–5 min','Lia   /   Praça','Escolher «Começar». Prever o que se verá do mar. Voltar à Lia e escolher «No barco».'),
    ('5–12 min','Tomás   /   Convés','Procurar a lanterna sobre a rocha. Virar-se para o marinheiro e escolher «No alto».'),
    ('12–18 min','Inês   /   Miradouro','Localizar o barco. Apontar a base da torre e o nível do mar. Seguir para a «Oficina».'),
    ('18–33 min','Rui   /   Oficina','Comparar os pisos. Desenhar três retângulos de igual contorno. Construir um deles.'),
    ('33–45 min','Eva   /   Pátio do museu','Defender uma planta e explicar o que se quer preservar. Ouvir um colega e rever.')]):
    passo(str(i+1),469+45*i,tempo,titulo,pista)
box(40,688,515,89,light)
tx(52,709,'Antes de abrir o mundo',13,'B',green)
tx(52,728,'Distribuir uma cópia por par ou projetar. Imprimir as páginas 1 e 2 do caderno por par.',10.5)
tx(52,745,'Nos últimos 5 minutos, entregar os bilhetes da página 3, um por aluno.',10.5)
tx(52,762,'Para regressar à praça como docente, escrever  /tp @s 5.5 98 -30.5 8 -7',10.5)
C.showPage()
head('02','GUIA DO PROFESSOR     /     DISCUSSÃO E SOLUÇÕES','O que se vê de cada lado?','02')
for i,(img,leg) in enumerate([('barco','NO BARCO    /    OLHAR PARA CIMA'),('miradouro','NO ALTO    /    OLHAR PARA BAIXO')]):
    x=40+263*i
    C.drawImage(str(BASE/(img+'.jpg')),x,h-111-141.75,width=252,height=141.75)
    tx(x,269,leg,9,'B',green)
tx(40,290,'Usar estas vistas da maqueta se o nevoeiro do jogo esconder a torre ou o barco.',10,'L',grey)
label(325,'01','Onde começa cada medida?')
for i,t in enumerate([
    'A torre tem 14 m desde a base. A luz está a 312 m acima do nível médio do mar.',
    'A arriba já coloca a base num ponto alto. O farol entrou em serviço a 5 de junho de 1922.',
    'A escala da costa varia. O barco, a varanda e a oficina fazem parte da história da aula.']):
    tx(40,348+17*i,t,11)
label(419,'02','Que piso cabe dentro dos 14 metros de grade?')
for i,(nome,area,cont) in enumerate([('Ouro, 4 × 3','12 m²','14 m de contorno'),('Diamante, 6 × 2','12 m²','16 m de contorno')]):
    y=438+32*i
    box(40,y,515,30,light if not i else '#F0F3F4')
    tx(54,y+20,nome,11,'B')
    tx(246,y+20,area,11,'B',green)
    tx(541,y+20,cont,11,'B',ink,'right')
tx(40,524,'Com 14 m, dois lados vizinhos somam 7 m. Para lados inteiros só há três possibilidades.',11)
for i,(a,b) in enumerate([(6,1),(5,2),(4,3)]):
    x=40+i*175
    grid(x,541,a,b,15,'#FBEBBD' if i==2 else light)
    tx(x,606,f'{a} × {b}  =  {a*b} m²',11,'B',green)
tx(40,633,'O piso de ouro já é o maior possível. Pedir ao aluno que mostre as filas e as arestas de fora.',11)
label(670,'03','O que leva cada aluno da aula?')
tx(40,693,'No bilhete, 5 filas de 3 quadrados dão 15 m². Os quatro lados exigem 5 + 3 + 5 + 3 = 16 m.',11)
tx(40,711,'Recolher uma planta, os cálculos com unidades e uma frase sobre a revisão feita pelo par.',11)
line(40,735,555,735)
tx(40,756,'Fontes do lugar',10,'B',grey)
for x,t,url in [(132,'Direção de Faróis','https://www.amn.pt/DF/Paginas/FaroldaPontadoPargo.aspx'),
                (244,'Turismo da Madeira','https://visitmadeira.com/pt/onde-ir/madeira/costa-oeste/calheta/miradouro-do-farol-da-ponta-do-pargo/'),
                (372,'Terreno da Madeira, DROTe','https://dados.gov.pt/en/datasets/modelo-digital-do-terreno-mdt-do-arquipelago-da-madeira-5-m')]:
    tx(x,756,t,10,'B',green)
    C.linkURL(url,(x,h-760,x+pdfmetrics.stringWidth(t,'B',10),h-742),relative=0)
tx(40,776,'As vistas são projeções dos blocos do mundo educativo. As cores no jogo podem variar.',9.5,'L',grey)
C.showPage()
C.save()

C=Canvas(str(BASE/'Vigia-noturna.pdf'),pagesize=A4,invariant=True)
C.setTitle('Ponta do Pargo   /   Vigia noturna')
C.setAuthor('Oficina de mundos educativos')
C.setCreator('Ponta do Pargo')
C.setSubject('Observar e comparar o sinal luminoso do farol')
head('01','VIGIA NOTURNA     /     UMA CÓPIA POR PAR','Que sinal vês no escuro?','01')
tx(40,115,'Equipa',10,'B',grey)
line(82,116,369,116)
tx(400,115,'Data',10,'B',grey)
line(433,116,555,116)
for i,(img,leg) in enumerate([('barco','A    /    À LUZ DO DIA'),('clarao','B    /    DURANTE UM CLARÃO')]):
    x=40+263*i
    C.drawImage(str(BASE/(img+'.jpg')),x,h-135-141.75,width=252,height=141.75)
    tx(x,294,leg,9,'B',green)
tx(40,315,'Vistas da maqueta a partir do mesmo lugar no barco. A luz no jogo pode ter outro aspeto.',10,'L',grey)
label(350,'01','Olha para o alto da arriba.')
tx(40,373,'Com a Lia, escolhe «Barco à noite». Fica no convés. Que pormenor te ajuda a localizar',11)
tx(40,389,'o farol no escuro? E o que era mais fácil de ver durante o dia?',11)
line(40,415,555,415)
line(40,438,555,438)
label(475,'02','Conta os clarões de um grupo.')
tx(40,498,'Espera pela pausa longa. Um colega diz «agora» a cada clarão e o outro faz um traço.',11)
tx(40,515,'Na pausa longa seguinte, troca de tarefa com o teu colega e confirma o que viste.',11)
for i in range(2):
    x=40+263*i
    box(x,531,252,62,light)
    tx(x+12,549,'GRUPO '+str(i+1),9,'B',green)
    line(x+13,579,x+237,579)
label(629,'03','Descobre quando o sinal se repete.')
tx(40,652,'Começa a contar os segundos no primeiro clarão a seguir à pausa longa. Para no primeiro',11)
tx(40,669,'clarão do grupo seguinte. Compara o tempo que mediste com o de outro par.',11)
row(697,'Contámos cerca de ______ segundos. A pausa mais comprida ficou')
row(724,'Se outro farol só desse um clarão de cada vez, como os distinguirias?')
line(40,748,555,748)
tx(40,776,'Para regressar, fala com o Tomás e escolhe «De dia» ou «No alto».',10,'B',green)
C.showPage()
C.save()
