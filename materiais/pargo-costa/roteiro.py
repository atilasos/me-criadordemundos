"""Falas e percursos individuais dos NPCs."""
from json import dumps

CHEGADA = (5,98,-31)
LOCAIS = {'Lia': (4,98,-27), 'Rui': (44,100,10), 'Eva': (14,98,1),
          'Tomás': (-129,2,-45), 'Inês': (-23,92,-5)}


def pista(texto):
    return '/tellraw @initiator ' + dumps({'rawtext':[{'text':texto}]},ensure_ascii=False)


PATIO = '/tp @initiator 22.5 98 0.5 90 -8'
INICIO = '/tp @initiator 5.5 98 -30.5 8 -7'
OFICINA = '/tp @initiator 44.5 104 -6.5 0 20'
MAR = '/tp @initiator -127.5 2 -48.5 -69 -18'
VISTA = '/tp @initiator -25.75 93 -2.5 134 50'

DIA = '/function costa/dia'
NOITE = '/function costa/noite'
VIGIA = [NOITE, MAR, pista('Conta os clarões brancos acima da arriba. Quando se repete o grupo? Fala com o Tomás para voltar ao dia.')]

FALAS = {
    'Lia': ('Faroleira',
        'Chegaste à Ponta do Pargo. Porque fica a luz tão alta se a torre só mede 14 m? Observa a arriba a partir do barco e do miradouro. Depois visita o Rui. O museu precisa de uma varanda.',
        [('Começar', ['/title @initiator times 10 70 15',
                      '/title @initiator subtitle Da arriba ao Atlântico',
                      '/title @initiator title A varanda do farol',
                      pista('Espreita do barco. Compara a torre e a parede de rocha. O Tomás ajuda-te a voltar.')]),
         ('No barco',[MAR]), ('Barco à noite',VIGIA), ('Miradouro',[VISTA]), ('Oficina',[OFICINA])]),
    'Rui': ('Construtor',
        'Há 14 metros de grade para os quatro lados da varanda. Que piso podemos cercar à justa? Cada aresta vale 1 m. Na grelha, testa se existe um retângulo maior com o mesmo contorno.',
        [('Uma pista',[pista('Conta só as arestas de fora. Num canto há duas. Quanto medem um lado curto e um comprido juntos?')]),
         ('Conferir',[pista('Multiplica o número de filas pelas peças de cada fila. Desenha as outras possibilidades com lados inteiros. Já fotografaste a tua solução?')]),
         ('Museu',[PATIO]),('Início',[INICIO])]),
    'Eva': ('Museu',
        'O farol entrou em serviço a 5 de junho de 1922. A luz está a 312 m de altitude. A torre mede 14 m. Mostra de onde se mede cada altura e explica onde colocarias a varanda.',
        [('Paisagem',[pista('O farol existe. A varanda, a oficina e o barco são da nossa história. A costa foi reduzida. Não contes os blocos da arriba para medir a altitude real.')]),
         ('Apresentar',[pista('Apresenta a planta, a área e o contorno. Que parte da paisagem queres preservar? Ouve uma sugestão e revê a proposta.')]),
         ('Oficina',[OFICINA]),('Início',[INICIO])]),
    'Tomás': ('Marinheiro',
        'Consegues ver a lanterna? À noite, conta os clarões entre duas pausas longas. O sinal repete-se sempre da mesma forma? A hora muda para todos neste mundo.',
        [('À noite',VIGIA), ('De dia',[DIA,MAR]), ('No alto',[DIA,VISTA]), ('Oficina',[DIA,OFICINA]), ('Museu',[DIA,PATIO]), ('Regressar',[DIA,INICIO])]),
    'Inês': ('Geógrafa',
        'O oceano Atlântico está aos teus pés. Vira-te e procura o caminho do farol. Que parte da altura da luz se deve à torre e que parte se deve ao relevo?',
        [('Uma pista',[pista('Compara duas medidas reais. A luz está a 312 m acima do mar. A torre mede 14 m desde a base. No jogo, a arriba foi reduzida.')]),
         ('No barco',[MAR]), ('Oficina',[OFICINA]), ('Início',[INICIO])])
}
