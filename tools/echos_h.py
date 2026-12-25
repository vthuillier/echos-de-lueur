"""Les plantes et les corps mous : vingt-deux Échos, chacun avec sa silhouette, sa pose et son petit truc."""

import math

import numpy as np

from atelier import *


def feuille(a, x0, y0, x1, y1, larg, c='A', nerf=None, **o):
    """Une feuille en amande, de sa tige (x0, y0) à sa pointe (x1, y1), avec sa nervure."""
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy) or 1
    px, py = -dy / n * larg, dx / n * larg
    haut = courbe([(x0, y0), (x0 + dx * 0.4 + px, y0 + dy * 0.4 + py), (x1, y1)])
    bas = courbe([(x1, y1), (x0 + dx * 0.5 - px, y0 + dy * 0.5 - py), (x0, y0)])
    a.p(haut + bas[1:-1], c, **o)
    if nerf is not None:
        a.l([(x0 + dx * 0.12, y0 + dy * 0.12), (x0 + dx * 0.75, y0 + dy * 0.75)], 0.6, 0.45, nerf, noline=1, **o)


def pencher(a, ang, cx, cy, debut=0, fin=None, dx=0, dy=0):
    """Fait pivoter (et glisse) les formes dessinées entre debut et fin : de quoi pencher une tête ou un corps."""
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    f = lambda pt: (cx + (pt[0] - cx) * c - (pt[1] - cy) * s + dx, cy + (pt[0] - cx) * s + (pt[1] - cy) * c + dy)
    for i in range(debut, len(a.shapes) if fin is None else fin):
        k, d, col, o = a.shapes[i]
        if k == 'e':
            x, y, rx, ry, r = d
            d = (*f((x, y)), rx, ry, r + ang)
        elif k == 'p':
            d = [f(q) for q in d]
        else:
            d = ([f(q) for q in d[0]], d[1], d[2])
        a.shapes[i] = (k, d, col, o)


def agrandir(a, k, debut, x, y):
    """Grossit autour de l'origine les formes dessinées depuis debut, puis les pose en (x, y)."""
    f = lambda pt: (x + pt[0] * k, y + pt[1] * k)
    for i in range(debut, len(a.shapes)):
        kind, d, col, o = a.shapes[i]
        if kind == 'e':
            d = (*f(d[:2]), d[2] * k, d[3] * k, d[4])
        elif kind == 'p':
            d = [f(q) for q in d]
        else:
            d = ([f(q) for q in d[0]], d[1] * k, d[2] * k)
        a.shapes[i] = (kind, d, col, o)


def agrandir_autour(a, k, debut, x, y):
    """Grandit ou rétrécit les formes dessinées depuis debut, autour du point (x, y)."""
    agrandir(a, 1, debut, -x, -y)
    agrandir(a, k, debut, x, y)


def bouche(a, x, y, w=3, c=1, **o):
    """Un petit sourire."""
    a.l(courbe([(x - w, y), (x, y + w * 0.6), (x + w, y)]), 0.65, 0.65, c, face=1, noline=1, **o)


def joues(a, x, y, e, c, r=2.0):
    for X in (x - e, x + e):
        a.e(X, y, r, r * 0.6, c, face=1, noline=1, flat=1)


def fleur(a, x, y, r, c, coeur, n=5, rot=0, bord=1, **o):
    """Une petite fleur ronde : ses pétales et son coeur."""
    for k in range(n):
        d = math.radians(rot + k * 360 / n)
        X, Y = x + math.cos(d) * r * 0.62, y + math.sin(d) * r * 0.62
        if bord is not None:
            a.e(X, Y, r * 0.58 + 0.7, r * 0.58 + 0.7, bord, noline=1, **o)
    for k in range(n):
        d = math.radians(rot + k * 360 / n)
        a.e(x + math.cos(d) * r * 0.62, y + math.sin(d) * r * 0.62, r * 0.58, r * 0.58, c, noline=1, **o)
    a.e(x, y, r * 0.42, r * 0.42, coeur, noline=1, **o)


# ------------------------------------------------------------ Germot, Florilège
# Germot : une graine à peine sortie de sa motte, penchée, qui serre contre elle le mot gentil qui l'a fait pousser.
def germot():
    a = Dessin(
        '#24182c #ffffff '
        '#2c5c3c #4a8f48 #7cc455 #bdea78 '  # les feuilles
        '#b08a68 #e2c796 #f8e9bc #fffbe4 '  # la graine
        '#4a2c2c #704432 #9c6440 #c8905a '  # la terre
        '#ff7f8e'
    )
    # la pousse : deux feuilles inégales, une goutte de rosée au bout
    a.l(courbe([(31, 29), (30, 22), (33, 18)]), 1.6, 1.2, 'A')
    feuille(a, 32, 19, 16, 13, 5.5, nerf=6)
    feuille(a, 33, 18, 47, 7, 5, nerf=6)
    a.e(47, 11.5, 1.9, 2.3, 2, noline=1).e(47.4, 12.2, 1, 1.2, 6, noline=1)
    # la graine
    debut = len(a.shapes)
    a.b([(32, 25), (43, 31), (47, 42), (41, 52), (25, 53), (18, 44), (21, 32)], 'B')
    a.l(courbe([(38, 28), (43, 34), (45, 42)]), 0.9, 0.5, 10, noline=1)
    for x, y in ((24, 33), (22, 37), (27, 30), (40, 49), (43, 45)):
        point(a, x, y, 7)
    # le visage : de grands yeux levés
    oeil(a, 25.5, 39, 3.4, sens=1)
    oeil(a, 37.5, 39, 3.4, sens=-0)
    joues(a, 31.5, 44.5, 10, 15, 2.4)
    bouche(a, 31.5, 44.5, 2.2)
    # de dos : la couture de la graine et ses taches de son
    a.l(courbe([(32, 27), (30, 38), (33, 51)]), 0.7, 0.7, 7, back=1, noline=1)
    for x, y in ((25, 34), (39, 36), (37, 44), (26, 46), (23, 41), (41, 41)):
        a.e(x, y, 1.3, 1.0, 7, back=1, noline=1)
    # la coiffe de la graine, pas encore tombée, de travers sur sa tête
    a.b([(19, 33), (20, 25), (27, 23.5), (31, 27), (27, 28), (25, 32), (22, 30)], 'C')
    a.l([(21.5, 28), (25, 25.5)], 0.7, 0.7, 14, noline=1)
    pencher(a, 11, 32, 50, debut=debut)
    # une petite racine-queue qui dépasse, de dos
    a.l(courbe([(40, 50), (48, 49), (50, 44), (47, 42)]), 1.8, 0.7, 'B', back=1)
    # la motte de terre, et ses mains-racines
    a.b([(9, 60), (15, 52), (24, 50), (32, 53), (42, 49), (51, 53), (56, 60), (32, 62)], 'C', tex='pierre')
    a.l([(14, 56), (20, 55)], 0.8, 0.8, 11, noline=1)
    a.l([(40, 57), (47, 58)], 0.8, 0.8, 11, noline=1)
    for x, y in ((18, 59), (29, 57), (50, 56), (36, 60)):
        a.e(x, y, 1.3, 0.9, 14, noline=1)
    # le billet plié, avec son coeur : le mot gentil
    a.p([(26, 49), (40, 47), (41, 56), (27, 58)], 1, face=1)
    a.p([(27, 49.8), (39.2, 48), (40, 55), (28, 57)], 2, face=1, noline=1)
    a.p([(27, 49.8), (33.5, 53), (39.2, 48)], 9, face=1, noline=1)
    a.e(32.2, 53.6, 1.5, 1.4, 15, face=1, noline=1).e(34.6, 53.3, 1.5, 1.4, 15, face=1, noline=1)
    a.p([(30.8, 54), (36, 53.4), (33.6, 56.6)], 15, face=1, noline=1)
    a.e(25.5, 53, 3, 2.4, 'B', face=1).e(41.5, 51.5, 3, 2.4, 'B', face=1)
    return a


# Florilège : tout un bouquet dans son cornet de papier noué, qui s'incline en offrant ses compliments.
def florilege():
    def icone(a):
        a.p([(7, 17), (25, 17), (18, 31), (14, 31)], 'B')
        a.e(16, 23, 4, 2, 15, noline=1)
        for x, y, r, c, k in ((8, 12, 4.6, 14, 10), (24, 11, 4.6, 6, 15), (13, 5, 4, 15, 10), (23, 4, 3.6, 9, 13)):
            fleur(a, x, y, r, c, k)
        fleur(a, 16, 13, 8.5, 13, 14, 8, bord=1)
        a.e(16, 13, 5.2, 5, 10, noline=1)
        point(a, 13.5, 12, 1)
        point(a, 18, 12, 1)
        point(a, 13.5, 13, 1)
        point(a, 18, 13, 1)
        a.l([(14.5, 15.5), (17.5, 15.5)], 0.6, 0.6, 1)

    a = Dessin(
        '#2a1630 #ffffff '
        '#245038 #3c8048 #68b854 #a8e070 '  # le feuillage
        '#96684c #c89868 #ecc890 #fff0c4 '  # le kraft et la crème
        '#8c2458 #cc3c74 #f46c94 #ffaabc '  # les roses
        '#ffcc3c',
        icone,
    )
    # le feuillage qui déborde
    for x0, y0, x1, y1, w in (
        (24, 36, 3, 36, 5), (24, 32, 5, 18, 5), (40, 36, 62, 33, 5), (40, 30, 58, 14, 5),
        (28, 24, 22, 2, 4), (38, 24, 47, 3, 4),
    ):  # fmt: skip
        feuille(a, x0, y0, x1, y1, w, nerf=6)
    # des brins de lavande
    for pts in ([(20, 30), (12, 14), (9, 5)], [(45, 30), (53, 22), (60, 21)]):
        c = courbe(pts, 8)
        a.l(c, 0.7, 0.5, 4, noline=1)
        for i, (x, y) in enumerate(c[-9::2]):
            a.e(x + (-1.6 if i % 2 else 1.6), y, 1.7, 1.4, 'C' if i % 2 else 14)
    # les fleurs : aucune n'est la même
    fleur(a, 13, 27, 8, 15, 4, 6, 10)  # souci
    fleur(a, 50, 27, 7.5, 2, 15, 8)  # marguerite
    a.e(21, 13, 6, 6, 'C')  # une rose, en spirale
    anneau(a, 21, 13, 3.8, 3.6, 0.6, 11, de=0, a_=280)
    anneau(a, 21.5, 13, 1.6, 1.6, 0.6, 14, de=90, a_=400)
    a.p([(36, 13), (38, 3), (41.5, 8), (44, 2), (46.5, 8), (50, 4), (49, 14), (43, 18)], 15)  # tulipe
    a.l([(41.5, 8), (43, 16)], 0.6, 0.6, 9, noline=1)
    fleur(a, 32, 10, 5.5, 9, 12, 5, -90)
    # la grande fleur du milieu : son visage, un peu de côté
    fleur(a, 30, 26, 13.5, 13, 14, 8, -80, bord=11)
    for k in range(8):
        d = math.radians(-80 + k * 45)
        a.l([(30 + math.cos(d) * 9, 26 + math.sin(d) * 9), (30 + math.cos(d) * 12.5, 26 + math.sin(d) * 12.5)],
            0.6, 0.5, 14, noline=1)  # fmt: skip
    a.e(30, 26.5, 9.6, 9.2, 8, noline=1)
    a.e(30.3, 26, 9, 8.6, 10, noline=1)
    oeil(a, 26.5, 24.5, 2.6, sens=0.5)
    oeil(a, 35, 24, 2.6, sens=0.5)
    joues(a, 31, 29, 7.2, 13, 2.0)
    a.p([(28.5, 29), (34, 28.6), (32.6, 32), (29.8, 32)], 1, face=1, noline=1)
    a.e(31.2, 31.2, 1.5, 0.8, 13, face=1, noline=1)
    # de dos : le revers de la grande fleur et son calice
    for x in (-8, 0, 8):
        feuille(a, 32, 37, 32 + x * 1.4, 22 + abs(x) * 0.5, 4, back=1, nerf=6)
    a.e(32, 35, 5, 4, 'A', back=1)
    # le cornet de papier, ses plis et son pli rabattu
    a.p([(12, 36), (22, 40), (32, 35), (43, 40), (52, 36), (38, 61), (26, 61)], 'B', tex='papier')
    a.p([(12, 36), (22, 40), (30, 61), (26, 61)], 10, noline=1)
    a.p([(43, 40), (52, 36), (38, 61), (35, 61)], 7, noline=1)
    a.l([(22, 40), (30, 56)], 0.6, 0.6, 7, noline=1)
    for x, y in ((21, 44), (40, 43), (45, 41), (25, 57), (35, 57)):
        fleur(a, x, y, 1.8, 12, 15, 4, 45, bord=None)
    # des boutons et des feuilles au bord du cornet
    for x0, x1 in ((24, 17), (30, 27), (35, 39), (40, 47)):
        feuille(a, x0, 42, x1, 36, 2.6, nerf=6)
    for x, y, c, k in ((19, 39, 2, 15), (27, 40.5, 12, 14), (37, 40, 15, 13), (45, 39, 14, 12)):
        fleur(a, x, y, 3.4, c, k, 5, x * 7, bord=4)
    # le ruban
    a.p([(22.5, 49), (41.5, 49), (39.5, 53), (24.5, 53)], 'C')
    for s in (-1, 1):
        a.p([(32, 51), (32 + s * 10, 45.5), (32 + s * 11, 54)], 'C')
        a.l(courbe([(32 + s, 52), (32 + s * 5, 57), (32 + s * 4, 62)]), 1.5, 1.0, 'C')
        a.p([(32 + s * 3, 51), (32 + s * 8, 48), (32 + s * 8.5, 52)], 11, noline=1)
    a.e(32, 51, 3, 3, 'C')
    # la petite carte glissée dans le bouquet
    a.p([(44, 43), (56, 40), (59, 49), (47, 52)], 1, face=1)
    a.p([(45, 43.6), (55.4, 41.2), (57.8, 48.4), (47.6, 50.8)], 2, face=1, noline=1)
    a.l([(48, 45.5), (54, 44)], 0.6, 0.6, 7, face=1, noline=1)
    a.l([(49, 48), (53, 47)], 0.6, 0.6, 7, face=1, noline=1)
    pencher(a, 7, 32, 58)
    # des pétales qui tombent, un compliment sur chacun
    for x, y, c in ((5, 50, 13), (10, 58, 14), (58, 58, 13)):
        a.p([(x - 2.5, y), (x, y - 2), (x + 3, y + 0.5), (x, y + 2.2)], c)
    return a


ARTS = {'Germot': germot, 'Florilège': florilege}


# ------------------------------------------------------------ Cactounet, Épinoble, Saguarroi
def aiguilles(a, pts, c=2, d=1.8, **o):
    """De petites croix d'épines claires."""
    for x, y in pts:
        a.l([(x - d * 0.6, y - d * 0.6), (x, y)], 0.45, 0.45, c, noline=1, **o)
        a.l([(x + d * 0.6, y - d * 0.6), (x, y)], 0.45, 0.45, c, noline=1, **o)
        point(a, x - 0.5, y - 0.2, c, **o)


def bouchon(a, x, y, rot=0, **o):
    """Un bouchon de liège."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    q = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    a.p([q(-3, -2.6), q(3, -3.2), q(3, 3.2), q(-3, 2.6)], 'B', **o)
    a.l([q(-1, -2), q(-1, 2)], 0.45, 0.45, 8, noline=1, **o)
    for u, v in ((1, -1.4), (1.6, 1.2)):
        point(a, *q(u, v), 7, **o)


# Cactounet : une petite boule qui ouvre les bras pour un câlin, les épines des mains piquées dans des bouchons.
def cactounet():
    a = Dessin(
        '#14282a #ffffff '
        '#1f5a4c #2f7f62 #62b27a #a6dc96 '
        '#7a5638 #a87c4c #d4a868 #f0d498 '  # le liège et le pot
        '#7c2c44 #c0486a #ff8fa8 #ffc8d2 '
        '#e8f6d0'
    )
    # les bras tendus, pleins d'espoir
    a.l(courbe([(22, 45), (13, 46), (10, 40), (9, 35)]), 4.6, 3.8, 'A')
    a.l(courbe([(42, 45), (51, 43), (55, 36), (54, 29)]), 4.6, 3.8, 'A')
    d0 = len(a.shapes)
    bouchon(a, 0, 0, 80)
    agrandir(a, 1.3, d0, 8.8, 33)
    d0 = len(a.shapes)
    bouchon(a, 0, 0, 95)
    agrandir(a, 1.3, d0, 54, 27)
    # les petits pieds
    a.e(25, 58, 5, 3.4, 'A', rot=-10).e(40, 58, 5, 3.4, 'A', rot=12)
    # le corps : une boule côtelée
    a.b([(32, 25), (45, 29), (50, 42), (45, 54), (32, 59), (19, 54), (14, 42), (19, 29)], 'A')
    for dx in (-12, -5, 5, 12):
        a.l(courbe([(32 + dx * 0.4, 26), (32 + dx * 1.25, 41), (32 + dx * 0.7, 56)]), 0.6, 0.6, 4, noline=1)
    aiguilles(a, [(21, 32), (17, 43), (21, 52), (43, 32), (47, 42), (43, 52), (32, 55), (13, 45), (51, 41), (54, 36), (10, 40)], 15)
    # la fleur, de travers
    for d in (-70, -25, 20, 65, -115):
        r = math.radians(d - 90)
        a.e(40 + math.cos(r) * 4.6, 24 + math.sin(r) * 4.6, 2.6, 4, 'C', rot=d)
    a.e(40, 24, 2.8, 2.2, 10)
    # le visage : de grands yeux mouillés
    oeil(a, 25.5, 39, 4)
    oeil(a, 38.5, 39, 4)
    point(a, 26, 40.5, 2, face=1)
    point(a, 39, 40.5, 2, face=1)
    joues(a, 32, 46, 11.5, 13, 2.6)
    a.l(courbe([(28.5, 46.5), (30.3, 48), (32, 46.8), (33.7, 48), (35.5, 46.5)]), 0.65, 0.65, 1, face=1, noline=1)
    # de dos : un sparadrap en croix, souvenir du dernier câlin
    for r in (40, -40):
        c, s = math.cos(math.radians(r)) * 7, math.sin(math.radians(r)) * 7
        a.l([(30 - c, 42 - s), (30 + c, 42 + s)], 2.2, 2.2, 'B', back=1)
    a.e(30, 42, 2, 2, 10, back=1, noline=1)
    aiguilles(a, [(32, 30), (26, 52), (38, 50), (41, 36)], 15, back=1)
    return a


# Épinoble : un gentilhomme tout en longueur qui s'incline et offre l'eau gardée tout l'été.
def epinoble():
    def icone(a):
        a.p([(14, 19), (6, 29), (13, 27), (15, 22)], 'C').p([(19, 19), (27, 27), (20, 27), (17, 22)], 11)
        a.l([(15, 23), (10, 30)], 1.8, 1.5, 'A').l([(18, 23), (21, 30)], 1.8, 1.5, 'A')
        a.b([(17, 2), (21, 5), (21, 20), (18, 26), (13, 24), (12, 6)], 'A')
        a.p([(12, 18), (17, 21), (21, 18), (20, 26), (13, 26)], 'C')
        a.p([(14, 17), (20, 17), (17, 22)], 2, noline=1)
        a.e(15, 9, 1.2, 1.5, 1).e(19, 9, 1.2, 1.5, 1)
        a.l([(17, 12.5), (13, 13.5), (11, 11)], 0.8, 0.5, 15).l([(17, 12.5), (21, 13.5), (23, 11)], 0.8, 0.5, 15)
        fleur(a, 16, 3, 2.6, 13, 15, 5, bord=11)
        a.p([(1, 13), (10, 13), (7, 18), (4, 18)], 9)
        a.p([(2, 14.5), (9, 14.5), (7, 17), (4, 17)], 8, noline=1)
        a.l([(5.5, 18), (8, 21), (13, 20)], 0.8, 1.4, 'A')

    a = Dessin(
        '#14282a #ffffff '
        '#1f5a4c #2f7f62 #62b27a #a6dc96 '
        '#27527c #3f8cb4 #74c6e4 #c4f0f8 '  # l'eau et le verre
        '#7c2c44 #c0486a #ff8fa8 #ffc8d2 '  # l'habit
        '#e8f6d0',
        icone,
    )
    # les basques de l'habit, qui battent derrière lui
    a.p([(28, 39), (20, 46), (10, 57), (19, 55), (20, 61), (30, 49)], 'C', tex='tissu')
    a.p([(38, 39), (46, 47), (53, 55), (45, 54), (44, 60), (35, 49)], 11)
    # les jambes : l'une tendue en avant, l'autre fléchie
    a.l(courbe([(29, 48), (24, 54), (19, 59)]), 3.4, 2.8, 'A')
    a.l(courbe([(36, 48), (39, 53), (37, 60)]), 3.4, 2.8, 'A')
    a.p([(12, 61), (15, 57), (21, 57), (22, 61)], 11)
    a.p([(34, 61), (35, 58), (41, 57), (46, 61)], 11)
    point(a, 17, 58, 15)
    point(a, 39, 58, 15)
    debut = len(a.shapes)
    # le buste, mince et droit
    a.b([(33, 7), (40, 10), (42, 20), (40, 32), (41, 44), (37, 51), (28, 51), (25, 44), (26, 32), (24, 20), (27, 10)], 'A')
    for dx in (-4, 4):
        a.l(courbe([(33 + dx * 0.6, 10), (33 + dx * 1.3, 22), (33 + dx, 32)]), 0.6, 0.6, 4, noline=1)
    aiguilles(a, [(27, 13), (39, 13), (40, 23), (26, 23)], 15, d=1.5)
    # le gilet et le jabot
    a.p([(25, 34), (33, 40), (41, 34), (41, 46), (36, 51), (30, 51), (25, 46)], 'C', tex='tissu')
    a.p([(25, 34), (31, 39), (30, 50), (25, 46)], 12, noline=1)
    for y in (42, 45.5, 49):
        point(a, 33, y, 15)
    a.p([(27.5, 32), (39, 32), (36, 36), (38, 39), (33, 42), (29, 39), (31, 36)], 2, noline=1)
    a.l([(30, 34.5), (33, 40)], 0.5, 0.5, 10, noline=1)
    a.l([(36, 34.5), (34, 39)], 0.5, 0.5, 10, noline=1)
    a.e(33, 33, 2, 2, 'B')
    # le visage : paupières basses, moustache d'épines en crocs
    oeil(a, 29, 20, 2.6, doux=1)
    oeil(a, 37.5, 20, 2.6, doux=-1)
    a.l(courbe([(33, 26), (27, 28), (22.5, 26.5), (22, 23)]), 1.7, 0.5, 15, face=1, noline=1)
    a.l(courbe([(33, 26), (39, 28), (43.5, 26.5), (44.5, 23)]), 1.7, 0.5, 15, face=1, noline=1)
    bouche(a, 33, 29.5, 1.8)
    # une fleur à la boutonnière, et une mèche de raquette en toupet
    feuille(a, 34, 8, 45, 3, 3.2, nerf=6)
    fleur(a, 30, 8, 3.8, 13, 15, 5, -90, bord=11)
    # de dos : le noeud du catogan et la couture de l'habit
    a.p([(33, 30), (24, 26), (25, 35)], 'C', back=1)
    a.p([(33, 30), (42, 26), (41, 35)], 'C', back=1)
    a.e(33, 30, 2.4, 2.4, 13, back=1)
    a.p([(31, 32), (28, 42), (32, 40)], 12, back=1).p([(35, 32), (38, 42), (34, 40)], 12, back=1)
    aiguilles(a, [(31, 14), (36, 19), (30, 24), (37, 45), (29, 46)], 15, back=1)
    pencher(a, -8, 33, 50, debut=debut)
    # le bras derrière le dos
    a.l(courbe([(39, 37), (48, 40), (47, 48), (40, 47)]), 3.0, 2.6, 'A')
    # le bras qui offre, et la coupe pleine
    a.l(courbe([(24, 35), (16, 40), (11, 36)]), 3.0, 2.8, 'A')
    a.e(21, 39, 3, 3.4, 'C')
    a.p([(3, 23), (17, 23), (15, 30), (10, 33), (5, 30)], 9)
    a.p([(4, 25.5), (16, 25.5), (14.4, 29.6), (10, 32), (5.6, 29.6)], 'B', tex='eau')
    a.l([(4.5, 25.8), (15.5, 25.8)], 0.5, 0.5, 10, noline=1)
    a.l([(10, 33), (10, 36)], 0.9, 0.9, 9, noline=1)
    a.l([(5, 25), (6, 29)], 0.5, 0.5, 2, noline=1)
    a.e(11, 36, 3.4, 2.6, 'A')
    a.e(10, 17, 1.6, 2.2, 'B').e(14.5, 13, 1.0, 1.4, 9, noline=1)
    return a


# Saguarroi : un géant paisible aux bras en candélabre, qui abreuve à ses pieds tout un désert.
def saguarroi():
    def icone(a):
        a.l([(12, 20), (5, 19), (5, 9)], 2.6, 2.4, 'A')
        a.l([(20, 17), (27, 16), (27, 6)], 2.6, 2.4, 'A')
        a.b([(16, 2), (22, 5), (22, 26), (16, 30), (10, 26), (10, 5)], 'A')
        a.e(16, 29.5, 13, 2.4, 'B')
        a.l([(12.5, 10), (15, 10)], 0.6, 0.6, 1).l([(17.5, 10), (20, 10)], 0.6, 0.6, 1)
        a.p([(11, 13), (21, 13), (19, 19), (16, 17), (13, 19)], 15, noline=1)
        fleur(a, 5, 7, 2.8, 13, 15, 5, bord=None)
        fleur(a, 27, 4, 2.8, 13, 15, 5, bord=None)

    a = Dessin(
        '#12222a #ffffff '
        '#1b4a44 #2f7f62 #56a872 #98d490 '
        '#24608c #3f8cb4 #74c6e4 #c4f0f8 '  # la source
        '#8a4a3c #c07a50 #eab878 #ffe0a8 '  # le sable et l'oiseau
        '#e8f6d0',
        icone,
    )
    # les bras, hauts et lourds
    a.l([(22, 40), (10, 39), (8, 35), (8, 17)], 5.4, 5.0, 'A')
    a.l([(9, 37), (3.5, 29), (3.5, 25)], 2.6, 2.4, 'A')
    a.l([(42, 34), (53, 33), (56, 29), (56, 10)], 5.6, 5.0, 'A')
    a.l([(56, 24), (60.5, 20), (60.5, 15)], 2.4, 2.2, 'A')
    # le tronc
    a.b([(32, 2), (43, 6), (45, 18), (44, 34), (46, 48), (50, 57), (32, 59), (14, 57), (18, 48), (20, 34), (19, 18), (21, 6)], 'A')
    for dx in (-8, -3, 3, 8):
        a.l(courbe([(32 + dx * 0.6, 4), (32 + dx * 1.3, 24), (32 + dx * 1.1, 42), (32 + dx * 1.6, 57)]), 0.6, 0.6, 4, noline=1)
    for x, haut, bas in ((8, 19, 35), (56, 12, 29)):
        a.l([(x, haut), (x, bas)], 0.6, 0.6, 4, noline=1)
        a.l([(x - 2.4, haut + 2), (x - 2.4, bas - 3)], 0.6, 0.6, 6, noline=1)
    aiguilles(a, [(24, 9), (40, 9), (21, 19), (43, 19), (23, 41), (41, 40), (20, 52), (44, 52), (4, 22), (12, 25),
                  (6, 39), (52, 16), (60, 24), (54, 34), (32, 5)], 15)  # fmt: skip
    # des fleurs au bout des bras : sa seule parure
    for x, y, r in ((8, 12, 4.4), (56, 5.5, 4.6), (3.5, 23, 2.6)):
        fleur(a, x, y, r, 2, 13, 7, x, bord=12)
    # un nid au creux du bras, et son locataire au jabot blanc
    a.e(50.5, 29, 3.8, 3.6, 'C').e(51.8, 26, 2.8, 2.6, 'C')
    a.p([(48, 29), (44, 26), (45, 31.5)], 11)
    a.e(50.5, 30.4, 2.2, 2, 2, noline=1)
    a.p([(54, 25), (58, 26), (54, 27.6)], 15)
    point(a, 52, 24.8, 1)
    a.p([(45, 31.5), (58, 31.5), (55, 36), (48, 36)], 11)
    for y in (32.5, 34.5):
        a.l([(46.5, y), (56, y + 0.8)], 0.5, 0.5, 12, noline=1)
    # le visage : yeux clos de bienheureux, sourcils et barbe d'épines blanches
    for x in (25.5, 38.5):
        a.l(courbe([(x - 4, 19), (x, 21), (x + 4, 19)]), 0.75, 0.75, 1, face=1, noline=1)
        a.l(courbe([(x - 5, 16), (x, 13.6), (x + 5, 15.6)]), 1.5, 0.8, 15, face=1, noline=1)
    joues(a, 32, 24, 11, 12, 2.6)
    a.p(courbe([(32, 25.5), (26, 24), (19, 28), (22, 31), (21, 36), (26, 35), (27, 42), (31, 39), (32, 46),
                (34, 39), (38, 42), (38, 35), (43, 36), (42, 31), (45, 28), (38, 24)], 4, 1), 15, face=1, noline=1)  # fmt: skip
    for x0, y0, x1, y1 in ((25, 29, 23, 34), (32, 31, 32, 42), (39, 29, 41, 34), (28, 31, 27, 38), (36, 31, 37, 38)):
        a.l([(x0, y0), (x1, y1)], 0.4, 0.4, 6, face=1, noline=1)
    a.e(32, 24.6, 3, 2.6, 'A', face=1)
    bouche(a, 32, 28.6, 3)
    # de dos : un trou de pic où luit une petite fenêtre, et ses épines en chevrons
    a.e(32, 24, 5.4, 6.4, 3, back=1).e(32, 24.6, 4.2, 5, 1, back=1, noline=1)
    a.e(32, 26, 2.8, 2.8, 'C', back=1).p([(34, 26), (37.5, 27), (34, 28)], 15, back=1, noline=1)
    point(a, 32.4, 24.6, 1, back=1)
    for y in (10, 37, 45, 52):
        aiguilles(a, [(28, y), (36, y)], 15, back=1)
    # la source à ses pieds, et la bête qui vient boire
    a.e(32, 59, 27, 4.4, 13)
    a.e(32, 58.6, 24, 3.2, 'B', tex='eau')
    for x, y in ((16, 58), (40, 60), (30, 57.6)):
        a.l([(x, y), (x + 5, y)], 0.45, 0.45, 10, noline=1)
    a.e(10, 54, 4.6, 3.8, 'C').e(13.5, 56, 3, 2.6, 'C')
    a.p([(6, 52), (4, 45), (9, 50)], 'C').p([(10, 50), (12, 44), (13, 51)], 'C')
    a.e(14, 55, 0.9, 0.9, 1, noline=1)
    return a


ARTS.update({'Cactounet': cactounet, 'Épinoble': epinoble, 'Saguarroi': saguarroi})


# ------------------------------------------------------------ Champinote, Symphonge
def chapeau(a, x, y, rx, ry, c='C', taches=(), ret=10, **o):
    """Un chapeau de champignon : le dôme, les lamelles dessous, les pois."""
    a.e(x, y + 0.5, rx * 0.92, ry * 0.34, ret, **o)
    for k in range(-3, 4):
        a.l([(x + k * rx * 0.1, y), (x + k * rx * 0.26, y + ry * 0.34)], 0.45, 0.45, 8, noline=1, **o)
    haut = [(x + rx * math.cos(t), y - ry * math.sin(t)) for t in np.linspace(0, math.pi, 24)]
    bas = courbe([(x - rx, y), (x - rx * 0.5, y + ry * 0.12), (x, y + ry * 0.02), (x + rx * 0.5, y + ry * 0.12), (x + rx, y)])
    a.p(haut + bas[1:-1], c, **o)
    for dx, dy, r in taches:
        a.e(x + dx * rx, y - dy * ry, r, r * 0.8, 9, noline=1, **o)


def note(a, x, y, c=1, double=0, **o):
    """Une note de musique."""
    a.e(x, y, 2.2, 1.7, c, rot=-18, noline=1, **o)
    a.l([(x + 1.6, y - 0.4), (x + 1.6, y - 8)], 0.6, 0.6, c, noline=1, **o)
    if double:
        a.e(x + 6, y - 1.4, 2.2, 1.7, c, rot=-18, noline=1, **o)
        a.l([(x + 7.6, y - 2), (x + 7.6, y - 9.4)], 0.6, 0.6, c, noline=1, **o)
        a.l([(x + 1.6, y - 8), (x + 7.6, y - 9.4)], 1.1, 1.1, c, noline=1, **o)
    else:
        a.l([(x + 1.6, y - 8), (x + 4.6, y - 5)], 0.9, 0.4, c, noline=1, **o)


# Champinote : un petit champignon au béret de travers, qui donne le la, diapason en main.
def champinote():
    a = Dessin(
        '#2a1622 #ffffff '
        '#27305c #3f54a0 #6c8cd8 #aaccf8 '  # la musique et la pluie
        '#a8785c #dcb494 #f8dcc0 #fff8ea '  # le pied
        '#7a2234 #ac3840 #d8574c #f8907a '  # le chapeau
        '#ffd84a'
    )
    # les petits pieds : l'un bat la mesure
    a.e(26, 59.5, 5, 2.8, 'B')
    a.e(42, 56.5, 5, 2.8, 'B', rot=-28)
    a.l([(45, 61), (50, 60)], 0.6, 0.6, 1, noline=1)
    a.l([(44, 63), (47, 63)], 0.5, 0.5, 1, noline=1)
    # le pied, dodu
    a.b([(31, 29), (43, 33), (45, 47), (42, 57), (27, 59), (20, 52), (20, 39)], 'B')
    for x, y in ((23, 50), (25, 54), (40, 50), (41, 44)):
        point(a, x, y, 8)
    # le col : une collerette en feston
    for x in (23, 28, 33, 38, 43):
        a.e(x, 49 - abs(x - 33) * 0.1, 3.4, 2.6, 10)
    a.e(32, 50.5, 2.2, 2, 'C').p([(30, 52), (34, 52), (36, 56), (32, 54.5), (28, 56)], 'C')
    # le visage : bouche ronde sur le « la »
    oeil(a, 26.5, 39, 3.2, doux=0)
    oeil(a, 37.5, 39, 3.2)
    joues(a, 32, 43.5, 10, 13, 2.4)
    a.e(32, 44.8, 2.6, 3.0, 1, face=1, noline=1).e(32, 46.2, 1.6, 1.2, 13, face=1, noline=1)
    # le chapeau, posé de côté comme un béret
    debut = len(a.shapes)
    chapeau(a, 29, 30, 21, 19, taches=((-0.5, 0.45, 3.4), (0.15, 0.68, 3.8), (0.62, 0.3, 2.6), (-0.1, 0.25, 1.8), (-0.75, 0.12, 1.6)))
    a.l([(29, 12), (30, 7), (33, 6)], 1.4, 1.0, 'C')
    pencher(a, -13, 30, 30, debut=debut)
    # sa main tient le diapason qui vibre
    a.l(courbe([(42, 46), (48, 45), (51, 40)]), 2.4, 2.0, 'B')
    a.l([(52, 40), (52, 34)], 1.0, 1.0, 6)
    a.l(courbe([(48.5, 24), (48.5, 32), (52, 35), (55.5, 32), (55.5, 24)]), 1.3, 1.3, 'A')
    a.e(52, 41, 2.6, 2.4, 'B')
    for x0, s in ((46, -1), (58, 1)):
        a.l(courbe([(x0, 23), (x0 + s * 2, 27), (x0, 31)]), 0.55, 0.55, 2, noline=1)
    a.l(courbe([(22, 46), (15, 49), (16, 53)]), 2.4, 2.0, 'B')
    note(a, 9, 40, 5)
    note(a, 52, 14, 15)
    # de dos : une clé de sol brodée sur le béret et le noeud de la collerette
    cle = courbe([(30, 24), (33, 22), (30, 19), (26, 22), (29, 27), (34, 24), (30, 15), (31, 11), (33, 13), (28, 29), (25, 27)], 8)
    a.l(cle, 0.8, 0.8, 15, back=1, noline=1)
    a.p([(32, 49), (24, 45), (25, 54)], 'C', back=1).p([(32, 49), (40, 45), (39, 54)], 'C', back=1)
    a.e(32, 49.5, 2.4, 2.4, 12, back=1)
    a.l([(32, 52), (32, 57)], 0.5, 0.5, 8, back=1, noline=1)
    return a


# Symphonge : la cheffe d'un orchestre de champignons, qui lève sa baguette sous la pluie, sur sa gouttière.
def symphonge():
    def icone(a):
        a.p([(2, 26), (30, 26), (28, 30), (4, 30)], 'A')
        for x, y, r in ((6, 22, 4.4), (27, 21, 4)):
            a.p([(x - 1.5, y), (x + 1.5, y), (x + 1.5, 26), (x - 1.5, 26)], 9)
            chapeau(a, x, y, r, r)
        a.p([(12, 12), (20, 12), (23, 27), (9, 27)], 'B')
        chapeau(a, 16, 10, 11, 9, taches=((-0.4, 0.45, 1.6), (0.35, 0.55, 1.8)))
        a.l([(12.5, 15), (14.5, 15)], 0.6, 0.6, 1).l([(17.5, 15), (19.5, 15)], 0.6, 0.6, 1)
        a.e(16, 19, 1.6, 1.8, 1, noline=1)
        a.l([(20, 20), (28, 9)], 0.6, 0.6, 15)

    a = Dessin(
        '#2a1622 #ffffff '
        '#27305c #3f54a0 #6c8cd8 #aaccf8 '
        '#a8785c #dcb494 #f8dcc0 #fff8ea '
        '#7a2234 #ac3840 #d8574c #f8907a '
        '#ffd84a',
        icone,
    )
    # la queue-de-pie, qui est son voile de champignon
    a.p([(25, 34), (13, 50), (19, 49), (20, 55), (27, 50)], 'A', tex='tissu')
    a.p([(39, 34), (51, 50), (45, 49), (44, 55), (37, 50)], 4)
    # le pied, élancé et cambré
    a.b([(27, 22), (38, 22), (43, 34), (42, 44), (40, 53), (32, 55), (24, 53), (22, 44), (22, 34)], 'B')
    # la robe de scène : un voile de dentelle
    a.p([(25, 41), (39, 41), (45, 53), (41, 51), (38, 55), (34, 52), (30, 55), (26, 52), (22, 55), (19, 52)], 10)
    for x, y in ((27, 44), (32, 47), (37, 44), (24, 49), (40, 49), (32, 43)):
        a.e(x, y, 1.2, 1.2, 8, noline=1)
    a.l([(25, 41), (39, 41)], 1.3, 1.3, 12, noline=1)
    a.e(32, 41, 2, 2, 15)
    # le visage : les yeux fermés d'extase, la bouche qui chante
    for x in (28, 36.5):
        a.l(courbe([(x - 2.8, 33), (x, 30.4), (x + 2.8, 33)]), 0.75, 0.75, 1, face=1, noline=1)
    joues(a, 32.2, 35.4, 7, 13, 1.8)
    a.e(32.3, 36.4, 1.7, 2.0, 1, face=1, noline=1)
    # le grand chapeau-pupitre et ses pois
    debut = len(a.shapes)
    chapeau(a, 30, 21, 23, 16, taches=((-0.55, 0.38, 3), (-0.12, 0.7, 3.6), (0.45, 0.55, 3), (0.72, 0.18, 2), (0.05, 0.28, 2.2), (-0.82, 0.1, 1.5)))
    pencher(a, 6, 30, 22, debut=debut)
    # un petit chapeau sur le grand : sa fille chante avec elle
    a.e(21.5, 8, 1.8, 2.6, 'B')
    chapeau(a, 21, 7, 4.6, 4)
    # le bras qui lève la baguette, et celui qui retient les cuivres
    a.l(courbe([(38, 37), (47, 37), (52, 29)]), 2.6, 1.8, 'B')
    a.l([(52, 29), (60, 12)], 0.7, 0.5, 15)
    a.e(52, 29, 2.4, 2.4, 'B')
    a.l(courbe([(26, 37), (17, 36), (13, 29)]), 2.6, 1.8, 'B')
    a.e(12.6, 28, 2.6, 2.2, 'B')
    a.p([(9.5, 27), (7, 24), (11, 26)], 10, noline=1)
    # la gouttière, qui porte l'orchestre
    a.p([(2, 55), (62, 55), (59, 62), (5, 62)], 'A', tex='metal')
    a.l([(2, 55), (62, 55)], 1.2, 1.2, 6, noline=1)
    a.l([(6, 59), (58, 59)], 0.45, 0.45, 3, noline=1)
    # trois musiciens : le tambour, la trompette et le tout petit triangle
    for x, y, r in ((10, 45, 7.6), (53, 46, 7)):
        a.p([(x - 2.8, y), (x + 2.8, y), (x + 3.6, 56), (x - 3.6, 56)], 'B')
        chapeau(a, x, y, r, r * 0.85, taches=((-0.35, 0.5, 1.6), (0.45, 0.35, 1.2)))
        for X in (x - 1.6, x + 1.6):
            a.e(X, y + 4.6, 0.9, 1.2, 1, face=1, noline=1)
    a.p([(4.5, 52), (15.5, 52), (14.5, 57), (5.5, 57)], 'C')  # le tambour
    a.e(10, 52, 5.5, 1.6, 10)
    a.l([(4, 47), (9, 52)], 0.6, 0.6, 15).l([(16, 47), (11, 52)], 0.6, 0.6, 15)
    a.l([(52, 52.5), (44, 51)], 1.2, 1.2, 15)  # la trompette
    a.p([(45, 49), (41, 47.5), (41, 54), (45, 52.6)], 15)
    a.e(22, 53, 2, 3, 'B')
    chapeau(a, 22, 51, 4.6, 4)
    point(a, 21, 52.6, 1, face=1)
    point(a, 23, 52.6, 1, face=1)
    note(a, 49, 11, 5, double=1)
    note(a, 3, 17, 5)
    for x, y in ((5, 6), (41, 1), (60, 37), (2, 34)):  # la pluie
        a.l([(x + 1, y), (x, y + 3.4)], 0.5, 1.0, 6, noline=1)
    # de dos : la clé de sol sur le chapeau et la queue-de-pie fendue
    cle = courbe([(31, 16), (35, 13), (31, 9), (26, 13), (30, 19), (37, 15), (31, 6), (32, 3), (34, 5), (29, 20), (26, 18)], 8)
    a.l(cle, 0.9, 0.9, 15, back=1, noline=1)
    a.p([(27, 34), (37, 34), (46, 54), (38, 52), (32, 40), (26, 52), (18, 54)], 'A', tex='tissu', back=1)
    for x in (28, 36):
        a.e(x, 37, 1.5, 1.5, 15, back=1)
    return a


ARTS.update({'Champinote': champinote, 'Symphonge': symphonge})


# ------------------------------------------------------------ Tournesolo, Héliorateur
def tournesol(a, x, y, r, n=12, coeur='C', ecrase=1.0, rot=0, **o):
    """Une tête de tournesol : deux rangs de pétales et un coeur de graines."""
    for rang, (dr, c) in enumerate(((1.0, 8), (0.86, 9))):
        for k in range(n):
            d = math.radians(rot + (k + rang * 0.5) * 360 / n)
            ux, uy = math.cos(d), math.sin(d) * ecrase
            px, py = -math.sin(d) * r * 0.2, math.cos(d) * r * 0.2 * ecrase
            a.p([(x + ux * r * 0.45 + px, y + uy * r * 0.45 + py), (x + ux * r * 0.82 * dr + px * 0.9, y + uy * r * 0.82 * dr + py * 0.9),
                 (x + ux * r * 1.12 * dr, y + uy * r * 1.12 * dr), (x + ux * r * 0.82 * dr - px * 0.9, y + uy * r * 0.82 * dr - py * 0.9),
                 (x + ux * r * 0.45 - px, y + uy * r * 0.45 - py)], c, **o)  # fmt: skip
            a.l([(x + ux * r * 0.6, y + uy * r * 0.6), (x + ux * r * dr, y + uy * r * dr)], 0.45, 0.45, 10 if rang else 7, noline=1, **o)
    a.e(x, y, r * 0.68, r * 0.68 * ecrase, coeur, **o)


def graines(a, x, y, rx, ry, c, pas=3.6, mini=0.74, **o):
    """Des graines en couronne autour d'un visage."""
    for j in np.arange(-ry, ry, pas * 0.8):
        for i in np.arange(-rx + (int(j) % 2) * pas / 2, rx, pas):
            q = (i / rx) ** 2 + (j / ry) ** 2
            if mini < q < 0.95:
                point(a, x + i, y + j, c, **o)


# Tournesolo : assis sur ses racines, la tête penchée, la feuille en cornet à l'oreille : il écoute vraiment.
def tournesolo():
    a = Dessin(
        '#2a1c18 #ffffff '
        '#2c5c38 #458a48 #6fb060 #a8d884 '
        '#c06a1c #ee8e20 #ffb52e #ffe27a '
        '#5c2c20 #8a4a2a #b86c38 #e09c5c '
        '#ff8468'
    )
    # les racines croisées, en tailleur
    a.l(courbe([(30, 52), (20, 56), (16, 60), (27, 61)]), 3.0, 1.8, 'A')
    a.l(courbe([(36, 52), (47, 55), (50, 60), (35, 61)]), 3.0, 1.8, 'A')
    # la tige courbée et sa collerette
    a.l(courbe([(33, 53), (37, 45), (35, 36)]), 4.6, 3.6, 'A')
    a.e(34, 51, 7, 6, 'A', tex='feuille')
    for y in (46, 49, 52):
        point(a, 34, y, 6)
    feuille(a, 37, 48, 55, 51, 5, nerf=6)  # l'autre feuille, posée par terre
    # la tête, penchée vers qui parle
    debut = len(a.shapes)
    tournesol(a, 30, 26, 16.5, 11, rot=8)
    graines(a, 30, 26, 11.4, 11.4, 14)
    a.e(30.5, 27.5, 9.4, 8.8, 14, noline=1)
    a.e(31, 27, 8.6, 8, 14)
    a.e(31, 27.4, 8, 7.2, 10, noline=1)
    oeil(a, 27, 26, 2.8, sens=1)
    oeil(a, 36, 26, 2.8, sens=1)
    joues(a, 31.5, 30.6, 7, 15, 2.0)
    bouche(a, 31.8, 31.6, 2.4)
    # de dos : le calice vert en étoile
    for k in range(9):
        d = math.radians(k * 40 + 10)
        feuille(a, 30, 27, 30 + math.cos(d) * 15, 27 + math.sin(d) * 15, 3.4, back=1, nerf=6)
    a.e(30, 27, 6, 6, 'A', back=1)
    anneau(a, 30, 27, 3, 3, 0.6, 6, back=1)
    pencher(a, 14, 33, 40, debut=debut)
    # la grande feuille en cornet, contre l'oreille
    a.l(courbe([(33, 46), (47, 44), (48, 36)]), 2.0, 1.6, 'A')
    feuille(a, 46, 39, 49, 13, 7, nerf=6)
    feuille(a, 46.2, 35, 47.4, 19, 3.2, c=4)
    # la coccinelle qui lui raconte sa journée
    d0 = len(a.shapes)
    a.e(58, 25, 4.4, 4, 15)
    a.e(55, 23.6, 2.4, 2.4, 1, noline=1)
    a.l([(58.6, 21), (59.4, 29)], 0.45, 0.45, 1, noline=1)
    for x, y in ((57, 26.8), (60.6, 23.4), (61, 27)):
        point(a, x, y, 1)
    point(a, 54, 22.8, 2)
    for x, y in ((52.6, 17.4), (55.6, 15), (59, 13.4)):
        a.e(x, y, 1.3, 1.3, 2)
    pencher(a, 0, 0, 0, debut=d0, dx=-0.6, dy=4)
    return a


# Héliorateur : un orateur solaire à sa tribune, la tête rejetée en arrière, la feuille levée en pleine envolée.
def heliorateur():
    def icone(a):
        tournesol(a, 16, 10, 9, 10)
        a.e(16, 10, 5, 5, 10, noline=1)
        a.l([(13, 9), (15, 8)], 0.6, 0.6, 1).l([(17, 8), (19, 9)], 0.6, 0.6, 1)
        a.e(16, 12.5, 2, 1.6, 1, noline=1)
        feuille(a, 20, 20, 30, 7, 3.4, nerf=6)
        a.p([(6, 19), (26, 19), (24, 22), (22, 31), (10, 31), (8, 22)], 'C', tex='bois')
        a.e(16, 25.5, 3, 3, 15)
        feuille(a, 11, 20, 4, 19, 2.6)

    a = Dessin(
        '#2a1c18 #ffffff '
        '#2c5c38 #458a48 #6fb060 #a8d884 '
        '#c06a1c #ee8e20 #ffb52e #ffe27a '
        '#5c2c20 #8a4a2a #b86c38 #e09c5c '
        '#fff0c0',
        icone,
    )
    # les rayons de son discours
    for d in (-176, -150, -125, -55, -30, -4):
        r = math.radians(d)
        a.l([(31 + math.cos(r) * 24, 20 + math.sin(r) * 19), (31 + math.cos(r) * 31, 20 + math.sin(r) * 26)], 1.1, 0.5, 9, noline=1)
    a.l(courbe([(31, 42), (30, 33), (33, 24)]), 4.2, 3.4, 'A')
    # la tête, renversée en pleine envolée
    debut = len(a.shapes)
    tournesol(a, 30, 19, 16.5, 14, rot=4)
    graines(a, 30, 19, 11.4, 11.4, 14)
    a.e(30, 20, 9.6, 8.8, 14, noline=1)
    a.e(30, 19.8, 8.8, 8, 10, noline=1)
    for x, s in ((25.5, 1), (34.5, -1)):
        a.l(courbe([(x - 3, 18), (x, 16), (x + 3, 18)]), 0.75, 0.75, 1, face=1, noline=1)
        a.l([(x - 3.4, 13.6 + s * 0.6), (x + 3.4, 13.6 - s * 0.6)], 1.0, 1.0, 11, face=1, noline=1)
    joues(a, 30, 21.4, 7.4, 15, 1.9)
    a.p(courbe([(25.5, 22), (30, 23), (34.5, 22), (33, 26.5), (30, 28), (27, 26.5)], 4, 1), 1, face=1, noline=1)
    a.e(30, 26.4, 2.4, 1.2, 8, face=1, noline=1)
    for k in range(11):  # de dos : le calice en collerette
        d = math.radians(k * 360 / 11)
        feuille(a, 30, 20, 30 + math.cos(d) * 14.5, 20 + math.sin(d) * 14.5, 3, back=1, nerf=6)
    a.e(30, 20, 7, 7, 'A', back=1)
    anneau(a, 30, 20, 3.6, 3.6, 0.6, 6, back=1)
    pencher(a, -9, 30, 34, debut=debut)
    # le bras levé
    a.l(courbe([(35, 38), (47, 37), (53, 26)]), 2.6, 1.8, 'A')
    feuille(a, 52, 29, 57, 6, 6.4, nerf=6)
    feuille(a, 53, 25, 62, 19, 2.4, c=5)
    # la tribune de bois, à pans, sur son estrade
    a.p([(8, 55), (56, 55), (60, 62), (4, 62)], 'C', tex='bois')
    a.l([(8, 55.4), (56, 55.4)], 0.8, 0.8, 14, noline=1)
    a.p([(15, 40), (47, 40), (43, 56), (19, 56)], 'C', tex='bois')
    a.p([(15, 40), (23, 40), (25, 56), (19, 56)], 13, noline=1)
    a.p([(39, 40), (47, 40), (43, 56), (37, 56)], 11, noline=1)
    a.p([(11, 36), (51, 36), (49, 41), (13, 41)], 'C')
    a.l([(11.5, 36.5), (50.5, 36.5)], 0.9, 0.9, 14, noline=1)
    # le soleil sculpté au fronton
    for k in range(8):
        d = math.radians(k * 45)
        a.l([(31 + math.cos(d) * 3.4, 48 + math.sin(d) * 3.4), (31 + math.cos(d) * 6.6, 48 + math.sin(d) * 6.6)], 0.9, 0.4, 9, noline=1)
    a.e(31, 48, 3.6, 3.6, 'B')
    a.e(30, 47, 1.2, 1.2, 15, noline=1)
    # l'autre feuille, à plat sur le pupitre, près des notes
    a.p([(36, 32.5), (46, 33.5), (45.5, 37), (35.5, 36)], 15, face=1)
    a.l([(37, 34), (44, 34.7)], 0.45, 0.45, 12, face=1, noline=1)
    feuille(a, 26, 36, 9, 34, 4.6, nerf=6)
    # de dos : la porte de la tribune, son verre d'eau et une plante grimpante
    a.p([(23, 43), (39, 43), (37, 55), (25, 55)], 11, back=1)
    a.p([(24.5, 44.5), (37.5, 44.5), (36, 54), (26, 54)], 12, back=1, tex='bois')
    a.e(34, 49.5, 1.3, 1.3, 9, back=1)
    a.l(courbe([(19, 55), (21, 48), (17, 44), (19, 40)]), 0.8, 0.6, 4, back=1, noline=1)
    for x, y, s in ((21, 49, 1), (17.5, 44, -1), (19.5, 53, -1)):
        feuille(a, x, y, x + s * 4, y - 3, 2, back=1)
    return a


ARTS.update({'Tournesolo': tournesolo, 'Héliorateur': heliorateur})


# ------------------------------------------------------------ Corailleur, Récifée
def branche(a, pts, w0, w1, c='A', bouts=None, **o):
    """Une branche de corail, ses polypes au bout."""
    a.l(courbe(pts), w0, w1, c, **o)
    if bouts is not None:
        x, y = pts[-1]
        a.e(x, y, w1 + 0.7, w1 + 0.7, bouts, noline=1, **o)
        point(a, x - 1, y - 1, 2, **o)


def poisson(a, x, y, s=1, c=15, t=1.0, **o):
    """Un tout petit poisson ; s : de quel côté il regarde."""
    a.e(x, y, 3.6 * t, 2.4 * t, c, **o)
    a.p([(x - s * 3 * t, y), (x - s * 6 * t, y - 2.6 * t), (x - s * 6 * t, y + 2.6 * t)], c, noline=1, **o)
    a.l([(x - s * 0.4, y - 2 * t), (x - s * 0.4, y + 2 * t)], 0.45, 0.45, 2, noline=1, **o)
    point(a, x + s * 1.4 * t - 0.5, y - 1, 1, **o)


# Corailleur : un petit railleur à bois de corail, un oeil clos, la langue tirée, et un locataire sous le bras.
def corailleur():
    a = Dessin(
        '#2c1430 #ffffff '
        '#a03c58 #d45c68 #f08a7a #ffc0a4 '
        '#8c6c88 #c8aab0 #f4dcd0 #fff8ec '
        '#6c2064 #a83480 #e0508a #ff90b0 '
        '#7fe8e0'
    )
    # son bois de corail, tout de guingois
    branche(a, [(27, 30), (19, 22), (20, 13), (15, 7)], 4.0, 2.0, bouts=15)
    branche(a, [(20, 19), (11, 18), (7, 12)], 2.6, 1.6, bouts=15)
    branche(a, [(20, 13), (25, 9), (25, 4)], 2.0, 1.4, bouts=15)
    branche(a, [(38, 30), (47, 25), (48, 17), (55, 13)], 4.2, 2.0, bouts=14)
    branche(a, [(47, 22), (56, 26), (60, 22)], 2.4, 1.6, bouts=14)
    branche(a, [(48, 17), (43, 10)], 2.0, 1.5, bouts=14)
    # le rocher où il se perche
    a.b([(9, 60), (13, 52), (24, 50), (42, 51), (54, 48), (58, 56), (55, 61), (31, 62)], 'C', tex='pierre')
    for x, y in ((15, 56), (26, 59), (47, 57), (51, 52), (37, 59)):
        a.e(x, y, 1.7, 1.2, 11, noline=1)
    # le corps, penché en avant
    a.b([(30, 24), (44, 30), (47, 43), (40, 54), (24, 54), (17, 44), (19, 31)], 'A', tex='pierre')
    for x, y in ((23, 29), (41, 33), (44, 42), (21, 46), (27, 27), (39, 49), (25, 50)):
        a.e(x, y, 1.1, 1.1, 6, noline=1)
    a.e(32, 49, 9, 5.4, 'B')
    # le visage : un oeil grand ouvert, l'autre qui cligne
    oeil(a, 26, 37, 4, sens=0.6)
    a.l(courbe([(35.5, 36), (39.5, 34), (43.5, 37)]), 0.9, 0.9, 1, face=1, noline=1)
    a.l([(21.5, 31), (30, 31.5)], 1.0, 1.0, 3, face=1, noline=1)
    a.l([(35, 30), (43.5, 28)], 1.0, 1.0, 3, face=1, noline=1)
    joues(a, 32.5, 42.5, 11, 13, 2.2)
    # la langue
    a.l(courbe([(27, 43), (33, 45.5), (40, 42)]), 0.8, 0.8, 1, face=1, noline=1)
    a.p([(31, 45), (38, 44), (38.5, 49), (35.5, 51.5), (32.5, 49.5)], 1, face=1, noline=1)
    a.p([(32, 45), (37, 44.6), (37.4, 48.6), (35.4, 50.4), (33.2, 48.8)], 'C', face=1)
    a.l([(34.6, 45.5), (35.2, 49)], 0.45, 0.45, 11, face=1, noline=1)
    # les petits bras
    a.l([(20, 43), (13, 41), (13, 35)], 2.6, 1.8, 'A')
    a.e(13, 34, 2.4, 2.4, 'A')
    a.l([(44, 45), (50, 45)], 2.6, 2.2, 'A')
    # le locataire, qu'il héberge quand même
    a.e(52, 42, 6, 5.4, 'B', tex='pierre')
    a.e(52, 42.6, 3.4, 3.8, 1, noline=1)
    poisson(a, 52.6, 43, -1, 15, 0.8)
    a.l([(48, 36.5), (52, 33), (56, 36.5)], 1.0, 1.0, 12, noline=1)
    # de dos : d'autres branches, des étoiles de mer et une seconde fenêtre
    branche(a, [(32, 34), (32, 27), (28, 22)], 2.4, 1.4, bouts=15, back=1)
    branche(a, [(32, 29), (37, 24)], 1.8, 1.3, bouts=15, back=1)
    for k in range(5):
        d = math.radians(k * 72 - 90)
        a.l([(27, 43), (27 + math.cos(d) * 6, 43 + math.sin(d) * 6)], 1.8, 0.6, 'C', back=1)
    point(a, 26.5, 42.5, 2, back=1)
    a.e(39, 44, 3.6, 3.6, 'B', back=1).e(39, 44, 2.2, 2.2, 15, back=1, noline=1)
    a.l([(39, 42), (39, 46)], 0.45, 0.45, 7, back=1, noline=1).l([(37, 44), (41, 44)], 0.45, 0.45, 7, back=1, noline=1)
    a.e(8, 7, 1.4, 1.4, 2, noline=1).e(58, 6, 2.0, 2.0, 15).e(58, 6, 1, 1, 2, noline=1)
    return a


# Récifée : Corailleur devenu tout un récif, ses bois ouverts en éventails-ailes, ses locataires aux fenêtres.
def eventail(a, s, bouts, x0=32, y0=38):
    """Une aile de gorgone : une dentelle échancrée entre des rameaux qui partent d'un même pied."""
    pied = (x0 + s * 7, y0)
    pts = [(x0 + s * u, v) for u, v in bouts]
    bord = [(x0 + s * 6, y0 - 12), pts[0]]
    for p, q in zip(pts, pts[1:]):  # une échancrure profonde entre deux rameaux
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        bord += [(m[0] + (pied[0] - m[0]) * 0.27, m[1] + (pied[1] - m[1]) * 0.27), q]
    a.p(bord + [(x0 + s * 8, y0 + 5)], 'C')
    rameaux = []
    for X, Y in pts:
        mi = (pied[0] + (X - pied[0]) * 0.5 + s * 1.6, pied[1] + (Y - pied[1]) * 0.42)
        rameaux.append(courbe([pied, mi, (X, Y)], 12))
    for t in (0.5, 0.74):  # les mailles, en points
        for p, q in zip(rameaux, rameaux[1:]):
            (ax, ay), (bx, by) = p[int(t * (len(p) - 1))], q[int(t * (len(q) - 1))]
            point(a, (ax + bx) / 2 - 0.5, (ay + by) / 2 - 0.5, 1)
            point(a, (ax * 3 + bx) / 4 - 0.5, (ay * 3 + by) / 4 - 0.5, 14)
            point(a, (ax + bx * 3) / 4 - 0.5, (ay + by * 3) / 4 - 0.5, 14)
    for k, c in enumerate(rameaux):
        a.l(c, 1.7, 0.8, 14, noline=1)
        x, y = c[int(len(c) * 0.55)]
        a.l([(x, y), (x + s * (3.4 if k % 2 else -2.6), y - 4)], 0.8, 0.5, 14, noline=1)
        X, Y = c[-1]
        a.e(X, Y, 2.0, 2.0, 'A')
        point(a, X - 1, Y - 1, 15)


def recifee():
    def icone(a):
        for s in (-1, 1):
            a.p([(16 + s * u, v) for u, v in ((3, 19), (6, 6), (11, 1), (15, 5), (15, 14), (12, 21))], 'C')
            for u, v in ((10, 3), (14, 8), (14, 16)):
                a.l([(16 + s * 4, 19), (16 + s * u, v)], 0.9, 0.5, 8 if Art.paupieres else 6, noline=1)
                point(a, 16 + s * u - 0.5, v - 0.5, 15)
        a.p([(8, 22), (24, 22), (28, 27), (30, 31), (2, 31), (4, 27)], 'C')
        for x, y in ((8, 28), (23, 28)):
            a.e(x, y, 2.4, 2.4, 1)
            point(a, x - 1, y - 1, 15)
            point(a, x + 0.6, y - 1, 15)
        a.b([(16, 8), (23, 11), (25, 19), (21, 25), (11, 25), (7, 19), (9, 11)], 'A')
        a.l([(13, 9), (12, 4)], 1.4, 0.9, 'A').l([(19, 9), (20, 4)], 1.4, 0.9, 'A')
        point(a, 11.5, 3, 15)
        point(a, 19.5, 3, 15)
        a.e(12.5, 16, 2.6, 3, 2).e(13, 16.4, 1.5, 2.2, 1)
        a.l([(17.5, 16), (20, 14.6), (22.5, 16)], 0.6, 0.6, 1)
        a.l([(13, 20.5), (16, 22), (20, 20)], 0.55, 0.55, 1)
        a.p([(16, 21.6), (19.4, 21), (19, 24.4), (17, 24.6)], 14, noline=1)

    a = Dessin(
        '#2c1430 #ffffff '
        '#a03c58 #d45c68 #f08a7a #ffc0a4 '
        '#8c6c88 #c8aab0 #f4dcd0 #fff8ec '
        '#6c2064 #a83480 #e0508a #ff90b0 '
        '#7fe8e0',
        icone,
    )
    # les ailes : les ramures de Corailleur, devenues deux grands éventails inégaux
    eventail(a, -1, ((12, 5), (24, 5), (29, 17), (29, 30), (24, 41)))
    eventail(a, 1, ((11, 3), (22, 3), (29, 13), (29, 27), (25, 40)))
    # la jupe : un récif irrégulier, hérissé d'éponges, de cerveaux de corail et de rameaux
    a.b([(10, 50), (17, 47), (21, 41), (32, 43), (43, 40), (47, 47), (56, 49), (61, 58), (52, 62), (30, 61), (8, 62), (3, 57)],
        'A', tex='pierre')  # fmt: skip
    for x, y, h in ((8, 50, 8), (13, 48, 11)):  # les éponges en tuyaux
        a.l([(x + 1, y + 6), (x, y - h + 6)], 2.4, 2.2, 'C')
        a.e(x, y - h + 6, 2.2, 1.3, 14, noline=1)
        a.e(x, y - h + 6, 1.2, 0.7, 1, noline=1)
    a.e(51, 49, 6.4, 5, 'C', tex='pierre')  # le cerveau de corail
    a.l(courbe([(46, 49), (48, 46), (50, 50), (53, 46), (56, 50)]), 0.55, 0.55, 14, noline=1)
    branche(a, [(56, 53), (60, 47), (59, 40)], 1.8, 1.1, 'A', bouts=15)
    branche(a, [(59, 46), (62, 44)], 1.0, 0.9, 'A', bouts=15)
    for x0, x1, y in ((14, 27, 51), (37, 49, 49.6), (9, 17, 57.4), (41, 58, 57)):  # des corniches rompues
        a.l(courbe([(x0, y), ((x0 + x1) / 2, y + 1.8), (x1, y - 0.4)]), 1.3, 0.9, 9, noline=1)
    for x, y in ((22, 56), (44, 53.6), (34, 59.6), (6, 60), (58, 60), (30, 47)):
        a.e(x, y, 1.4, 1.2, 3, noline=1)
        point(a, x - 0.5, y - 0.2, 6)
    # les locataires qui passent la tête : un poisson, un crabe, une murène
    a.e(13, 57, 5.4, 4.4, 1, noline=1)
    a.e(14, 55.6, 4.2, 3.6, 15)
    a.e(15.8, 54.6, 1.6, 1.8, 2, noline=1)
    point(a, 15.6, 54.4, 1)
    a.l([(15.6, 57.6), (18, 57)], 0.5, 0.5, 1, noline=1)
    a.e(50, 58.4, 6, 3.8, 1, noline=1)
    a.e(50, 59, 4.4, 2.8, 'C')
    for x in (47.6, 52.4):
        a.l([(x, 57), (x, 54.4)], 0.8, 0.8, 13, noline=1)
        a.e(x, 53.4, 1.9, 1.9, 2)
        point(a, x - 0.4, 53.4, 1)
    a.e(28, 57.6, 3.8, 3.4, 1, noline=1)
    a.l(courbe([(28, 59), (29, 53), (34, 52)]), 2.4, 2.2, 'B')
    a.e(35.4, 52.4, 3.4, 2.8, 'B')
    point(a, 36, 50.8, 1)
    a.l([(35, 53.8), (38.4, 53)], 0.45, 0.45, 1, noline=1)
    a.e(32, 44.6, 14, 3, 3, noline=1)  # l'ombre de sa tête sur le récif
    # le corps : la tête de Corailleur, grandie, même pierre de corail et même ventre
    debut = len(a.shapes)
    a.b([(31, 12), (44, 17), (48, 29), (43, 40), (33, 44), (21, 40), (16, 29), (20, 17)], 'A', tex='pierre')
    a.e(32, 39.4, 9, 4.6, 'B')
    for x, y in ((22, 19), (41, 19), (45, 32), (19, 33), (28, 15.5), (41, 38), (23, 38)):
        a.e(x, y, 1.6, 1.4, 3, noline=1)
        point(a, x - 0.4, y - 0.2, 6)
    # ses deux petites ramures, à polypes
    branche(a, [(25, 15), (22, 9), (23, 4)], 2.6, 1.4, bouts=15)
    branche(a, [(23, 10), (18, 7)], 1.4, 1.0, bouts=15)
    branche(a, [(37, 14), (41, 8), (39, 3)], 2.6, 1.4, bouts=14)
    branche(a, [(41, 9), (46, 7)], 1.4, 1.0, bouts=14)
    # le visage : le même oeil rond, le même clin, la même langue
    oeil(a, 25.6, 26, 4, sens=0.6)
    a.l(courbe([(34.5, 26), (38.6, 23.4), (42.6, 26)]), 0.9, 0.9, 1, face=1, noline=1)
    a.l([(21, 20.4), (29.5, 20)], 0.9, 0.9, 3, face=1, noline=1)
    a.l([(34.5, 19.4), (43, 18.4)], 0.9, 0.9, 3, face=1, noline=1)
    joues(a, 32, 31.4, 11.5, 13, 2.4)
    a.l(courbe([(26.5, 32), (33, 34.8), (40, 30.6)]), 0.8, 0.8, 1, face=1, noline=1)
    a.p([(33, 34.6), (37.6, 33.2), (38.4, 36.8), (36.4, 38.6), (33.8, 37.6)], 1, face=1, noline=1)
    a.p([(33.8, 34.8), (37, 33.8), (37.4, 36.6), (36.2, 37.6), (34.4, 36.8)], 14, face=1, noline=1)
    # de dos : le récif, ses coraux-cerveaux, son étoile de mer et une fenêtre habitée
    a.e(26, 21, 6.6, 5.6, 'C', back=1, tex='pierre')
    a.l(courbe([(21, 21), (23, 18), (26, 22), (28, 18), (31, 22)]), 0.55, 0.55, 14, back=1, noline=1)
    a.l(courbe([(22, 24), (25, 22.6), (28, 24.6)]), 0.55, 0.55, 14, back=1, noline=1)
    for k in range(5):
        d = math.radians(k * 72 - 100)
        a.l([(39, 30), (39 + math.cos(d) * 6.4, 30 + math.sin(d) * 6.4)], 1.9, 0.6, 15, back=1, noline=1)
    a.e(39, 30, 1.2, 1.2, 2, back=1, noline=1)
    a.e(27, 34, 4.4, 4.8, 3, back=1).e(27, 34.6, 3.4, 3.8, 1, back=1, noline=1)
    for x in (25.6, 28.6):
        a.e(x, 34.4, 1.3, 1.6, 2, back=1, noline=1)
        point(a, x - 0.4, 34.4, 1, back=1)
    for x, y in ((35, 17), (40, 22), (33, 40), (21, 29)):
        a.e(x, y, 2.0, 2.0, 9, back=1)
        point(a, x - 0.5, y - 0.5, 11, back=1)
    agrandir_autour(a, 0.92, debut, 32, 44)
    pencher(a, 6, 32, 42, debut=debut)
    # les petits bras de corail, et le tout petit qu'il taquine
    a.l(courbe([(19, 36), (12, 37), (11, 31)]), 2.4, 1.7, 'A')
    a.e(11, 30, 2.4, 2.4, 'A')
    a.l(courbe([(45, 37), (52, 38), (54, 33)]), 2.4, 1.7, 'A')
    poisson(a, 53.6, 30, -1, 15, 0.9)
    for x, y, r in ((4, 46, 1.8), (60, 43, 1.4), (59, 49, 0.9)):  # des bulles
        a.e(x, y, r, r, 15, noline=1)
    return a


ARTS.update({'Corailleur': corailleur, 'Récifée': recifee})


# ------------------------------------------------------------ Racinelle
# Racinelle : la forêt elle-même, assise et endormie, dont les deux mains-racines se tiennent sous la terre.
def racinelle():
    def icone(a):
        a.p([(3, 25), (29, 25), (31, 31), (1, 31)], 'C')
        a.b([(10, 14), (22, 14), (25, 26), (16, 27), (7, 26)], 'B', tex='ecorce')
        for x, y, r in ((7, 12, 6), (25, 12, 6), (12, 7, 6.4), (21, 7, 6.4), (16, 5, 5.6)):
            a.e(x, y, r, r * 0.85, 'A')
        a.e(16, 17, 6.4, 6, 10)
        a.l([(12, 17), (14.5, 18)], 0.6, 0.6, 1).l([(17.5, 18), (20, 17)], 0.6, 0.6, 1)
        a.l([(14.5, 21), (17.5, 21)], 0.5, 0.5, 8)
        for s in (-1, 1):
            a.l([(16 + s * 9, 18), (16 + s * 11, 27), (16 + s * 2, 28.5)], 2.2, 1.4, 'B')
        point(a, 7, 10, 13)
        point(a, 24, 8, 13)
        point(a, 18, 3, 15)

    a = Dessin(
        '#14241e #ffffff '
        '#1e5440 #2f7c4c #4fa860 #9cd874 '  # les frondaisons
        '#7a5038 #a87c50 #d2ac78 #f2dcae '  # l'écorce claire
        '#2c1c20 #4a302c #6c4a38 #96704c '  # la terre
        '#ffe07a',
        icone,
    )
    # la canopée : sa chevelure, large comme un pays
    # deux maîtresses branches qui portent des bosquets au loin
    for pts in ([(22, 24), (14, 22), (8, 26)], [(42, 24), (50, 18), (54, 9)], [(24, 16), (16, 12), (12, 6)]):
        a.l(courbe(pts), 2.2, 1.0, 'B', tex='ecorce')
    touffes = ((7, 27, 6.6, 5.6), (55, 8, 8, 6.4), (11, 6, 7, 5), (18, 15, 9, 8), (47, 19, 9.6, 8), (27, 9, 10, 8),
               (39, 10, 10, 8), (58, 27, 5, 4.4), (32, 15, 13, 9))  # fmt: skip
    for x, y, rx, ry in touffes:
        a.e(x, y, rx, ry, 'A', tex='feuille')
        for dx, dy in ((-0.45, -0.3), (0.2, -0.55), (0.5, 0.05), (-0.1, 0.25)):
            anneau(a, x + dx * rx, y + dy * ry, 2.2, 1.6, 0.5, 6, de=190, a_=350)
    # les épaules de tronc et le corps assis
    a.b([(23, 24), (41, 24), (47, 33), (43, 46), (44, 53), (20, 53), (21, 46), (17, 33)], 'B', tex='ecorce')
    a.e(18, 32, 6.4, 4.2, 'A', rot=-30, tex='feuille').e(46, 32, 6.4, 4.2, 'A', rot=30, tex='feuille')  # la mousse aux épaules
    # la terre, en coupe
    a.p(courbe([(4, 52), (14, 49), (32, 52), (50, 49), (60, 52), (54, 57), (48, 62), (32, 60), (16, 62), (10, 57)], 4, 1), 'C', tex='pierre')
    a.l(courbe([(4, 52), (14, 49.6), (32, 52), (50, 49.6), (60, 52)]), 1.2, 1.2, 5, noline=1)
    for x, y in ((11, 55), (18, 59), (47, 59), (53, 55), (38, 59)):
        a.e(x, y, 1.5, 1.1, 14, noline=1)
    # les grands bras-racines, et les deux mains qui se tiennent sous la terre
    for s in (-1, 1):
        X = lambda u: 32 + s * u
        a.l(courbe([(X(13), 33), (X(24), 40), (X(23), 53), (X(5), 57)]), 3.8, 2.6, 'B', tex='ecorce')
        for pts in ([(X(22), 52), (X(28), 55), (X(29), 61)], [(X(14), 57), (X(15), 61)]):
            a.l(courbe(pts), 1.4, 0.6, 9, noline=1)
    a.e(32, 56.6, 5.4, 4, 'B')
    for y in (54.8, 57, 59.2):
        a.l([(29, y), (35.5, y + 0.6)], 0.5, 0.5, 7, noline=1)
    for x in (10, 53):
        a.l([(x, 52), (x - 2, 57)], 0.5, 0.45, 9, noline=1)
    # le visage : un masque de bois clair, endormi
    a.p(courbe([(32, 18), (42, 22), (43.5, 32), (39, 41), (32, 45), (25, 41), (20.5, 32), (22, 22)], 6, 1), 10)
    a.p(courbe([(32, 18), (42, 22), (43.5, 32), (39, 41), (37, 30), (36, 23)], 6, 1), 9, noline=1)
    for x, s in ((26, 1), (38, -1)):
        a.l(courbe([(x - 4, 29), (x, 32), (x + 4, 29)]), 0.8, 0.8, 1, face=1, noline=1)
        a.l([(x - s * 3.4, 30.6), (x - s * 5, 32.6)], 0.5, 0.45, 1, face=1, noline=1)
        a.l(courbe([(x - 4.6, 26), (x, 23.6), (x + 4.6, 25)]), 1.4, 0.8, 6, face=1, noline=1)
    a.l([(32, 27), (31, 35), (33, 36)], 0.9, 0.9, 8, face=1, noline=1)
    joues(a, 32, 35.5, 8, 15, 2.2)
    bouche(a, 32, 39.4, 3, 7)
    # la barbe de mousse et son collier de fleurs
    a.p(courbe([(22, 40), (27, 44), (32, 46), (37, 44), (42, 40), (40, 48), (36, 47), (32, 52), (28, 47), (24, 48)], 4, 1), 'A', face=1, tex='feuille')
    for x, y in ((25, 44), (39, 44), (32, 48)):
        fleur(a, x, y, 2.4, 2, 15, 5, x * 9, bord=None, face=1)
    # les habitants : une cabane, un oiseau, un faon qui dort
    a.p([(46, 14), (56, 14), (55, 22), (47, 22)], 'B', tex='bois')
    a.p([(43.5, 15), (51, 8), (58.5, 15)], 'C')
    a.e(51, 18, 2.2, 2.6, 15, noline=1)
    a.l([(51, 16), (51, 20.4)], 0.45, 0.45, 7, noline=1)
    a.e(14, 11, 3.4, 3, 10).e(16, 8.6, 2.3, 2.2, 10)
    a.p([(18, 8), (21.4, 9), (18, 10)], 15, noline=1)
    point(a, 16, 7.6, 1)
    for x, y in ((6, 25), (21, 7), (41, 5), (58, 26), (36, 12), (56, 7)):
        fleur(a, x, y, 2.6, 2 if x % 2 else 15, 9, 5, x * 5, bord=None)
    a.e(50, 46.5, 5.4, 3.4, 9).e(45.6, 44.6, 2.8, 2.6, 10)
    a.p([(44, 42), (43, 38.6), (46.4, 41.6)], 9).p([(47, 42), (49.4, 39.4), (49, 43)], 9)
    a.l([(44, 44.8), (46, 45.2)], 0.45, 0.45, 1, noline=1)
    for x in (49, 52):
        point(a, x, 45.4, 2)
    # de dos : la canopée descend en cascade le long d'un grand tronc gravé d'une spirale
    a.b([(23, 24), (41, 24), (44, 42), (38, 52), (26, 52), (20, 42)], 'B', back=1, tex='ecorce')
    spir = [(32 + math.cos(t) * t * 0.55, 38 + math.sin(t) * t * 0.55) for t in np.linspace(0, 14, 50)]
    a.l(spir, 0.7, 0.7, 15, back=1, noline=1)
    for x, y, r in ((24, 20, 8), (40, 19, 8), (32, 24, 8)):
        a.e(x, y, r, r * 0.8, 'A', back=1, tex='feuille')
    a.l(courbe([(27, 26), (24, 36), (27, 45)]), 1.0, 0.6, 5, back=1, noline=1)
    for x, y in ((24, 35), (27, 44), (25, 29)):
        feuille(a, x, y, x - 4, y + 2, 2, back=1)
    fleur(a, 32, 22, 3.4, 2, 15, 5, back=1, bord=None)
    for x, y in ((2, 15), (61, 17), (60, 42), (3, 42)):  # des lucioles
        a.e(x, y, 1.1, 1.1, 15, noline=1)
    return a


ARTS.update({'Racinelle': racinelle})


# ------------------------------------------------------------ Mijotin, Marmitou, Chaudronde
def vapeur(a, pts, w=2.0, c=2, **o):
    """Un filet de vapeur qui s'enroule."""
    a.l(courbe(pts, 8), w, 0.5, c, noline=1, **o)


def carotte(a, x, y, x2, y2, larg, **o):
    """Une carotte, du collet (x, y) à la pointe (x2, y2), avec ses fanes."""
    dx, dy = x2 - x, y2 - y
    n = math.hypot(dx, dy)
    px, py = -dy / n * larg, dx / n * larg
    for d in (-0.5, 0, 0.5):
        feuille(a, x, y, x - dx * 0.45 + px * d * 3, y - dy * 0.45 + py * d * 3, larg * 0.5, 13, **o)
    a.p([(x + px, y + py), (x - px, y - py), (x2, y2)], 'A', **o)
    a.e(x, y, larg, larg * 0.8, 5, noline=1, **o)
    for t in (0.3, 0.55):
        a.l([(x + dx * t - px * (1 - t) * 0.6, y + dy * t - py * (1 - t) * 0.6), (x + dx * t, y + dy * t)], 0.45, 0.45, 4, noline=1, **o)


def cuillere(a, x, y, x2, y2, r=3.4, **o):
    """Une cuillère de bois."""
    a.l([(x, y), (x2, y2)], 1.3, 1.3, 'B', **o)
    a.e(x2, y2, r, r * 1.2, 'B', rot=math.degrees(math.atan2(y2 - y, x2 - x)) - 90, **o)
    a.e(x2, y2, r * 0.55, r * 0.7, 8, noline=1, **o)


# Mijotin : une toute petite casserole au couvercle de travers, qui goûte sa soupe... au caillou.
def mijotin():
    a = Dessin(
        '#1c1626 #ffffff '
        '#8c3424 #c4581c #f08a3c #ffc070 '  # la soupe et la carotte
        '#8a5a3c #bc8850 #e4bc78 #ffe7a8 '  # le bois
        '#2a2440 #4c4660 #7a7494 #b4b0cc '  # la fonte
        '#ffe04a'
    )
    # la longue queue de la casserole
    a.l([(40, 45), (59, 37)], 2.8, 2.6, 'C', tex='metal')
    a.l([(51, 40.6), (60, 36.6)], 3.0, 3.0, 'B', tex='bois')
    point(a, 59, 36, 1)
    # ses petits pieds
    a.e(21, 59.4, 4.4, 2.6, 'C').e(37, 59.4, 4.4, 2.6, 'C')
    # la casserole
    a.p(courbe([(11, 39), (13, 51), (19, 58), (29, 60), (39, 58), (45, 51), (47, 39)], 5), 'C', tex='metal')
    a.e(29, 39, 19, 5, 'C')
    a.e(29, 39.4, 16, 3.4, 'A', tex='eau')
    a.l([(13, 46), (13.6, 51), (18, 55)], 0.8, 0.5, 14, noline=1)
    # le caillou qui flotte dans la soupe
    a.e(20, 37.5, 4.2, 2.8, 14, rot=-10)
    a.e(19, 36.6, 1.6, 0.9, 2, noline=1)
    # le visage
    oeil(a, 22, 48, 3.3, sens=1)
    oeil(a, 36, 48, 3.3, sens=1)
    joues(a, 29, 52.6, 11.5, 5, 2.2)
    a.l(courbe([(25.5, 52.5), (29, 54.5), (32.5, 52.5)]), 0.65, 0.65, 2, face=1, noline=1)
    a.p([(29.5, 54), (33, 53.4), (32.6, 56.6), (30.4, 56.8)], 6, face=1, noline=1)
    # la louche qu'il porte à la bouche, un caillou dedans
    cuillere(a, 44, 56, 45, 30, 4)
    a.e(45, 29.4, 2.4, 1.8, 14)
    a.e(44.6, 48, 3, 2.8, 'C')
    a.l([(14, 49), (7, 47), (6, 43)], 1.6, 1.4, 'C')
    a.e(6, 42, 2.4, 2.4, 'C')
    # le couvercle en béret
    debut = len(a.shapes)
    a.e(24, 27, 14, 4, 'A')
    a.p(courbe([(11, 27), (14, 20), (24, 17), (34, 20), (37, 27)], 6), 'A')
    a.e(24, 15.5, 3, 2.6, 'B', tex='bois')
    a.l(courbe([(14, 23), (18, 20.6), (23, 19.6)]), 0.9, 0.5, 6, noline=1)
    pencher(a, -17, 24, 27, debut=debut)
    vapeur(a, [(33, 32), (37, 27), (34, 22), (38, 17), (41, 18)], 1.8)
    vapeur(a, [(28, 33), (30, 29), (29, 26)], 1.0, 14)
    # de dos : la soupière rafistolée et son torchon noué à la queue
    a.p([(23, 45), (36, 44), (37, 54), (24, 55)], 'B', back=1, tex='tissu')
    for x, y in ((23, 45), (36, 44), (37, 54), (24, 55)):
        a.l([(x - 1.4, y - 1.4), (x + 1.4, y + 1.4)], 0.5, 0.5, 2, back=1, noline=1)
    carotte(a, 27, 48, 34, 52, 2.2, back=1)
    a.p([(45, 40), (53, 40), (55, 51), (50, 48), (47, 53)], 'A', back=1, tex='tissu')
    return a


# Marmitou : une marmite dégingandée en tablier, en équilibre sur une jambe ; la recette change à chaque pas.
def marmitou():
    def icone(a):
        a.l([(13, 23), (13, 30)], 1.4, 1.4, 'C').l([(19, 22), (25, 26), (22, 28)], 1.4, 1.4, 'C')
        a.e(12.5, 30, 3, 1.6, 'B').e(22.5, 28.5, 3, 1.6, 'B', rot=35)
        a.p(courbe([(8, 10), (6, 17), (9, 23), (16, 26), (23, 23), (26, 17), (24, 10)], 4), 'C')
        a.e(16, 10, 9, 2.8, 'C')
        a.e(16, 10.2, 7.2, 1.8, 'A')
        a.e(8, 6, 3.6, 3.2, 2).p([(6, 8), (11, 8), (11, 11), (6, 11)], 10)
        a.e(12.5, 15, 1.6, 2, 1)
        a.l([(18, 15.4), (20, 14), (22, 15.4)], 0.6, 0.6, 2)
        a.p([(10, 19), (22, 19), (21, 25), (11, 25)], 'B')
        a.l([(27, 17), (22, 4)], 1.0, 1.0, 'B').e(22, 5, 2, 2.4, 'B')
        a.l([(8, 19), (3, 17), (3, 13)], 1.0, 1.0, 'C').l([(24, 18), (29, 18), (27, 14)], 1.0, 1.0, 'C')

    a = Dessin(
        '#1c1626 #ffffff '
        '#8c3424 #c4581c #f08a3c #ffc070 '
        '#8a5a3c #bc8850 #e4bc78 #ffe7a8 '
        '#2a2440 #4c4660 #7a7494 #b4b0cc '
        '#8ccc4c',
        icone,
    )
    # les longues jambes : l'une plantée, l'autre en plein pas
    a.l(courbe([(29, 46), (27, 53), (28, 59)]), 2.6, 2.4, 'C')
    a.l(courbe([(39, 45), (48, 50), (44, 55)]), 2.6, 2.4, 'C')
    a.e(27, 60, 5.4, 2.8, 'B', tex='bois')
    a.e(44, 56.4, 5.4, 2.8, 'B', rot=38, tex='bois')
    debut = len(a.shapes)
    # la marmite haute et ses anses
    for x in (15, 51):
        anneau(a, x, 31, 4.6, 5.4, 1.6, 12)
    a.p(courbe([(19, 20), (15, 33), (19, 45), (33, 50), (47, 45), (51, 33), (47, 20)], 5), 'C', tex='metal')
    a.e(33, 20.5, 16.5, 4.8, 'C')
    a.e(33, 21, 13.6, 3.2, 'A', tex='eau')
    # ce qui mijote aujourd'hui
    carotte(a, 25, 17, 31, 22.5, 2.6)
    a.e(39, 19, 3.4, 2.8, 15).l([(39, 16.4), (40.5, 13.6)], 0.8, 0.5, 13, noline=1)
    a.p([(43, 22), (49.6, 14), (51, 19)], 10)  # une arête
    a.l([(44, 21), (50, 15)], 0.6, 0.6, 2, noline=1)
    # la toque
    a.e(17.6, 14, 4.6, 4.4, 2).e(22, 10.6, 5.4, 5, 2).e(27, 13.6, 4.4, 4, 2)
    a.e(22.6, 13, 6, 4.4, 2, noline=1)
    a.p([(18, 15), (27, 15), (26.6, 20), (18.6, 20)], 10)
    a.l([(20, 15.6), (20.4, 19.4)], 0.45, 0.45, 9, noline=1).l([(24, 15.6), (24, 19.4)], 0.45, 0.45, 9, noline=1)
    # le visage : un oeil fermé qui savoure
    oeil(a, 26.5, 30, 3.4, sens=1)
    a.l(courbe([(36.6, 30.6), (40.5, 28.4), (44.4, 30.6)]), 0.9, 0.9, 2, face=1, noline=1)
    joues(a, 33.5, 34.6, 13, 4, 2.4)
    a.p([(30, 34.4), (37.4, 34), (35.8, 37.4), (32, 37.6)], 1, face=1, noline=1)
    a.e(34, 36.6, 2, 0.9, 6, face=1, noline=1)
    # le tablier à carreaux
    a.p([(23, 39), (44, 39), (46, 49), (33, 52), (21, 48)], 'B', face=1, tex='tissu')
    a.l([(17, 37), (23, 40), (44, 40), (50, 37)], 0.9, 0.9, 8, noline=1)
    a.p([(28, 43), (38, 43), (37, 47.4), (29, 47.4)], 9, face=1)
    a.l([(31, 44), (30, 39.5)], 0.9, 0.9, 13, face=1, noline=1)
    pencher(a, -8, 33, 46, debut=debut)
    # les bras : l'un touille, l'autre lance une pincée
    cuillere(a, 56, 33, 45, 14, 3.6)
    a.l(courbe([(48, 36), (58, 37), (55, 30)]), 1.9, 1.7, 'C')
    a.e(55, 29.4, 2.8, 2.8, 'C')
    a.l(courbe([(17, 36), (7, 34), (8, 24)]), 1.9, 1.7, 'C')
    a.e(8, 23, 2.8, 2.8, 'C')
    for x, y, c in ((6, 17, 15), (10, 15, 2), (5, 12, 15), (11, 10, 6), (8, 7, 2)):
        a.e(x, y, 1.0, 1.0, c, noline=1)
    vapeur(a, [(34, 15), (30, 10), (33, 6), (38, 7), (37, 11)], 2.2)
    vapeur(a, [(44, 11), (43, 6), (47, 3)], 1.6, 14)
    # de dos : le noeud du tablier et le livre de recettes coincé dedans
    a.l([(16, 38), (33, 42), (50, 36)], 1.6, 1.6, 9, back=1, noline=1)
    a.p([(33, 42), (25, 38), (25, 47)], 'B', back=1, tex='tissu').p([(33, 42), (41, 37), (41, 46)], 'B', back=1, tex='tissu')
    a.l(courbe([(32, 43), (29, 49), (30, 52)]), 1.6, 1.0, 'B', back=1).l(courbe([(35, 43), (38, 48), (36, 53)]), 1.6, 1.0, 'B', back=1)
    a.e(33, 42, 2.6, 2.6, 8, back=1)
    a.p([(38, 24), (48, 26), (46, 38), (36, 36)], 'A', back=1, tex='papier')
    a.p([(39.6, 26), (46.4, 27.4), (45.6, 32), (38.8, 30.6)], 10, back=1, noline=1)
    carotte(a, 41, 29, 45, 30.6, 1.2, back=1)
    return a


# Chaudronde : un chaudron immense et rond, l'unique carotte brandie comme un flambeau, le village à sa table.
def chaudronde():
    def icone(a):
        a.e(16, 20, 13, 11, 'C')
        a.e(16, 11, 12, 3.4, 'C')
        a.e(16, 11.2, 9.6, 2.2, 'A')
        carotte(a, 25, 4, 27, 11, 1.8)
        a.l([(10, 19), (13, 18)], 0.6, 0.6, 2).l([(19, 18), (22, 19)], 0.6, 0.6, 2)
        a.p([(12, 22), (20, 22), (18, 25), (14, 25)], 1, noline=1)
        for x in (4, 27):
            a.p([(x - 3, 27), (x + 3, 27), (x + 2, 31), (x - 2, 31)], 'B')
        vapeur(a, [(12, 9), (9, 5), (13, 2), (17, 4)], 1.8)

    a = Dessin(
        '#1c1626 #ffffff '
        '#8c3424 #c4581c #f08a3c #ffc070 '
        '#8a5a3c #bc8850 #e4bc78 #ffe7a8 '
        '#2a2440 #4c4660 #7a7494 #b4b0cc '
        '#8ccc4c',
        icone,
    )
    # la grande nuée de soupe
    for x, y, r in ((12, 12, 7), (20, 8, 7.6), (29, 9, 6.6), (9, 19, 5), (36, 6, 4.4)):
        a.e(x, y, r + 0.7, r * 0.85 + 0.7, 14, noline=1)
    for x, y, r in ((12, 12, 7), (20, 8, 7.6), (29, 9, 6.6), (9, 19, 5), (36, 6, 4.4)):
        a.e(x, y, r, r * 0.85, 2, noline=1)
    for x, y, r in ((12, 15, 5), (22, 12, 5), (9, 21, 3.4), (31, 12, 3.4)):  # le dessous de la nuée
        anneau(a, x, y - 1, r, r * 0.6, 0.9, 14, de=20, a_=160)
    for x, y, c in ((8, 11, 6), (25, 6, 15), (16, 5, 7)):  # des rondelles qui s'envolent
        a.e(x, y, 1.8, 1.5, c, noline=1)
        point(a, x - 0.5, y - 0.5, 10)
    anneau(a, 18, 10, 4.6, 3.6, 0.6, 14, de=30, a_=300)
    anneau(a, 30, 10, 3, 2.4, 0.6, 14, de=120, a_=400)
    vapeur(a, [(30, 25), (27, 19), (30, 14)], 2.4)
    # le feu sous lui
    for x, h in ((14, 8), (22, 6), (42, 6), (50, 8), (32, 5)):
        a.p([(x - 4.4, 62), (x - 1, 62 - h * 0.6), (x + 0.4, 62 - h - 2), (x + 2, 62 - h * 0.5), (x + 4.4, 62)], 6)
        a.p([(x - 2, 62), (x + 0.4, 62 - h * 0.7), (x + 2.2, 62)], 15 if x == 32 else 10, noline=1)
    a.l([(9, 61), (55, 61)], 1.6, 1.6, 'B', tex='bois')
    # la panse
    for x in (5.5, 56.5):
        anneau(a, x + (1 if x < 30 else -1), 36, 4.8, 6.4, 2.0, 12)
    a.e(31, 41, 25.5, 18.5, 'C', tex='metal')
    a.l(courbe([(10, 36), (11, 46), (19, 54)]), 1.4, 0.6, 14, noline=1)
    a.e(31, 26.5, 22, 6, 'C')
    a.e(31, 26.6, 18.6, 4.2, 'A', tex='eau')
    a.l(courbe([(12, 33), (31, 37.4), (50, 33)]), 1.0, 1.0, 13, noline=1)
    for x, y in ((15, 34), (23, 35.8), (31, 36.6), (39, 35.8), (47, 34)):
        a.e(x, y, 1.1, 1.1, 14, noline=1)
    for x, y, r in ((21, 26, 2.2), (37, 27.6, 1.6), (29, 25, 1.2)):
        a.e(x, y, r, r * 0.8, 6, noline=1)
        point(a, x - 1, y - 1, 2)
    # le visage : large sourire, yeux plissés de bonheur
    for x in (22, 40):
        a.l(courbe([(x - 4, 43.4), (x, 40.4), (x + 4, 43.4)]), 1.0, 1.0, 2, face=1, noline=1)
    joues(a, 31, 47, 15, 4, 3.2)
    a.p(courbe([(23, 46), (31, 47), (39, 46), (36, 52), (31, 54), (26, 52)], 5, 1), 1, face=1, noline=1)
    a.e(31, 52, 4, 1.6, 6, face=1, noline=1)
    a.l([(25, 46.8), (37, 46.8)], 0.7, 0.7, 2, face=1, noline=1)
    # la carotte brandie, seule et superbe
    a.l(courbe([(52, 36), (60, 30), (56, 22)]), 2.6, 2.4, 'C')
    carotte(a, 53, 8, 58, 30, 4.2)
    a.e(55.6, 21.5, 3.4, 3, 'C')
    astre(a, 46, 9, 2.6, 15)
    astre(a, 62, 17, 2.0, 2)
    # le village, bol levé
    for x, c, chap in ((7, 'B', 13), (56, 'A', 15)):
        a.p([(x - 4, 62), (x - 2.6, 53), (x + 2.6, 53), (x + 4, 62)], c)
        a.e(x, 51, 3.4, 3.2, 10)
        a.p([(x - 3.6, 49.4), (x, 45.4), (x + 3.6, 49.4)], chap)
        point(a, x - 1.6, 50.6, 1)
        point(a, x + 0.8, 50.6, 1)
        bx = x + (7 if x < 30 else -7)
        a.p([(bx - 3.6, 54), (bx + 3.6, 54), (bx + 2, 58), (bx - 2, 58)], 2)
        a.l([(bx - 3.4, 54.4), (bx + 3.4, 54.4)], 0.9, 0.9, 6, noline=1)
        a.l([(x, 56), (bx, 57.6)], 1.0, 1.0, 9, noline=1)
    # de dos : une échelle de meunier et un petit marmiton qui monte goûter
    for x in (24, 34):
        a.l([(x, 58), (x + 2, 27)], 0.9, 0.9, 8, back=1, noline=1)
    for y in (32, 38, 44, 50, 56):
        a.l([(24 + (58 - y) * 0.065, y), (34 + (58 - y) * 0.065, y)], 0.8, 0.8, 9, back=1, noline=1)
    a.e(30, 41, 3.4, 4.4, 'A', back=1)
    a.e(30.4, 35, 3, 3, 10, back=1)
    a.p([(27, 33.6), (30.6, 29), (34, 33.6)], 15, back=1)
    return a


ARTS.update({'Mijotin': mijotin, 'Marmitou': marmitou, 'Chaudronde': chaudronde})


# ------------------------------------------------------------ Gélatin, Flasquelet, Blobaroque
def eclat(a, pts, c=2, w=1.0, **o):
    """Un reflet sur la gelée."""
    a.l(courbe(pts), w, w * 0.4, c, noline=1, **o)


# Gélatin : un cube de gelée tout mou sur sa soucoupe, endormi d'un oeil, qui commence à prendre la forme de son rêve.
def gelatin():
    a = Dessin(
        '#2c1040 #ffffff '
        '#8c3a98 #b854b0 #e58ad0 #ffc4ec '
        '#8890b8 #c4cce4 #ecf0fc #fffaff '  # la porcelaine
        '#54287c #7c40a0 #9a55b8 #c08ce0 '
        '#fff28a'
    )
    # la soucoupe
    a.e(31, 57, 24, 5.6, 'B')
    a.e(31, 56, 18, 3.2, 8, noline=1)
    a.l(courbe([(10, 59), (31, 62), (52, 59)]), 0.6, 0.6, 7, noline=1)
    for x in (14, 23, 40, 49):
        a.e(x, 59.4, 1.1, 0.8, 13, noline=1)
    # le cube qui s'affaisse
    a.b([(14, 33), (19, 27), (33, 28), (45, 27), (49, 36), (48, 47), (53, 55), (40, 58), (22, 58), (9, 56), (15, 46)], 'A')
    a.l(courbe([(16, 33), (30, 35), (46, 31)]), 0.8, 0.8, 6, noline=1)
    a.l(courbe([(46, 31), (44, 44), (47, 54)]), 0.6, 0.6, 4, noline=1)
    eclat(a, [(18, 49), (17, 39), (20, 31), (25, 30)], w=1.3)
    for x, y, r in ((40, 52, 1.4), (19, 53, 1.0), (44, 38, 0.9)):
        a.e(x, y, r, r, 6, noline=1)
        point(a, x - 1, y - 1, 2)
    # le visage : un oeil ouvert, l'autre encore dans le rêve
    oeil(a, 23, 43, 3.4, sens=1)
    a.l(courbe([(34.5, 43), (38, 45.4), (41.5, 43)]), 0.85, 0.85, 1, face=1, noline=1)
    joues(a, 30.5, 49, 11, 13, 2.4)
    a.e(30, 49.6, 2, 1.7, 1, face=1, noline=1)
    a.e(33.6, 51.6, 1.1, 1.7, 9, face=1, noline=1)  # un peu de bave
    # ce qu'il a rêvé : un poisson qui pousse sur sa tête, encore relié par un fil de gelée
    a.l(courbe([(27, 29), (28, 22), (33, 18)]), 3.4, 1.6, 'A')
    a.e(39, 16, 8, 6, 'A', rot=-14)
    a.p([(45.5, 14), (54, 7), (52, 15), (55, 21), (45.5, 18)], 'A')
    a.e(36, 14.6, 1.4, 1.6, 1, noline=1)
    point(a, 35.4, 13.6, 2)
    eclat(a, [(34, 13), (37, 11), (41, 11)], w=0.8)
    anneau(a, 40, 16, 2.4, 3.6, 0.5, 4, de=-80, a_=80)
    for x, y, r in ((14, 19, 2.6), (10, 12, 1.8), (13, 7, 1.0)):  # les bulles du songe
        a.e(x, y, r + 0.6, r + 0.6, 14, noline=1)
        a.e(x, y, r - 0.3, r - 0.3, 9, noline=1)
    astre(a, 52, 29, 2.6, 15)
    astre(a, 20, 14, 1.8, 15)
    # de dos : ce qu'il a avalé en dormant, vu par transparence
    a.e(24, 40, 4.4, 4.4, 15, back=1).e(24, 40, 2.6, 2.6, 7, back=1, noline=1)
    a.e(24, 40, 0.9, 0.9, 15, back=1, noline=1)
    a.l([(36, 46), (43, 52)], 1.3, 1.3, 7, back=1, noline=1)
    a.e(35, 45, 2.6, 2.6, 8, back=1).e(35, 45, 1, 1, 6, back=1, noline=1)
    a.p([(31, 33), (33, 36.5), (37, 37), (34, 39.6), (35, 43.4), (31.6, 41)], 13, back=1)
    return a


# Flasquelet : une grande flaque qui bondit de joie, les bras en l'air, toute secouée d'enthousiasme.
def flasquelet():
    a = Dessin(
        '#2c1040 #ffffff '
        '#8c3a98 #b854b0 #e58ad0 #ffc4ec '
        '#8890b8 #c4cce4 #ecf0fc #fffaff '
        '#54287c #7c40a0 #9a55b8 #c08ce0 '
        '#fff28a'
    )
    # la flaque qu'il vient de quitter, et les éclaboussures
    a.b([(9, 58), (19, 54), (28, 57), (40, 54), (52, 58), (44, 62), (20, 62)], 'C', tex='eau')
    a.e(32, 57.6, 9, 2, 12, noline=1)
    for x, y, r in ((9, 50, 2.4), (15, 46, 1.4), (52, 49, 2.8), (57, 42, 1.5), (46, 53, 1.2)):
        a.e(x, y, r, r * 1.2, 'A')
        point(a, x - 1, y - 1, 2)
    # la queue encore filante, qui le retient
    a.l(courbe([(32, 57), (27, 51), (34, 44), (33, 36)]), 3.0, 7, 'A')
    # les bras en l'air
    a.l(courbe([(23, 29), (13, 26), (13, 16), (9, 10)]), 4.4, 2.2, 'A')
    a.l(courbe([(43, 28), (53, 25), (50, 15), (56, 8)]), 4.4, 2.2, 'A')
    for x, y in ((9, 9), (56, 7)):
        a.e(x, y, 3.6, 3.4, 'A')
        point(a, x - 1.5, y - 1.5, 2)
    # le corps étiré en goutte, avec sa houppette
    a.b([(36, 9), (39, 15), (47, 21), (49, 32), (43, 41), (31, 44), (20, 39), (18, 27), (24, 18), (33, 14)], 'A')
    a.l(courbe([(35, 13), (34, 6), (40, 3), (43, 6), (40, 8)]), 2.4, 0.8, 'A')
    eclat(a, [(22, 33), (22, 25), (27, 19), (31, 17)], w=1.5)
    a.e(23.4, 37.4, 1.2, 1.2, 2, noline=1)
    # une étoile avalée, qui tournoie dedans
    astre(a, 39, 37, 4.2, 15, 0.36)
    anneau(a, 39, 37, 5.6, 5.6, 0.45, 6, de=100, a_=300)
    # le visage : des yeux en étoiles et la bouche grande ouverte
    for x in (27.5, 40):
        oeil(a, x, 25, 3.8)
        if not Art.paupieres:
            astre(a, x + 0.4, 25.4, 2.6, 2, 0.28, face=1)
    joues(a, 33.8, 30, 12, 13, 2.4)
    a.p(courbe([(28.5, 30.5), (34, 31.5), (39.5, 30.5), (37.5, 35.5), (34, 37), (30.5, 35.5)], 5, 1), 1, face=1, noline=1)
    a.e(34, 35.2, 2.8, 1.5, 6, face=1, noline=1)
    # il tremble : des traits de secousse
    for x, s in ((12, -1), (54, 1)):
        for d, r in ((0, 6), (3.6, 9)):
            a.l(courbe([(x + s * d, 35 - r * 0.6), (x + s * (d + 2), 35), (x + s * d, 35 + r * 0.6)]), 0.55, 0.55, 1, noline=1)
    # de dos : les bulles qui remontent et une coquille emportée
    for x, y, r in ((27, 33, 2.8), (33, 23, 1.8), (39, 18, 1.2), (30, 16, 0.9), (42, 36, 1.6)):
        a.e(x, y, r, r, 6, back=1, noline=1)
        a.e(x - r * 0.3, y - r * 0.3, max(0.6, r * 0.35), max(0.6, r * 0.35), 2, back=1, noline=1)
    a.e(36, 30, 4.6, 4.2, 9, back=1)
    anneau(a, 36, 30, 2.6, 2.4, 0.5, 13, back=1)
    anneau(a, 36.4, 30.4, 1.0, 1.0, 0.5, 13, back=1)
    return a


# Blobaroque : une pièce montée de gelée, cannelée et moulurée, à deux grandes volutes dorées. Rien n'est trop.
def blobaroque():
    def volute(a, x, y, s, r, c, w):
        pts = [(x + s * math.cos(t) * r * (1 - t / 13), y - math.sin(t) * r * (1 - t / 13)) for t in np.linspace(-1.6, 7.6, 40)]
        a.l(pts, w, w * 0.45, c)

    def icone(a):
        a.p([(3, 27), (29, 27), (26, 31), (6, 31)], 15)
        for s in (-1, 1):
            volute(a, 16 + s * 11, 18, s, 4.6, 'C', 1.6)
        a.b([(6, 27), (8, 17), (16, 14), (24, 17), (26, 27), (16, 29)], 'A')
        a.b([(10, 16), (11, 9), (16, 7), (21, 9), (22, 16), (16, 18)], 'A')
        a.l([(8, 16), (16, 18), (24, 16)], 0.6, 0.6, 15)
        volute(a, 16, 4, 1, 3, 15, 0.9)
        a.l([(12.5, 21), (15, 20)], 0.6, 0.6, 1).l([(17, 20), (19.5, 21)], 0.6, 0.6, 1)
        a.l([(13.5, 24), (18.5, 23.4)], 0.6, 0.6, 1)

    def volute_dos(a, x, y, s):
        a.l([(x + s * math.cos(t) * 4.6 * (1 - t / 13), y - math.sin(t) * 4.6 * (1 - t / 13)) for t in np.linspace(-1.6, 7.6, 40)],
            1.2, 0.6, 9, back=1, noline=1)  # fmt: skip

    a = Dessin(
        '#2c1040 #ffffff '
        '#8c3a98 #b854b0 #e58ad0 #ffc4ec '
        '#8c5a30 #c48c34 #f0c850 #fff2a8 '  # la dorure
        '#54287c #7c40a0 #9a55b8 #c08ce0 '
        '#fff28a',
        icone,
    )
    # les grandes volutes des côtés
    for s in (-1, 1):
        volute(a, 32 + s * 22, 31, s, 8.6, 'C', 3.0)
        a.l(courbe([(32 + s * 22, 40), (32 + s * 16, 47), (32 + s * 14, 42)]), 3.0, 2.2, 'C')
        a.e(32 + s * 22, 31, 1.6, 1.6, 9)
    # le socle doré à pieds de lion (de gelée)
    a.p([(8, 54), (56, 54), (52, 59), (12, 59)], 'B', tex='metal')
    for x in (12, 26, 38, 52):
        anneau(a, x, 60, 2.6, 2.2, 1.2, 8)
    # l'étage du bas, cannelé
    a.b([(11, 52), (13, 41), (22, 35), (32, 34), (42, 35), (51, 41), (53, 52), (32, 55)], 'A')
    for dx in (-15, -8, 8, 15):
        a.l(courbe([(32 + dx * 0.72, 39), (32 + dx * 0.98, 46), (32 + dx * 1.1, 52)]), 1.3, 2.0, 4, noline=1)
        a.l(courbe([(32 + dx * 0.72 - 2, 39), (32 + dx * 0.98 - 2.6, 46), (32 + dx * 1.1 - 3, 51)]), 0.5, 0.6, 6, noline=1)
    for x in range(14, 55, 6):
        a.e(x, 53.4 + (1.2 if 20 < x < 44 else 0), 2.6, 2.0, 9)
    # la moulure entre les étages
    a.l(courbe([(14, 37), (32, 41), (50, 37)]), 2.0, 2.0, 'B')
    for x, y in ((18, 38.6), (25, 40), (32, 40.8), (39, 40), (46, 38.6)):
        a.e(x, y + 2.2, 1.3, 1.7, 9 if x != 32 else 2)
    # l'étage du haut : la tête, moue d'artiste
    a.b([(20, 37), (19, 26), (23, 18), (32, 15), (41, 18), (45, 26), (44, 37), (32, 39)], 'A')
    eclat(a, [(22.5, 34), (22, 26), (26, 20)], w=1.2)
    eclat(a, [(17, 50), (17, 44), (21, 40)], w=1.0)
    oeil(a, 27, 27, 3, doux=0)
    oeil(a, 37.6, 27, 3)
    for x, s in ((27, 1), (37.6, -1)):  # paupières lourdes et cils en volute
        a.p([(x - 4, 22.6), (x + 4, 22.6), (x + 4, 25.6), (x - 4, 25.6)], 6, face=1, noline=1)
        a.l([(x - 4, 25.8), (x + 4, 25.8)], 0.7, 0.7, 1, face=1, noline=1)
        a.l(courbe([(x - s * 3.6, 25.8), (x - s * 6, 24), (x - s * 4.8, 23)]), 0.6, 0.45, 1, face=1, noline=1)
    joues(a, 32.3, 31.6, 9, 13, 2.2)
    a.p(courbe([(29, 33), (31, 32), (32.3, 33), (33.6, 32), (35.6, 33), (32.3, 35.6)], 4, 1), 11, face=1, noline=1)
    a.e(37.5, 33.6, 0.8, 0.8, 1, face=1, noline=1)  # la mouche
    # le toupet : une volute de crème, un diadème de coquille
    volute(a, 34, 9, 1, 5.4, 'A', 2.6)
    a.l(courbe([(31, 17), (30, 12), (32, 6)]), 2.8, 2.0, 'A')
    for d in (-60, -30, 0, 30, 60):
        r = math.radians(d - 90)
        a.e(27 + math.cos(r) * 4.4, 17 + math.sin(r) * 4.4, 1.5, 3, 'B', rot=d)
    a.e(27, 17, 2.2, 2.0, 9)
    a.e(27, 16.6, 0.9, 0.9, 2, noline=1)
    for x, y, r in ((8, 14, 3), (57, 17, 2.4), (49, 5, 1.8), (16, 7, 1.6)):
        astre(a, x, y, r, 15 if r > 2 else 2)
    # de dos : un grand cartouche doré et ses rubans
    for s in (-1, 1):
        volute_dos(a, 32 + s * 9, 26, s)
        a.l(courbe([(32 + s * 4, 44), (32 + s * 10, 48), (32 + s * 7, 52)]), 1.2, 0.6, 9, back=1, noline=1)
    a.e(32, 28, 7.4, 9, 'B', back=1)
    a.e(32, 28, 5, 6.6, 12, back=1)
    astre(a, 32, 28, 4.6, 10, back=1)
    return a


ARTS.update({'Gélatin': gelatin, 'Flasquelet': flasquelet, 'Blobaroque': blobaroque})


# ------------------------------------------------------------ Rature, Gommorphe
def miettes(a, pts, c=8, **o):
    """Des peluches de gomme."""
    for i, (x, y) in enumerate(pts):
        a.l([(x, y), (x + 2.2, y + (0.9 if i % 2 else -0.9))], 1.1, 0.7, c, **o)


# Rature : une petite gomme sur la pointe des pieds, la mèche gribouillée, qui efface la dernière lettre du mot.
def rature():
    def icone(a):
        a.p([(2, 27), (30, 26), (31, 31), (1, 31)], 'A')
        a.l([(21, 29), (25, 19), (29, 29)], 1.1, 1.1, 12)
        a.p([(9, 8), (21, 6), (23, 9), (21, 27), (10, 28), (6, 25)], 'A')
        a.p([(7, 19), (22, 18), (21, 27), (10, 28), (6, 25)], 'B')
        a.e(11, 13.5, 1.5, 1.9, 1).e(17, 13, 1.5, 1.9, 1)
        a.l([(9, 10), (12.5, 11.5)], 0.6, 0.6, 1).l([(19, 9.4), (15.5, 11)], 0.6, 0.6, 1)
        a.l(courbe([(13, 7), (9, 3), (14, 2), (17, 6), (12, 6), (16, 1), (21, 3), (17, 4), (20, 1)]), 0.6, 0.6, 11)
        a.l([(18, 22), (23, 24)], 1.2, 1.2, 'C').e(24, 25, 2, 2, 'B')

    a = Dessin(
        '#24243c #ffffff '
        '#8c90ac #bcc0d4 #e4e6f0 #fbfbff '  # la gomme blanche et le papier
        '#9c4a68 #c86884 #e88fa0 #ffc0c8 '  # la gomme rose
        '#2c3058 #4a4f7a #6a6f94 #9ca2c4 '  # l'encre
        '#ffd84a',
        icone,
    )
    # la feuille au sol : une ligne d'écriture, et un trou là où elle est passée
    a.p([(5, 52), (59, 50), (62, 61), (2, 62)], 'A', tex='papier')
    for y in (56, 60):
        a.l([(5, y), (59, y - 1)], 0.45, 0.45, 4, noline=1)
    # la lettre à moitié mangée
    a.l([(45, 58), (49, 45), (54, 57)], 1.6, 1.6, 12, noline=1)
    a.l([(47, 53), (52, 52.6)], 1.0, 1.0, 12, noline=1)
    a.p([(40, 43), (50, 42), (48, 50), (43, 54), (40, 52)], 5, noline=1)
    a.l([(48, 47), (50, 49)], 0.6, 0.6, 14, noline=1)
    # les petites jambes sur la pointe
    a.l([(19, 48), (16, 55), (18, 59)], 1.7, 1.5, 'C')
    a.l([(28, 49), (30, 55), (28, 59)], 1.7, 1.5, 'C')
    a.e(19, 59.6, 3.2, 1.8, 'C').e(29, 59.6, 3.2, 1.8, 'C')
    debut = len(a.shapes)
    # le bloc de gomme, penché : blanc en haut, rose à la pointe
    a.p(courbe([(13, 17), (32, 15), (35, 17), (36, 49), (33, 52), (14, 52), (11, 49), (10, 20)], 4, 1), 'A')
    a.p([(32, 17), (38, 14), (39, 45), (35, 50)], 4)
    a.p([(11, 19), (17, 14), (38, 14), (32, 18)], 6)
    a.p([(10.6, 39), (35.4, 39), (36, 49), (33, 52), (14, 52), (11, 49)], 'B')
    a.p([(35.4, 39), (39, 36), (39, 45), (36, 49)], 7)
    a.l([(11, 39), (35.4, 39)], 1.4, 1.4, 12, noline=1)
    a.l([(11, 36.6), (35.4, 36.6)], 0.5, 0.5, 13, noline=1)
    for x, y in ((14, 45), (31, 48), (20, 49), (33, 43)):
        point(a, x, y, 7)
    # le visage : concentrée, la langue au coin
    oeil(a, 18, 28, 3.2, sens=1, fache=-1)
    oeil(a, 29, 28, 3.2, sens=1, fache=1)
    joues(a, 23.5, 33, 9.4, 9, 2.0)
    a.l(courbe([(20, 33.6), (23.5, 34.6), (27.5, 32.8)]), 0.65, 0.65, 1, face=1, noline=1)
    a.e(27.4, 34.6, 1.6, 1.5, 9, face=1)
    # la mèche : un gribouillis
    meche = courbe([(20, 15), (13, 10), (20, 6), (28, 12), (20, 13), (18, 7), (27, 4), (32, 9), (25, 9), (30, 3), (37, 5)], 8)
    a.l(meche, 0.9, 0.7, 11, noline=1)
    # de dos : la gaine de carton et le mot rayé dessus
    a.p([(11, 24), (36, 24), (35.6, 37), (11, 37)], 'C', back=1, tex='papier')
    a.l([(11, 25.4), (36, 25.4)], 0.6, 0.6, 15, back=1, noline=1).l([(11, 35.6), (36, 35.6)], 0.6, 0.6, 15, back=1, noline=1)
    for x, y, h in ((15, 28, 5), (20, 29, 4), (25, 28, 5), (30, 29, 4)):
        a.l([(x, y + h), (x + 1.6, y), (x + 3.2, y + h)], 0.55, 0.55, 2, back=1, noline=1)
    a.l(courbe([(13, 32), (19, 29), (25, 33), (34, 29)]), 0.8, 0.8, 9, back=1, noline=1)
    pencher(a, 17, 24, 52, debut=debut)
    # le bras qui frotte la lettre
    a.l(courbe([(31, 43), (41, 44), (43, 49)]), 2.2, 1.8, 'C')
    a.e(43.4, 49.6, 3, 2.8, 'B')
    miettes(a, [(37, 53), (42, 56), (50, 40), (55, 46), (35, 58), (56, 36)])
    for x, y in ((52, 35), (57, 42)):
        a.l([(x, y), (x + 3, y - 2)], 0.55, 0.55, 1, noline=1)
    return a


# Gommorphe : une grande vague de gomme sans forme, qui efface tout sur son passage, jusqu'à son propre bord.
def gommorphe():
    def icone(a):
        a.b([(2, 30), (4, 20), (3, 10), (10, 4), (19, 5), (20, 12), (15, 14), (17, 19), (26, 24), (24, 30)], 'A')
        a.l([(3, 25), (26, 27)], 1.6, 1.6, 'B')
        for x, y in ((24, 17), (28, 21), (23, 10), (29, 28), (27, 13)):
            a.p([(x, y), (x + 2.2, y), (x + 2.2, y + 2.2), (x, y + 2.2)], 5, noline=1)
        a.e(8, 14, 2.6, 2.6, 1).e(14.5, 9.5, 1.6, 1.6, 1)
        point(a, 7, 12.6, 2)
        a.l([(8, 20), (15, 21.6)], 0.8, 0.8, 1)

    a = Dessin(
        '#24243c #ffffff '
        '#8c90ac #bcc0d4 #e4e6f0 #fbfbff '
        '#9c4a68 #c86884 #e88fa0 #ffc0c8 '
        '#2c3058 #4a4f7a #6a6f94 #9ca2c4 '
        '#ffd84a',
        icone,
    )
    # la ligne d'écriture devant lui, encore intacte
    a.l([(34, 61), (62, 61)], 0.6, 0.6, 13, noline=1)
    for x in (45, 51, 57):
        a.l(courbe([(x, 59), (x + 1.5, 54), (x + 3.5, 59), (x + 5, 56)]), 0.7, 0.7, 12, noline=1)
    # la grande masse qui se cabre et retombe en crête
    a.b([(3, 61), (8, 49), (6, 34), (8, 20), (17, 9), (30, 4), (43, 8), (48, 17), (44, 24), (38, 20), (33, 22), (34, 31),
         (40, 40), (47, 49), (42, 61), (22, 62)], 'A')  # fmt: skip
    a.l(courbe([(11, 45), (10, 30), (15, 17), (24, 10)]), 2.2, 0.8, 6, noline=1)
    a.l(courbe([(30, 25), (30, 36), (38, 48), (38, 58)]), 2.6, 1.0, 4, noline=1)
    # la bande rose d'une vieille gomme avalée, qui ondule
    a.l(courbe([(7, 50), (16, 47), (27, 53), (40, 50), (45, 52)]), 3.4, 2.2, 'B')
    a.l(courbe([(8, 56), (18, 53), (28, 59), (38, 57)]), 0.8, 0.5, 13, noline=1)
    # des mots à demi digérés, pâles dans sa chair
    for pts in ([(12, 39), (14, 36), (16, 39), (18, 37)], [(22, 43), (25, 41), (27, 44)], [(16, 14), (20, 13), (21, 15)]):
        a.l(courbe(pts), 0.55, 0.55, 4, noline=1)
    # le visage : un oeil immense, et l'autre presque effacé
    oeil(a, 17, 25, 5, sens=1)
    if Art.paupieres:
        a.l([(27, 17), (30, 18.4), (33, 17)], 0.6, 0.6, 13, face=1, noline=1)
    else:
        a.e(30, 16.6, 3, 3.2, 6, face=1).e(30.4, 17, 1.4, 1.8, 13, face=1, noline=1)
        a.p([(30.4, 12), (36, 12), (36, 17.6), (32, 16)], 5, face=1, noline=1)
    a.l(courbe([(10, 23), (16, 17.6), (23, 19)]), 0.9, 0.5, 1, face=1, noline=1)
    a.p(courbe([(14, 33), (22, 35), (30, 31), (28, 38), (21, 41), (16, 38)], 5, 1), 1, face=1, noline=1)
    a.e(22.5, 38.4, 3.6, 1.8, 9, face=1, noline=1)
    # de dos : l'échine rose et le dernier contour qui lui reste, cousu en pointillés
    for x, y, r in ((21, 12, 3.4), (17, 21, 3.8), (17, 31, 4.2), (21, 40, 3.8)):
        a.e(x, y, r, r * 0.8, 'B', back=1)
    for k in range(10):
        x, y = 30 + 5 * math.sin(k * 0.8), 12 + k * 4.6
        a.l([(x, y), (x + 0.6, y + 2.2)], 0.65, 0.65, 13, back=1, noline=1)
    a.e(30, 27, 1.4, 1.4, 15, back=1, noline=1)
    # son bord s'en va en miettes carrées
    for x, y, t, c in ((46, 25, 4, 5), (50, 19, 3.4, 5), (47, 33, 3, 6), (53, 29, 2.4, 5), (44, 40, 3.4, 5), (51, 41, 2.6, 6),
                       (55, 16, 2, 5), (57, 36, 2, 5), (51, 50, 3, 5), (58, 47, 1.6, 6), (48, 8, 2, 5), (41, 30, 2.6, 5)):  # fmt: skip
        a.p([(x, y), (x + t, y - 0.6), (x + t + 0.5, y + t - 0.6), (x + 0.5, y + t)], c)
    miettes(a, [(39, 27), (55, 23), (46, 46)], 9)
    return a


ARTS.update({'Rature': rature, 'Gommorphe': gommorphe})


# ------------------------------------------------------------ Poussiérin, Moutonoir
def meches(a, x, y, rx, ry, n, long, c, w=1.2, graine=0, **o):
    """Des mèches folles tout autour d'une boule."""
    for k in range(n):
        t = k / n * 2 * math.pi + graine
        ux, uy = math.cos(t), math.sin(t)
        L = long * (0.55 + 0.45 * ((k * 7) % 5) / 4)
        p0 = (x + ux * rx * 0.85, y + uy * ry * 0.85)
        p2 = (x + ux * (rx + L), y + uy * (ry + L))
        p1 = ((p0[0] + p2[0]) / 2 - uy * L * 0.4, (p0[1] + p2[1]) / 2 + ux * L * 0.4)
        a.l(courbe([p0, p1, p2]), w, 0.35, c, noline=1, **o)


def bouton(a, x, y, r, c=15, **o):
    a.e(x, y, r, r, c, **o)
    a.e(x, y, r * 0.66, r * 0.66, 1, noline=1, **o)
    a.e(x, y, r * 0.5, r * 0.5, c, noline=1, **o)
    for d in (-1, 1):
        point(a, x + d * r * 0.22 - 0.5, y - 0.5, 1, **o)


# Poussiérin : un mouton de poussière tapi, qui veille sur un bouton et une pièce perdus.
def poussierin():
    a = Dessin(
        '#1e1a2c #ffffff '
        '#48425c #6a6478 #8a8494 #aca6b8 '
        '#8c6c3c #c49c4c #f0d070 #fff0b0 '  # les trésors
        '#5c2c3c #9c4450 #d06870 #f0a0a0 '
        '#ffe07a'
    )
    # le dessous du meuble : un pied et la traverse, au-dessus de lui
    a.p([(2, 16), (62, 16), (62, 21), (2, 21)], 'B', tex='bois')
    a.p([(51, 21), (59, 21), (57, 34), (58.6, 48), (56, 61), (53, 61), (51.6, 48), (53, 34)], 'B', tex='bois')
    a.l([(3, 17), (61, 17)], 0.6, 0.6, 10, noline=1)
    # la boule de poussière, tapie
    meches(a, 27, 47, 17, 12, 30, 7, 4, 1.0)
    meches(a, 27, 47, 16, 11, 19, 6, 5, 0.9, 0.3)
    a.e(27, 47, 18, 13, 'A', tex='laine')
    a.e(21, 41, 8, 6, 'A', tex='laine').e(34, 42, 7, 5.6, 'A', tex='laine')
    meches(a, 26, 36, 5, 2, 9, 5, 6, 0.8, 3.3)
    for pts in ([(12, 45), (17, 52), (24, 55)], [(40, 43), (38, 53), (31, 57)], [(17, 37), (24, 34), (30, 36)]):
        a.l(courbe(pts), 0.5, 0.45, 6, noline=1)
    # la mèche en point d'interrogation
    a.l(courbe([(29, 34), (26, 28), (30, 24), (35, 27), (33, 30)]), 1.3, 0.5, 5, noline=1)
    # le visage : deux grands yeux dans l'ombre
    oeil(a, 20.5, 45, 4.2, sens=1)
    oeil(a, 33, 45, 4.2, sens=1)
    a.l(courbe([(24.5, 52), (27, 53.4), (29.5, 52)]), 0.6, 0.6, 2, face=1, noline=1)
    joues(a, 27, 50.6, 11, 13, 2.2)
    # ses trésors : le bouton, la pièce, l'épingle, la bille
    bouton(a, 42, 57, 4.6, 13)
    a.e(11, 57.6, 4.6, 3.6, 'B', tex='metal')
    a.e(11, 57.6, 2.8, 2.1, 9, noline=1)
    a.l([(10, 57.6), (12.4, 57)], 0.5, 0.5, 7, noline=1)
    a.l([(27, 60), (36, 56)], 0.55, 0.55, 2, noline=1)
    a.e(36.6, 55.6, 1.6, 1.6, 15)
    for x in (19, 36):
        a.e(x, 59, 3.2, 2, 'A')
    # de dos : une chaussette prise dans la poussière et une petite clé
    a.p(courbe([(21, 36), (29, 37), (28, 47), (35, 51), (32, 56), (25, 53), (20, 47)], 4, 1), 'C', back=1)
    for y in (39, 42):
        a.l([(21, y), (28.6, y + 0.8)], 0.8, 0.8, 10, back=1, noline=1)
    anneau(a, 38, 43, 2.8, 2.8, 1.0, 9, back=1)
    a.l([(38, 46), (39, 55)], 1.0, 1.0, 9, back=1, noline=1).l([(39, 52), (42, 52)], 0.8, 0.8, 9, back=1, noline=1)
    a.l([(38.8, 55), (41.6, 55)], 0.8, 0.8, 9, back=1, noline=1)
    for x, y in ((7, 29), (44, 27), (13, 33), (47, 39)):
        point(a, x, y, 6)
    return a


# Moutonoir : une vie de poussière et de « plus tard », montée sur échasses, qui se cache derrière un masque de mouton.
def moutonoir():
    def icone(a):
        for x, y, r in ((17, 13, 8), (25, 17, 6), (9, 15, 6), (21, 8, 5), (12, 8, 4.6)):
            a.e(x, y, r, r, 'A')
        a.l([(12, 20), (9, 31)], 0.8, 0.8, 8).l([(21, 21), (24, 31)], 0.8, 0.8, 8)
        a.b([(8, 11), (14, 9), (19, 13), (17, 22), (13, 25), (9, 21)], 'B')
        for s in (-1, 1):
            anneau(a, 13.5 + s * 7, 12, 3, 3, 1.1, 9)
        a.e(11.4, 15, 1.6, 2, 1).e(16, 15, 1.6, 2, 1)
        point(a, 11, 14, 15)
        point(a, 15.6, 14, 15)
        a.e(26, 10, 2.6, 2.6, 2)

    a = Dessin(
        '#16121e #ffffff '
        '#2c2838 #45404f #5a5568 #8a8494 '  # la nuée sombre
        '#8c6c58 #c4a080 #ecd4ac #fff2d8 '  # le carton et le bois
        '#5c2c3c #9c4450 #d06870 #f0a0a0 '
        '#ffe07a',
        icone,
    )
    # les échasses inégales qui lui font des pattes
    for pts in ([(24, 44), (21, 52), (23, 61)], [(34, 46), (37, 53), (35, 58)], [(43, 43), (50, 50), (52, 61)]):
        a.l(pts, 1.4, 1.3, 'B', tex='bois')
        a.e(pts[-1][0], pts[-1][1], 2.8, 1.8, 3)
        a.e(pts[1][0], pts[1][1], 2.0, 1.6, 13)
    # la chaussette dépareillée qui traîne en guise de queue
    a.l(courbe([(52, 33), (60, 37), (58, 45), (62, 49)]), 2.8, 2.6, 'C')
    for y, x in ((38, 59), (42, 58.6), (46, 60)):
        a.l([(x - 2.6, y), (x + 2.6, y + 0.4)], 0.6, 0.6, 2, noline=1)
    # le grand nuage
    meches(a, 36, 26, 22, 17, 28, 5, 4, 1.0)
    for x, y, r in ((36, 27, 17), (19, 32, 11), (52, 29, 10), (26, 16, 11), (42, 13, 11), (52, 19, 8), (38, 38, 11), (24, 40, 8), (49, 38, 8)):
        a.e(x, y, r, r * 0.9, 'A', tex='laine')
    # tout ce qu'il a remis à plus tard, pris dedans
    a.e(52, 20, 5.4, 5.4, 'B')
    a.e(52, 20, 3.9, 3.9, 10, noline=1)
    a.l([(52, 17.4), (52, 20), (54.2, 21)], 0.6, 0.6, 1, noline=1)
    a.p([(36, 6), (48, 3), (50, 10), (38, 13)], 10)  # la lettre jamais ouverte
    a.l([(36.4, 6.4), (43.6, 8.6), (47.8, 3.4)], 0.55, 0.55, 7, noline=1)
    a.e(43.4, 8.8, 1.4, 1.4, 12, noline=1)
    a.p([(44, 35), (53, 33), (55, 39), (46, 41)], 'C')  # le livre jamais fini
    a.l([(45, 37), (54, 35)], 0.55, 0.55, 2, noline=1)
    a.l([(48, 33.6), (50, 30)], 0.9, 0.5, 15, noline=1)
    # le masque de carton : il se veut mouton
    debut = len(a.shapes)
    for s in (-1, 1):
        cornes = [(20 + s * (8 + math.cos(t) * r), 24 - math.sin(t) * r) for t, r in
                  zip(np.linspace(2.4, -3.2, 26), np.linspace(8.6, 2.4, 26))]  # fmt: skip
        a.l(cornes, 2.8, 1.2, 'B')
    a.p(courbe([(10, 22), (14, 17), (26, 17), (30, 22), (28, 37), (24, 45), (16, 45), (12, 37)], 5, 1), 'B', tex='papier')
    for x, y in ((14, 18), (20, 15), (26, 18), (17, 17), (23, 17)):
        a.e(x, y, 4, 3.6, 2)
    for x in (15.6, 24.4):
        a.e(x, 28.6, 3.9, 4.4, 1, face=1, noline=1)
        if Art.paupieres:
            a.l([(x - 2.4, 29), (x, 30.4), (x + 2.4, 29)], 0.6, 0.6, 15, face=1, noline=1)
        else:
            a.e(x + 0.5, 29.4, 2.2, 2.6, 15, face=1, noline=1)
            a.e(x + 0.7, 29.8, 0.9, 1.6, 1, face=1, noline=1)
            point(a, x - 0.8, 27.4, 2, face=1)
    a.p([(17, 37), (23, 37), (20, 40.4)], 12, face=1)
    a.l([(20, 40), (20, 42.4)], 0.5, 0.5, 7, face=1, noline=1)
    a.l(courbe([(17, 43.4), (20, 42.4), (23, 43.4)]), 0.5, 0.5, 7, face=1, noline=1)
    a.l([(27, 21), (25, 25)], 1.2, 1.2, 11, face=1, noline=1)  # un bout de scotch
    a.l([(11, 34), (14, 36)], 0.5, 0.5, 8, face=1, noline=1)
    pencher(a, -9, 20, 30, debut=debut)
    a.p([(20, 45), (16, 51), (24, 51)], 15, face=1)  # la clochette
    a.e(20, 51.4, 1.3, 1.3, 7, face=1)
    # de dos : l'élastique du masque noué, et le reste du bric-à-brac
    a.l(courbe([(14, 26), (30, 29), (48, 27), (56, 30)]), 1.0, 1.0, 12, back=1, noline=1)
    a.l(courbe([(30, 29), (26, 36), (28, 41)]), 0.8, 0.6, 12, back=1, noline=1)
    a.l(courbe([(31, 29), (36, 36), (34, 42)]), 0.8, 0.6, 12, back=1, noline=1)
    a.e(30.6, 29, 2.2, 2.2, 13, back=1)
    a.p([(15, 33), (24, 31), (26, 40), (17, 42)], 15, back=1)  # un pense-bête
    for y in (35, 37.6):
        a.l([(17.4, y), (23.6, y - 1.4)], 0.5, 0.5, 8, back=1, noline=1)
    anneau(a, 40, 22, 5.4, 5.4, 0.9, 10, back=1)  # un cerceau oublié
    bouton(a, 44, 37, 3.6, 9, back=1)
    a.l([(10, 14), (22, 24)], 1.1, 1.1, 9, back=1).l([(22, 24), (24.4, 26.2)], 1.8, 0.5, 13, back=1)  # un crayon
    for x, y in ((6, 8), (60, 9), (4, 46), (12, 55)):
        a.e(x, y, 1.0, 1.0, 5, noline=1)
    return a


ARTS.update({'Poussiérin': poussierin, 'Moutonoir': moutonoir})
