"""Falas, desafios e destinos. Cada guião tem cinco paragens com atalhos reversíveis."""
import json
from uuid import NAMESPACE_URL, uuid5

from paisagem import BASE, Edicao
from lugares import LUGARES

TITULOS = {
    'funchal': ('O Funchal de outros tempos', 'As legendas trocadas'),
    'agua': ('A viagem da água', 'Doze turnos de rega'),
    'cidade': ('A cidade matemática', 'Dez euros para o piquenique'),
    'viagem': ('A Madeira dos Descobrimentos', 'Duas ilhas, várias histórias'),
    'oficinas': ('A casa das oficinas', 'O meu plano de trabalho'),
}


def mensagem(t):
    return '/tellraw @initiator '+json.dumps({'rawtext':[{'text':t}]},ensure_ascii=False)


def salto(destino):
    x,y,z,yaw,pitch=destino
    return f'/tp @initiator {x+.5} {y} {z+.5} {yaw} {pitch}'


class Missao:
    def __init__(self,tema):
        self.tema=tema
        self.titulo,self.subtitulo=TITULOS[tema]
        self.pasta=BASE/tema
        self.m=LUGARES[tema]()
        self.locais={}
        self.falas={}
        self.destinos={}
        self.partilhadas={}

    def guia(self,nome,cargo,pos,destino,texto,*respostas):
        self.locais[nome]=pos
        self.destinos[nome]=destino
        self.falas[nome]=(cargo,texto,list(respostas))

    def construir(self):
        nome=self.tema
        nomes=list(self.locais)
        funcoes={}
        falas={}
        for i,(pessoa,(papel,texto,acoes)) in enumerate(self.falas.items()):
            botoes=[]
            if i==0:
                botoes.append(('Começar',['/title @initiator times 8 60 12',
                    '/title @initiator subtitle '+self.subtitulo,
                    '/title @initiator title '+self.titulo,
                    mensagem('Fala de novo comigo e escolhe uma paragem. Podemos repetir os desafios.')]))
            for label,acao in acoes:
                if isinstance(acao,tuple):
                    efeito,pista=acao
                    chave=f'{nome}/{efeito}'
                    funcoes[chave]=self.partilhadas[efeito]
                    cmds=['/function '+chave,mensagem(pista)]
                elif acao in self.destinos:
                    cmds=[salto(self.destinos[acao])]
                else:
                    cmds=[mensagem(acao)]
                botoes.append((label,cmds))
            if i>0:
                botoes.append(('Início',[salto(self.destinos[nomes[0]])]))
            assert 2<=len(botoes)<=6 and len(texto)<300
            falas[pessoa]=(papel,texto,botoes)
        for i,pessoa in enumerate(nomes):
            k='inicio' if i==0 else f'ponto{i+1}'
            funcoes[f'{nome}/{k}']=[salto(self.destinos[pessoa])[1:].replace('@initiator','@s')]
        chave='https://github.com/atilasos/me-criadordemundos/ilhas/'+nome
        return Edicao(self.titulo,self.pasta/(nome+'.mcworld'),self.destinos[nomes[0]][:3],
                      self.locais,falas,[nome+'_'+str(i+1) for i in range(len(nomes))],
                      'behavior_packs/Ilhas_'+nome+'/',str(uuid5(NAMESPACE_URL,chave)),
                      str(uuid5(NAMESPACE_URL,chave+'/dados')),[1,0,0],self.subtitulo,funcoes,
                      self.pasta/'capa.jpg')


def funchal(a):
    a.partilhadas={
        'datas':['fill 40 7 6 42 7 8 gold_block','fill 50 7 6 52 7 8 prismarine_bricks'],
        'limpar':['fill 40 7 6 42 7 8 gray_concrete','fill 50 7 6 52 7 8 gray_concrete']}
    a.guia('Clara','Arquivista',(32,8,18),(32,8,14,0,-6),
        'Estamos numa reconstituição imaginada do Funchal por volta de 1650. Trocaram as legendas da Sé e da fortaleza de São Lourenço. Segue a faixa cor de mel até à ponte. Qual começou primeiro?',
        ('Ponte','Ivo'),('Sé','Leonor'),('Fortaleza','Tomé'),('Arquivo','Rosa'))
    a.guia('Ivo','Barqueiro',(14,8,4),(18,8,4,90,-7),
        'Vim do cais com mercadorias. Da ponte vejo a ribeira, a torre e as muralhas. Consegues encontrar a minha rota? Distingue o que observas daquilo que só uma fonte pode confirmar.',
        ('Uma observação','Desenha a ponte e assinala o mar. A cor das telhas prova a idade da Sé?'),
        ('Sé','Leonor'),('Fortaleza','Tomé'))
    a.guia('Leonor','Canteira',(-6,8,-5),(-4,8,1,180,-21),
        'Observa o portal em arco e a torre. Segundo o Turismo da Madeira, a construção da Sé começou em 1493. O portal usa cantaria do Cabo Girão. Escreve uma legenda com uma observação e uma informação da fonte.',
        ('Século XIV','Em que ano termina o século XIV? Compara esse limite com 1493.'),
        ('Século XV','Certo. O século XV vai de 1401 a 1500. A data marca o início da construção.'),
        ('Fortaleza','Tomé'),('Arquivo','Rosa'))
    a.guia('Tomé','Guarda',(-17,8,6),(-14,8,4,90,-12),
        'A primeira função da fortaleza foi defender o Funchal. Segundo o Turismo da Madeira, a obra começou na primeira metade do século XVI. Porque faria sentido vigiar o mar a partir daqui?',
        ('Comparar','Marca 1493 e o período de 1501 a 1550 na mesma linha de tempo. O que vem primeiro?'),
        ('Sé','Leonor'),('Arquivo','Rosa'))
    a.guia('Rosa','Conservadora',(46,8,5),(46,8,10,180,4),
        'Que obra começou primeiro? Escolhe a ordem e explica a prova. Os dois mosaicos mudam para todos. Na grelha junto ao cais, cria um pormenor que identifique o monumento sem usar palavras.',
        ('Sé primeiro',('datas','Ouro para a Sé. Verde para a fortaleza. Lê as duas legendas corrigidas a um colega.')),
        ('Forte primeiro','A data da Sé é anterior a 1501. Revê o intervalo do século XVI.'),
        ('Repor mosaicos',('limpar','Mosaicos cinzentos. Outro par pode experimentar.')),
        ('Ponte','Ivo'))


def agua(a):
    def marcas(material):
        return [f'setblock {x+2+2*i} {17-x//6} 5 {material}' for x,n in [(4,2),(22,4),(40,6)] for i in range(n)]
    a.partilhadas={
        'abrir':['fill -12 19 -8 -12 22 -6 air','fill -12 19 -8 -12 19 -6 water',
                 'fill -13 20 -8 -13 20 -6 water','fill -11 19 -8 -11 19 -6 water'],
        'regar':marcas('sea_lantern'),
        'repor':['fill -13 20 -8 -13 20 -6 dark_prismarine','fill -11 19 -8 -11 19 -6 dark_prismarine',
                 'fill -12 19 -8 -12 22 -6 dark_oak_planks']+marcas('gray_concrete')}
    a.guia('Bia','Guia da nascente',(-56,27,-1),(-56,27,-4,0,0),
        'Segue a levada desde a nascente. Passa pelo túnel até à comporta de madeira. Repara nas alturas do caminho. Como chega a água aos poios sem subir a montanha?',
        ('Túnel','Dinis'),('Comporta','Luz'),('Poios','Nuno'),('Tanque','Ana'))
    a.guia('Dinis','Levadeiro',(-32,23,-3),(-36,23,-3,-90,0),
        'A levada aproveita um pequeno declive. Na realidade os túneis atravessam o relevo. Aqui os degraus foram exagerados. Compara a altura da nascente com a do tanque. Em que sentido desce a água?',
        ('Para o tanque','Sim. A nascente fica mais alta. Desenha uma seta no sentido em que a água se desloca.'),
        ('Para a nascente','Olha para o segundo número das coordenadas. Em qual dos extremos é mais elevado?'),
        ('Comporta','Luz'))
    a.guia('Luz','Responsável pela rega',(-14,20,-2),(-16,20,-4,-116,6),
        'A comporta fechada interrompe o canal. Prevê o que vais ver e abre-a. A mudança é partilhada. O modelo mostra o percurso da água. O tempo de rega vai ser representado por luzes.',
        ('Abrir comporta',('abrir','Observa a passagem na madeira. Segue agora até ao primeiro poio.')),
        ('Fechar e repor',('repor','Comporta fechada e luzes apagadas.')),
        ('Poios','Nuno'),('Tanque','Ana'))
    a.guia('Nuno','Agricultor',(9,17,2),(8,17,0,0,16),
        'Temos 12 turnos iguais de rega. Há 2, 4 e 6 filas de plantas nos três poios. Cada fila precisa da mesma água. Conta as filas e decide quantos turnos dar a cada terreno.',
        ('4, 4 e 4','O total está certo. Mas no primeiro poio cada fila teria dois turnos. E no terceiro?'),
        ('2, 4 e 6',('regar','Um turno por fila. Conta as marcas acesas no início das filas de cada poio.')),
        ('Tanque','Ana'),('Comporta','Luz'))
    a.guia('Ana','Guardiã do tanque',(58,8,8),(60,8,10,180,14),
        'Conta a viagem de uma gota, da nascente até aqui. Se amanhã só houver seis turnos, como podes manter a mesma proporção entre os poios? Explica com um desenho.',
        ('Ajuda','Metade da água para cada fila. Agrupa as filas duas a duas.'),
        ('Comparar','Um turno no primeiro poio, dois no segundo e três no terceiro. Soma e compara com doze.'),
        ('Poios','Nuno'),('Repor',('repor','A turma pode começar uma nova distribuição.')))


def cidade(a):
    a.partilhadas={'troco':['fill -29 7 1 -23 7 3 gold_block'],
                   'jardins':['fill 23 7 1 29 7 3 emerald_block'],
                   'repor':['fill -29 7 1 -23 7 3 gray_concrete','fill 23 7 1 29 7 3 gray_concrete']}
    a.guia('Mia','Organizadora',(0,8,-13),(0,8,-17,0,-4),
        'Tens 10 euros para o piquenique. Compra duas caixas de fruta, um pão e um sumo. Regista cada preço. Depois decide qual dos dois jardins é mais económico vedar.',
        ('Fruta e pão','Lia'),('Sumo e caixa','Hugo'),('Jardins','Sara'),('Projeto','Gui'))
    a.guia('Lia','Feirante',(-30,8,-19),(-30,8,-15,180,3),
        'Cada caixa de fruta custa 2,40 €. O pão custa 1,35 €. Para duas caixas e um pão, quanto deves reservar? Estima primeiro. O sumo paga-se na banca seguinte.',
        ('3,75 €','Contaste uma caixa. A encomenda pede duas.'),
        ('6,15 €','Duas caixas custam 4,80 €. Com o pão, reservaste 6,15 €. Falta o sumo.'),
        ('Sumo e caixa','Hugo'))
    a.guia('Hugo','Caixa',(-26,8,-6),(-26,8,-2,180,0),
        'O sumo custa 1,90 €. Pagas a encomenda completa com 10 €. Quanto recebes de troco? Se justificares a conta, mostra o recibo dourado no chão junto à banca.',
        ('1,95 €',('troco','A despesa é 8,05 €. Confirma somando a despesa e o troco.')),
        ('2,05 €','Experimenta completar de 8,05 € até 9 € e depois até 10 €.'),
        ('Preços','Lia'),('Jardins','Sara'))
    a.guia('Sara','Jardineira',(27,8,-20),(27,8,-16,180,26),
        'O jardim a poente mede 6 por 4 metros. O outro mede 8 por 3. Uma aresta vale um metro. Qual exige menos vedação? Percorre a borda de cada um e conta as filas.',
        ('6 por 4',('jardins','As duas áreas são 24 m². Os perímetros são 20 e 22 m. O mosaico verde marca a decisão.')),
        ('8 por 3','O lado curto engana. Soma também os dois lados compridos.'),
        ('Custam o mesmo','Mesma área garante o mesmo contorno? Testa a tua ideia.'),
        ('Projeto','Gui'))
    a.guia('Gui','Projetista',(29,8,18),(29,8,14,0,14),
        'Nas grelhas, desenha dois pisos diferentes com 24 quadrados. Quantos metros de vedação poupas com a tua escolha? Apresenta a planta e o recibo do piquenique.',
        ('Outra ideia','Experimenta organizar os 24 quadrados em três filas e depois em quatro.'),
        ('Repor sinais',('repor','Os dois mosaicos voltaram a cinzento. As construções dos alunos ficam intactas.')),
        ('Jardins','Sara'))


def viagem(a):
    a.guia('Eva','Cartógrafa',(10,3,1),(10,3,-3,0,-4),
        'Estamos numa viagem imaginada pelo século XV. Observa a carta sobre a mesa e distingue a ilha de areia da ilha verde. O que quer dizer descobrir uma ilha já desenhada num mapa?',
        ('A carta','Gil'),('Porto Santo','Joana'),('Madeira','Rita'),('Exposição','Simão'))
    a.guia('Gil','Leitor de cartas',(13,3,1),(12,3,4,137,16),
        'A Casa Colombo refere cartas náuticas do século XIV onde já aparece o arquipélago. A nossa mesa é uma miniatura. Aparecer num mapa prova que alguém já vivia nas ilhas?',
        ('Sim','Um mapa mostra conhecimento de um lugar. Que fonte seria precisa para demonstrar que havia moradores?'),
        ('Não basta','Exato. Conhecer a localização, desembarcar e povoar são afirmações diferentes.'),
        ('Porto Santo','Joana'))
    a.guia('Joana','Investigadora',(50,4,-43),(49,4,-39,180,-8),
        'O Turismo da Madeira situa a chegada portuguesa a Porto Santo em 1418 e à Madeira em 1419. A Casa Colombo propõe uma chegada a Porto Santo a partir de 1420. Como guardamos esta diferença na exposição?',
        ('Indicar a fonte','Escreve duas legendas com «segundo…». Sublinha a divergência e evita inventar uma certeza.'),
        ('Apagar uma data','Antes de apagar, identifica a instituição e a hipótese a que pertence cada data.'),
        ('Madeira','Rita'),('Voltar à carta','Gil'))
    a.guia('Rita','Guia do engenho',(-60,8,36),(-56,8,36,90,1),
        'Avançámos várias décadas. Os canaviais e os engenhos mudaram a paisagem. No açúcar trabalharam pessoas livres e pessoas escravizadas, privadas da liberdade. Que histórias ficam de fora se só contarmos os navios?',
        ('Olhar de novo','Procura a água, a roda e a cana. O que revela este cenário? Que parte precisa de documentos?'),
        ('Exposição','Simão'),('Porto Santo','Joana'))
    a.guia('Simão','Curador',(-48,8,32),(-44,8,32,90,1),
        'Na grelha, constrói um símbolo para o teu mapa. Apresenta duas datas com as fontes, uma mudança na paisagem e uma pergunta sobre as pessoas que aqui trabalharam.',
        ('Rever legenda','Separa o que vês na maqueta, o que leste e o que ainda queres investigar.'),
        ('Engenho','Rita'),('Porto Santo','Joana'))


def oficinas(a):
    a.guia('Inês','Conselho de turma',(0,8,1),(0,8,-3,0,0),
        'O que precisas de treinar hoje? Escreve um objetivo, escolhe uma oficina e combina de quem podes receber ajuda. No fim, todos apresentam uma descoberta. Podes mudar o plano se explicares porquê.',
        ('Azul · ponte','Nilo'),('Amarela · padrão','Eva'),('Vermelha · conto','Mara'),('Partilha','Duarte'))
    a.guia('Nilo','Oficina da ponte',(-30,8,2),(-27,8,0,90,12),
        'Entre as margens há seis blocos de vão. Constrói uma ponte com duas filas de largura, começando pela margem. Um colega testa a travessia. Que melhoria propõe?',
        ('Apoio','Faz uma fila de seis blocos. Quantos precisas para uma segunda fila igual?'),
        ('Desafio','Mantém o vão e aumenta a largura para três filas. Prevê quantos blocos vão faltar.'),
        ('Partilha','Duarte'))
    a.guia('Eva','Oficina dos padrões',(1,8,-25),(1,8,-21,180,11),
        'Observa a fila colorida ao fundo. Constrói na grelha a continuação do padrão. Pede a um colega para descobrir a regra sem lha dizeres.',
        ('Apoio','Lê as cores em voz alta. Qual é o grupo mais curto que se repete?'),
        ('Desafio','Se a sequência continuar, qual será a cor da peça número vinte? Convence o colega.'),
        ('Partilha','Duarte'))
    a.guia('Mara','Oficina das histórias',(33,8,3),(30,8,3,-90,3),
        'No fundo da caixa apareceu uma chave coberta de sal. Que porta abriria? Escreve ou conta um final. Constrói na grelha uma pista que o leitor consiga interpretar.',
        ('Apoio','Escolhe uma personagem, um lugar e um problema. Liga as ações com «por isso».'),
        ('Desafio','Conta o mesmo acontecimento do ponto de vista da pessoa que perdeu a chave.'),
        ('Partilha','Duarte'))
    a.guia('Duarte','Anfiteatro',(0,9,24),(0,8,18,0,-7),
        'Apresenta a primeira ideia e o que alteraste. Quem ouve faz uma pergunta e dá uma sugestão concreta. Regista no plano o que conseguiste, a ajuda que deste e o próximo passo.',
        ('Rever a ponte','Nilo'),('Rever o padrão','Eva'),('Rever o conto','Mara'),
        ('Terminar','Completa a frase «Agora consigo…». Mostra uma prova e marca um objetivo para a próxima sessão.'))


def preparar(nome):
    a=Missao(nome)
    dict(funchal=funchal,agua=agua,cidade=cidade,viagem=viagem,oficinas=oficinas)[nome](a)
    return a

