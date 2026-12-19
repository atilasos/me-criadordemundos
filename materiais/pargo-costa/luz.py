"""Característica Fl(3) W 20s do farol. As durações são em ticks de jogo."""
# Direção de Faróis, https://www.amn.pt/DF/Paginas/FaroldaPontadoPargo.aspx
# Os tempos alternam clarão e eclipse, a 20 ticks por segundo.
FASES = (10, 56, 10, 56, 10, 258)
FACES = ('-2 111 0 -2 113 1', '-1 111 -2 0 113 -2',
         '2 111 -1 2 113 0', '0 111 2 1 113 2')
ATIVO = 'if entity @a[tag=turno_pargo]'


def funcao_luz(centro, vidro):
    return [f'fill -1 112 -1 1 112 1 {centro}'] + [f'fill {face} {vidro}' for face in FACES]


def funcoes():
    # A primeira pausa dá ao cliente tempo para mudar de vista e carregar a torre.
    passo = ['scoreboard players add Pargo pargo_foco 1',
             f'execute if score Pargo pargo_foco matches {sum(FASES)+1}.. run scoreboard players set Pargo pargo_foco 1']
    inicio = 1
    for i,duracao in enumerate(FASES):
        etapa = 'clarao' if i%2==0 else 'eclipse'
        passo.append(f'execute if score Pargo pargo_foco matches {inicio} run function costa/{etapa}')
        inicio += duracao
    return {
        'noite': [
            'time set 18000',
            'execute unless entity @a[tag=turno_pargo] run function costa/preparar_luz',
            'tag @a add turno_pargo',
            'scoreboard players set Pargo pargo_foco -40',
            'function costa/eclipse',
        ],
        'preparar_luz': [
            'scoreboard objectives add pargo_foco dummy',
            'tickingarea add -16 0 -16 15 0 15 pargo_lanterna true',
        ],
        'relogio': [f'execute {ATIVO} run function costa/passo'],
        'passo': passo,
        'clarao': funcao_luz('sea_lantern','sea_lantern'),
        'eclipse': funcao_luz('air','white_stained_glass'),
        'dia': [
            'time set 3500',
            f'execute {ATIVO} run function costa/repor',
        ],
        'repor': [
            'tag @a remove turno_pargo',
            *funcao_luz('sea_lantern','white_stained_glass'),
            'scoreboard objectives remove pargo_foco',
            'tickingarea remove pargo_lanterna',
        ],
    }
