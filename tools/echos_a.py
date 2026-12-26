"""Les oiseaux et les volants : hiboux, horloges, chauves-souris, orateurs, chanteurs, papiers, orages et girouette."""

import math

from atelier import *
from pix import Art


def tourne(pts, cx, cy, deg):
    """Les mêmes points, penchés autour de (cx, cy)."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


def rond(x, y, rx, ry, n=28, rot=0):
    """Les points d'une ellipse, pour la pencher ou la découper."""
    pts = [(x + rx * math.cos(2 * math.pi * i / n), y + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
    return tourne(pts, x, y, rot) if rot else pts


def festons(a, rangs, c=3, clair=None, r=2.6, **o):
    """Des plumes en écailles, rang par rang : ((y, (x, x...)), ...)."""
    for y, xs in rangs:
        for x in xs:
            a.l([(x - r, y - r * 0.4), (x, y + r * 0.6), (x + r, y - r * 0.4)], 0.55, 0.55, c, noline=1, **o)
            if clair:
                point(a, x - 0.5, y - 1.2, clair, **o)


def trois_points(a, x, y, r, c=15, **o):
    """Le signe « donc » : trois points en triangle, la marque de la famille Logibou."""
    for dx, dy in ((0, -r * 1.4), (-r * 1.5, r * 1.1), (r * 1.5, r * 1.1)):
        a.e(x + dx, y + dy, r, r, c, flat=1, noline=1, **o)


# ---------------------------------------------------------------- la famille Logibou : une question qui grandit
HIBOU = (
    '#122430 #ffffff '
    '#14505a #1e7c7c #34ac9c #7ad8b8 '  # le plumage sarcelle
    '#8a6a68 #c8a48c #eeddb8 #fff6dc '  # la crème du disque et du ventre
    '#6a3420 #b4621c #eca02c #ffd458 '  # bec, pattes, bois, laiton
)


# Logibou : la tête penchée, une aile levée bien haut, il attend qu'on l'interroge.
def logibou():
    a = Dessin(HIBOU + '#ffe878', tex='plume')
    T = lambda pts: tourne(pts, 30, 40, -13)
    # la queue
    a.p([(36, 50), (50, 56), (46, 58), (48, 61), (40, 59), (34, 56)], 4)
    a.l([(39, 53), (47, 57)], 0.5, 0.5, 5, noline=1)
    # l'aile levée, au bout de laquelle les rémiges font des doigts
    a.b([(40, 46), (45, 34), (47, 24), (46, 17), (50, 21), (51, 14), (54, 20), (57, 17), (57, 27), (54, 38), (47, 49)], 'A')
    a.l([(50, 22), (50, 32), (46, 42)], 0.6, 0.6, 6, noline=1)
    a.l([(54, 23), (53, 34), (48, 45)], 0.6, 0.6, 3, noline=1)
    for y, x in ((29, 49), (34, 47.5), (39, 46)):
        a.l([(x, y), (x + 3, y + 2), (x + 6, y - 1)], 0.5, 0.5, 4, noline=1)
    # le corps, rond comme un oeuf
    a.e(30, 46, 17, 13, 'A')
    a.e(29, 49, 11.5, 10, 'B', tex='lisse')
    for x, y in ((21, 45), (37, 45), (23, 55), (35, 55)):
        a.l([(x - 1.5, y), (x, y + 1.6), (x + 1.5, y)], 0.55, 0.55, 8, noline=1, face=1)
    trois_points(a, 29, 51, 1.7, 13, face=1)
    # les pattes
    for x in (23, 35):
        a.e(x, 59.5, 4, 2.2, 'C')
        a.l([(x - 1.2, 59), (x - 1.4, 61.5)], 0.45, 0.45, 11, noline=1)
        a.l([(x + 1.4, 59), (x + 1.6, 61.5)], 0.45, 0.45, 11, noline=1)
    # l'aile sage, repliée
    a.b([(16, 40), (11, 46), (11, 53), (17, 58), (18, 50), (20, 43)], 'A')
    a.l([(14, 46), (13.5, 52), (16, 56)], 0.6, 0.6, 3, noline=1)
    # la tête, penchée ; une aigrette droite, l'autre qui se courbe en point d'interrogation
    a.p(T([(13, 24), (11, 7), (25, 17)]), 'A')
    a.p(T([(14, 20), (13, 11), (20, 17)]), 3, noline=1)
    a.l(T(courbe([(42, 19), (46, 9), (43, 3), (37, 4), (37, 9)])), 4.2, 1.2, 'A')
    a.p(T(rond(30, 29, 19, 15.5)), 'A')
    a.p(T(rond(21.5, 30.5, 10, 10.5)), 'B', tex='lisse')
    a.p(T(rond(38.5, 30.5, 10, 10.5)), 'B', tex='lisse')
    a.p(T([(30, 24), (23, 17), (30, 19), (37, 17)]), 'A', face=1)
    for x, y in ((24, 17.5), (30, 16), (36, 17.5)):
        a.e(*T([(x, y)])[0], 1.1, 1.1, 6, face=1, flat=1, noline=1)
    for k, x in enumerate((22, 38)):
        X, Y = T([(x, 30)])[0]
        oeil(a, X, Y, 4.6, iris=13, sens=1 - 2 * k)
    a.p(T([(27, 34), (33, 34), (30, 41)]), 'C', face=1)
    a.p(T([(27.5, 34), (32.5, 34), (30, 36)]), 14, face=1, noline=1)
    a.e(*T([(15, 37)])[0], 2.4, 1.2, 8, face=1, flat=1, noline=1)
    a.e(*T([(45, 37)])[0], 2.4, 1.2, 8, face=1, flat=1, noline=1)
    # l'ombre de la tête sur le ventre
    a.l(T(courbe([(19, 44), (30, 45.5), (42, 43)])), 0.8, 0.8, 7, noline=1, face=1)
    # de dos : la nuque, les trois points, les plumes du manteau et la queue en éventail
    a.p(T(rond(30, 29, 17, 13.5)), 'A', back=1)
    trois_points(a, 29, 26, 2.0, 15, back=1)
    festons(a, ((21, (19, 25, 37)), (33, (17, 23, 29, 35, 41)), (38, (20, 26, 32, 38))), 4, 6, back=1)
    a.l(courbe([(16, 40), (30, 43), (44, 38)]), 1.0, 1.0, 9, back=1, noline=1)
    festons(a, ((46, (20, 26, 34, 40)), (51, (17, 23, 37, 43))), 3, 6, r=3, back=1)
    a.b([(25, 43), (30, 41), (36, 44), (40, 54), (34, 50), (30, 56), (26, 50), (20, 54)], 4, back=1)
    a.l([(30, 43), (30, 52)], 0.6, 0.6, 15, back=1, noline=1)
    a.l([(27, 45), (23, 51)], 0.6, 0.6, 5, back=1, noline=1)
    a.l([(33, 45), (37, 51)], 0.6, 0.6, 5, back=1, noline=1)
    return a


# Syllogibou : grandi en hauteur, l'aile dans le dos, il se penche pour relire un panneau, monocle en avant.
def syllogibou():
    a = Dessin(HIBOU + '#c8f4ff', tex='plume')
    # la queue, longue, à trois pointes
    a.p([(38, 40), (56, 50), (53, 52), (60, 57), (52, 56), (55, 62), (42, 54), (36, 48)], 'A')
    a.l([(42, 45), (55, 55)], 0.6, 0.6, 6, noline=1)
    # les longues pattes, et les culottes de plumes
    for x, x2 in ((26, 24), (37, 39)):
        a.l([(x, 47), (x2, 58)], 1.6, 1.4, 12)
        a.p([(x2 - 5, 61.5), (x2 - 2, 57.5), (x2 + 2, 57.5), (x2 + 4, 61.5), (x2, 60)], 'C')
        a.e(x, 48, 3.6, 4.2, 'A')
    # le corps, penché vers le panneau
    a.b([(21, 24), (33, 23), (43, 31), (46, 44), (38, 51), (26, 49), (19, 38)], 'A')
    a.b([(21, 28), (29, 28), (35, 37), (34, 47), (26, 47), (21, 39)], 'B', tex='lisse', face=1)
    # trois propositions : trois chevrons, le dernier en or
    for y, c in ((33, 8), (38, 8), (43, 13)):
        a.l([(23, y), (27.5, y + 2.5), (32, y)], 0.8, 0.8, c, noline=1, face=1)
    # l'aile repliée dans le dos, comme des mains de professeur
    a.b([(35, 27), (45, 32), (49, 44), (46, 49), (39, 45), (37, 36)], 'A')
    a.l([(40, 33), (45, 40), (46, 47)], 0.6, 0.6, 6, noline=1)
    a.l([(38, 38), (42, 44), (43, 47)], 0.5, 0.5, 3, noline=1)
    # la tête, en avant et de côté
    a.p([(31, 14), (43, 2), (39, 8), (46, 8), (37, 19)], 'A')
    a.p([(16, 12), (9, 2), (13, 7), (20, 5), (23, 11)], 'A')
    a.p(rond(27, 19, 15.5, 12.5, rot=10), 'A')
    a.p(rond(20, 20, 8.5, 9, rot=10), 'B', tex='lisse', face=1)
    a.p(rond(34, 22, 7.5, 8.5, rot=10), 'B', tex='lisse', face=1)
    # les sourcils en broussaille
    a.l([(12, 13), (19, 10), (26, 15)], 1.3, 0.7, 5, face=1, noline=1)
    a.l([(29, 16), (36, 13.5), (43, 18)], 0.7, 1.3, 5, face=1, noline=1)
    # un oeil normal, l'autre énorme derrière le monocle
    oeil(a, 34.5, 22, 3.0, iris=13, sens=-1)
    a.e(19, 20, 8, 8, 12, face=1, flat=1)
    a.e(19, 20, 6.6, 6.6, 15, face=1, flat=1, noline=1)
    oeil(a, 19, 20.3, 4.4, iris=13, sens=-1)
    anneau(a, 19, 20, 7.4, 7.4, 0.7, 14, face=1)
    a.l([(14.5, 16), (16.5, 14.5)], 0.6, 0.6, 2, face=1, noline=1)
    a.l(courbe([(25, 25), (30, 33), (33, 37), (37, 34)]), 0.55, 0.55, 14, face=1, noline=1)
    a.p([(24, 25.5), (30, 26.5), (26, 32)], 'C', face=1)
    a.l([(25, 26.5), (29, 27.2)], 0.5, 0.5, 14, face=1, noline=1)
    # le panneau : un poteau de bois et sa planche couverte de gribouillis
    a.p([(8, 46), (12, 46), (12.5, 62), (7.5, 62)], 'C', tex='bois')
    a.p([(2, 36), (16, 34), (21, 39), (17, 46), (3, 47)], 'C', tex='bois')
    for y, x1 in ((39, 15), (42, 16), (45, 11)):
        a.l([(5, y), (7, y - 0.7), (9, y + 0.3), (x1, y - 0.6)], 0.5, 0.5, 11, noline=1)
    a.e(16.5, 40, 1, 1, 14, flat=1, noline=1)
    a.l([(3, 62), (6, 58), (8, 62), (13, 59), (15, 62)], 0.9, 0.5, 5)
    # de dos : la nuque rayée, l'aile et les trois plumes croisées
    a.p(rond(27, 19, 13.5, 10.5, rot=10), 'A', back=1)
    trois_points(a, 28, 18, 1.8, 14, back=1)
    festons(a, ((14, (20, 34)), (24, (19, 24, 29, 34)), (27.5, (27, 32))), 4, 6, r=2.3, back=1)
    a.b([(22, 29), (33, 27), (42, 34), (44, 46), (36, 50), (25, 46)], 'A', back=1)
    for k, y in enumerate((30, 35, 40)):
        a.l([(26 + k, y), (32 + k, y + 3.5), (39 + k, y + 1)], 0.9, 0.9, 9 if k < 2 else 13, back=1, noline=1)
    for x0, x1 in ((29, 31), (34, 40), (39, 49)):
        a.l([(x0, 46), (x1, 58)], 2.8, 1.0, 'A', back=1)
        a.l([(x0, 48), (x1, 56)], 0.5, 0.5, 6, back=1, noline=1)
    return a


# Théorhibou : un grand-duc dont l'aile déployée est un tableau noir ; l'ancienne preuve barrée, la meilleure entourée.
def theorhibou():
    a = Dessin(HIBOU + '#f4fff8', tex='plume')
    # l'aile-tableau, immense, qui monte d'un seul côté
    a.b([(36, 34), (44, 24), (46, 10), (50, 3), (56, 1), (63, 5), (60, 10), (64, 16), (60, 21), (63, 29), (59, 33),
         (62, 42), (56, 44), (56, 52), (45, 52)], 'A')  # fmt: skip
    a.p([(44, 25), (48, 7), (58, 7), (59, 40), (51, 46), (42, 41)], 3, tex='lisse')
    for x, y in ((60, 9), (60, 19), (59, 31), (56, 43)):
        a.l([(x - 4, y - 1), (x, y + 1)], 0.6, 0.6, 6, noline=1)
    # la craie : un vieux triangle barré, puis un meilleur, entouré
    a.l([(47, 19), (51.5, 10), (56, 19), (47, 19)], 0.55, 0.55, 5, noline=1)
    a.l([(46, 11), (57, 20)], 0.7, 0.7, 12, noline=1)
    anneau(a, 51, 32, 7.2, 7.2, 0.55, 15)
    a.l([(44.2, 34.5), (51, 25), (57.5, 34.5), (44.2, 34.5)], 0.6, 0.6, 14, noline=1)
    a.l([(51, 25), (51, 34.5)], 0.45, 0.45, 15, noline=1)
    a.l([(51, 32), (53, 32), (53, 34)], 0.4, 0.4, 15, noline=1)
    for x, y in ((47, 42), (51, 42), (55, 41)):
        point(a, x, y, 14)
    # le corps, large et droit
    a.b([(12, 30), (30, 26), (44, 34), (48, 48), (40, 58), (20, 58), (9, 48)], 'A')
    a.b([(17, 34), (29, 36), (39, 34), (38, 50), (29, 57), (19, 50)], 'B', tex='lisse', face=1)
    for y, n in ((42, 4), (47, 3), (52, 2)):
        for i in range(n):
            x = 29 + (i - (n - 1) / 2) * 5.5
            a.l([(x - 1.8, y), (x, y + 1.8), (x + 1.8, y)], 0.6, 0.6, 8, noline=1, face=1)
    # les serres sur une pile de deux gros livres
    a.p([(8, 57), (46, 57), (47, 60), (8, 60)], 'C', tex='tissu')
    a.p([(12, 60), (51, 60), (51, 63), (12, 63)], 12)
    a.l([(14, 61.5), (49, 61.5)], 0.6, 0.6, 9, noline=1)
    for x in (20, 36):
        a.e(x, 56, 5, 2.6, 'C')
        for d in (-2.5, 0.5, 3.5):
            a.l([(x + d - 0.5, 56), (x + d - 1, 59.5)], 0.9, 0.4, 13)
    # l'autre aile, repliée, une craie entre deux rémiges
    a.b([(13, 31), (6, 40), (4, 52), (8, 56), (9, 50), (13, 54), (16, 46), (18, 36)], 'A')
    a.l([(9, 40), (7.5, 50)], 0.6, 0.6, 6, noline=1)
    a.l([(13, 40), (11.5, 50)], 0.6, 0.6, 3, noline=1)
    a.l([(9, 45), (20, 40)], 1.4, 1.4, 2, face=1)
    a.b([(10, 41), (15, 40), (16, 46), (11, 48)], 'A', face=1)
    # la tête : deux longues aigrettes qui retombent en sourcils de vieux savant
    a.p([(9, 16), (2, 2), (11, 6), (13, 2), (21, 12)], 'A')
    a.p([(37, 12), (44, 3), (41, 12), (44, 14), (39, 20)], 'A')
    a.e(25, 22, 17, 14, 'A')
    a.p(rond(18, 23, 9, 9.5), 'B', tex='lisse', face=1)
    a.p(rond(33, 23, 8.5, 9.5), 'B', tex='lisse', face=1)
    oeil(a, 18.5, 24, 3.6, iris=13)
    oeil(a, 32.5, 24, 3.6, iris=13)
    # paupières lourdes : il réfléchit
    a.l([(13, 20.5), (24, 21)], 1.6, 1.6, 8, face=1, noline=1)
    a.l([(27, 21), (38, 20.5)], 1.6, 1.6, 8, face=1, noline=1)
    a.l([(3, 6), (9, 15), (17, 17), (25, 21)], 0.7, 2.0, 'B', face=1)
    a.l([(43, 7), (38, 15), (31, 17), (25, 21)], 0.7, 2.0, 'B', face=1)
    # le bec, et la barbe de plumes
    a.p([(22, 27), (29, 27), (26, 35), (23.5, 32)], 'C', face=1)
    a.l([(23, 28), (27.5, 28)], 0.5, 0.5, 14, face=1, noline=1)
    a.p([(14, 31), (21, 32), (25.5, 37), (30, 32), (37, 31), (33, 37), (30, 36), (25.5, 43), (21, 36), (18, 37)], 10, face=1)
    trois_points(a, 25.5, 14, 1.3, 15, face=1)
    # de dos : le manteau de théorèmes
    a.e(25, 22, 15, 12, 'A', back=1)
    trois_points(a, 25, 20, 2.2, 14, back=1)
    festons(a, ((15, (17, 33)), (27, (14, 20, 26, 32, 38))), 4, 6, back=1)
    a.b([(12, 33), (25, 30), (38, 33), (43, 50), (34, 60), (25, 55), (16, 60), (8, 50)], 'A', back=1)
    a.l([(25, 34), (17, 48), (33, 48), (25, 34)], 0.8, 0.8, 14, back=1, noline=1)
    anneau(a, 25, 43.5, 9.8, 9.8, 0.7, 15, back=1)
    for x in (13, 19, 31, 37):
        a.l([(x, 49), (x + (x - 25) * 0.2, 57)], 0.6, 0.6, 6, back=1, noline=1)
    return a


ARTS = {'Logibou': logibou, 'Syllogibou': syllogibou, 'Théorhibou': theorhibou}


# ---------------------------------------------------------------- la famille Tictoque : une horloge vivante
HORLOGE = (
    '#241a2c #ffffff '
    '#6a3a22 #a0622a #d0933c #f4c870 '  # le laiton et le plumage
    '#8c7468 #cdb89c #f2e6c8 #fffaea '  # le cadran
    '#2c3458 #465684 #6c80ac #a4b8d8 '  # l'acier bleui
)


def cadran(a, x, y, r, h=(0, 0), m=(0, 0), tour='A', **o):
    """Un cadran cerclé, ses douze heures et deux aiguilles (bouts en h et m, relatifs au centre)."""
    a.e(x, y, r + 2.4, r + 2.4, tour, tex='metal', **o)
    a.e(x, y, r, r, 'B', tex='lisse', **o)
    for i in range(12):
        t = math.radians(30 * i)
        point(a, x - 0.5 + math.sin(t) * (r - 1.6), y - 0.5 - math.cos(t) * (r - 1.6), 3 if i % 3 == 0 else 8, **o)
    a.l([(x, y), (x + h[0], y + h[1])], 1.1, 0.7, 1, noline=1, **o)
    a.l([(x, y), (x + m[0], y + m[1])], 0.8, 0.4, 12, noline=1, **o)


# Tictoque : un poussin dont la coquille est une montre à gousset ouverte ; en avance, et bien désolé.
def tictoque():
    a = Dessin(HORLOGE + '#e8543c', tex='plume')
    # la chaîne, en guise de queue
    for x, y in ((47, 55), (51, 57), (55, 56), (57, 52), (56, 48)):
        anneau(a, x, y, 2.4, 1.8, 0.7, 5, rot=30 if x % 2 else -40)
    a.e(56, 44.5, 1.8, 1.8, 15)
    # le couvercle ouvert, derrière, comme un chapeau de coquille
    a.p(rond(47, 29, 9, 15, rot=34), 'A', tex='metal')
    a.p(rond(46, 29.5, 6.4, 12, rot=34), 3, tex='lisse')
    a.l([(42, 33), (51, 23)], 0.5, 0.5, 5, noline=1)
    # les pattes
    for x in (24, 37):
        a.l([(x, 54), (x, 60)], 1.3, 1.3, 'A')
        a.p([(x - 4, 62), (x - 1, 59), (x + 2, 59), (x + 4, 62), (x, 61)], 'A')
    # la montre : le ventre du poussin
    cadran(a, 30, 46, 12, h=(-7, 2), m=(5, 6), tour='C')
    # la tête qui dépasse, un peu rentrée dans les épaules
    a.e(29, 28, 13, 11.5, 'A')
    a.p(rond(28, 30, 9.5, 8), 6, face=1, noline=1)
    # la couronne du remontoir sur le crâne, et son anneau
    a.p([(27, 17), (31, 17), (31, 12), (27, 12)], 'C', tex='metal')
    a.p([(24, 9), (34, 9), (33, 13), (25, 13)], 'C', tex='metal')
    for x in (26, 28.5, 31):
        a.l([(x, 9.5), (x, 12.5)], 0.45, 0.45, 11, noline=1)
    anneau(a, 29, 6, 4, 3, 0.9, 13)
    # le regard en coin, navré
    oeil(a, 23, 27, 3.4, sens=1)
    oeil(a, 34, 27, 3.4, sens=1)
    a.l([(18.5, 23), (25, 20.5)], 0.8, 0.8, 3, face=1, noline=1)
    a.l([(32, 20.5), (38.5, 23)], 0.8, 0.8, 3, face=1, noline=1)
    a.p([(26, 31.5), (31, 31.5), (28.5, 36)], 'C', face=1)
    a.l([(26.5, 32), (30.5, 32)], 0.45, 0.45, 14, face=1, noline=1)
    a.e(19, 32, 2.2, 1.2, 15, face=1, flat=1, noline=1)
    a.e(38, 32, 2.2, 1.2, 15, face=1, flat=1, noline=1)
    # la goutte de sueur
    a.p([(44, 9), (46.5, 14), (44, 16), (41.5, 14)], 14, face=1)
    point(a, 43, 13, 2, face=1)
    # les petites ailes jointes devant : « pardon »
    a.b([(15, 35), (20, 36), (28, 39), (27, 42.5), (20, 42), (15, 39)], 'A', face=1)
    a.b([(43, 35), (38, 36), (30, 39), (31, 42.5), (38, 42), (43, 39)], 'A', face=1)
    a.l([(17, 38), (24, 40)], 0.5, 0.5, 4, face=1, noline=1)
    a.l([(41, 38), (34, 40)], 0.5, 0.5, 4, face=1, noline=1)

    # de dos : le fond du boîtier, gravé, avec sa clef de remontage
    a.e(30, 44, 13.5, 13, 'A', tex='metal', back=1)
    anneau(a, 30, 44, 10.5, 10, 0.55, 4, back=1)
    anneau(a, 30, 44, 6, 6, 0.55, 6, back=1)
    a.l([(30, 44), (30, 52)], 1.2, 1.2, 12, back=1)
    a.e(26, 53, 4, 3, 'C', tex='metal', back=1)
    a.e(34, 53, 4, 3, 'C', tex='metal', back=1)
    a.e(30, 44, 2, 2, 1, back=1)
    a.e(29, 27, 11.5, 10, 'A', back=1)
    festons(a, ((24, (23, 29, 35)), (29, (20, 26, 32, 38)), (34, (23, 29, 35))), 4, 6, back=1)
    a.p([(27, 16), (31, 16), (29, 22)], 'C', back=1)
    a.b([(14, 37), (19, 36), (22, 44), (18, 48), (13, 42)], 'A', back=1)
    a.b([(46, 37), (41, 36), (38, 44), (42, 48), (47, 42)], 'A', back=1)
    return a


# Horlobec : une poule-coucou de profil, grelots de réveil en crête, qui couve l'heure ; son oeuf dur attend au coquetier.
def horlobec():
    a = Dessin(HORLOGE + '#e8543c', tex='plume')
    # la queue : trois aiguilles de pendule qui se dressent
    for pts, bout in (([(42, 33), (50, 18), (51, 9)], (51, 8)), ([(43, 36), (56, 25), (59, 17)], (59, 16)),
                      ([(43, 39), (55, 36), (60, 30)], (60.5, 29))):  # fmt: skip
        a.l(courbe(pts), 2.6, 0.9, 'C', tex='metal')
        astre(a, bout[0], bout[1], 3.4, 13, 0.4)
    # les longues pattes
    for x, x2 in ((28, 26), (39, 40)):
        a.l([(x, 49), (x2 + 1, 55), (x2, 60)], 1.3, 1.1, 5)
        a.p([(x2 - 5.5, 62), (x2 - 1, 59), (x2 + 2, 59.5), (x2 + 3, 62), (x2, 61)], 'A')
    # le corps, profil vers la gauche
    a.b([(18, 27), (27, 33), (41, 31), (49, 38), (46, 49), (35, 53), (23, 50), (16, 40)], 'A')
    # le plastron
    a.b([(17, 33), (23, 37), (24, 46), (20, 47), (16, 40)], 'B', tex='lisse', face=1)
    for x, y in ((19, 38), (21, 42), (18, 43)):
        a.l([(x - 1, y), (x, y + 1), (x + 1, y)], 0.5, 0.5, 8, face=1, noline=1)
    # le cadran sur le flanc
    cadran(a, 34, 42, 7.5, h=(3.5, -2.5), m=(-1, -5.5), face=1)
    # l'aile en volet, au-dessus du cadran, comme la porte d'un coucou
    a.b([(34, 31), (45, 30), (52, 36), (48, 38), (50, 42), (45, 42), (43, 36)], 'C', face=1)
    a.l([(37, 32), (47, 35)], 0.5, 0.5, 14, face=1, noline=1)
    # le cou et la tête
    a.b([(13, 14), (25, 14), (28, 26), (27, 36), (18, 34), (14, 26)], 'A')
    a.e(19, 18, 11, 10, 'A')
    a.p(rond(17, 19, 7, 7), 'B', tex='lisse', face=1)
    oeil(a, 17.5, 18, 3.4, iris=13, sens=-1, doux=-1)
    # le grand bec en aiguille
    a.p([(11, 19), (1, 24), (2, 26), (7, 25), (13, 25)], 'A', tex='metal')
    a.p([(12, 18.5), (1, 23.5), (13, 22)], 6, noline=1)
    a.l([(3, 24), (13, 22.5)], 0.45, 0.45, 1, noline=1)
    a.p([(8, 26), (13, 25), (11, 31)], 15, face=1)  # la caroncule
    # la crête : deux grelots de réveil et leur marteau
    a.e(14, 9, 4.6, 4.2, 'C', rot=-25, tex='metal')
    a.e(24.5, 9, 4.6, 4.2, 'C', rot=25, tex='metal')
    a.l([(19.3, 10), (19.3, 3.5)], 0.6, 0.6, 1, noline=1)
    a.e(19.3, 3.5, 1.7, 1.7, 15)
    for x, y in ((12, 7), (23, 7)):
        point(a, x, y, 2)
    a.l([(7, 5), (9.5, 7)], 0.5, 0.5, 2, noline=1)
    a.l([(31.5, 5), (29, 7)], 0.5, 0.5, 2, noline=1)
    # l'oeuf dur dans son coquetier, et la vapeur
    a.e(9, 48.5, 4.6, 6, 'B', tex='lisse')
    a.p([(3.5, 49), (14.5, 49), (12, 55), (6, 55)], 'C', tex='metal')
    a.p([(7.5, 55), (10.5, 55), (12.5, 60), (5.5, 60)], 'C', tex='metal')
    a.l([(4.5, 50.5), (13.5, 50.5)], 0.6, 0.6, 15, noline=1)
    a.l(courbe([(7, 41), (5, 38), (8, 36), (6, 33)]), 0.7, 0.4, 2, noline=1)
    a.l(courbe([(11, 40), (13, 37), (11, 35)]), 0.6, 0.4, 2, noline=1)
    # de dos : la nuque, le balancier brodé entre les ailes
    a.e(19, 18, 9.5, 8.5, 'A', back=1)
    festons(a, ((15, (16, 22)), (19, (13, 19, 25)), (23, (16, 22)), (28, (19, 25))), 4, 6, back=1)
    a.b([(20, 29), (33, 30), (46, 36), (44, 49), (33, 53), (22, 47), (18, 36)], 'A', back=1)
    a.l([(32, 31), (32, 45)], 0.7, 0.7, 1, back=1, noline=1)
    a.e(32, 46, 4.5, 4.5, 'C', tex='metal', back=1)
    a.e(31, 45, 1.3, 1.3, 2, back=1, flat=1, noline=1)
    a.b([(17, 32), (25, 33), (29, 43), (24, 46), (26, 49), (19, 47), (15, 39)], 'C', back=1)
    a.b([(47, 32), (39, 33), (35, 43), (40, 46), (38, 49), (45, 47), (49, 39)], 'C', back=1)
    for x, s in ((19, 1), (45, -1)):
        a.l([(x, 35), (x + 6 * s, 44)], 0.5, 0.5, 14, back=1, noline=1)
    return a


def chronaigle_icone(a):
    for pts in ([(13, 17), (2, 1), (2, 11), (8, 19)], [(19, 17), (30, 3), (30, 13), (24, 20)]):
        a.p(pts, 'A')
    a.l([(2, 3), (5, 13)], 1.0, 1.0, 13).l([(30, 5), (27, 15)], 1.0, 1.0, 13)
    a.p([(10, 13), (22, 13), (21, 23), (11, 23)], 'A')
    a.p([(13, 16), (19, 16), (18, 22), (14, 22)], 'B')
    a.p([(1, 25), (6, 22), (6, 24), (30, 24), (30, 27), (6, 27), (6, 29)], 'C')
    a.l([(17, 25), (22, 29)], 0.7, 0.7, 5)
    a.e(23, 29, 2.8, 2.8, 'A')
    a.p([(16, 4), (25, 2), (21, 7), (26, 9), (20, 12)], 'B')
    a.e(15, 9, 6.5, 6, 'B')
    a.p([(12, 8), (5, 10), (5, 15), (8, 13), (13, 13)], 6)
    a.e(15.5, 9, 2.8, 2.8, 2, flat=1, noline=1)
    a.e(15, 9.3, 1.6, 1.8, 15, flat=1, noline=1)
    point(a, 14.5, 9, 1)
    a.l([(11, 5), (19, 6)], 0.8, 0.8, 1, noline=1)


# Chronaigle : juché sur une grande aiguille, ailes à dix heures dix, le balancier sous lui ; il attend l'instant.
def chronaigle():
    a = Dessin(HORLOGE + '#e8543c', chronaigle_icone, tex='plume')
    # le balancier, parti d'un côté
    a.l([(32, 45), (45, 58)], 1.5, 1.5, 12)
    a.e(45, 58, 5.4, 5.4, 'A', tex='metal')
    a.e(45, 58, 2.8, 2.8, 6, flat=1)
    point(a, 43.5, 56.5, 2)
    # les ailes, à dix heures dix : longues rémiges comme des lames
    def aile(pts, plumes):
        a.p(pts, 'A')
        for p0, p1, p2 in plumes:
            a.p([p0, p1, p2], 'C', tex='metal')

    aile([(27, 28), (20, 17), (9, 4), (8, 13), (12, 24), (19, 34), (28, 40)],
         [((10, 9), (1, 3), (10, 16)), ((10, 15), (2, 13), (13, 23)), ((12, 21), (4, 23), (16, 29)),
          ((15, 27), (8, 32), (20, 34))])  # fmt: skip
    aile([(38, 28), (46, 18), (57, 9), (57, 18), (53, 28), (45, 36), (37, 40)],
         [((56, 13), (63, 9), (56, 21)), ((55, 20), (63, 19), (52, 28)), ((52, 26), (60, 29), (48, 33)),
          ((49, 31), (55, 37), (44, 37))])  # fmt: skip
    for pts in ([(10, 8), (17, 18), (26, 30)], [(12, 21), (19, 28), (27, 35)], [(55, 13), (47, 22), (39, 31)],
                [(52, 27), (45, 32), (38, 37)]):  # fmt: skip
        a.l(courbe(pts), 0.6, 0.6, 6, noline=1)
    # la grande aiguille qui sert de perchoir
    a.p([(2, 50), (10, 45), (10, 48), (52, 46.5), (54, 44), (59, 47), (55, 51), (52, 49.5), (10, 52), (10, 55)], 'C',
        tex='metal')  # fmt: skip
    a.l([(12, 49.5), (50, 48)], 0.45, 0.45, 14, noline=1)
    a.e(57, 47.5, 1.2, 1.2, 15, flat=1)
    # le corps, dressé et penché sur sa proie
    a.b([(24, 24), (39, 24), (43, 36), (38, 47), (27, 47), (21, 36)], 'A')
    a.b([(25, 30), (32, 33), (39, 30), (38, 42), (32, 47), (26, 42)], 'B', tex='lisse', face=1)
    # sur la poitrine, les chiffres romains : douze
    for x in (29, 32, 35):
        a.l([(x + (x - 32) * 0.3, 36), (x, 41.5)], 0.55, 0.55, 3, face=1, noline=1)
    a.l([(28, 35.5), (36, 35.5)], 0.55, 0.55, 3, face=1, noline=1)
    # les serres agrippées
    for x in (26, 38):
        a.e(x, 45, 3.6, 3, 'A')
        for d in (-2.5, 0.3, 3):
            a.l([(x + d * 0.6, 46), (x + d, 50), (x + d - 0.6, 52.5)], 1.2, 0.4, 6)
    # la tête, de trois quarts, basse : une huppe blanche et le bec en crochet
    a.p([(30, 8), (50, 4), (42, 10), (52, 13), (41, 19)], 'B', tex='plume')
    a.p([(33, 6), (45, 1), (40, 9)], 9, noline=1)
    a.b([(18, 15), (25, 8), (37, 9), (43, 18), (39, 28), (28, 29), (19, 24)], 'B')
    a.p([(41, 24), (38, 33), (34.5, 28), (31, 35), (27.5, 28), (23, 32), (22, 25)], 'A', face=1)
    a.p([(23, 14), (15, 16), (10, 21), (9.5, 31), (13.5, 26), (17, 27), (25, 24)], 1, face=1)
    a.p([(23, 15), (16, 17), (12, 21), (10.8, 28), (13.5, 24), (25, 21)], 5, face=1, noline=1)
    a.p([(23, 15), (16, 17), (13, 20.5), (20, 19)], 6, face=1, noline=1)
    a.p([(15, 25.5), (25, 22), (23, 24.5), (17, 26)], 4, face=1, noline=1)
    point(a, 18, 18.5, 1, face=1)
    # un seul grand oeil cerclé comme un cadran, l'autre à peine
    a.e(29, 18, 6.6, 6.6, 'A', tex='metal', face=1)
    oeil(a, 29, 18, 3.8, iris=15, sens=-1)
    a.l([(21, 10.5), (29, 13), (38, 12)], 1.4, 0.7, 1, face=1, noline=1)
    a.l([(29, 11), (29, 9.5)], 0.5, 0.5, 1, face=1, noline=1)
    # de dos : la nuque blanche, le dos en plumes de laiton et la queue en aiguilles
    a.b([(23, 23), (32, 26), (42, 23), (44, 38), (38, 47), (27, 47), (20, 37)], 'A', back=1)
    festons(a, ((30, (26, 32, 38)), (34.5, (23, 29, 35, 41)), (39, (26, 32, 38))), 4, 6, r=3, back=1)
    a.b([(19, 14), (26, 8), (37, 9), (43, 18), (40, 27), (32, 32), (24, 27)], 'B', back=1)
    festons(a, ((17, (28, 36)), (22, (25, 32, 39)), (27, (29, 35))), 8, back=1)
    for x0, x1 in ((28, 24), (32, 32), (36, 40)):
        a.l([(x0, 42), (x1, 55)], 3.0, 1.2, 'C', back=1, tex='metal')
        a.e(x1, 55, 1.4, 1.4, 15, back=1, flat=1)
    return a


ARTS |= {'Tictoque': tictoque, 'Horlobec': horlobec, 'Chronaigle': chronaigle}


# ---------------------------------------------------------------- la famille Murmurin : des secrets à l'envers
NUIT = (
    '#1c1030 #ffffff '
    '#3a2060 #583494 #7c52bc #a882e0 '  # le pelage violet
    '#8a4a78 #c478a0 #f0b0c4 #ffe4ea '  # l'intérieur des ailes et des oreilles
    '#180e34 #2c1c5c #463484 #6a58b0 '  # la nuit des membranes
)


def oreille(a, pts, creux):
    a.b(pts, 'A', tex='poil')
    a.b(creux, 'B', tex='lisse')


def membrane(a, pts, os_, doigts, **o):
    """Une aile de chauve-souris : la peau, le bras et les doigts qui la tendent."""
    a.p(pts, 'C', tex='tissu', **o)
    a.l(os_, 1.5, 0.9, 5, **o)
    for d in doigts:
        a.l([os_[1], d], 0.7, 0.4, 14, noline=1, **o)


# Murmurin : une boule de poils aux oreilles démesurées, qui met l'aile devant la bouche pour glisser un secret.
def murmurin():
    a = Dessin(NUIT + '#fff09c', tex='poil')
    # la petite aile de derrière, qui bat
    membrane(a, [(40, 40), (50, 30), (61, 29), (57, 34), (60, 40), (53, 39), (52, 46), (42, 46)],
             [(41, 42), (50, 32), (60, 29.5)], [(59, 39), (52, 45)])  # fmt: skip
    # les oreilles : une dressée, l'autre tendue vers ce qu'on dit
    oreille(a, [(17, 32), (8, 18), (9, 6), (19, 14), (27, 26)], [(17, 27), (11, 17), (11.5, 11), (19, 18), (23, 26)])
    oreille(a, [(31, 27), (38, 15), (52, 10), (58, 16), (50, 26), (41, 34)],
            [(36, 27), (41, 19), (51, 13), (54, 17), (47, 24), (40, 30)])  # fmt: skip
    # le corps-tête
    a.e(29, 39, 15, 14, 'A')
    for x, y in ((17, 49), (22, 52), (36, 52), (41, 49)):
        a.p([(x - 2.5, y - 2), (x + 2.5, y - 2), (x, y + 2.5)], 4)
    # des yeux qui surveillent si on écoute
    oeil(a, 23, 35, 4.2, sens=1)
    oeil(a, 35, 35, 4.2, sens=1)
    a.e(16.5, 41, 2.4, 1.3, 8, face=1, flat=1, noline=1)
    a.p([(28, 40), (31, 40), (29.5, 42)], 1, face=1)
    a.p([(33, 42.5), (37, 41), (35.5, 45.5)], 1, face=1)
    a.p([(34.6, 43), (36.4, 42.3), (35.6, 44.4)], 9, face=1, noline=1)
    # l'aile en paravent devant la bouche
    a.p([(8, 36), (16, 43.5), (34, 40), (33, 47), (30, 53), (26, 49.5), (21, 55), (17, 50), (10, 52)], 'B', face=1)
    for x, y in ((31, 51), (22, 53), (12, 51)):
        a.l([(19, 45), (x, y)], 0.6, 0.4, 7, face=1, noline=1)
    a.l([(9, 37), (17, 45), (35, 40.5)], 2.0, 1.2, 'A', face=1)
    # le secret, qui s'échappe tout de même
    for x, y, r in ((45, 45, 1.3), (50, 50, 2.0), (55, 57, 3.6)):
        a.e(x, y, r, r, 2, flat=1, face=1)
    for x in (53.5, 55.5, 57.5):
        point(a, x - 0.5, 56.5, 3, face=1)
    # les petits pieds qui pendent
    for x in (24, 34):
        a.l([(x, 52), (x - 1, 58)], 1.1, 0.8, 4)
        a.l([(x - 3, 59), (x - 1, 57.5), (x + 1, 59.5)], 0.6, 0.6, 1, noline=1)
    # de dos : l'épi, les deux ailes et la petite queue
    a.e(29, 39, 14, 13, 'A', back=1)
    festons(a, ((33, (23, 29, 35)), (38, (20, 26, 32, 38)), (43, (23, 29, 35))), 4, 6, r=2.6, back=1)
    a.p([(26, 28), (29, 21), (30, 26), (34, 23), (33, 29)], 'A', back=1)
    membrane(a, [(22, 40), (12, 30), (2, 33), (6, 37), (3, 44), (11, 43), (12, 50), (22, 48)],
             [(23, 43), (12, 32), (3, 33)], [(4, 43), (12, 49)], back=1)  # fmt: skip
    a.l([(29, 50), (30, 55), (27, 58)], 1.3, 0.6, 5, back=1)
    return a


# Chuchauve : pendu par les pieds, emmailloté dans ses ailes ; les idées descendent et s'allument sous sa tête.
def chuchauve():
    a = Dessin(NUIT + '#fff09c', tex='poil')
    # la branche et ses feuilles
    a.l(courbe([(3, 8), (16, 4), (32, 6), (48, 3), (61, 7)]), 2.8, 1.6, 'C', tex='ecorce')
    a.l(courbe([(5, 7), (16, 3), (32, 5), (48, 2), (59, 5.5)]), 0.5, 0.5, 14, noline=1)
    a.l([(47, 4), (54, 11)], 1.0, 0.6, 12)
    a.p([(53, 10), (60, 11), (58, 17), (54, 15)], 14)
    a.p([(8, 7), (2, 13), (9, 14), (12, 8)], 13)
    # les pieds crochus
    for x in (26, 37):
        a.l([(x, 14), (x, 6)], 1.8, 1.4, 4)
        a.l([(x - 2.5, 8), (x - 1.5, 3.5), (x + 1.5, 3), (x + 3, 6)], 0.9, 0.6, 1, noline=1)
    # le corps, long, roulé dans les ailes comme dans un sac de couchage
    a.b([(27, 11), (37, 11), (45, 22), (47, 36), (41, 46), (23, 46), (17, 36), (19, 22)], 'C', tex='tissu')
    # le col de fourrure qui dépasse, et le col des ailes croisées
    a.p([(19, 24), (23, 16), (32, 29), (41, 16), (45, 24), (35, 40), (30, 42)], 'C', tex='tissu', face=1)
    a.l([(23, 16), (32, 29), (41, 16)], 1.0, 1.0, 5, face=1, noline=1)
    a.l([(19, 23), (31, 42)], 1.0, 1.0, 14, face=1, noline=1)
    a.l([(45, 23), (33, 38)], 1.0, 1.0, 14, face=1, noline=1)
    a.p([(27, 13), (37, 13), (39, 18), (32, 27), (25, 18)], 'A', face=1)
    for y in (16, 19.5):
        a.l([(29, y), (32, y + 2), (35, y)], 0.5, 0.5, 6, face=1, noline=1)
    # les griffes des pouces, sur les bords
    for x, s in ((19, -1), (45, 1)):
        a.p([(x, 21), (x + 4 * s, 19), (x + 2 * s, 24)], 10)
    # la tête, en bas
    a.p([(21, 53), (10, 63), (19, 61), (27, 57)], 'A')
    a.p([(43, 53), (54, 63), (45, 61), (37, 57)], 'A')
    a.p([(20, 55), (14, 60.5), (24, 57)], 9, noline=1)
    a.p([(44, 55), (50, 60.5), (40, 57)], 8, noline=1)
    a.e(32, 48, 14.5, 11.5, 'A')
    a.p([(20, 43), (26, 40), (29, 43), (32, 39), (35, 43), (38, 40), (44, 43), (38, 45), (26, 45)], 'A')
    # paupières mi-closes, à l'envers
    oeil(a, 25.5, 48, 3.8, iris=15)
    oeil(a, 38.5, 48, 3.8, iris=15)
    a.p([(20.5, 49), (30.5, 49), (30, 54), (21, 54)], 5, face=1, noline=1)
    a.p([(33.5, 49), (43.5, 49), (43, 54), (34, 54)], 5, face=1, noline=1)
    a.l([(21, 49), (30, 49)], 0.6, 0.6, 1, face=1, noline=1)
    a.l([(34, 49), (43, 49)], 0.6, 0.6, 1, face=1, noline=1)
    # la bouche en « chut », au-dessus du nez
    a.p([(30.5, 43.5), (33.5, 43.5), (32, 41.5)], 1, face=1)
    a.e(32, 53.5, 1.6, 2, 1, face=1, flat=1, noline=1)
    a.e(18.5, 47, 2, 1.1, 9, face=1, flat=1, noline=1)
    a.e(45.5, 47, 2, 1.1, 8, face=1, flat=1, noline=1)
    # les idées, descendues tout en bas
    for x, y, r in ((32, 61.5, 2.4), (7, 49, 3.4), (56, 45, 2.6), (58, 57, 1.8), (5, 34, 1.6)):
        astre(a, x, y, r, 15)
    # de dos : l'échine, les doigts des ailes et la petite queue
    a.b([(27, 11), (37, 11), (46, 22), (48, 36), (42, 47), (22, 47), (16, 36), (18, 22)], 'C', tex='tissu', back=1)
    a.p([(29, 11), (35, 11), (36, 44), (28, 44)], 'A', back=1)
    for s in (-1, 1):
        for x1, y1 in ((13, 24), (15, 36), (10, 43)):
            a.l([(32 + 3 * s, 16), (32 + 11 * s, 22), (32 + x1 * s, y1)], 0.8, 0.5, 6, back=1, noline=1)
    a.l([(32, 14), (32, 24)], 1.2, 1.2, 14, back=1, noline=1)
    a.e(32, 48, 13.5, 10.5, 'A', back=1)
    festons(a, ((43, (26, 32, 38)), (48, (23, 29, 35, 41)), (53, (26, 32, 38))), 4, 6, back=1)
    return a


def vampirade_icone(a):
    a.p([(12, 15), (1, 1), (2, 12), (1, 19), (5, 20), (5, 28), (13, 24)], 'C')
    a.p([(20, 15), (29, 12), (31, 30), (26, 28), (22, 31), (18, 24)], 'C')
    a.p([(11, 17), (5, 7), (16, 13), (27, 7), (21, 17)], 'C')
    a.p([(10, 16), (8, 11), (16, 16), (24, 11), (22, 16), (16, 18)], 9)
    a.p([(12, 16), (20, 16), (19, 27), (13, 27)], 'A')
    a.p([(13, 17), (19, 17), (16, 23)], 10, noline=1)
    a.l([(13, 26), (13, 31)], 1.0, 1.0, 4).l([(18, 26), (18, 31)], 1.0, 1.0, 4)
    a.p([(10, 8), (9, 0), (15, 5)], 'A').p([(22, 8), (23, 0), (17, 5)], 'A')
    a.e(16, 10, 7, 6.5, 'A')
    a.e(16, 12, 5.5, 4.5, 10, noline=1)
    a.p([(13, 6), (19, 6), (16, 9)], 11)
    for x in (13, 19):
        a.e(x, 11, 1.8, 2, 2, flat=1, noline=1).e(x, 11.3, 1.1, 1.4, 15, flat=1, noline=1)
        point(a, x - 0.5, 11, 1)
    point(a, 14, 15, 2)
    a.l([(17, 14), (24, 22)], 0.6, 0.6, 2, noline=1)
    a.p([(20, 21), (29, 21), (26, 25), (23, 25)], 15)
    a.l([(24.5, 25), (24.5, 29)], 0.6, 0.6, 2).l([(22, 30), (27, 30)], 0.7, 0.7, 2)


# Vampirade : un tragédien à grand col qui sirote à la paille la fin d'une phrase, petit doigt levé.
def vampirade():
    a = Dessin(NUIT + '#ff5c6c', vampirade_icone, tex='poil')
    # l'aile gauche, lancée en l'air comme au théâtre
    membrane(a, [(24, 32), (16, 14), (2, 3), (5, 14), (1, 22), (7, 25), (3, 37), (11, 37), (9, 51), (17, 47),
                 (22, 55), (27, 45)], [(25, 34), (13, 13), (2, 3)], [(1, 22), (3, 37), (9, 50)])  # fmt: skip
    # l'aile droite, en cape qui traîne
    membrane(a, [(40, 32), (52, 28), (58, 34), (61, 48), (63, 61), (56, 56), (52, 63), (46, 57), (40, 62), (36, 50)],
             [(39, 33), (54, 30), (59, 36)], [(62, 60), (52, 62), (41, 60)])  # fmt: skip
    # le grand col dressé, doublé de rose
    a.p([(23, 37), (7, 12), (22, 22), (32, 27), (42, 22), (57, 12), (41, 37)], 'C', tex='tissu')
    a.p([(24, 34), (11, 17), (23, 24), (32, 30), (41, 24), (53, 17), (40, 34)], 'B', tex='tissu')
    # les jambes croisées
    a.l([(29, 50), (31, 56), (27, 61)], 2.0, 1.2, 4)
    a.l([(36, 50), (37, 61)], 2.0, 1.2, 'A')
    for x in (26, 38):
        a.e(x, 61.5, 3.4, 1.6, 'C')
    # le corps étroit, jabot blanc
    a.b([(25, 28), (39, 28), (42, 40), (38, 53), (27, 53), (23, 40)], 'A')
    a.p([(26, 31), (38, 31), (35, 36), (37, 41), (32, 46), (27, 41), (29, 36)], 10, face=1)
    a.l([(29, 35.5), (35, 35.5)], 0.6, 0.6, 8, face=1, noline=1)
    a.l([(30, 39), (34, 39)], 0.5, 0.5, 8, face=1, noline=1)
    a.e(32, 33, 1.8, 1.8, 15, face=1)
    # la tête, menton levé, longues oreilles et mèche en pointe
    g = lambda pts: [(32 + (x - 32) * 1.3, 19 + (y - 18) * 1.25) for x, y in pts]
    a.p(g([(23, 16), (19, 3), (30, 10)]), 'A')
    a.p(g([(41, 16), (45, 3), (34, 10)]), 'A')
    a.p(g([(22.5, 12), (21, 6), (27, 10)]), 8, noline=1)
    a.p(g([(41.5, 12), (43, 6), (37, 10)]), 8, noline=1)
    a.b(g([(22, 15), (28, 8), (36, 8), (42, 15), (39, 24), (32, 28), (25, 24)]), 'A')
    a.p(g([(24, 16), (31, 14), (32, 17), (33, 14), (40, 16), (38, 23), (32, 27), (26, 23)]), 'B', tex='lisse', face=1)
    a.p(g([(27, 8), (37, 8), (32, 14)]), 11, face=1)
    oeil(a, 26, 19, 3.4, iris=15, doux=1)
    oeil(a, 38, 19, 3.4, iris=15, doux=-1)
    a.p([(31, 23), (33, 23), (32, 24.5)], 1, face=1)
    a.l([(27, 26.5), (32, 27.5), (37, 25.5)], 0.6, 0.6, 1, face=1, noline=1)
    a.p([(28, 27), (30.4, 27.6), (29, 31)], 2, face=1, noline=1)
    # la paille, qui monte d'un verre à pied plein de points de suspension
    a.l([(33, 27), (41, 32), (46, 40)], 0.9, 0.9, 10, face=1)
    a.p([(39, 36), (55, 36), (51, 44), (47, 46), (43, 44)], 'B', tex='lisse', face=1)
    a.p([(41, 38), (53, 38), (50, 43), (44, 43)], 15, face=1, noline=1)
    for x in (43.5, 46.5, 49.5):
        a.e(x, 40.5, 0.9, 0.9, 2, face=1, flat=1, noline=1)
    a.l([(47, 46), (47, 53)], 0.8, 0.8, 10, face=1)
    a.l([(43, 54), (51, 54)], 0.9, 0.9, 10, face=1)
    for x, y in ((49.5, 33.5), (53.5, 31.5), (57.5, 29)):  # les points de suspension qu'il aspire
        a.e(x, y, 1.6, 1.6, 2, face=1, flat=1)
    a.l([(36, 40), (42, 48), (47, 49)], 2.2, 1.4, 'A', face=1)
    a.l([(47, 49), (52, 46)], 0.8, 0.5, 6, face=1)
    # de dos : la cape entière, ses plis et sa lune brodée
    a.p([(23, 28), (41, 28), (50, 42), (56, 60), (48, 55), (44, 63), (38, 56), (32, 63), (26, 56), (20, 63),
         (16, 55), (8, 60), (14, 42)], 'C', tex='tissu', back=1)  # fmt: skip
    for x0, x1 in ((27, 19), (32, 32), (37, 45)):
        a.l([(x0, 30), (x1, 56)], 0.7, 0.7, 11, back=1, noline=1)
        a.l([(x0 + 2, 32), (x1 + 3, 53)], 0.7, 0.7, 14, back=1, noline=1)
    a.e(32, 40, 5, 5, 15, back=1, flat=1)
    a.e(34.5, 38.5, 4.2, 4.2, 12, back=1, flat=1, noline=1)
    a.p([(14, 9), (24, 17), (32, 22), (40, 17), (50, 9), (42, 32), (32, 35), (22, 32)], 'C', tex='tissu', back=1)
    a.l([(14, 10), (24, 18), (32, 23), (40, 18), (50, 10)], 0.7, 0.7, 9, back=1, noline=1)
    a.p([(24, 13), (28, 8), (36, 8), (40, 13), (37, 21), (32, 23), (27, 21)], 'A', back=1)
    a.l([(32, 10), (32, 19)], 0.6, 0.6, 3, back=1, noline=1)
    return a


ARTS |= {'Murmurin': murmurin, 'Chuchauve': chuchauve, 'Vampirade': vampirade}


# ---------------------------------------------------------------- Bavardeau et Orateigle : la parole
AZUR = (
    '#14183c #ffffff '
    '#1c3a80 #2c62b8 #4a94e0 #90ccf8 '  # le plumage bleu
    '#94786c #d8bca0 #f8e8c8 #fffcf0 '  # le blanc crème
    '#8a3424 #cc5a24 #f49c2c #ffd458 '  # bec, pattes, orangé
)


# Bavardeau : de profil, bec grand ouvert, il sautille et sème des bulles ; sa huppe est un guillemet.
def bavardeau():
    a = Dessin(AZUR + '#ff7c90', tex='plume')
    # la queue, dressée comme un point d'exclamation
    a.p([(42, 40), (56, 24), (59, 30), (62, 29), (57, 40), (47, 48)], 'A')
    a.l([(45, 41), (57, 28)], 0.6, 0.6, 6, noline=1)
    # une patte en l'air, l'autre qui pousse
    a.l([(35, 52), (39, 57), (36, 61)], 1.2, 1.0, 12)
    a.l([(32, 61), (36, 60), (40, 62)], 0.9, 0.9, 12)
    a.l([(27, 52), (21, 54), (20, 58)], 1.2, 1.0, 13)
    a.l([(17, 58), (20, 57), (21, 60)], 0.8, 0.8, 13)
    # la boule
    a.e(32, 39, 17, 15.5, 'A')
    a.p(rond(27, 44, 11.5, 10, rot=-15), 'B', face=1)
    for x, y in ((22, 45), (27, 48), (31, 44)):
        a.l([(x - 1.4, y), (x, y + 1.4), (x + 1.4, y)], 0.5, 0.5, 8, face=1, noline=1)
    # l'aile qui fait de grands gestes
    a.b([(35, 35), (46, 33), (55, 37), (50, 39), (54, 43), (47, 43), (49, 48), (38, 46)], 'A')
    a.l([(38, 37), (50, 37)], 0.6, 0.6, 6, noline=1)
    a.l([(39, 41), (49, 43)], 0.6, 0.6, 3, noline=1)
    # le guillemet sur le crâne
    for dx in (0, 7):
        a.e(31 + dx, 20, 2.8, 2.8, 'A')
        a.l(courbe([(30 + dx, 20), (31 + dx, 14), (36 + dx, 12)]), 2.2, 0.6, 'A')
    # le bec, ouvert à s'en décrocher, et la langue qui n'arrête pas
    a.p([(20, 30), (2, 29), (8, 34), (20, 37)], 'C')
    a.p([(20, 37), (10, 38), (5, 47), (12, 49), (23, 43)], 'C')
    a.p([(20, 34), (9, 34), (11, 39), (8, 44), (20, 40)], 1)
    a.l(courbe([(19, 39), (14, 39), (11, 42), (9, 40)]), 1.8, 1.1, 15)
    a.l([(5, 30), (19, 31.5)], 0.5, 0.5, 14, noline=1)
    oeil(a, 25, 29, 4.4, sens=-1)
    oeil(a, 37, 29.5, 3.0, sens=-1)
    a.e(32, 36, 2.6, 1.4, 15, face=1, flat=1, noline=1)
    # les potins qui s'envolent
    for x, y, rx, ry in ((9, 17, 7, 5), (17, 6, 4.4, 3.4), (4, 55, 4, 3.2)):
        a.e(x, y, rx, ry, 10, flat=1)
        for d in (-1, 0, 1):
            point(a, x - 0.5 + d * rx * 0.5, y - 0.5, 4)
    a.p([(12, 21), (16, 25), (13, 20)], 10)
    # de dos : le capuchon, les deux ailes croisées et la queue
    a.e(32, 38, 15.5, 14, 'A', back=1)
    festons(a, ((28, (25, 31, 37)), (32, (22, 28, 34, 40))), 4, 6, back=1)
    a.b([(20, 37), (30, 39), (35, 52), (27, 50), (18, 45)], 'A', back=1)
    a.b([(44, 37), (34, 39), (29, 52), (37, 50), (46, 45)], 'A', back=1)
    for x0, x1 in ((21, 31), (43, 33)):
        a.l([(x0, 40), (x1, 49)], 0.6, 0.6, 9, back=1, noline=1)
    a.p([(29, 46), (24, 58), (29, 55), (32, 60), (35, 55), (40, 58), (35, 46)], 'A', back=1)
    a.l([(32, 47), (32, 56)], 0.6, 0.6, 15, back=1, noline=1)
    return a


# Orateigle : drapé comme un tribun sur son bout de colonne, l'aile tendue ; le vent s'arrête en volute pour l'écouter.
def orateigle():
    a = Dessin(AZUR + '#c8c0e8', tex='plume')
    # le vent qui s'est arrêté : deux volutes suspendues
    a.l(courbe([(46, 62), (58, 54), (60, 42), (54, 35), (49, 39), (53, 43)]), 1.8, 0.5, 15)
    a.l(courbe([(52, 61), (61, 56), (62, 49)]), 1.2, 0.4, 2)
    # la colonne
    a.p([(20, 55), (44, 55), (44, 58), (20, 58)], 'B', tex='pierre')
    a.p([(23, 58), (41, 58), (42, 64), (22, 64)], 'B', tex='pierre')
    for x in (27, 32, 37):
        a.l([(x, 59), (x, 63)], 0.6, 0.6, 7, noline=1)
    # l'aile tendue, à la tribune, ses rémiges comme des doigts
    a.b([(26, 29), (17, 24), (9, 17), (7, 8), (5, 15), (1, 9), (2, 19), (0, 22), (5, 27), (3, 31), (10, 33),
         (15, 39), (26, 39)], 'A')  # fmt: skip
    for pts in ([(24, 32), (12, 25), (3, 13)], [(23, 35), (11, 30), (3, 22)]):
        a.l(courbe(pts), 0.6, 0.6, 6, noline=1)
    a.l(courbe([(25, 37), (15, 36), (7, 30)]), 0.6, 0.6, 3, noline=1)
    # le corps bombé
    a.b([(27, 23), (40, 24), (46, 38), (44, 52), (28, 54), (21, 40)], 'A')
    # les serres
    for x in (27, 39):
        a.e(x, 53, 3.6, 3, 'C')
        for d in (-2.8, 0, 2.8):
            a.l([(x + d * 0.5, 53), (x + d, 56.5)], 1.0, 0.4, 13)
    # la toge, d'une seule épaule, à bord orangé
    a.p([(25, 27), (32, 25), (43, 44), (47, 57), (39, 52), (33, 55), (27, 50), (24, 39)], 'B', tex='tissu')
    a.l([(32, 25.5), (43, 44), (46.5, 56)], 1.2, 1.2, 13, noline=1)
    for pts in ([(27, 30), (34, 42), (37, 51)], [(26, 37), (29, 45), (30, 50)]):
        a.l(courbe(pts), 0.8, 0.5, 8, noline=1)
    a.e(29, 27, 2.6, 2.6, 'C', tex='metal')
    # l'autre aile, la main sur le coeur
    a.b([(42, 28), (49, 36), (46, 45), (38, 43), (31, 40), (34, 37), (41, 37)], 'A', face=1)
    a.l([(43, 33), (45, 41), (35, 40)], 0.6, 0.6, 6, face=1, noline=1)
    # la tête blanche, menton haut, la crinière de plumes rejetée
    a.p([(34, 7), (52, 6), (45, 11), (55, 15), (45, 17), (50, 24), (38, 23)], 'B')
    a.b([(23, 14), (28, 6), (38, 6), (43, 15), (40, 26), (30, 28), (24, 21)], 'B')
    # le bec, levé, ouvert sur la fin de la phrase
    a.p([(26, 13), (18, 8), (13, 9), (11, 16), (15, 13), (19, 16), (27, 19)], 'C', face=1)
    a.p([(26, 19), (19, 19), (17, 22), (27, 23)], 'C', face=1)
    a.l([(13, 11), (20, 11), (26, 15)], 0.5, 0.5, 14, face=1, noline=1)
    # les yeux mi-clos de qui s'écoute, sous un sourcil noble
    oeil(a, 31, 15, 3.0, iris=13, sens=-1)
    a.l([(27, 13), (35, 12.5)], 1.7, 1.7, 9, face=1, noline=1)
    a.l([(26, 11), (30, 9.8), (35, 11.5)], 1.1, 0.6, 'A', face=1)
    for x, y in ((38, 10), (41, 13)):
        a.l([(x - 2, y - 2), (x + 2, y)], 0.7, 0.3, 8, face=1, noline=1)
    # de dos : la crinière, la toge en pans, la queue en éventail
    a.b([(23, 14), (28, 6), (38, 6), (44, 15), (41, 26), (30, 29), (22, 22)], 'B', back=1)
    festons(a, ((14, (28, 36)), (19, (25, 32, 39)), (24, (28, 36))), 8, back=1)
    a.b([(25, 25), (40, 24), (46, 38), (43, 50), (25, 50), (20, 38)], 'A', back=1)
    a.p([(40, 24), (43, 29), (27, 46), (25, 56), (20, 45), (22, 39)], 'B', tex='tissu', back=1)
    a.l([(43, 29), (27.5, 46), (25.5, 55)], 1.1, 1.1, 13, back=1, noline=1)
    a.l([(39, 28), (25, 42)], 0.6, 0.6, 8, back=1, noline=1)
    festons(a, ((38, (37, 43)), (43, (34, 40)), (48, (37,))), 4, 6, back=1)
    for x0, x1 in ((31, 26), (34, 34), (37, 43)):
        a.l([(x0, 46), (x1, 59)], 3.2, 1.6, 'A', back=1)
        a.l([(x1 - 0.5, 55), (x1, 58)], 1.4, 1.4, 10, back=1, noline=1)
    return a


ARTS |= {'Bavardeau': bavardeau, 'Orateigle': orateigle}


# ---------------------------------------------------------------- Sifflune et Rossignuit : la berceuse
BERCEUSE = (
    '#160e30 #ffffff '
    '#2e2664 #483c94 #6c60c4 #9c90e8 '  # le plumage indigo
    '#7884b4 #b4c0e4 #dce8ff #f8fcff '  # le jabot clair
    '#8a5420 #c8862c #f4c040 #ffe890 '  # la lune et les notes
)


def note(a, x, y, c=14, penche=0, double=0):
    """Une note de musique, plus ou moins de travers."""
    a.e(x, y, 2.6, 2.0, c, rot=-20, flat=1)
    a.l([(x + 2, y), (x + 2 + penche, y - 9)], 0.8, 0.8, c)
    if double:
        a.e(x + 7, y - 1.5, 2.6, 2.0, c, rot=-20, flat=1)
        a.l([(x + 9, y - 1.5), (x + 9 + penche, y - 10.5)], 0.8, 0.8, c)
        a.l([(x + 2 + penche, y - 9), (x + 9 + penche, y - 10.5)], 1.2, 1.2, c)
    else:
        a.l([(x + 2 + penche, y - 9), (x + 5 + penche, y - 6)], 1.0, 0.5, c)


# Sifflune : assis dans un croissant comme sur une balançoire, joues gonflées, un clin d'oeil et un couac.
def sifflune():
    a = Dessin(BERCEUSE + '#ff98b0', tex='plume')
    # le fil qui tient la lune au ciel
    a.l([(47, 2), (49, 27)], 0.5, 0.5, 8, noline=1)
    astre(a, 47, 3, 3, 14)
    # la queue passe derrière la lune
    a.p([(38, 45), (52, 52), (58, 62), (50, 58), (47, 63), (40, 55)], 'A')
    # la boule, renversée en arrière
    a.e(32, 36, 15.5, 14.5, 'A', rot=12)
    a.p(rond(28, 41, 10.5, 9, rot=10), 'B', face=1)
    for x, y in ((24, 43), (29, 46), (33, 42)):
        a.l([(x - 1.4, y), (x, y + 1.4), (x + 1.4, y)], 0.5, 0.5, 8, face=1, noline=1)
    # la mèche en petite lune
    a.l(courbe([(34, 23), (32, 14), (37, 9), (43, 11)]), 3.0, 0.7, 'A')
    # joues gonflées, bec en rond : il siffle
    a.e(16.5, 37, 5, 4.6, 'A', face=1)
    a.e(36, 39, 5, 4.6, 'A', face=1)
    a.e(16.5, 37.5, 2.6, 1.6, 15, face=1, flat=1, noline=1)
    a.e(36, 39.5, 2.6, 1.6, 15, face=1, flat=1, noline=1)
    a.p([(26, 32.5), (22, 33), (15, 36), (23, 36.5), (28, 35.5)], 1, face=1)
    a.p([(25.5, 33.5), (22, 34), (17, 35.8), (25, 35.6)], 14, face=1, noline=1)
    a.p([(26.5, 41), (22, 40), (16, 38.5), (23, 37.5), (28, 37.5)], 1, face=1)
    a.p([(25.5, 39.8), (22, 39.3), (18.5, 38.7), (25, 38.4)], 13, face=1, noline=1)
    for x, y in ((12.5, 37), (9, 35.5), (9.5, 39.5)):  # le souffle
        point(a, x, y, 2, face=1)
    # un oeil ouvert, l'autre qui cligne : c'est fait exprès
    oeil(a, 20, 28, 3.8, sens=1)
    a.l([(29, 29), (33, 26.5), (37, 29.5)], 1.0, 1.0, 1, face=1, noline=1)
    # la balançoire : un croissant couché
    a.b([(3, 39), (8, 50), (20, 56), (36, 56), (48, 49), (53, 26), (59, 40), (55, 54), (43, 62), (26, 64),
         (11, 59), (4, 50)], 'C', tex='lisse')  # fmt: skip
    for x, y, r in ((15, 58, 2.2), (30, 60, 1.4), (52, 49, 2.6)):
        a.e(x, y, r, r, 12, flat=1, noline=1)
    a.l(courbe([(7, 47), (18, 57), (36, 58), (48, 52), (55, 40)]), 0.7, 0.7, 14, noline=1)
    # les pattes qui ballent devant
    for x in (22, 32):
        a.l([(x, 49), (x - 1, 58)], 1.0, 0.8, 8)
        a.l([(x - 4, 59.5), (x - 1, 58), (x + 1.5, 60)], 0.8, 0.8, 8)
    # les notes : une juste, une qui déraille
    note(a, 7, 22, 14, penche=-3)
    a.l([(2, 27), (5, 30), (8, 27.5), (11, 31)], 0.7, 0.7, 15)
    note(a, 56, 16, 10, penche=2)
    # de dos : la capuche étoilée et les ailes
    a.e(32, 35, 14.5, 13.5, 'A', back=1)
    festons(a, ((27, (26, 32, 38)), (31, (23, 29, 35, 41))), 4, 6, back=1)
    a.b([(20, 34), (30, 37), (33, 51), (24, 49), (18, 43)], 'A', back=1)
    a.b([(45, 34), (35, 37), (32, 51), (41, 49), (47, 43)], 'A', back=1)
    for x, y in ((24, 40), (27, 45), (41, 40), (38, 45)):
        astre(a, x, y, 2.2, 14, back=1)
    a.p([(28, 48), (26, 56), (32, 53), (38, 56), (36, 48)], 'A', back=1)
    return a


# Rossignuit : dressé, gorge offerte au chant, une traîne de nuit étoilée et un dormeur niché au creux.
def rossignuit():
    a = Dessin(BERCEUSE + '#ff98b0', tex='plume')
    # la traîne : un long manteau de nuit qui fait le tour et revient
    a.b([(28, 34), (40, 36), (52, 44), (61, 54), (56, 62), (40, 63), (24, 62), (10, 57), (18, 56), (30, 54),
         (27, 46)], 'A')  # fmt: skip
    a.b([(33, 45), (48, 49), (56, 55), (50, 59), (34, 60), (22, 58), (36, 54)], 3, tex='lisse')
    for x, y, r in ((44, 55, 2.8), (53, 56, 1.8), (32, 58, 1.8), (48, 48, 1.6)):
        astre(a, x, y, r, 14)
    for x, y in ((39, 52), (50, 52), (27, 59), (41, 60)):
        point(a, x, y, 10)
    # la berceuse sans fin : une portée qui s'enroule et n'arrête jamais
    portee = courbe([(22, 16), (10, 14), (4, 22), (9, 31), (18, 28), (15, 21), (6, 36), (4, 48), (12, 55)])
    a.l(portee, 0.9, 0.9, 8, noline=1)
    a.l([(x + 3, y + 2) for x, y in portee[3:]], 0.5, 0.5, 8, noline=1)
    note(a, 4, 41, 14)
    note(a, 9, 9, 10, penche=1)
    note(a, 47, 14, 14, penche=2, double=1)
    # la patte fine
    a.l([(30, 48), (29, 57)], 1.0, 0.8, 12)
    a.l([(25, 58.5), (29, 56.5), (33, 59)], 0.8, 0.8, 12)
    # le corps en S, penché en arrière
    a.b([(23, 17), (33, 16), (39, 27), (44, 40), (39, 50), (29, 50), (22, 38)], 'A')
    a.b([(24, 19), (29, 26), (33, 36), (34, 47), (27, 46), (22, 35)], 'B', face=1)
    for y, x in ((31, 26), (36, 27.5), (41, 29)):
        a.l([(x - 1.6, y), (x, y + 1.6), (x + 1.6, y)], 0.5, 0.5, 8, face=1, noline=1)
    # l'aile, posée sur le coeur puis étirée
    a.b([(33, 25), (43, 30), (52, 42), (56, 50), (46, 46), (39, 43), (32, 34)], 'A')
    a.l([(35, 29), (44, 36), (52, 47)], 0.6, 0.6, 6, noline=1)
    a.l([(35, 34), (42, 41), (49, 46)], 0.6, 0.6, 3, noline=1)
    # la tête renversée, et deux longues plumes fines
    a.l(courbe([(33, 9), (42, 3), (52, 5), (56, 11)]), 1.8, 0.4, 'A')
    a.l(courbe([(35, 13), (44, 10), (49, 14)]), 1.4, 0.4, 'A')
    a.e(28, 14, 10.5, 9.5, 'A', rot=-20)
    a.p([(21, 8.5), (8, 0), (18, 14.5)], 1, face=1)
    a.p([(20, 9.5), (11, 3), (18, 13)], 14, face=1, noline=1)
    a.p([(20.5, 15.5), (9, 15), (20.5, 21)], 1, face=1)
    a.p([(19, 16.5), (12, 16), (19, 19.5)], 13, face=1, noline=1)
    a.p([(20, 10), (13, 6), (17, 14), (13, 15.5), (20, 17)], 1, face=1)
    a.l([(22, 12), (31, 10)], 0.4, 0.4, 3, face=1, noline=1)
    a.l([(25, 12), (28.5, 14.5), (33, 11.5)], 1.0, 1.0, 1, face=1, noline=1)
    a.l([(25.5, 13.2), (28.5, 15.7), (32.5, 13)], 0.5, 0.5, 9, face=1, noline=1)
    a.e(33, 17, 2.4, 1.3, 15, face=1, flat=1, noline=1)
    # le dormeur, au creux de la traîne : il n'aura jamais la fin
    a.e(14, 55, 6.5, 5.2, 'B')
    a.p([(9, 52), (10, 47), (14, 50)], 'B')
    a.l([(11, 55), (13, 56), (15, 55)], 0.5, 0.5, 1, noline=1)
    a.l([(16, 46), (19, 46), (16, 49), (19, 49)], 0.45, 0.45, 2, noline=1)
    # de dos : le dos en plumes et les ailes croisées sur la traîne
    a.e(28, 14, 9.5, 8.5, 'A', back=1)
    festons(a, ((12, (25, 31)), (17, (22, 28, 34))), 4, 6, back=1)
    a.b([(22, 20), (34, 19), (42, 33), (45, 47), (33, 52), (22, 43)], 'A', back=1)
    a.b([(22, 26), (30, 32), (38, 52), (29, 50), (20, 40)], 'A', back=1)
    a.b([(42, 28), (34, 34), (24, 54), (36, 49), (45, 41)], 'A', back=1)
    for x, y in ((27, 36), (39, 35), (29, 44), (37, 44)):
        astre(a, x, y, 2.4, 14, back=1)
    return a


ARTS |= {'Sifflune': sifflune, 'Rossignuit': rossignuit}


# ---------------------------------------------------------------- Papelin et Origrue : pliés dans une page de cahier
PAPIER = (
    '#241c34 #ffffff '
    '#8a2438 #c43c48 #ee6a60 #ffa090 '  # le papier rouge
    '#8c84a4 #bcb6d0 #e4e0ee #fbfaff '  # la page blanche
    '#22467c #3474bc #5ca4e4 #a8d8fc '  # l'encre et les lignes du cahier
)


def pli(a, pts, c, arete=2, **o):
    """Une facette de papier : un aplat net, son arête de lumière sur le premier côté."""
    a.p(pts, c, **o)
    if arete:
        a.l([pts[0], pts[1]], 0.5, 0.5, arete, noline=1, **o)


def lignes(a, segments, c=13, **o):
    for p0, p1 in segments:
        a.l([p0, p1], 0.45, 0.45, c, noline=1, **o)


# Papelin : plié en deux de rire, il se tient le ventre ; une larme, et sa propre page qui glousse avec lui.
def papelin():
    a = Dessin(PAPIER + '#ffd040')
    # la queue en pointe, qui remonte très haut
    pli(a, [(40, 45), (58, 16), (53, 46)], 9)
    pli(a, [(46, 45), (58, 16), (53, 46)], 8, 0)
    pli(a, [(52, 27), (58, 16), (56, 29)], 5, 0)
    # le corps : un bateau de papier
    pli(a, [(14, 40), (40, 37), (32, 57)], 9)
    pli(a, [(40, 37), (55, 45), (32, 57)], 8)
    pli(a, [(14, 40), (32, 57), (18, 52)], 7, 0)
    lignes(a, (((19, 43), (36, 41)), ((21, 46.5), (35, 45)), ((25, 50), (34, 49)), ((42, 42), (50, 46)),
               ((39, 47), (46, 49))))  # fmt: skip
    a.l([(36.5, 39), (31.5, 55)], 0.45, 0.45, 5, noline=1)
    # les pattes de papier : l'une bat l'air
    pli(a, [(27, 53), (31, 54), (24, 62), (19, 61)], 'A', 0)
    pli(a, [(36, 53), (40, 51), (50, 56), (52, 61), (47, 60)], 'A', 0)
    # l'aile qui tape sur le ventre
    pli(a, [(34, 36), (50, 37), (27, 50)], 5)
    pli(a, [(34, 36), (50, 37), (42, 31)], 6, 0)
    a.l([(34, 37), (30, 47)], 0.5, 0.5, 4, noline=1)
    # la tête, renversée en avant : un grand carré plié en losange
    pli(a, [(8, 22), (25, 8), (25, 25)], 10)
    pli(a, [(25, 8), (43, 21), (25, 25)], 9)
    pli(a, [(8, 22), (25, 25), (27, 41)], 9, 0)
    pli(a, [(25, 25), (43, 21), (27, 41)], 8, 0)
    # la crête : un coin rabattu
    pli(a, [(19, 13), (20, 2), (27, 9)], 'A')
    pli(a, [(27, 9), (36, 5), (34, 14.5)], 4)
    # les yeux plissés de rire
    for x in (17.5, 31.5):
        a.l([(x - 4, 23), (x, 19), (x + 4, 23)], 1.2, 1.2, 1, face=1, noline=1)
    a.e(12.5, 26, 2.6, 1.4, 6, face=1, flat=1, noline=1)
    a.e(36.5, 25.5, 2.6, 1.4, 6, face=1, flat=1, noline=1)
    # le grand rire : un bec bleu ouvert en losange
    a.p([(17, 27), (25, 24), (34, 27), (29, 37), (24, 38)], 1, face=1)
    a.p([(18, 27), (25, 24.5), (33, 27), (25, 29)], 13, face=1, noline=1)
    a.p([(22, 34), (26, 32), (30, 34), (27, 37), (24, 37)], 5, face=1, noline=1)
    # la larme, et les éclats de rire
    a.p([(8, 26), (10.5, 31), (8, 33), (5.5, 31)], 14, face=1)
    point(a, 7, 30, 2, face=1)
    for pts in ([(46, 8), (50, 3)], [(49, 13), (56, 9)], [(5, 13), (1, 8)], [(8, 8), (8, 2)]):
        a.l(pts, 0.9, 0.5, 1, noline=1)
    # de dos : la nuque pliée et le dos ligné, avec sa marge rouge
    pli(a, [(8, 22), (25, 8), (25, 40)], 8, back=1)
    pli(a, [(25, 8), (43, 21), (25, 40)], 9, back=1)
    lignes(a, (((13, 20), (38, 18)), ((13, 24), (39, 23)), ((18, 29), (34, 28)), ((21, 34), (30, 33))), back=1)
    a.l([(20, 14), (23, 35)], 0.5, 0.5, 5, back=1, noline=1)
    pli(a, [(14, 40), (26, 38), (34, 55)], 8, back=1)
    pli(a, [(26, 38), (52, 43), (34, 55)], 9, back=1)
    lignes(a, (((20, 43), (44, 43)), ((24, 47), (42, 47)), ((28, 51), (38, 51))), back=1)
    pli(a, [(30, 40), (42, 26), (40, 44)], 'A', back=1)
    return a


# Origrue : une grande grue pliée, sur une patte, les ailes en voiles ; un coin mal plié, recollé, qu'elle cache mal.
def origrue():
    a = Dessin(PAPIER + '#f4e4a0')
    # l'aile du fond
    pli(a, [(30, 38), (7, 7), (24, 23), (38, 36)], 8)
    pli(a, [(30, 38), (7, 7), (13, 27)], 7, 0)
    pli(a, [(7, 7), (13, 10), (11, 14)], 'A', 0)
    # la grande aile levée, en facettes, avec une page imprimée en plein milieu
    pli(a, [(32, 39), (44, 3), (49, 27)], 10)
    pli(a, [(44, 3), (62, 5), (49, 27)], 9)
    pli(a, [(49, 27), (62, 5), (56, 34), (46, 42)], 8)
    pli(a, [(32, 39), (49, 27), (46, 42)], 9, 0)
    pli(a, [(44, 3), (62, 5), (53, 10)], 'A', 0)
    lignes(a, (((42, 17), (52, 18)), ((40, 22), (50, 23)), ((38, 27), (47, 28)), ((37, 32), (43, 33))), 12)
    a.l([(46, 11), (37, 37)], 0.45, 0.45, 5, noline=1)
    # la queue, fine comme une lame
    pli(a, [(43, 41), (62, 33), (48, 49)], 9)
    pli(a, [(52, 40), (62, 33), (55, 43)], 'A', 0)
    # les pattes : une droite, l'autre repliée
    a.l([(35, 50), (34, 61)], 1.0, 0.8, 4)
    a.l([(29, 62.5), (34, 60), (39, 62.5)], 0.8, 0.8, 4)
    a.l([(40, 49), (46, 54), (39, 56)], 1.0, 0.7, 5)
    # le corps : un losange plié
    pli(a, [(21, 39), (36, 33), (34, 52)], 10)
    pli(a, [(36, 33), (48, 43), (34, 52)], 8)
    pli(a, [(21, 39), (34, 52), (24, 48)], 7, 0)
    lignes(a, (((25, 41), (38, 39)), ((27, 45), (40, 43)), ((31, 49), (37, 48))))
    # l'erreur : un coin retourné, tenu par un bout de ruban adhésif
    pli(a, [(40, 45), (47, 42), (44, 51)], 'C', 0)
    a.p([(38, 43), (42, 41), (48, 47), (44, 49)], 15, face=1)
    # le cou, long, et la tête pliée, de profil
    pli(a, [(21, 39), (12, 16), (30, 37)], 9)
    pli(a, [(12, 16), (18, 15), (30, 37)], 8, 0)
    pli(a, [(12, 16), (16, 8), (24, 17), (16, 22)], 10)
    pli(a, [(16, 8), (24, 17), (18, 15)], 8, 0)
    pli(a, [(12.5, 14), (1, 24), (15, 21)], 'A')
    pli(a, [(15, 9), (19, 1), (22, 14)], 4, 0)
    oeil(a, 17.5, 15.5, 3.3, iris=13, sens=1, doux=-1)
    a.l([(16, 24), (22, 32)], 0.45, 0.45, 13, noline=1)
    # de dos : le dos plié en éventail
    pli(a, [(14, 16), (20, 8), (28, 18), (22, 24)], 9, back=1)
    pli(a, [(14, 16), (22, 24), (32, 36), (22, 40)], 8, back=1)
    pli(a, [(22, 38), (34, 30), (34, 55)], 10, back=1)
    pli(a, [(34, 30), (48, 42), (34, 55)], 8, back=1)
    for x in (26, 30, 38, 42):
        a.l([(34, 31), (x, 46)], 0.45, 0.45, 7, back=1, noline=1)
    lignes(a, (((26, 40), (42, 40)), ((28, 44), (40, 44)), ((31, 48), (37, 48))), back=1)
    pli(a, [(30, 46), (38, 46), (34, 60)], 'A', back=1)
    return a


ARTS |= {'Papelin': papelin, 'Origrue': origrue}


# ---------------------------------------------------------------- Fulminet et Tonnerrible : l'orage
ORAGE = (
    '#140c22 #ffffff '
    '#2a2444 #423a66 #605890 #8a82b8 '  # le plumage d'orage
    '#a8581c #e49820 #ffd030 #fff088 '  # les éclairs
    '#5c6480 #8c96b0 #bcc6da #e8eef8 '  # le nuage
    '#ff5c5c'
)


def eclair(a, pts, c=13, **o):
    a.p(pts, c, **o)


# Fulminet : une pelote hérissée qui tape du pied, rouge de colère... et une ficelle au bout de l'aile, pour quoi déjà ?
def fulminet():
    a = Dessin(ORAGE, tex='poil')
    # la boule toute hérissée
    piques = []
    for i in range(30):
        t = 2 * math.pi * i / 30
        r = 18.5 if i % 2 == 0 else 14.5
        piques.append((30 + r * math.cos(t), 38 + r * 0.93 * math.sin(t)))
    # la houppe en éclair
    eclair(a, [(28, 23), (24, 12), (31, 13), (28, 2), (42, 12), (35, 13), (39, 23)], 'B')
    a.p(piques, 'A')
    a.p(rond(30, 46, 10, 8), 'B', tex='plume', face=1)
    # une patte qui tape, l'autre plantée
    a.l([(23, 52), (21, 60)], 1.3, 1.1, 8)
    a.l([(16, 62), (21, 60), (25, 62)], 0.9, 0.9, 8)
    a.l([(37, 52), (44, 53), (46, 57)], 1.3, 1.1, 8)
    a.l([(43, 59), (46, 57), (50, 57.5)], 0.9, 0.9, 8)
    for x, y in ((7, 61), (10, 57), (33, 62)):
        a.l([(x, y), (x + 3, y - 1)], 0.7, 0.7, 8, noline=1)
    # les joues cramoisies et les yeux : très fâché d'un côté, perplexe de l'autre
    oeil(a, 22.5, 34, 4.2, iris=9, fache=1)
    oeil(a, 37.5, 33, 4.8, iris=9)
    a.l([(32, 25), (38, 24), (43, 27)], 0.9, 0.9, 1, face=1, noline=1)
    a.e(17, 41, 3, 1.8, 15, face=1, flat=1, noline=1)
    a.e(43, 40, 3, 1.8, 15, face=1, flat=1, noline=1)
    a.p([(26, 40), (34, 40), (30, 44)], 'B', face=1)
    a.l([(26.5, 45.5), (30, 44), (33.5, 45.5)], 0.6, 0.6, 1, face=1, noline=1)
    # les ailes en poings serrés
    a.b([(15, 40), (6, 40), (4, 46), (9, 50), (17, 48)], 'A')
    a.l([(6, 44), (11, 46)], 0.5, 0.5, 6, noline=1)
    a.b([(44, 40), (52, 33), (57, 35), (57, 41), (46, 46)], 'A')
    # la ficelle du pense-bête
    a.l([(52, 34), (56, 41)], 1.0, 1.0, 15)
    a.l(courbe([(55, 37), (60, 34), (59, 30), (56, 34), (61, 39), (62, 45)]), 0.6, 0.6, 15, noline=1)
    # « ...pourquoi, déjà ? »
    a.l(courbe([(49, 12), (50, 8), (55, 7), (57, 11), (53, 15), (53, 18)]), 1.1, 1.1, 9)
    a.e(53, 23, 1.4, 1.4, 9, flat=1)
    # les étincelles
    eclair(a, [(9, 16), (15, 22), (12, 23), (16, 30), (7, 21), (11, 20)])
    # de dos : la houppe, l'éclair sur l'échine et la queue
    a.p(rond(30, 38, 14, 13), 'A', back=1)
    festons(a, ((30, (23, 29, 35)), (35, (20, 26, 34, 40)), (41, (23, 37))), 4, 6, back=1)
    eclair(a, [(33, 25), (25, 39), (30, 39), (26, 52), (37, 35), (31, 35), (37, 25)], 9, back=1)
    a.p([(24, 48), (20, 59), (27, 55), (30, 61), (33, 55), (40, 59), (36, 48)], 'A', back=1)
    return a


# Tonnerrible : il fond en piqué et sifflote, l'air de rien ; son « BOUM », petit nuage essoufflé, court derrière.
def tonnerrible():
    a = Dessin(ORAGE, tex='plume')
    # le bruit en retard : un nuage à bout de souffle, qui sue
    for x, y, r in ((49, 10, 7), (56, 13, 6), (43, 14, 5), (51, 16, 6.5)):
        a.e(x, y, r, r * 0.82, 'C', tex='laine')
    a.l([(46, 11.5), (49, 13)], 0.8, 0.8, 1, noline=1)
    a.l([(55, 11.5), (52, 13)], 0.8, 0.8, 1, noline=1)
    a.e(50.5, 17.5, 2.2, 2.4, 1, flat=1)
    a.p([(61, 4), (63, 8), (61, 9.5), (59.5, 8)], 2)
    a.l([(58, 22), (63, 24)], 0.6, 0.6, 2, noline=1)
    a.l([(54, 25), (58, 29)], 0.6, 0.6, 2, noline=1)
    # l'aile du fond, rejetée vers le haut
    a.p([(24, 34), (18, 16), (13, 2), (21, 8), (22, 3), (28, 13), (29, 9), (35, 27), (36, 36)], 3, tex='plume')
    # la traîne en éclair
    eclair(a, [(38, 40), (52, 36), (49, 42), (63, 38), (53, 51), (57, 51), (50, 61), (51, 50), (44, 52), (46, 46),
               (36, 49)], 'B', tex='metal')  # fmt: skip
    # le corps fuselé, lancé en diagonale
    a.b([(14, 34), (26, 28), (41, 34), (47, 44), (38, 52), (22, 52), (13, 44)], 'A')
    a.p(rond(23, 47, 11, 6, rot=14), 'C', face=1)
    for x, y in ((18, 46), (24, 49), (29, 48)):
        a.l([(x - 1.4, y), (x, y + 1.4), (x + 1.4, y)], 0.5, 0.5, 12, face=1, noline=1)
    # la grande aile de devant, ses rémiges lisérées d'or
    a.p([(27, 36), (38, 26), (52, 24), (63, 26), (55, 30), (61, 34), (51, 35), (55, 40), (44, 41), (36, 45)], 'A')
    for pts in ([(34, 34), (48, 27), (60, 27)], [(36, 38), (49, 33), (58, 34)], [(37, 42), (46, 39), (53, 40)]):
        a.l(courbe(pts), 0.6, 0.6, 9, noline=1)
    # la tête, en avant et en bas
    a.p([(20, 28), (33, 22), (28, 29), (36, 30), (26, 36)], 'A')
    eclair(a, [(17, 29), (28, 17), (25, 24), (33, 19), (23, 32)], 'B')
    a.e(16, 37, 11.5, 10.5, 'A')
    a.p(rond(14, 40, 8.5, 7), 'C', face=1)
    # les yeux levés au ciel : « moi ? »
    for x in (11, 21):
        a.e(x, 34, 3.8, 4.4, 2, face=1, flat=1)
        if Art.paupieres:
            a.l([(x - 3, 34), (x, 36), (x + 3, 34)], 0.8, 0.8, 1, face=1, noline=1)
        else:
            a.e(x + 1.2, 32.2, 2.0, 2.3, 1, face=1, flat=1, noline=1)
            point(a, x + 0.4, 31, 2, face=1)
    a.p([(12, 40), (19, 40), (13, 45), (6, 46)], 'B', face=1)
    a.l([(12, 41), (8, 45)], 0.5, 0.5, 11, face=1, noline=1)
    # il sifflote
    note(a, 3.5, 57, 9, penche=1)
    a.e(8, 49.5, 1.2, 1.2, 2, flat=1, face=1)
    # les serres rentrées
    for x in (27, 35):
        a.l([(x, 51), (x + 5, 56)], 1.4, 1.0, 8)
        a.l([(x + 3, 58), (x + 5, 56), (x + 8, 56)], 0.7, 0.7, 8)
    # de dos : l'échine, la foudre brodée et les deux ailes
    a.e(16, 36, 10.5, 9.5, 'A', back=1)
    festons(a, ((33, (13, 19)), (38, (10, 16, 22))), 4, 6, back=1)
    a.b([(16, 41), (30, 30), (44, 36), (46, 48), (34, 55), (20, 50)], 'A', back=1)
    eclair(a, [(33, 31), (24, 43), (29, 43), (26, 54), (38, 39), (32, 39), (38, 31)], 9, back=1)
    festons(a, ((40, (39,)), (45, (36, 42)), (50, (33,))), 4, 6, back=1)
    return a


ARTS |= {'Fulminet': fulminet, 'Tonnerrible': tonnerrible}


# ---------------------------------------------------------------- Vérilumine, Quiproquo, Girouettard
def verilumine_icone(a):
    a.p([(9, 21), (0, 21), (0, 29)], 10, noline=1).p([(23, 20), (31, 18), (31, 27)], 10, noline=1)
    for f in ([(12, 17), (5, 14), (4, 4), (8, 9), (10, 6), (13, 12)], [(12, 20), (3, 20), (1, 14), (7, 17), (13, 16)]):
        a.p(f, 'A').p([(32 - x, y) for x, y in f], 'A')
    a.p([(10, 20), (12, 11), (14, 8), (12, 3), (16, 6), (17, 0), (20, 7), (19, 9), (22, 6), (21, 14), (22, 20),
         (19, 23), (13, 23)], 'A')  # fmt: skip
    a.e(16, 14, 5, 4.5, 'B')
    for x in (13, 17):
        a.p([(x, 12), (x + 2, 12), (x + 2, 16), (x, 16)], 1, noline=1)
        point(a, x, 12, 15)
    a.p([(15, 16), (17, 16), (16, 18)], 4, noline=1)
    a.p([(8, 22), (24, 22), (21, 25), (11, 25)], 14)
    a.p([(6, 25), (26, 25), (26, 27), (6, 27)], 'C')
    a.p([(10, 27), (22, 27), (24, 32), (8, 32)], 'C')
    a.p([(14.5, 29), (17.5, 29), (17.5, 32), (14.5, 32)], 6, noline=1)


# Vérilumine : la flamme-oiseau dans la lanterne du Grand Phare ; son faisceau surprend une petite chose qui se cachait.
def verilumine():
    a = Dessin(
        '#2a1428 #ffffff '
        '#b02c28 #ec5c20 #ffa028 #ffd850 '  # la flamme
        '#b88c70 #ecd0a0 #fff0c8 #fffdf0 '  # son coeur
        '#34405c #5c6c8c #94a4c0 #d4ac4c '  # la pierre du phare, et le laiton
        '#8ce0ff',
        verilumine_icone,
    )
    # les faisceaux, qui partent de la lanterne
    a.p([(22, 43), (0, 44), (0, 58)], 10, noline=1)
    a.p([(21, 44), (0, 48), (0, 53)], 2, noline=1)
    a.p([(42, 41), (63, 36), (63, 55)], 10, noline=1)
    a.p([(43, 42), (63, 41), (63, 49)], 2, noline=1)
    # la chose surprise au bout du rayon : toute petite, les yeux ronds
    a.e(57, 45, 4.6, 4.2, 11, face=1)
    a.p([(53, 42), (53.5, 37.5), (56.5, 41)], 11, face=1)
    a.p([(58, 41), (61, 37.5), (61, 43)], 11, face=1)
    for x in (55, 59):
        a.e(x, 44.5, 1.5, 1.7, 2, flat=1, noline=1, face=1)
        point(a, x - 0.5, 44.5, 1, face=1)
    # les ailes de feu, qui débordent de la lanterne
    ailes = [(24, 34), (13, 30), (8, 20), (11, 8), (13, 17), (17, 12), (18, 22), (24, 18), (27, 30)]
    bas = [(23, 40), (9, 41), (2, 33), (10, 35), (7, 29), (17, 33), (25, 32)]
    for f in (ailes, bas):
        for pts in (f, [(64 - x, y) for x, y in f]):
            a.p(pts, 'A')
    for pts in ([(23, 31), (15, 27), (11, 14)], [(22, 38), (12, 38), (6, 34)]):
        a.l(courbe(pts), 1.2, 0.6, 6, noline=1)
        a.l(courbe([(64 - x, y) for x, y in pts]), 1.2, 0.6, 6, noline=1)
    # la flamme qui monte, avec sa tête d'oiseau
    a.b([(20, 40), (23, 26), (27, 20), (24, 9), (31, 14), (33, 1), (39, 12), (38, 18), (44, 13), (42, 28), (44, 40),
         (38, 48), (26, 48)], 'A')  # fmt: skip
    a.b([(25, 40), (26, 29), (30, 24), (30, 17), (34, 11), (36, 22), (39, 30), (39, 40), (32, 46)], 6)
    a.e(32, 29, 9.5, 8.5, 'B', face=1)
    oeil(a, 28, 28, 2.8, iris=15)
    oeil(a, 36, 28, 2.8, iris=15)
    a.p([(30, 32), (34, 32), (32, 36.5)], 4, face=1)
    a.b([(27, 38), (32, 36.5), (37, 38), (35, 44), (32, 46), (29, 44)], 'B', face=1)
    astre(a, 32, 41, 3.4, 15, 0.3, face=1)
    # la lanterne : la vasque de laiton, le balcon et la tour de pierre
    a.p([(18, 44), (46, 44), (42, 51), (22, 51)], 14)
    a.l([(19, 45), (45, 45)], 0.6, 0.6, 9, noline=1)
    a.l([(23, 50), (41, 50)], 0.6, 0.6, 7, noline=1)
    for x in (21, 26, 38, 43):
        a.l([(x, 44), (x, 38)], 0.7, 0.7, 14)
    a.p([(14, 51), (50, 51), (50, 55), (14, 55)], 'C', tex='pierre')
    for x in (17, 23, 29, 35, 41, 47):
        a.l([(x, 51), (x, 49)], 0.6, 0.6, 13)
    a.p([(20, 55), (44, 55), (48, 64), (16, 64)], 'C', tex='pierre')
    a.p([(29, 64), (29, 59), (32, 57), (35, 59), (35, 64)], 1)
    a.p([(30.5, 63), (30.5, 59.5), (33.5, 59.5), (33.5, 63)], 6, noline=1)
    a.l([(20, 59), (27, 59)], 0.5, 0.5, 11, noline=1)
    a.l([(37, 60), (45, 60)], 0.5, 0.5, 11, noline=1)
    # quelques braises
    for x, y in ((21, 5), (48, 7), (5, 49), (50, 22), (16, 46)):
        point(a, x, y, 6)
        point(a, x + 1, y - 1, 5)
    # de dos : le plumage de feu, en langues superposées
    a.b([(21, 40), (23, 26), (28, 18), (33, 8), (37, 18), (42, 28), (43, 40), (38, 47), (26, 47)], 4, back=1)
    for y, xs, c in ((22, (32,), 6), (29, (27, 37), 5), (35, (32,), 6), (37, (24, 40), 5)):
        for x in xs:
            a.p([(x - 4, y), (x, y - 3), (x + 4, y), (x, y + 8)], c, back=1)
    astre(a, 32, 27, 3.2, 15, back=1)
    return a


# Quiproquo : un cornet à l'oreille, il a compris « victoire » : il danse sur une patte en brandissant sa poire.
def quiproquo():
    a = Dessin(
        '#241430 #ffffff '
        '#8a2840 #c84048 #f07060 #ffa894 '  # le plumage corail
        '#14586c #20909c #40c4c0 #a0f0dc '  # les ailes turquoise
        '#6c7c1c #a4b424 #d8dc44 #fff4a0 '  # la poire, les confettis
        '#f4a824',
        tex='plume',
    )
    # la queue en bouquet
    for x1, y1, c in ((60, 38, 'B'), (61, 48, 'A'), (56, 56, 'B')):
        a.l([(38, 46), (x1, y1)], 2.0, 3.4, c)
    # la patte d'appui et la patte en l'air
    a.l([(31, 52), (28, 61)], 1.3, 1.1, 15)
    a.l([(23, 62.5), (28, 60.5), (33, 62.5)], 0.9, 0.9, 15)
    a.l([(38, 52), (47, 53), (49, 59)], 1.3, 1.1, 15)
    a.l([(47, 61), (49, 58), (53, 59)], 0.9, 0.9, 15)
    # le corps, déhanché
    a.b([(23, 33), (37, 32), (43, 43), (39, 53), (28, 54), (21, 45)], 'A')
    a.p(rond(29, 46, 7.5, 7.5, rot=15), 13, face=1)
    a.l([(25, 44), (29, 46), (33, 43)], 0.5, 0.5, 11, face=1, noline=1)
    # la cocarde du vainqueur
    a.p([(36, 45), (34, 54), (37, 52), (39, 55), (39, 45)], 'B', face=1)
    a.e(37.5, 43.5, 4, 4, 15, face=1)
    a.e(37.5, 43.5, 2, 2, 2, face=1, flat=1, noline=1)
    point(a, 37, 43, 3, face=1)
    # l'aile qui brandit la poire, tout là-haut
    a.b([(36, 36), (45, 30), (50, 19), (56, 20), (54, 24), (58, 26), (51, 33), (42, 42)], 'B')
    a.l([(41, 37), (50, 28), (53, 22)], 0.6, 0.6, 10, noline=1)
    a.e(51, 14, 7.5, 6.8, 'C', tex='lisse')
    a.e(50.5, 7.5, 4.4, 5.4, 'C', tex='lisse')
    a.l([(50.5, 3), (52.5, 0.5)], 0.9, 0.7, 1)
    a.p([(52, 2), (58, 1), (56, 5)], 8)
    a.e(48, 11.5, 1.6, 2.4, 14, flat=1, noline=1)
    for x, y in ((53, 15), (55, 12), (51, 17)):
        point(a, x, y, 12)
    # la tête, penchée pour mieux (mal) entendre
    a.l(courbe([(31, 15), (33, 6), (39, 5), (41, 9)]), 2.6, 0.8, 'B')
    a.l(courbe([(29, 16), (26, 8), (29, 3)]), 2.0, 0.6, 'A')
    a.e(28, 25, 13.5, 12, 'A', rot=12)
    a.p(rond(27, 27, 11, 8.5, rot=12), 6, face=1)
    # ravi : un oeil en étoile de joie, l'autre grand ouvert
    oeil(a, 23, 23, 3.6, sens=-1)
    a.l([(30, 26), (34, 22.5), (38, 27)], 1.1, 1.1, 1, face=1, noline=1)
    a.p([(23, 30), (34, 31), (28, 39)], 1, face=1)
    a.p([(23, 30), (34, 31), (28, 33)], 15, face=1, noline=1)
    a.p([(26, 35), (30.5, 35), (28, 38)], 6, face=1, noline=1)
    a.e(36, 30.5, 2.4, 1.3, 4, face=1, flat=1, noline=1)
    # le cornet acoustique, collé à l'oreille
    a.l(courbe([(19, 29), (12, 30), (10, 24)]), 1.6, 2.6, 15)
    a.p([(6, 26), (1, 13), (12, 11), (14, 23)], 15)
    a.e(6.5, 12, 6, 3.4, 14, rot=-10)
    a.e(6.5, 12, 3.8, 1.8, 1, rot=-10, flat=1, noline=1)
    a.l([(5, 17), (8, 23)], 0.5, 0.5, 14, noline=1)
    # l'autre aile, en plein tourbillon
    a.b([(24, 37), (14, 38), (5, 46), (11, 45), (8, 52), (15, 49), (17, 53), (27, 45)], 'B')
    a.l([(23, 40), (14, 43), (10, 49)], 0.6, 0.6, 10, noline=1)
    # ce qui entre dans le cornet ressort de travers
    anneau(a, 6.5, 11, 5, 5, 0.5, 2, de=215, a_=325)
    anneau(a, 6.5, 11, 8.5, 8.5, 0.5, 2, de=230, a_=310)
    # la fête
    for x, y, c in ((4, 35, 13), (18, 7, 9), (43, 24, 5), (59, 31, 14), (8, 59, 6), (16, 61, 9), (61, 62, 13),
                    (42, 3, 15), (3, 3, 5)):  # fmt: skip
        a.p([(x, y - 1.6), (x + 1.8, y), (x, y + 1.6), (x - 1.8, y)], c, noline=1)
    # de dos : la nuque, les ailes et le ruban de la cocarde
    a.e(28, 25, 12, 10.5, 'A', rot=12, back=1)
    festons(a, ((19, (24, 30)), (24, (20, 26, 32, 38)), (29, (23, 29, 35))), 4, 6, back=1)
    a.b([(24, 34), (37, 33), (43, 45), (38, 53), (27, 53), (20, 44)], 'A', back=1)
    a.b([(24, 35), (31, 38), (30, 52), (20, 47)], 'B', back=1)
    a.b([(38, 34), (33, 38), (36, 53), (43, 47)], 'B', back=1)
    a.l([(25, 36), (37, 50)], 1.4, 1.4, 15, back=1)
    for x1 in (25, 32, 39):
        a.l([(32, 50), (x1, 61)], 1.6, 2.8, 'B' if x1 != 32 else 'A', back=1)
    return a


# Girouettard : affalé sur sa flèche de métal, l'écharpe encore au vent d'il y a dix minutes.
def girouettard():
    a = Dessin(
        '#1c1c30 #ffffff '
        '#384464 #586a90 #8494b8 #bccada '  # le zinc
        '#8c2c2c #c84434 #ee7450 #ffac80 '  # l'écharpe, la crête
        '#1c3830 #2c5c4c #4c8c6c #88c09c '  # le vert-de-gris
        '#f4c448',
        tex='metal',
    )
    # le mât, les quatre vents et sa boule
    a.p([(29.5, 46), (34.5, 46), (34.5, 64), (29.5, 64)], 'C')
    a.l([(20, 56), (44, 56)], 0.9, 0.9, 12)
    a.e(32, 56, 3.4, 3.4, 15)
    a.l([(14, 60), (14, 52.5), (20, 60), (20, 52.5)], 0.9, 0.9, 15)  # N
    a.l([(50, 52.5), (45, 52.5), (45, 60), (50, 60)], 0.9, 0.9, 15)  # E
    a.l([(45, 56), (49, 56)], 0.9, 0.9, 15)
    # la queue : une plaque de métal découpée en faucilles, rivetée
    a.p([(38, 36), (44, 17), (55, 6), (63, 7), (57, 11), (63, 17), (55, 19), (62, 28), (52, 28), (58, 37),
         (44, 42)], 'C')  # fmt: skip
    for pts in ([(42, 34), (48, 18), (59, 8)], [(43, 37), (51, 24), (60, 17)], [(44, 39), (53, 31), (59, 28)]):
        a.l(courbe(pts), 0.6, 0.6, 14, noline=1)
    # la flèche, qui pointe de l'autre côté
    a.p([(3, 46), (12, 41), (12, 44.5), (52, 44.5), (58, 40), (63, 40), (59, 46), (63, 52), (58, 52), (52, 47.5),
         (12, 47.5), (12, 51)], 'C')  # fmt: skip
    a.l([(13, 46), (52, 46)], 0.5, 0.5, 14, noline=1)
    # le corps, affalé sur la flèche
    a.b([(18, 27), (29, 26), (42, 33), (46, 41), (40, 46), (22, 46), (15, 37)], 'A')
    a.p(rond(23, 39, 7, 7), 'B', tex='plume', face=1)
    # les pattes qui pendent
    for x, x2 in ((25, 22), (38, 40)):
        a.l([(x, 44), (x2, 51.5)], 1.2, 1.0, 15)
        a.l([(x2 - 3, 53), (x2, 51), (x2 + 2.5, 53)], 0.7, 0.7, 15)
    # l'aile, posée en coude sous le menton
    a.b([(31, 33), (42, 35), (45, 41), (36, 44), (24, 42), (20, 37), (29, 38)], 'A')
    for x, y in ((35, 39), (39, 40)):
        a.l([(x - 4, y), (x, y + 2), (x + 3, y - 1)], 0.6, 0.6, 3, noline=1)
    for x, y in ((41, 37), (44, 41), (18, 33)):
        point(a, x, y, 6)
    # l'écharpe, qui vole encore à gauche comme si de rien n'était
    a.b([(16, 27), (28, 29), (35, 27), (35, 32), (27, 35), (17, 32)], 'B', tex='tissu')
    a.b([(18, 29), (9, 27), (2, 31), (4, 35), (1, 38), (10, 37), (9, 33), (19, 34)], 'B', tex='tissu')
    a.l([(4, 33), (11, 30), (19, 32)], 0.6, 0.6, 10, noline=1)
    a.l([(19, 30), (32, 30)], 0.6, 0.6, 10, noline=1)
    # la tête, somnolente, le bec de zinc
    a.p([(19, 9), (20, 2), (25, 7), (29, 1), (31, 8), (36, 5), (33, 13)], 'B', tex='lisse')
    a.e(25, 18, 11, 10.5, 'A')
    a.p(rond(22, 20, 8, 7), 6, face=1)
    oeil(a, 20.5, 18, 3.4, iris=15, sens=1)
    oeil(a, 30, 18, 3.0, iris=15, sens=1)
    # les paupières tombantes
    for x0, x1, y in ((16.5, 24.5, 15.5), (26.5, 33.5, 15.5)):
        a.p([(x0, y - 2.5), (x1, y - 2.5), (x1, y + 1.5), (x0, y + 1.5)], 4, face=1, noline=1)
        a.l([(x0, y + 1.5), (x1, y + 1.5)], 0.6, 0.6, 1, face=1, noline=1)
    a.p([(17, 22), (7, 24), (9, 26), (18, 26)], 15, face=1)
    a.p([(23, 26), (21, 30), (19, 26)], 'B', face=1)
    # trois petits « z »
    for x, y, t in ((40, 16, 3.4), (45, 9, 2.6), (48, 3, 2.0)):
        a.l([(x, y), (x + t, y), (x, y + t), (x + t, y + t)], 0.55, 0.55, 2, noline=1)
    # de dos : la crête, les plaques rivetées du dos, les bouts de l'écharpe
    a.e(25, 18, 10, 9.5, 'A', back=1)
    festons(a, ((16, (21, 29)), (20, (18, 25, 32))), 3, 6, back=1)
    a.b([(17, 29), (29, 27), (43, 34), (45, 43), (22, 45), (15, 37)], 'A', back=1)
    for y, x0, x1 in ((34, 19, 40), (39, 18, 44)):
        a.l([(x0, y), (x1, y + 1)], 0.6, 0.6, 3, back=1, noline=1)
    for x, y in ((21, 36), (29, 37), (37, 37), (24, 42), (33, 42), (41, 42)):
        point(a, x, y, 6, back=1)
    a.b([(16, 26), (28, 28), (35, 26), (34, 32), (25, 34), (17, 32)], 'B', back=1, tex='tissu')
    a.b([(27, 31), (33, 31), (37, 43), (33, 41), (31, 45), (28, 37)], 'B', back=1, tex='tissu')
    a.l([(30, 33), (33, 41)], 0.6, 0.6, 10, back=1, noline=1)
    return a


ARTS |= {'Vérilumine': verilumine, 'Quiproquo': quiproquo, 'Girouettard': girouettard}
