"""Marcos de orientação nos cruzamentos da encosta e ao longo dos jardins."""

from encosta import AR, BAS, CINZA

# Quem se aproxima lê o destino nessa direção. Ao voltar vê o percurso inverso.
SINAIS = [
    (-117, -42, 'S', 'Largo da Fonte|Igreja >|Cestos >', 'Colégio|Portão'),
    (-92, -45, 'O', 'Caminho|do Monte|Igreja', 'Colégio|e Belvedere'),
    (-117, -55, 'S', 'Largo da Fonte|Ponte e parque', 'Colégio|< Igreja'),
    (-124, -129, 'S', 'Largo da Fonte|Ponte >|Jardim >', 'Colégio|C. do Monte'),
    (-111, -191, 'O', 'Largo da Fonte|Antiga estação|Coreto', 'Saída|C. do Monte'),
    (-83, -131, 'S', 'Largo da Fonte|Coreto', 'Jardim do Monte|Lago e igreja'),
    (-61, -162, 'S', 'Largo da Fonte|e estação', 'Adro da igreja'),
    (16, -69, 'O', 'Caminho|das Babosas|Monte Palace', 'Igreja|e colégio'),
    (64, -89, 'O', 'Monte Palace|Teleférico|Babosas', 'Igreja|Carros de cesto'),
    (91, -119, 'O', 'Monte Palace|Desce à direita|Teleférico|em frente', 'Igreja|Jardim do Monte'),
    (116, -108, 'N', 'Teleférico|e Babosas', 'Monte Palace|e igreja'),
    (150, -69, 'O', 'Teleférico|Cais e cabina|Babosas', 'Monte Palace|e igreja'),
    (195, -88, 'O', 'Babosas|Largo e capela', 'Teleférico|Plataforma'),
    (234, -96, 'O', 'Babosas|Miradouro', 'Teleférico|e igreja'),
    (270, -129, 'S', 'Capela|Miradouro >', 'Teleférico|Monte Palace'),
    (-131, 47, 'O', 'Belvedere|Pagode|Lago central', 'Colégio|e igreja'),
    (-68, 80, 'O', 'Pagode|Lago central', 'Colégio|e Belvedere'),
    (-20, 14, 'O', 'Jardim oriental|Saída norte', 'Pagode|Belvedere'),
    (118, -63, 'N', 'Jardim oriental|Ponte e lago', 'Monte Palace|Saída norte'),
    (60, 50, 'E', 'Lago central|Palácio', 'Jardim oriental|Ponte e saída'),
    (34, 91, 'N', 'Lago central|e cascata', 'Jardim oriental'),
    (-25, 128, 'E', 'Palácio|e galeria', 'Lago central|e cascata'),
]

CANDEEIROS = [
    (-112, -49),
    (-102, -44),
    (-87, -52),
    (-77, -47),
    (-63, -55),
    (-131, -30),
    (-140, -16),
    (-149, -1),
    (-124, -65),
    (-120, -84),
    (-128, -104),
    (-123, -119),
    (-128, -144),
    (-117, -162),
    (-120, -178),
    (-82, -124),
    (-89, -147),
    (-75, -165),
    (-64, -149),
    (-56, -170),
    (-14, -54),
    (7, -73),
    (24, -72),
    (42, -83),
    (59, -85),
    (76, -110),
    (89, -125),
    (106, -127),
    (124, -108),
    (129, -89),
    (144, -80),
    (188, -92),
    (210, -92),
    (227, -101),
    (240, -109),
    (257, -123),
    (274, -134),
    (-154, 31),
    (-144, 39),
    (-121, 48),
    (-101, 49),
    (-79, 67),
    (47, 8),
    (30, -5),
    (7, 12),
    (-13, 17),
    (-34, 26),
    (-47, 45),
    (-48, 59),
    (116, -91),
    (126, -72),
    (106, -49),
    (104, -29),
    (88, -6),
    (74, 40),
    (49, 49),
    (44, 70),
    (41, 80),
    (31, 96),
    (24, 121),
    (4, 127),
    (-15, 127),
    (-36, 105),
]


def construir(m):
    for x, z, lado, ida, volta in SINAIS:
        y = m.y(x, z)
        assert m.b(x, y, z) == AR and m.b(x, y - 1, z) in (BAS, CINZA, 'smooth_stone', 'andesite')
        m.placa(x, y, z, lado, ida, volta)
    for x, z in CANDEEIROS:
        y = m.y(x, z)
        assert all(m.b(x, y + k, z) == AR for k in range(6)), (x, y, z)
        m.poste(x, y, z)
