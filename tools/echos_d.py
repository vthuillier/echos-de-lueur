"""Les Échos de pierre, les meubles, les machines et les instruments : dix-neuf corps qui n'ont rien en commun.

ARTS : {nom : fabrique d'un dessin de 64x64}, réuni par atelier.galerie().
"""

import math
import random

from atelier import *


def pointilles(a, pts, c, pas=3.0, w=0.55, **o):
    """Une couture : des petits traits le long d'une ligne brisée."""
    reste = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        d = reste
        while d < L:
            t, u = d / L, min(L, d + pas * 0.55) / L
            a.l([(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t), (x1 + (x2 - x1) * u, y1 + (y2 - y1) * u)], w, w, c,
                noline=1, **o)  # fmt: skip
            d += pas
        reste = d - L


def trait(a, pts, c, w=0.55, **o):
    a.l(pts, w, w, c, noline=1, **o)


def bouche(a, x, y, l, h=1.6, c=1, **o):
    """Un sourire."""
    trait(a, courbe([(x - l, y), (x, y + h), (x + l, y)]), c, 0.6, face=1, **o)


# ---------------------------------------------------------------- la famille des pierres
PIERRE = '#1d1430 #ffffff #4a3a52 #75626e #a8928a #dcccae '
MOUSSE = '#22462f #3b7438 #68a843 #b8de6c '


def gravillon_icone(a):
    a.b([(8, 14), (11, 9), (17, 8), (23, 11), (25, 16), (22, 22), (16, 23), (10, 21), (7, 17)], 'A')
    a.l([(17, 8), (16, 4)], 0.6, 0.6, 12, noline=1)
    a.p([(16, 4), (11, 2), (12, 5)], 'C')
    a.p([(16, 4), (18, 1), (21, 3), (19, 5)], 'C')
    for x in (12, 18):
        mur(a, x, 12, 3, 4, 2)
        mur(a, x + 1, 13, 2, 3, 1)
    mur(a, 15, 17, 3, 2, 1)
    a.p([(3, 19), (10, 20), (16, 21), (22, 20), (29, 19), (27, 27), (16, 31), (5, 27)], 'B')
    for x in range(5, 28, 3):
        mur(a, x, 22 if 9 < x < 22 else 21, 2, 1, 15)
    for x in (7, 22):
        a.e(x + 1.5, 20, 3, 2, 5)


# Gravillon : un caillou oublié au fond d'une poche, qui dépasse, ravi d'y être.
def gravillon():
    a = Dessin(PIERRE + '#232c55 #35507e #527aae #8fb0d6 ' + MOUSSE + '#ffb648', icone=gravillon_icone)
    # le fond de la poche, derrière le caillou
    a.b([(15, 33), (32, 27), (50, 33), (48, 44), (18, 44)], 7, noline=1)
    # le caillou, penché
    a.b([(18, 27), (24, 19), (35, 17), (45, 22), (49, 33), (45, 43), (32, 47), (20, 43), (16, 35)], 'A', tex='pierre')
    trait(a, [(36, 17), (39, 22), (37, 25), (42, 30), (47, 30)], 2, 0.8, clip=1)  # la veine de quartz
    trait(a, [(39, 22), (43, 22)], 6, 0.6)
    for x, y in ((22, 24), (44, 37), (26, 20)):
        a.e(x, y, 1.6, 1.1, 4, noline=1)
        a.e(x - 0.4, y - 0.7, 1.0, 0.6, 6, noline=1)
    # le brin de mousse, sa première forêt
    a.b([(22, 21), (25, 17), (30, 17), (31, 20), (26, 22)], 'C')
    trait(a, [(27, 18), (26, 12)], 12, 0.9)
    a.b([(26, 13), (20, 9), (19, 12), (23, 15)], 'C')
    a.b([(26, 12), (28, 6), (32, 7), (30, 11)], 'C')
    point(a, 22, 11, 14)
    point(a, 29, 8, 14)
    yeux(a, 32, 30, 7, r=3)
    a.e(21, 35, 2.4, 1.3, 15, noline=1, face=1, flat=1)
    a.e(43, 35, 2.4, 1.3, 15, noline=1, face=1, flat=1)
    a.b([(28, 35), (36, 35), (32, 39.5)], 1, face=1)
    a.e(32, 37.6, 1.6, 0.8, 15, noline=1, face=1)
    # la poche de jean : la forme à cinq côtés qu'on reconnaît, coins droits et pointe en bas
    a.p([(7, 38), (20, 40.5), (32, 42), (44, 40.5), (57, 38), (54, 54), (32, 63), (10, 54)], 'B', tex='tissu')
    a.p([(7, 38), (20, 40.5), (32, 42), (44, 40.5), (57, 38), (56.4, 43), (32, 47), (7.6, 43)], 10, noline=1)
    trait(a, [(7.6, 43.6), (32, 47.6), (56.4, 43.6)], 8)
    pointilles(a, [(9, 40.5), (32, 44.8), (55, 40.5)], 15)
    pointilles(a, [(11, 47), (13, 53), (32, 60.4), (51, 53), (53, 47)], 15)
    for x, y in ((10.6, 41), (53.4, 41)):
        a.e(x, y, 2.2, 2.2, 15, noline=1)
        point(a, x - 1, y - 1, 2)
    # ses deux petites mains accrochées au bord
    for x in (18, 46):
        a.e(x, 40.6, 5, 3.2, 1, face=1)
        for k in (-2.8, 0, 2.8):
            a.e(x + k, 42, 1.9, 3.2, 1, face=1)
            a.e(x + k, 41.8, 1.2, 2.5, 5, face=1, noline=1)
            point(a, x + k - 0.8, 40, 6, face=1)
    # un bouton et un fil qui pend
    a.e(42, 52, 3.4, 3.4, 'A', tex='metal', face=1)
    point(a, 40.6, 51.4, 1, face=1)
    point(a, 42.8, 51.4, 1, face=1)
    trait(a, courbe([(22, 58), (19, 62), (23, 63)]), 15, 0.55)
    trait(a, [(17, 49), (21, 55)], 10, 0.5, face=1)
    # de dos : la couture du milieu et la pièce cousue
    trait(a, [(32, 48), (32, 62)], 8, 0.8, back=1)
    a.p([(20, 47), (30, 46), (31, 56), (21, 57)], 'C', back=1, tex='tissu')
    pointilles(a, [(21, 48), (29, 47), (30, 55), (22, 56), (21, 48)], 2, back=1)
    trait(a, [(24, 25), (29, 31), (27, 38)], 4, back=1)
    return a


# Éboulis : un tas de rochers qui dévale en se retenant, et s'excuse auprès d'un tout petit arbre.
def eboulis():
    a = Dessin(PIERRE + '#3c1f2e #66382f #96603a #c99456 ' + MOUSSE + '#ffb648')
    # la pente
    a.p([(2, 50), (16, 53), (34, 57), (62, 60), (62, 63), (2, 63)], 4)
    trait(a, [(2, 50.6), (16, 53.6), (34, 57.6), (62, 60.6)], 12, 1.0)
    # la traîne de cailloux qui le suit, et la poussière
    for x, y, r in ((56, 16, 3.4), (60, 27, 2.4), (51, 8, 2.0)):
        a.b([(x - r, y), (x - r * 0.3, y - r), (x + r, y - r * 0.4), (x + r * 0.6, y + r), (x - r * 0.5, y + r * 0.8)], 'A')
    for pts in ([(48, 13), (53, 9)], [(55, 23), (61, 20)], [(56, 33), (62, 31)]):
        trait(a, pts, 6, 0.5)
    # la hanche, le gros rocher du bas, et ses deux pieds qui freinent
    a.b([(34, 37), (48, 31), (59, 40), (57, 52), (45, 55), (35, 48)], 'A', tex='pierre')
    a.b([(46, 51), (56, 51), (59, 58), (49, 59)], 'A', tex='pierre')
    # le torse, rocher penché en avant
    a.b([(20, 29), (31, 19), (46, 22), (50, 35), (40, 45), (27, 46), (19, 39)], 'A', tex='pierre')
    trait(a, [(46, 27), (41, 31), (43, 36), (39, 41)], 3, 0.7)
    a.b([(30, 46), (40, 47), (38, 57), (27, 56)], 'A', tex='pierre')
    a.b([(21, 55), (37, 54), (39, 59), (22, 60)], 'A')
    # la mousse sur l'épaule et le dos
    a.b([(31, 20), (40, 15), (48, 20), (49, 27), (44, 24), (41, 29), (37, 22), (33, 25)], 'C', tex='feuille')
    a.b([(48, 33), (55, 34), (59, 41), (54, 39), (51, 43)], 'C', tex='feuille')
    for x, y in ((37, 18), (44, 21), (55, 37)):
        point(a, x, y, 14)
    trait(a, [(44, 17), (45, 11)], 12, 0.7)
    a.b([(45, 12), (49, 9), (50, 12)], 'C')
    # la tête, penchée, toute gênée
    a.b([(10, 23), (15, 14), (25, 11), (34, 16), (35, 27), (27, 33), (15, 32)], 'A', tex='pierre')
    a.b([(13, 16), (19, 10), (28, 10), (33, 15), (27, 14), (24, 18), (21, 14), (17, 19)], 'C', tex='feuille')
    point(a, 20, 12, 14)
    yeux(a, 21, 22, 5.2, r=2.6)
    trait(a, [(12.5, 17.6), (18, 15.6)], 1, 0.6, face=1)
    trait(a, [(24, 15.6), (29.5, 17.6)], 1, 0.6, face=1)
    a.e(13.5, 27, 2.2, 1.2, 15, noline=1, face=1, flat=1)
    a.e(29.5, 27, 2.2, 1.2, 15, noline=1, face=1, flat=1)
    trait(a, courbe([(18, 29.4), (20, 28), (22, 29.4), (24, 28.2)]), 1, 0.6, face=1)
    # la goutte de gêne
    a.b([(7, 15), (9.6, 20), (7, 22), (4.6, 20)], 2, face=1)
    # la main levée pour demander pardon
    a.l([(34, 34), (27, 38), (19, 36)], 3.4, 2.8, 'A')
    a.b([(12, 31), (18, 30), (21, 37), (17, 42), (11, 39)], 'A')
    for y in (33, 36, 39):
        trait(a, [(11.5, y), (15, y + 0.6)], 3, 0.5)
    # le petit arbre qu'il évite
    a.l([(8, 53), (8, 45)], 1.5, 1.0, 'B')
    trait(a, [(8, 48), (11, 45)], 8, 0.7)
    a.b([(2, 43), (4, 37), (9, 35), (14, 39), (13, 45), (6, 47)], 'C', tex='feuille')
    a.e(7, 39, 2.2, 1.4, 14, noline=1)
    point(a, 11, 42, 15)
    # de dos : la toison de mousse et les strates
    a.b([(24, 24), (34, 19), (44, 24), (42, 30), (38, 28), (34, 34), (30, 28), (25, 31)], 'C', back=1, tex='feuille')
    for pts in ([(23, 37), (34, 40), (47, 33)], [(37, 47), (47, 44), (57, 47)]):
        trait(a, pts, 4, 0.8, back=1)
        trait(a, [(x, y + 1.6) for x, y in pts], 6, 0.5, back=1)
    a.e(30, 43, 2, 1.2, 15, noline=1, back=1)
    return a


def sapin(a, x, y, h, c=12, clair=13, **o):
    a.p([(x, y - h), (x + h * 0.38, y - h * 0.45), (x + h * 0.2, y - h * 0.45), (x + h * 0.48, y), (x - h * 0.48, y),
         (x - h * 0.2, y - h * 0.45), (x - h * 0.38, y - h * 0.45)], c, **o)  # fmt: skip
    trait(a, [(x - 0.4, y - h + 1.4), (x - h * 0.3, y - 1.2)], clair, 0.45, **o)


def maison(a, x, y, l, **o):
    a.p([(x, y - 3.5), (x + l, y - 3.5), (x + l, y + 1), (x, y + 1)], 2, **o)
    a.p([(x - 1, y - 3), (x + l / 2, y - 7), (x + l + 1, y - 3)], 15, **o)
    point(a, x + l / 2 - 0.5, y - 2, 3, **o)


def montagrave_icone(a):
    a.p([(2, 31), (4, 21), (9, 16), (22, 15), (29, 20), (30, 31)], 'A')
    a.p([(9, 18), (12, 9), (17, 1), (23, 10), (24, 17), (17, 20)], 'A')
    a.p([(12, 9), (17, 1), (23, 10), (20, 9), (18, 11), (16, 8), (14, 11)], 'B')
    for x in (15, 20):
        a.e(x, 14, 1.7, 2, 2, noline=1)
        mur(a, x, 13.6, 1, 2, 1)
    for x in (7, 13, 19, 25):
        a.e(x, 20.6, 4, 2.2, 'B')
    a.l([(27, 19), (29.6, 13), (24, 10)], 1.8, 1.4, 'A')
    for x, y in ((5, 27), (9, 30), (24, 29), (27, 31)):
        sapin(a, x, y, 6)
    mur(a, 13, 26, 4, 3, 2)
    mur(a, 13, 24, 4, 2, 15)
    mur(a, 19, 27, 3, 3, 2)
    mur(a, 19, 25, 3, 2, 15)


def mur(a, x, y, l, h, c=3, **o):
    """Un petit rectangle net."""
    a.p([(x, y), (x + l, y), (x + l, y + h), (x, y + h)], c, noline=1, **o)


# Montagrave : la montagne debout, main en visière, qui regarde l'autre versant avec son village sur l'épaule.
def montagrave():
    a = Dessin(PIERRE + '#4c5688 #8294c0 #c2d2ea #f6faff ' + MOUSSE + '#ff8a3c', icone=montagrave_icone)
    # le massif : un grand corps en pente, les épaules inégales
    a.p([(6, 62), (8, 44), (14, 34), (18, 36), (22, 24), (44, 22), (50, 32), (55, 29), (60, 44), (61, 62)], 'A', tex='pierre')
    for pts in ([(14, 35), (13, 46), (8, 56)], [(55, 30), (52, 42), (56, 52)], [(24, 40), (20, 50), (23, 61)],
                [(45, 40), (48, 50), (43, 61)]):  # fmt: skip
        trait(a, pts, 3, 0.9)
        trait(a, [(x - 1.4, y) for x, y in pts], 6, 0.5)
    # le sommet, qui est sa tête, tourné vers la droite
    a.p([(19, 31), (23, 20), (28, 16), (34, 3), (39, 11), (43, 9), (49, 22), (50, 31), (40, 38), (27, 37)], 'A', tex='pierre')
    a.p([(26, 18), (34, 3), (39, 11), (43, 9), (49, 22), (45, 20), (42, 24), (39, 17), (35, 22), (31, 16), (28, 22)],
        'B')  # fmt: skip
    trait(a, [(34, 5), (30, 13)], 2, 0.8)
    trait(a, [(43, 11), (46, 18)], 2, 0.6)
    # le regard, sous la corniche de neige
    yeux(a, 37, 26.5, 5, r=2.6)
    trait(a, [(28.5, 22.6), (34.5, 22)], 3, 1.0, face=1)
    trait(a, [(39.5, 22), (45.5, 22.6)], 3, 1.0, face=1)
    a.p([(36, 28), (39, 28), (39.6, 32), (36.4, 32)], 6, face=1, noline=1)
    bouche(a, 37.5, 34, 3, 1.4)
    # l'écharpe de nuages
    for x, y, rx, ry in ((18, 39, 8, 3.6), (27, 41, 8, 4.2), (37, 41.6, 9, 4), (47, 39, 8, 4), (55, 36, 5, 3)):
        a.e(x, y, rx, ry, 'B')
    for x, y in ((17, 37), (26, 39), (36, 39.4), (46, 37)):
        a.e(x, y, 3.4, 1.4, 10, noline=1)
    # le bras en visière
    a.l([(52, 37), (59, 27), (55, 19)], 4.2, 3.2, 'A')
    a.b([(42, 17), (51, 14), (57, 17), (56, 22), (46, 21)], 'A', tex='pierre')
    for x in (45, 48.4):
        trait(a, [(x, 17.4), (x + 0.6, 20.6)], 3, 0.5)
    sapin(a, 56.5, 26, 7)
    # la forêt, puis le village accroché au flanc
    for x, y, h in ((11, 39, 8), (16, 40, 10), (8, 48, 9), (13, 50, 8), (58, 50, 9), (53, 54, 8), (59, 60, 9)):
        sapin(a, x, y, h)
    a.p([(15, 55), (33, 52), (36, 55), (16, 59)], 'C', face=1)
    maison(a, 18, 54, 5, face=1)
    maison(a, 27, 52, 5, face=1)
    a.p([(24, 48), (26.6, 48), (26.6, 55), (24, 55)], 2, face=1)
    a.p([(23.4, 49), (25.3, 43), (27.2, 49)], 7, face=1)
    pointilles(a, [(30, 55), (38, 57), (34, 60), (40, 63)], 6, face=1)
    sapin(a, 12, 61, 8, face=1)
    sapin(a, 50, 61, 7, face=1)
    # de dos : l'autre versant, avec son torrent, son lac et son refuge
    a.l(courbe([(33, 36), (29, 44), (36, 50), (31, 56)]), 1.0, 2.4, 9, noline=1, back=1)
    trait(a, courbe([(32.6, 37), (29.4, 44), (35, 50), (31, 55)]), 10, 0.5, back=1)
    a.e(31, 58, 10, 3.4, 8, back=1)
    a.e(29, 57, 4, 1, 10, noline=1, back=1)
    for x, y, h in ((45, 54, 9), (50, 58, 10), (18, 52, 8), (41, 60, 8)):
        sapin(a, x, y, h, back=1)
    maison(a, 17, 60, 5, back=1)
    a.p([(22, 22), (34, 4), (44, 12), (40, 20), (36, 16), (32, 26), (28, 20), (24, 28)], 'B', back=1)
    # deux nuages et un oiseau autour du sommet
    a.e(10, 17, 6, 2.6, 'B')
    a.e(13, 15, 3.6, 2.6, 'B')
    trait(a, [(17, 6), (19.5, 8), (22, 6)], 1, 0.55)
    return a


# ---------------------------------------------------------------- la famille des dédales
DEDALE = '#1d1430 #ffffff #47425e #726c82 #a8a296 #e2dcc0 #0f4652 #157a7e #2ebcae #a0f2d8 #4a2c5a #7c4a80 #b4749c #e6a8b4 #ff5468'


# Méandrin : assis, le menton dans la main, pendant qu'un tout petit lui se promène dans sa tête avec une lanterne.
def meandrin():
    a = Dessin(DEDALE)
    # les jambes étalées
    a.l([(25, 54), (15, 57), (10, 58)], 3.4, 3, 'A', tex='pierre')
    a.l([(39, 54), (48, 56), (53, 59)], 3.4, 3, 'A', tex='pierre')
    for x, y in ((9, 58), (54, 59)):
        a.e(x, y, 3.8, 3.4, 'A')
        a.e(x, y + 0.4, 1.8, 1.6, 9, noline=1)
    a.b([(24, 47), (40, 47), (43, 57), (33, 61), (22, 57)], 'A', tex='pierre')
    trait(a, [(28, 57), (28, 53), (36, 53), (36, 58), (31, 58), (31, 55.6), (33.4, 55.6)], 9, 0.6, face=1)
    # la tête, penchée : un gros galet dont le dessus est un plateau de couloirs
    a.b([(9, 27), (13, 19), (31, 14), (52, 20), (55, 32), (50, 44), (38, 50), (21, 49), (11, 40)], 'A', tex='pierre')
    a.p([(12, 22), (33, 12), (54, 23), (33, 32)], 'B')
    a.p([(12, 22), (33, 32), (54, 23), (54, 25.6), (33, 35), (12, 24.6)], 3, noline=1)

    def iso(u, v):  # du plan du plateau (0 à 1) vers l'écran
        return (33 - 21 * v + 21 * u, 12.5 + 10 * v + 10.5 * u)

    for k, d in enumerate((0.09, 0.22, 0.35)):
        e = 1 - d
        m = [iso(0.5, d), iso(e, d), iso(e, e), iso(d, e), iso(d, d), iso(0.5 - 0.13, d)]
        if k == 1:
            m = [iso(0.5, e), iso(d, e), iso(d, d), iso(e, d), iso(e, e), iso(0.5 + 0.13, e)]
        trait(a, m, 7, 0.65)
    # le petit lui, debout sur le plateau, qui cherche avec sa lanterne
    a.p([(28.5, 14), (35.5, 14), (37, 23), (27, 23)], 'C')
    a.e(32, 10, 4.6, 4.4, 'A')
    point(a, 33, 9, 1)
    point(a, 35.4, 9, 1)
    trait(a, [(29, 23), (28, 25)], 3, 1.0)
    trait(a, [(35, 23), (36.6, 24.6)], 3, 1.0)
    trait(a, [(34, 16), (40, 14), (42, 12)], 4, 0.9)
    trait(a, [(42, 11), (42, 13)], 1, 0.5)
    a.e(42.4, 16, 2.8, 3.2, 15)
    point(a, 41.2, 14.6, 2)
    point(a, 34.6, 6, 2)
    # le visage, rêveur, les yeux levés vers son propre dessus
    oeil(a, 23, 38, 3.4, sens=1, iris=8)
    oeil(a, 39, 39, 3.4, sens=1, iris=8)
    trait(a, [(19, 32), (26, 33.6)], 3, 0.7, face=1)
    trait(a, [(36, 34), (43, 32.6)], 3, 0.7, face=1)
    a.e(31, 45.4, 1.5, 1.8, 1, face=1)
    for x, y in ((16.6, 43), (46, 44)):
        a.e(x, y, 2.6, 1.4, 14, noline=1, face=1, flat=1)
    # de dos : un méandre gravé
    trait(a, [(15, 44), (15, 33), (29, 33), (29, 42), (22, 42), (22, 38), (25.5, 38)], 9, 0.9, back=1)
    trait(a, [(29, 42), (34, 42), (34, 33), (48, 33), (48, 44), (40, 44), (40, 38), (44, 38)], 9, 0.9, back=1)
    # un coude posé, la main sous le menton ; l'autre main à plat
    a.l([(23, 53), (14, 54), (24, 49)], 3.2, 2.6, 'A', face=1)
    a.e(25.6, 49, 3.6, 3, 'A', face=1)
    a.l([(41, 52), (48, 53), (47, 58)], 3.2, 2.8, 'A')
    # les points de suspension de ses pensées
    for x, y, r in ((53, 13, 2.2), (57, 8, 1.7), (59, 3, 1.2)):
        a.e(x, y, r, r, 10)
    return a


def dedale(nx, ny, graine):
    """Un vrai labyrinthe de nx sur ny cases, toujours le même : les passages ouverts, et le chemin depuis l'entrée."""
    alea, vus, ouverts, pile, loin = random.Random(graine), {(3, 0)}, set(), [(3, 0)], [(3, 0)]
    while pile:
        x, y = pile[-1]
        v = [(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + i < nx and 0 <= y + j < ny]
        v = [c for c in v if c not in vus]
        if v:
            c = alea.choice(v)
            ouverts.add(frozenset((pile[-1], c)))
            vus.add(c)
            pile.append(c)
            loin = max(loin, pile[:], key=len)
        else:
            pile.pop()
    return ouverts, loin


def murs(a, x0, y0, nx, ny, ouverts, entree):
    """Les murs d'un pixel, les couloirs de trois."""
    for i in range(nx + 1):
        for j in range(ny):
            if i in (0, nx) or frozenset(((i - 1, j), (i, j))) not in ouverts:
                mur(a, x0 + i * 4, y0 + j * 4, 1, 5, face=1)
    for i in range(nx):
        for j in range(ny + 1):
            if j == 0 and i == entree:
                continue
            if j in (0, ny) or frozenset(((i, j - 1), (i, j))) not in ouverts:
                mur(a, x0 + i * 4, y0 + j * 4, 5, 1, face=1)


def labyrinthon_icone(a):
    a.p([(5, 13), (27, 13), (27, 28), (5, 28)], 'A')
    for x in (5, 22):
        a.p([(x, 27), (x + 5, 27), (x + 5, 31), (x, 31)], 'A')
    a.p([(8, 15), (24, 15), (24, 27), (8, 27)], 6, noline=1)
    for x, y, lo, h in ((8, 15, 7, 1), (17, 15, 7, 1), (8, 15, 1, 12), (23, 15, 1, 12), (8, 26, 16, 1), (11, 18, 10, 1),
                        (11, 18, 1, 6), (14, 21, 7, 1), (20, 21, 1, 3), (14, 23, 4, 1)):  # fmt: skip
        mur(a, x, y, lo, h)
    mur(a, 15, 13, 1, 5, 15)
    mur(a, 12, 17, 4, 1, 15)
    a.p([(9, 4), (23, 4), (24, 13), (8, 13)], 'A')
    for x in (9, 14, 19):
        a.p([(x, 1), (x + 4, 1), (x + 4, 5), (x, 5)], 'A')
    a.p([(11, 7), (21, 7), (21, 11), (11, 11)], 7, noline=1)
    for x in (13, 19):
        a.e(x, 9, 1.5, 1.8, 2, noline=1)
        point(a, x - 0.5, 8.6, 1)
    a.l([(27, 17), (29, 9)], 2, 1.6, 'A')
    a.e(28, 6, 2.6, 2.6, 15)


# Labyrinthon : un rempart vivant dont le ventre est un vrai labyrinthe, et le dos cache la porte de sortie.
def labyrinthon():
    a = Dessin(DEDALE, icone=labyrinthon_icone)
    # les pieds en tours
    for x in (13, 41):
        a.p([(x, 50), (x + 10, 50), (x + 11, 62), (x - 1, 62)], 'A', tex='pierre')
        trait(a, [(x, 57), (x + 10, 57)], 3, 0.5)
    # les bras : d'énormes piliers qui touchent le sol
    a.p([(2, 29), (12, 27), (13, 52), (1, 52)], 'A', tex='pierre')
    a.l([(56, 31), (60, 24), (57, 18)], 4.6, 3.4, 'A', tex='pierre')
    a.e(56, 15, 4.4, 4.4, 15)
    anneau(a, 56, 15, 3, 1.6, 0.45, 2, rot=30)
    anneau(a, 56, 15, 1.6, 3, 0.45, 13, rot=30)
    a.b([(51.5, 17), (57, 18), (62, 17), (61, 22), (53, 22)], 'A')
    trait(a, courbe([(53, 13), (49, 7), (38, 2), (30, 6), (29, 27)]), 15, 0.5, face=1)
    for x in (1,):
        a.p([(x - 0.4, 49), (x + 12.4, 49), (x + 11.6, 59), (x + 0.4, 59)], 'A', tex='pierre')
        for k in (3.5, 6.5, 9.5):
            trait(a, [(x + k, 54), (x + k, 58.6)], 3, 0.5)
    for x in (2,):
        trait(a, [(x + 1, 34), (x + 8, 34), (x + 8, 41), (x + 3, 41), (x + 3, 37.4), (x + 5, 37.4)], 9, 0.7)
    # les créneaux des épaules et leurs haies
    for x in (2, 8):
        a.p([(x, 23), (x + 5, 23), (x + 5, 30), (x, 30)], 'A')
    for x, y in ((6, 27), (11, 26), (53, 26)):
        a.e(x, y, 3.6, 2.4, 'B', tex='feuille')
    # le corps carré
    a.p([(11, 24), (53, 24), (52, 55), (12, 55)], 'A', tex='pierre')
    a.p([(15, 29), (50, 29), (50, 52), (15, 52)], 6, face=1)
    ouverts, chemin = dedale(8, 5, 12)
    murs(a, 16, 30, 8, 5, ouverts, 3)
    # le fil rouge qui entre en haut et cherche son chemin
    fil = [(30, 27)] + [(18 + i * 4 + 0.5, 32 + j * 4 + 0.5) for i, j in chemin[: len(chemin) * 3 // 4]]
    for (x1, y1), (x2, y2) in zip(fil, fil[1:]):
        mur(a, min(x1, x2) - 0.5, min(y1, y2) - 0.5, abs(x2 - x1) + 1, abs(y2 - y1) + 1, 15, face=1)
    point(a, fil[-1][0] - 0.5, fil[-1][1] - 0.5, 2, face=1)
    for x, y in ((14.5, 29), (49.5, 29), (14.5, 53), (49.5, 53)):
        a.e(x, y, 2, 2, 'B', face=1)
    # la tête : un donjon
    a.p([(19, 9), (45, 9), (47, 27), (17, 27)], 'A', tex='pierre')
    for x in (18, 25.5, 33, 40.5):
        a.p([(x, 4), (x + 5.5, 4), (x + 5.5, 10), (x, 10)], 'A')
        trait(a, [(x + 0.8, 5), (x + 4.6, 5)], 6, 0.5)
    a.p([(21, 13), (43, 13), (43.6, 22), (20.4, 22)], 7, face=1)
    yeux(a, 32, 17.5, 6.5, r=2.6)
    trait(a, [(28, 24.4), (36, 24.4)], 1, 0.6, face=1)
    a.e(32, 11, 2, 1.6, 9, face=1)
    a.b([(16, 26), (21, 23), (25, 26), (19, 30)], 'B', tex='feuille')
    a.b([(42, 9), (47, 8), (48, 15), (45, 12), (44, 17)], 'B', tex='feuille')
    point(a, 20, 25, 10)
    # de dos : la porte de sortie, entrouverte sur la lumière
    a.p([(22, 55), (22, 40), (26, 35), (32, 33), (38, 35), (42, 40), (42, 55)], 'C', back=1)
    a.p([(24.5, 55), (24.5, 41), (28, 37), (32, 36), (36, 37), (39.5, 41), (39.5, 55)], 2, back=1)
    a.p([(24.5, 55), (24.5, 41), (28, 37), (33, 38), (33, 53)], 'C', back=1, tex='bois')
    a.e(30.5, 47, 1.2, 1.2, 15, back=1)
    a.p([(33, 55), (39.5, 55), (44, 62), (30, 62)], 10, back=1, noline=1)
    a.p([(26, 27), (38, 27), (38, 32), (26, 32)], 8, back=1)
    trait(a, [(29, 29.5), (35, 29.5), (33, 28), (35, 29.5), (33, 31)], 2, 0.5, back=1)
    for y in (13, 20):
        trait(a, [(20, y), (44, y)], 3, 0.5, back=1)
    trait(a, [(28, 13), (28, 20)], 3, 0.5, back=1)
    trait(a, [(37, 20), (37, 26)], 3, 0.5, back=1)
    return a


# ---------------------------------------------------------------- le bois qui lit
BOIS = '#1d1430 #ffffff #45231f #743c25 #aa622f #d9984e #7c5a68 #c9ab94 #f2e3c2 #fffaea #1f2d6b #2f55a8 #4b8ad8 #9cd0f6 #ff6a58'


def portee(a, x0, y0, x1, y1, notes, c=12, **o):
    """Des lignes de partition, de (x0, y0) à (x1, y1), et des notes."""
    for k in range(3):
        trait(a, [(x0, y0 + k * 2.6), (x1, y1 + k * 2.6)], 8, 0.4, **o)
    for t, k in notes:
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + k * 1.3
        a.e(x, y, 1.4, 1.1, 1, noline=1, **o)
        trait(a, [(x + 1, y), (x + 1, y - 4)], 1, 0.4, **o)


# Lutrain : un petit lutin-lutrin, droit sur la pointe des pieds, sa première partition à bout de bras.
def lutrain():
    a = Dessin(BOIS)
    # le pied tourné et ses trois griffes de bois
    for pts in ([(32, 53), (25, 56), (19, 61)], [(32, 53), (39, 56), (45, 61)]):
        a.l(pts, 2.6, 2.2, 'A', tex='bois')
    a.e(19, 61, 3, 2, 'A')
    a.e(45, 61, 3, 2, 'A')
    a.l([(32, 56), (32, 61)], 2.4, 2, 'A')
    a.p([(28, 38), (36, 38), (35, 44), (37, 48), (35, 54), (29, 54), (27, 48), (29, 44)], 'A', tex='bois')
    for y in (44, 52):
        a.e(32, y, 5.4, 1.7, 'A')
    a.e(32, 48, 1.6, 1.6, 15, face=1)
    # les grandes oreilles en copeaux
    a.b([(20, 20), (11, 17), (5, 9), (13, 10), (22, 13)], 'A', tex='bois')
    a.b([(44, 20), (53, 17), (59, 9), (51, 10), (42, 13)], 'A', tex='bois')
    trait(a, [(19, 17), (9, 11)], 6, 0.7)
    trait(a, [(45, 17), (55, 11)], 6, 0.7)
    # la tête ronde comme un pommeau
    a.b([(19, 14), (25, 7), (32, 6), (40, 7), (45, 14), (44, 24), (32, 28), (20, 24)], 'A', tex='bois')
    anneau(a, 37, 10, 4, 1.6, 0.4, 4, rot=12)
    # la mèche : un diapason
    a.l([(32, 7), (32, 5)], 1.0, 1.0, 'C')
    a.l(courbe([(29.4, 0.8), (29.6, 4.2), (32, 5.4), (34.4, 4.2), (34.6, 0.8)]), 0.9, 0.9, 14, noline=1)
    yeux(a, 32, 16.5, 6, r=3, iris=12)
    bouche(a, 32, 22.6, 2.4, 1.2)
    a.e(22, 21.6, 2, 1.2, 15, noline=1, face=1, flat=1)
    a.e(42, 21.6, 2, 1.2, 15, noline=1, face=1, flat=1)
    # le cou tourné, qui monte du lutrin, et le noeud papillon
    a.p([(29, 26), (35, 26), (36, 35), (28, 35)], 'A', tex='bois')
    trait(a, [(29, 31), (35, 31)], 3, 0.5)
    a.p([(32, 28.6), (25.6, 26), (26, 32)], 'C', face=1)
    a.p([(32, 28.6), (38.4, 26), (38, 32)], 'C', face=1)
    a.e(32, 28.8, 1.8, 1.8, 15, face=1)
    # la tablette penchée et sa partition ouverte
    a.p([(14, 32), (32, 35), (50, 32), (52, 45), (32, 48), (12, 45)], 'A', face=1)
    a.p([(15.5, 31), (31.5, 34), (31.5, 45), (14, 42.4)], 'B', face=1, tex='papier')
    a.p([(32.5, 34), (48.5, 31), (50, 42.4), (32.5, 45)], 'B', face=1, tex='papier')
    portee(a, 16.5, 34, 29.5, 36.4, ((0.2, 4), (0.55, 2), (0.85, 3)), face=1)
    portee(a, 34.5, 36.4, 47.5, 34, ((0.15, 1), (0.5, 3), (0.8, 0)), face=1)
    trait(a, [(32, 34), (32, 46)], 7, 0.5, face=1)
    a.p([(39, 44), (42, 43.6), (43, 52), (41, 50), (40, 52.6)], 15, face=1)
    # les petites mains qui la tiennent bien haut
    for x, sens in ((13, 1), (51, -1)):
        a.l([(32 - 4 * sens, 39), (x, 46)], 1.8, 1.6, 'A', face=1)
        a.e(x + sens, 43.5, 3, 3.4, 'A')
        trait(a, [(x, 43), (x + sens * 3.4, 43.4)], 3, 0.45, face=1)
    # de dos : la planche du lutrin, sa rosace et les bras
    a.p([(15, 31), (32, 34), (49, 31), (51, 45), (32, 48), (13, 45)], 'A', back=1, tex='bois')
    trait(a, [(17, 34), (32, 36.6), (47, 34), (48.6, 42.6), (32, 45), (15.4, 42.6), (17, 34)], 4, 0.55, back=1)
    a.e(32, 41, 4.6, 4.2, 3, back=1, noline=1)
    for k in range(4):
        d = math.pi / 4 * k
        trait(a, [(32 - 4 * math.cos(d), 41 - 3.6 * math.sin(d)), (32 + 4 * math.cos(d), 41 + 3.6 * math.sin(d))], 6, 0.5,
              back=1)  # fmt: skip
    a.e(32, 41, 1.4, 1.4, 15, back=1)
    a.p([(19, 29.6), (27, 31), (27, 33.6), (19, 32)], 9, back=1)
    return a


def note(a, x, y, c=12, **o):
    a.e(x, y, 2.2, 1.7, c, rot=-20, **o)
    trait(a, [(x + 1.6, y), (x + 1.6, y - 7)], c, 0.6, **o)
    trait(a, [(x + 1.6, y - 7), (x + 4, y - 4.6)], c, 0.8, **o)


def pupitroll_icone(a):
    a.p([(15, 12), (29, 9), (31, 28), (17, 27)], 'A')
    a.p([(5, 17), (14, 14), (23, 19), (23, 28), (6, 28)], 'A')
    for x in (4, 23):
        a.e(x, 29, 3.4, 2.4, 'A')
    a.p([(3, 8), (1, 6), (7, 9)], 'A')
    for x in (7, 13, 18):
        mur(a, x, 1, 4, 6, 10)
        mur(a, x + 1, 3, 2, 1, 7)
    a.e(12, 11, 8, 7, 'A')
    a.e(21, 10, 3, 2, 'A')
    for x in (9, 15):
        a.e(x, 9, 1.8, 2, 2, noline=1)
        mur(a, x - 0.5, 9, 1, 2, 1)
        mur(a, x - 2, 5.6, 4, 1, 13)
    a.e(12, 15, 3.6, 2.6, 1, noline=1)
    mur(a, 10, 16, 4, 1, 15)
    a.p([(5, 19), (13, 22), (21, 19), (22, 27), (13, 30), (4, 27)], 'C')
    a.p([(6, 20), (12.6, 22.6), (12.6, 28), (6, 25.6)], 10, noline=1)
    a.p([(13.6, 22.6), (20, 20), (20.6, 25.6), (13.6, 28)], 10, noline=1)
    a.l([(23, 22), (28, 18), (28, 11)], 2, 1.2, 'A')


# Pupitroll : un grand troll-pupitre assis de travers, qui déclame son livre à pleine voix, le doigt en l'air.
def pupitroll():
    a = Dessin(BOIS, icone=pupitroll_icone)
    # le dos : un pupitre d'écolier au couvercle penché
    a.p([(30, 25), (57, 19), (62, 45), (58, 56), (34, 54)], 'A', tex='bois')
    a.p([(29, 23), (57, 16), (60, 21), (31, 28)], 'A')
    trait(a, [(31, 25), (58, 18.6)], 6, 0.7)
    for x, y in ((55, 58), (38, 57)):
        a.p([(x - 2.4, y - 5), (x + 2.4, y - 5), (x + 3, y + 5), (x - 3, y + 5)], 'A')
    # l'encrier et sa plume, posés sur le couvercle
    a.p([(48, 13), (54, 12), (55, 19), (48, 20)], 'C', tex='metal')
    a.b([(51, 13), (52, 5), (60, 1), (58, 8), (53, 11)], 'B')
    trait(a, [(51, 13), (58, 3)], 7, 0.45)
    # le ventre assis et les grosses jambes
    a.b([(14, 34), (28, 29), (44, 36), (45, 52), (32, 59), (15, 54)], 'A', tex='bois')
    a.l([(20, 51), (10, 55), (7, 58)], 4.6, 4, 'A', tex='bois')
    a.l([(38, 52), (47, 57), (52, 59)], 4.6, 4, 'A', tex='bois')
    for x, y in ((7, 59), (53, 59)):
        a.e(x, y, 5, 3.8, 'A')
        for k in (-2.6, 0, 2.6):
            a.e(x + k, y + 1.6, 1.3, 1.5, 9, noline=1)
    # la tête énorme, tournée vers son livre
    a.b([(11, 19), (17, 11), (30, 9), (39, 16), (40, 30), (33, 38), (19, 38), (11, 30)], 'A', tex='bois')
    # les oreilles
    a.b([(12, 22), (3, 15), (2, 22), (6, 28), (12, 29)], 'A')
    a.b([(39, 21), (47, 15), (48, 22), (44, 28), (39, 28)], 'A')
    trait(a, [(5, 19), (9, 25)], 3, 0.8)
    trait(a, [(45, 19), (42, 25)], 3, 0.8)
    # la tignasse : des feuilles de musique
    for pts, y0, y1 in (([(12, 14), (10, 3), (20, 1), (22, 11)], 4, 2.4), ([(21, 10), (25, 1), (34, 3), (30, 11)], 4, 5),
                        ([(30, 11), (37, 4), (43, 11), (37, 16)], 7, 10)):  # fmt: skip
        a.p(pts, 'B', tex='papier')
    for x0, y0, x1, y1 in ((12, 5, 18, 3.6), (25.6, 3.6, 31.4, 4.8), (36, 7.6, 40, 11.4)):
        for k in (0, 2.2):
            trait(a, [(x0, y0 + k), (x1, y1 + k)], 8, 0.4)
        a.e(x0 + 1.6, y0 + 1.4, 1.1, 0.9, 1, noline=1)
        a.e(x1 - 1, y1 + 1.6, 1.1, 0.9, 1, noline=1)
    # les sourcils de mousse, les yeux, le gros nez et la bouche qui déclame
    yeux(a, 24.5, 19, 6.5, r=2.8, iris=12)
    trait(a, [(13, 15.6), (17, 13.4), (22, 14.6)], 13, 1.2, face=1)
    trait(a, [(27, 14), (32, 12), (36, 15)], 13, 1.2, face=1)
    a.b([(24.5, 19), (28, 26), (26, 29.4), (21, 29), (20.4, 25)], 'A', face=1)
    a.e(22.6, 24, 1.3, 2, 6, noline=1, face=1)
    a.b([(18, 31), (25, 30), (32, 31.6), (30, 37), (23, 38.4), (19, 35)], 1, face=1)
    a.e(25, 36, 3.8, 1.8, 15, face=1, noline=1)
    a.p([(20.4, 31), (23, 31), (22, 33.6)], 2, face=1, noline=1)
    a.p([(28, 31), (30.6, 31.4), (29, 34)], 2, face=1, noline=1)
    # le bras levé, l'index bien haut : « écoutez ça »
    a.l([(39, 41), (50, 40), (54, 32)], 4.8, 4.2, 1)
    a.e(54, 30, 5.2, 4.8, 1)
    a.l([(52.6, 29), (52.6, 20)], 2.6, 2.4, 1)
    a.l([(39, 41), (50, 40), (54, 32)], 3.6, 3.0, 5, noline=1)
    a.l([(40, 40), (49, 38.6), (52.6, 33)], 1.0, 1.0, 6, noline=1)
    a.e(54, 30, 4.0, 3.6, 5)
    a.l([(52.6, 29), (52.6, 20)], 1.5, 1.3, 6, noline=1)
    for y in (29.6, 32):
        trait(a, [(53.6, y), (57, y)], 3, 0.5)
    a.p([(36, 37), (44, 36), (44, 46), (36, 46)], 'B', face=1)
    # le livre ouvert, et la main qui le tient
    a.l([(15, 39), (8, 45), (13, 49)], 3.8, 3.2, 'A', face=1)
    a.p([(8, 41), (21, 45.4), (36, 40), (37, 52), (21, 57), (7, 52)], 'C', face=1)
    a.p([(10, 40), (20.6, 44), (20.6, 54), (9, 50)], 'B', face=1, tex='papier')
    a.p([(21.6, 44), (34, 39), (35, 50), (21.6, 54)], 'B', face=1, tex='papier')
    for k in (0, 2.8, 5.6):
        trait(a, [(11.6, 43 + k), (18.6, 45.8 + k)], 7, 0.45, face=1)
        trait(a, [(23.6, 45.6 + k), (32.6, 42 + k)], 7, 0.45, face=1)
    a.e(10, 50, 3.6, 3.2, 'A', face=1)
    for k in (-1.4, 1.4):
        trait(a, [(10 + k, 49), (10 + k + 0.6, 52)], 3, 0.45, face=1)
    # sa voix, qui monte en notes
    note(a, 4, 11, 13)
    note(a, 57, 37, 13)
    note(a, 5, 37, 13, face=1)
    # de dos : le couvercle gravé d'un coeur, une partition coincée dans la charnière
    a.p([(14, 30), (46, 30), (49, 52), (11, 52)], 'A', back=1, tex='bois')
    a.p([(12, 28), (48, 28), (48, 32), (12, 32)], 'A', back=1)
    for x in (17, 43):
        a.p([(x - 2, 29), (x + 2, 29), (x + 2, 33.6), (x - 2, 33.6)], 'C', back=1, tex='metal')
    a.p([(23, 22), (37, 24), (36, 32), (22, 30)], 'B', back=1)
    portee(a, 24, 24.4, 34.6, 26, ((0.3, 3), (0.75, 1)), back=1)
    trait(a, courbe([(22, 46), (17, 41), (19.5, 37.6), (22, 40), (24.5, 37.6), (27, 41), (22, 46)]), 3, 0.7, back=1)
    trait(a, [(33, 44), (41, 39)], 3, 0.7, back=1)
    trait(a, [(36, 46), (44, 45)], 6, 0.6, back=1)
    a.e(40, 47.6, 2.4, 1.6, 12, back=1, noline=1)
    return a


# ---------------------------------------------------------------- la scorie
LAVE = '#1d1430 #ffffff #2a1e34 #43323f #63495a #8f6c74 #7c1c22 #cc3c1e #ff8424 #ffd450 #30304e #474a70 #666e98 #99a4c6 #ffef9a'


def fissure(a, pts, w=0.8, **o):
    trait(a, pts, 8, w + 0.5, **o)
    trait(a, pts, 10, w * 0.55, **o)


def flamme(a, x, y, r, h, pli=0.0, **o):
    a.b([(x - r, y), (x - r * 0.6, y - h * 0.45), (x + pli, y - h), (x + r * 0.35, y - h * 0.5), (x + r, y - h * 0.65),
         (x + r, y), (x, y + r * 0.6)], 8, **o)  # fmt: skip
    a.b([(x - r * 0.55, y), (x + pli * 0.4, y - h * 0.6), (x + r * 0.55, y), (x, y + r * 0.35)], 9, noline=1, **o)
    a.e(x, y - 0.4, r * 0.3, r * 0.34, 10, noline=1, **o)


# Scorilège : une petite scorie dont le sort vient de lui péter au nez : projeté sur le derrière, baguette fumante.
def scorilege():
    a = Dessin(LAVE)
    # les pieds en l'air
    a.l([(27, 52), (19, 55), (14, 52)], 3.2, 3, 'A', tex='pierre')
    a.e(13, 51, 4.6, 3.6, 'A', rot=-35)
    a.l([(36, 55), (44, 57), (49, 56)], 3.2, 3, 'A', tex='pierre')
    a.e(50, 55.6, 4.4, 3.8, 'A', rot=20)
    fissure(a, [(12, 50), (15, 52)], 0.6)
    # la boule de scorie, renversée vers l'arrière, hérissée de croûtes
    a.p([(13, 35), (17, 27), (22, 28), (26, 21), (34, 24), (42, 21), (44, 29), (51, 32), (48, 42), (51, 48), (41, 55),
         (28, 57), (18, 50), (19, 44)], 'A', tex='pierre')  # fmt: skip
    # le toupet en braise, qui s'envole de travers
    flamme(a, 36, 23, 5, 16, 8)
    fissure(a, [(18, 31), (22, 33), (21, 36)])
    fissure(a, [(46, 34), (43, 39), (45, 43), (42, 48)])
    fissure(a, [(27, 51), (32, 49), (35, 53)])
    fissure(a, [(24, 25), (28, 28), (32, 27)], 0.6)
    # la suie et la grimace : un oeil écarquillé, un oeil tout plissé
    oeil(a, 26.5, 35.5, 4.4, iris=9, sens=1)
    trait(a, [(37, 33), (41, 35.6), (36.6, 37)], 10, 0.8, face=1)
    trait(a, courbe([(25, 45), (28, 43.6), (31, 45.6), (34, 43.6), (37, 45)]), 10, 0.75, face=1)
    a.e(22, 42, 2.2, 1.3, 9, noline=1, face=1, flat=1)
    for x, y in ((40, 41), (42, 43), (38, 44), (20, 39)):
        point(a, x, y, 3, face=1)
    # la baguette tordue, qui a claqué au bout
    a.l([(44, 46), (52, 41)], 3, 2.4, 'A')
    a.l([(52, 40), (54, 33), (52, 29), (55, 23)], 1.3, 1.0, 'C')
    a.e(52, 40.6, 3.2, 3, 'A')
    for x, y, r in ((55, 19, 3), (58, 14, 3.6), (54, 9, 4.2), (59, 5, 2.4)):
        a.e(x, y, r, r * 0.85, 'C')
    astre(a, 49, 22, 4, 15)
    astre(a, 60, 24, 2.8, 15)
    astre(a, 47, 7, 2.4, 2)
    # la fleur qu'il a fait apparaître à la place du feu
    trait(a, [(8, 61), (8, 54)], 13, 0.7)
    for i, j in ((0, -2.6), (2.6, 0), (0, 2.6), (-2.6, 0)):
        a.e(8 + i, 51 + j, 2, 2, 2)
    a.e(8, 51, 1.6, 1.6, 10)
    # de dos : la carapace fendue en étoile
    for pts in ([(32, 38), (27, 30), (22, 28)], [(32, 38), (42, 32), (47, 33)], [(32, 38), (37, 46), (34, 54)],
                [(32, 38), (23, 43), (19, 48)]):  # fmt: skip
        fissure(a, pts, 1.0, back=1)
    a.e(32, 38, 3.4, 3.4, 9, back=1, noline=1)
    a.e(32, 38, 1.6, 1.6, 10, back=1, noline=1)
    return a


def orgue(a, x, y, l, h, **o):
    """Une colonne de basalte : un prisme à six pans."""
    a.p([(x, y), (x + l / 2, y - 2), (x + l, y), (x + l, y + h), (x, y + h)], 'C', tex='pierre', **o)
    a.p([(x, y), (x + l / 2, y - 2), (x + l, y), (x + l / 2, y + 2)], 14, **o)
    trait(a, [(x + l / 2, y + 2), (x + l / 2, y + h)], 11, 0.5, **o)


# Magmage : un vieux mage de lave refroidie, immense, drapé d'orgues de basalte, et qui commence à bouillir.
def magmage():
    a = Dessin(LAVE)
    # la cape : des colonnes de basalte en tuyaux d'orgue
    for x, y, h in ((5, 42, 19), (11, 31, 31), (18, 24, 38), (41, 22, 40), (48, 29, 33), (55, 41, 20)):
        orgue(a, x, y, 7, h)
    # la robe, fendue de coulées
    a.p([(23, 30), (43, 30), (50, 62), (16, 62)], 'A', tex='pierre')
    fissure(a, [(32, 44), (30, 50), (33, 55), (31, 62)], 1.3)
    fissure(a, [(30, 50), (25, 53), (23, 59)], 0.8)
    fissure(a, [(33, 55), (39, 57), (41, 62)], 0.8)
    # le col haut, deux plaques
    a.p([(17, 16), (28, 30), (22, 35), (15, 28)], 'C', tex='pierre')
    a.p([(49, 14), (38, 30), (44, 35), (52, 27)], 'C', tex='pierre')
    trait(a, [(18, 18), (27, 30)], 14, 0.6)
    trait(a, [(48, 16), (39, 30)], 14, 0.6)
    # le chapeau : un cratère pointu qui fume, penché
    a.p([(20, 19), (30, 3), (37, 2), (44, 17)], 'A', tex='pierre')
    a.e(33.5, 3, 4.4, 2, 9)
    a.e(33.5, 2.6, 2.4, 0.9, 10, noline=1)
    fissure(a, [(34, 5), (33, 9), (35, 11), (34, 14)], 0.7)
    for x, y, r in ((42, 5, 2.8), (47, 3, 3.4), (53, 4, 2.6)):
        a.e(x, y, r, r * 0.8, 14)
    # le visage
    a.p([(23, 17), (41, 16), (41, 28), (32, 33), (23, 28)], 'A', tex='pierre')
    a.b([(15, 19), (26, 13), (32, 15), (40, 12), (50, 17), (32, 19)], 'A')
    trait(a, [(17, 18.6), (32, 17.6), (48, 16.4)], 6, 0.6)
    for x, sens in ((27, 1), (37, -1)):
        if Art.paupieres:
            trait(a, [(x - 3, 22.6), (x + 3, 22.6)], 10, 0.6, face=1)
        else:
            a.p([(x - 3.4, 20.6 - sens), (x + 3.4, 20.6 + sens), (x + 2, 24.4), (x - 2, 24.4)], 10, face=1)
            a.e(x + sens * 0.4, 22.6, 1.1, 1.3, 1, face=1, noline=1)
        trait(a, [(x - 4.4, 19.6 - 1.8 * sens), (x + 4.4, 19.6 + 1.8 * sens)], 1, 0.9, face=1)
    # la barbe de lave qui fige en gouttes
    a.p([(24, 26.6), (32, 28.4), (40, 26.6), (39, 34), (36.4, 33), (35, 41), (32.6, 37), (30, 45), (28.6, 36), (26, 38),
         (25, 31)], 8, face=1)  # fmt: skip
    a.p([(27, 29), (37, 29), (35, 34), (33, 33), (30.4, 40), (29.6, 33)], 9, noline=1, face=1)
    a.e(32, 31, 3, 1.4, 10, noline=1, face=1)
    trait(a, [(29, 27.6), (35, 27.6)], 1, 0.7, face=1)
    # le bâton, à gauche : un noyau en fusion dans une griffe
    a.l([(10, 62), (9, 40), (10, 18)], 1.7, 1.5, 'C')
    a.l(courbe([(10, 19), (3, 15), (3, 7), (7, 4)]), 1.7, 0.7, 'A')
    a.l(courbe([(10, 19), (17, 14), (16, 7), (12, 4)]), 1.7, 0.7, 'A')
    a.e(10, 10.6, 4.6, 4.6, 8)
    a.e(10, 10.6, 3, 3, 9, noline=1)
    a.e(9, 9.6, 1.6, 1.6, 15, noline=1)
    a.l([(22, 37), (15, 39), (10, 36)], 3.6, 3, 'A', tex='pierre')
    a.e(9.6, 36, 3.6, 3.8, 'A')
    for y in (34.4, 37):
        trait(a, [(6.6, y), (12, y)], 3, 0.5)
    # la main droite, paume ouverte, où la colère prend feu
    a.l([(42, 36), (50, 42), (55, 38)], 3.6, 3, 'A', tex='pierre')
    a.e(55, 37.4, 4, 3, 'A')
    flamme(a, 55.6, 32, 4, 11, -2)
    astre(a, 49, 27, 2.2, 15)
    point(a, 61, 25, 9)
    # de dos : la grande cape d'orgues, joints incandescents
    a.p([(14, 27), (50, 27), (58, 62), (6, 62)], 'C', back=1)
    for k, (x, y) in enumerate(((13, 34), (20, 28), (27, 25), (34, 25), (41, 28), (48, 34))):
        orgue(a, x, y, 6.6, 62 - y, back=1)
    for pts in ([(19.8, 40), (19.8, 62)], [(33.8, 30), (33.8, 46), (33.8, 52)], [(47.8, 44), (47.8, 62)]):
        fissure(a, pts, 0.9, back=1)
    fissure(a, [(20, 49), (23, 51), (27, 50)], 0.6, back=1)
    a.p([(22, 14), (42, 14), (44, 24), (32, 29), (20, 24)], 'A', back=1, tex='pierre')
    fissure(a, [(32, 16), (30, 20), (33, 24)], 0.7, back=1)
    return a


# ---------------------------------------------------------------- les pierres qui pensent
ARDOISE = '#1d1430 #ffffff #2e3352 #4b5578 #78839f #b4bccb #3a5a3c #5e8a48 #93b858 #d2e08a #14586a #1f9a9a #52d8c4 #b8fbe6 #ffb8a0'


# Cailloche : une grosse caboche assise en tailleur, le menton sur le poing depuis si longtemps qu'on a niché dessus.
def cailloche():
    a = Dessin(ARDOISE)
    # les jambes croisées
    a.l([(20, 51), (32, 57), (46, 58)], 4, 3.4, 'A', tex='pierre')
    a.l([(46, 50), (33, 56), (18, 59)], 4, 3.4, 'A', tex='pierre')
    a.e(17, 59, 4.6, 3.4, 'A')
    a.e(48, 58, 4.6, 3.4, 'A')
    a.b([(24, 42), (43, 40), (47, 52), (34, 55), (22, 51)], 'A', tex='pierre')
    # la caboche : énorme, toute en bosses, penchée en arrière
    a.b([(8, 30), (12, 17), (24, 11), (40, 12), (52, 20), (54, 34), (45, 44), (28, 46), (13, 41)], 'A', tex='pierre')
    trait(a, [(46, 18), (43, 23), (47, 26), (45, 31)], 3, 0.6)
    trait(a, [(14, 22), (18, 25), (16, 28)], 3, 0.6)
    # la géode qui perce : l'idée arrive enfin
    for pts, c in (([(40, 15), (46, 3), (49, 16)], 'C'), ([(46, 18), (56, 9), (53, 22)], 'C'), ([(36, 14), (37, 7), (42, 13)], 'C')):
        a.p(pts, c, tex='cristal')
    trait(a, [(45.6, 5), (44, 13)], 2, 0.6)
    trait(a, [(54, 11), (50, 17)], 14, 0.5)
    astre(a, 56, 4, 3.4, 14)
    astre(a, 37, 3, 2, 2)
    # le nid sur le crâne, et son locataire
    a.b([(12, 14), (17, 17), (27, 15), (30, 11), (28, 18), (19, 20), (13, 18)], 'B', tex='bois')
    a.e(21, 11, 5, 4.6, 10)
    a.e(23.6, 9, 3.4, 3.2, 10)
    point(a, 24.6, 8, 1)
    a.p([(26.6, 9), (30, 10), (26.6, 11.2)], 15)
    trait(a, [(17, 11), (20, 13), (23, 12.6)], 9, 0.6)
    for x0, x1, y in ((11, 29, 15.4), (13, 27, 18)):
        trait(a, [(x0, y - 1), (x1, y + 0.6)], 8, 0.5)
    # la barbe de mousse et les sourcils
    a.b([(19, 37), (27, 35), (36, 36), (43, 34), (41, 43), (36, 41), (35, 49), (30, 45), (26, 52), (24, 43), (19, 44)],
        'B', face=1, tex='feuille')  # fmt: skip
    point(a, 27, 47, 10, face=1)
    oeil(a, 22, 27.5, 3.2, sens=-1, iris=12)
    oeil(a, 37, 26.5, 3.2, sens=-1, iris=12)
    trait(a, [(16.6, 23.4), (26, 21.6)], 8, 1.3, face=1)
    trait(a, [(33, 20.6), (42.6, 21.4)], 8, 1.3, face=1)
    trait(a, [(26, 39), (33, 38.6)], 1, 0.7, face=1)
    # le poing sous le menton, et l'escargot qui a eu le temps de monter
    a.l([(46, 49), (50, 50), (39, 45)], 3.6, 3, 'A', face=1)
    a.e(37.6, 43, 4, 3.8, 'A', face=1)
    for y in (41.4, 44):
        trait(a, [(34.6, y), (39, y + 0.4)], 3, 0.5, face=1)
    a.l([(48, 40), (55, 38)], 1.6, 1.3, 10)
    a.e(50.5, 35.6, 3.6, 3.4, 15)
    anneau(a, 50.5, 35.8, 1.8, 1.7, 0.45, 3, a_=300)
    trait(a, [(55, 38), (56.6, 34.6)], 10, 0.45)
    point(a, 56, 33.6, 1)
    # la toile d'araignée, preuve des trois siècles
    for pts in ([(53, 33), (62, 27)], [(53, 33), (62, 40)], [(58, 29.6), (57.6, 37)], [(61, 27.6), (60.6, 39)]):
        trait(a, pts, 6, 0.35, face=1)
    # de dos : la mousse dans la nuque et la géode
    a.b([(14, 35), (24, 30), (34, 33), (44, 29), (48, 37), (38, 43), (32, 39), (24, 44)], 'B', back=1, tex='feuille')
    for x, y in ((19, 36), (31, 36), (43, 34)):
        a.e(x, y, 1.4, 1.4, 15, noline=1, back=1)
        point(a, x - 0.5, y - 0.5, 2, back=1)
    a.p([(26, 24), (32, 16), (38, 24), (32, 30)], 'C', back=1, tex='cristal')
    trait(a, [(32, 18), (29, 24)], 2, 0.6, back=1)
    return a


# Monomuet : un monolithe qui lévite, où brille en creux le point d'interrogation de la question perdue.
def monomuet():
    a = Dessin(ARDOISE)
    # l'ombre et les éclats restés au sol
    a.e(33, 61, 15, 2, 3)
    for x, w, h in ((17, 4, 5), (47, 5, 4)):
        a.p([(x, 62), (x + 1, 62 - h), (x + w, 62 - h + 2), (x + w, 62)], 'A')
    # la stèle, haute et légèrement de travers
    stele = [(22, 6), (33, 1), (47, 5), (46, 30), (48, 54), (38, 57), (23, 54), (19, 30)]
    a.p(stele, 'A', tex='pierre')
    a.p([(33, 1), (47, 5), (46, 30), (48, 54), (42, 55.6), (41, 7)], 4, noline=1)
    trait(a, [(33, 2), (41, 7), (42, 55)], 6, 0.6)
    trait(a, [(22.6, 7), (32.6, 2.4)], 6, 0.7)
    # le point d'interrogation manquant
    trou = courbe([(26.6, 13), (27.6, 8.6), (32, 7.4), (36.4, 9.6), (36, 14), (31.6, 16.6), (31.4, 20)])
    a.l(trou, 2.6, 2.6, 1, face=1)
    a.l(trou, 1.4, 1.4, 14, noline=1, face=1)
    a.e(31.4, 25, 2.6, 2.4, 1, face=1)
    a.e(31.4, 25, 1.4, 1.3, 14, noline=1, face=1)
    # les yeux, mi-clos, graves
    for x, sens in ((25.6, 1), (37.4, -1)):
        if Art.paupieres:
            trait(a, [(x - 3.4, 32), (x + 3.4, 32)], 13, 0.6, face=1)
        else:
            a.p([(x - 4, 30), (x + 4, 30), (x + 2.6, 34.4), (x - 2.6, 34.4)], 1, face=1)
            a.p([(x - 2.6, 31), (x + 2.6, 31), (x + 1.6, 33.4), (x - 1.6, 33.4)], 13, face=1, noline=1)
            point(a, x - 1.4, 31, 2, face=1)
        trait(a, [(x - 4.6, 29.4 - sens * 0.6), (x + 4.6, 29.4 + sens * 0.6)], 3, 0.9, face=1)
    # les lignes de la réponse
    for y, segs in ((44.6, ((23, 27), (36, 41))), (48.2, ((24, 27), (36, 39))), (51.6, ((25, 33), (35, 42)))):
        for x0, x1 in segs:
            trait(a, [(x0, y), (x1, y)], 12, 0.8, face=1)
            trait(a, [(x0, y - 0.5), (x1 - 1, y - 0.5)], 14, 0.35, face=1)
    # « chut » : une main de pierre détachée, l'index dressé devant la bouche qu'il n'a pas
    a.l([(31.5, 44), (31.5, 35.4)], 2.6, 2.4, 1, face=1)
    a.b([(25.6, 43), (29, 40.6), (37, 41), (38.6, 45.6), (35, 49.6), (28, 49)], 1, face=1)
    a.b([(26.8, 43.4), (29.6, 41.8), (36, 42), (37.4, 45.4), (34.4, 48.4), (28.6, 47.8)], 5, face=1)
    a.l([(31.5, 43), (31.5, 35.6)], 1.5, 1.3, 6, noline=1, face=1)
    for y in (43.8, 46.2):
        trait(a, [(32.6, y), (36.6, y + 0.2)], 3, 0.5, face=1)
    trait(a, [(28, 43), (30.6, 46.6)], 6, 0.6, face=1)
    # les cailloux en orbite, et la mousse au pied
    for x, y, r in ((10, 20, 4), (55, 36, 4.6), (53, 13, 2.6), (8, 33, 2)):
        a.p([(x - r, y), (x, y - r), (x + r, y - r * 0.2), (x + r * 0.4, y + r), (x - r * 0.7, y + r * 0.7)], 'A')
        trait(a, [(x - r * 0.4, y), (x + r * 0.5, y)], 12, 0.5)
    anneau(a, 33, 28, 24, 7, 0.4, 12, de=-25, a_=40)
    anneau(a, 33, 28, 24, 7, 0.4, 12, de=140, a_=205)
    a.b([(21, 52), (27, 49), (27, 54), (33, 55), (24, 57)], 'B', tex='feuille')
    a.b([(38, 8), (47, 5), (47, 13), (44, 10), (42, 14)], 'B', tex='feuille')
    # de dos : la question, qu'il porte écrite sur l'échine sans le savoir
    for y in (33, 37, 41, 45, 49):
        x = 26 + (y * 7) % 5
        trait(a, [(23.4, y), (x, y)], 12, 0.7, back=1)
        trait(a, [(x + 3, y), (40, y)], 12, 0.7, back=1)
    trou2 = [(64 - x, y) for x, y in trou]
    a.l(trou2, 2.6, 2.6, 1, back=1)
    a.l(trou2, 1.4, 1.4, 14, noline=1, back=1)
    a.e(32.6, 25, 2.6, 2.4, 1, back=1)
    a.e(32.6, 25, 1.4, 1.3, 14, noline=1, back=1)
    return a


# ---------------------------------------------------------------- les erreurs d'affichage
BOGUE = '#1d1430 #ffffff #5c1650 #9c2674 #dc4a9c #ff98c8 #12505e #1b8c92 #36d0c0 #b0fbe4 #1c1838 #35305e #585294 #9a94d0 #ffe640'


def pave(a, x, y, t, c, **o):
    a.p([(x, y), (x + t, y), (x + t, y + t), (x, y + t)], c, **o)


def damier(a, x, y, nx, ny, t=3, c1=5, c2=1, **o):
    """La texture manquante."""
    for i in range(nx):
        for j in range(ny):
            pave(a, x + i * t, y + j * t, t, c1 if (i + j) % 2 else c2, noline=1, **o)


# Bugule : un petit cube buté, penché en avant, dont une tranche a glissé ; il repart toujours du même pied.
def bugule():
    a = Dessin(BOGUE)
    # les deux pattes de pixels, une en retard
    a.p([(20, 49), (25, 49), (24, 57), (19, 57)], 'C')
    a.p([(15, 57), (25, 57), (25, 61), (15, 61)], 'C')
    a.p([(38, 47), (43, 47), (47, 53), (42, 55)], 'C')
    a.p([(43, 52), (52, 52), (52, 56), (43, 56)], 'C')
    # le cube, en trois quarts : dessus turquoise, flanc sombre, face rose
    a.p([(11, 27), (22, 20), (51, 23), (42, 30)], 'B', tex='metal')
    a.p([(42, 30), (51, 23), (50, 44), (42, 52)], 4)
    a.p([(11, 27), (42, 30), (42, 52), (12, 49)], 'A')
    trait(a, [(11.6, 27.6), (41.6, 30.6)], 6, 0.7)
    # la tranche qui a glissé, avec ses franges de couleur
    a.p([(6, 41), (38, 43.6), (38, 47.6), (6, 45)], 5, noline=1)
    trait(a, [(6, 41), (38, 43.6)], 13, 0.6)
    trait(a, [(8, 45.4), (40, 48)], 9, 0.6)
    a.p([(42, 44), (46, 41), (46, 45), (42, 48)], 1, noline=1)
    # le flanc a perdu sa texture
    damier(a, 43, 35, 2, 3, 3, 5, 1)
    # le front têtu : les yeux froncés sous une barre d'erreur
    a.p([(14, 31), (39, 33.4), (39, 42), (15, 40)], 11, face=1)
    for x, y, sens in ((20.5, 35.8, 1), (32.5, 36.8, -1)):
        if Art.paupieres:
            trait(a, [(x - 3, y), (x + 3, y)], 15, 0.6, face=1)
        else:
            a.p([(x - 3, y - 2.6 + (sens < 0) * 2), (x + 3, y - 2.6 + (sens > 0) * 2), (x + 3, y + 3), (x - 3, y + 3)],
                15, face=1, noline=1)  # fmt: skip
            pave(a, x - 0.4 + sens * 0.6, y, 2.6, 1, noline=1, face=1)
            pave(a, x - 2, y - 0.2, 1.3, 2, noline=1, face=1)
    trait(a, [(22, 46.6), (25, 45.6), (28, 46.8), (31, 45.8)], 1, 0.7, face=1)
    # l'antenne en curseur qui clignote, et les pixels perdus
    trait(a, [(33, 22), (33, 14), (38, 10)], 1, 0.9)
    a.p([(36, 3), (47, 12), (42, 12.6), (44.6, 18), (41.6, 19), (39.4, 13.6), (36, 17)], 1)
    a.p([(37.2, 5.6), (44, 11.2), (41, 11.6), (43.4, 17), (42.2, 17.6), (39.8, 12), (37.2, 14.4)], 2, noline=1)
    for x, y, t, c in ((4, 19, 4, 15), (9, 13, 2.4, 9), (55, 31, 3.4, 5), (57, 17, 4, 'B'), (3, 51, 3, 9), (58, 47, 2.4, 15)):
        pave(a, x, y, t, c)
    # de dos : la trappe de service, ses vis, et la tranche décalée
    a.p([(16, 31), (46, 30), (46, 50), (16, 49)], 'A', back=1)
    a.p([(21, 34), (41, 33.4), (41, 46), (21, 46.6)], 'C', back=1, tex='metal')
    for x, y in ((23, 36), (39, 35.4), (23, 44.6), (39, 44)):
        a.e(x, y, 1.2, 1.2, 15, noline=1, back=1)
    for y in (38.4, 41):
        trait(a, [(26, y), (36, y)], 1, 0.6, back=1)
    a.p([(12, 40), (46, 39), (46, 42.6), (12, 43.6)], 9, noline=1, back=1)
    damier(a, 37, 46, 3, 2, 2.6, 5, 1, back=1)
    return a


def crayon(a, x0, y0, x1, y1, **o):
    """Un crayon de correcteur, la gomme en (x0, y0) et la mine en (x1, y1)."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L

    def q(t, w):
        return (x0 + ux * t - uy * w, y0 + uy * t + ux * w)

    for t0, t1, c in ((0, 5, 5), (5, 8, 13), (8, L - 6, 15)):
        a.p([q(t0, -2.8), q(t1, -2.8), q(t1, 2.8), q(t0, 2.8)], 1, **o)
        a.p([q(t0 + 0.4, -1.9), q(t1, -1.9), q(t1, 1.9), q(t0 + 0.4, 1.9)], c, noline=1, **o)
    a.p([q(L - 6, -2.8), q(L, 0), q(L - 6, 2.8)], 1, **o)
    a.p([q(L - 6, -1.8), q(L - 2, 0), q(L - 6, 1.8)], 2, noline=1, **o)


# Erratum : un grand flandrin en tranches décalées, plié de rire parce qu'un crayon essaie de le corriger.
def erratum():
    a = Dessin(BOGUE)
    # les jambes en escalier, qui se trémoussent
    a.p([(21, 45), (29, 45), (27, 53), (19, 53)], 'C')
    a.p([(16, 53), (24, 53), (24, 58), (16, 58)], 'C')
    a.p([(11, 58), (24, 58), (24, 62), (11, 62)], 'B')
    a.p([(36, 45), (44, 45), (48, 51), (40, 52)], 'C')
    a.p([(43, 51), (50, 51), (48, 58), (41, 58)], 'C')
    a.p([(41, 57), (54, 57), (54, 61), (41, 61)], 'B')
    # les fantômes de couleur, de part et d'autre
    a.p([(15, 30), (42, 30), (42, 46), (15, 46)], 9, noline=1)
    a.p([(21, 34), (48, 34), (48, 47), (21, 47)], 15, noline=1)
    a.e(42.5, 10, 15, 9, 9, noline=1)
    a.e(29.5, 18, 15, 9, 15, noline=1)
    # le bassin, le torse glissé à gauche, la tête glissée à droite
    a.p([(20, 40), (45, 40), (43, 47), (22, 47)], 'C')
    a.p([(17, 27), (43, 27), (44, 40), (18, 40)], 'A', tex='tissu')
    moitie = [(16 * math.cos(t), 12.5 * math.sin(t)) for t in (math.pi * k / 16 for k in range(17))]
    a.p([(39 + x, 14 - y) for x, y in moitie], 'A')
    a.p([(33 + x, 14.6 + y) for x, y in moitie], 'A')
    trait(a, [(23, 14.3), (55, 14.3)], 9, 0.6)
    trait(a, [(17, 15.4), (49, 15.4)], 15, 0.5)
    damier(a, 46, 6, 2, 2, 3, 6, 11)
    for x, y in ((24, 26), (45, 25), (30, 25.6)):
        pave(a, x, y, 2.4, 'B')
    # le visage qui éclate de rire, sa moitié haute partie à droite
    a.e(38, 10.5, 12, 4.8, 11, face=1, noline=1)
    a.e(34, 19, 11, 5, 11, face=1, noline=1)
    for x in (33, 44):
        trait(a, [(x - 3.2, 12.4), (x, 9), (x + 3.2, 12.4)], 2 if not Art.paupieres else 9, 1.0, face=1)
    a.p([(27, 16.6), (42, 16.6), (39.6, 22.6), (30, 22.6)], 2, face=1)
    a.p([(31, 20.4), (39, 20.4), (37.6, 22.6), (32, 22.6)], 5, noline=1, face=1)
    for x in (24, 45):
        pave(a, x - 1.4, 17, 2.8, 5, noline=1, face=1)
    # les marques du correcteur : biffure, et « à insérer »
    trait(a, [(19, 36), (41, 31)], 15, 1.0, face=1)
    trait(a, [(24, 40), (28, 35), (32, 40)], 2, 0.7, face=1)
    # les bras en morceaux qui se tiennent le ventre
    for x, y in ((12, 29), (8, 33), (11, 38), (16, 40)):
        pave(a, x, y, 5, 'B')
    for x, y in ((43, 29), (48, 31), (50, 36)):
        pave(a, x, y, 5, 'B')
    pave(a, 17.6, 38, 6, 'A', face=1)
    # le crayon rouge qui le chatouille sous l'aisselle
    crayon(a, 62, 27, 43, 39, face=1)
    for pts in ([(40, 36), (37, 34)], [(40, 42), (37, 44)], [(56, 40), (60, 43)]):
        trait(a, pts, 2, 0.6, face=1)
    # les pixels qui sautent de joie
    for x, y, t, c in ((6, 12, 4, 'B'), (12, 5, 2.6, 15), (58, 45, 3.4, 5), (4, 49, 3, 9), (13, 17, 2.4, 5)):
        pave(a, x, y, t, c)
    # de dos : la grille, et un grand « stet » au milieu de la biffure
    for x in (30, 36, 42):
        trait(a, [(x + 2, 4), (x + 2, 13)], 12, 0.45, back=1)
        trait(a, [(x - 2, 16), (x - 2, 25)], 12, 0.45, back=1)
    trait(a, [(27, 9), (51, 9)], 12, 0.45, back=1)
    trait(a, [(21, 20), (45, 20)], 12, 0.45, back=1)
    damier(a, 37.4, 15, 2, 2, 3, 5, 1, back=1)
    trait(a, [(22, 31), (39, 36)], 15, 0.9, back=1)
    trait(a, [(22, 36), (39, 31)], 15, 0.9, back=1)
    trait(a, [(24, 43), (40, 43)], 9, 0.8, back=1)
    return a


# ---------------------------------------------------------------- les boussoles
LAITON = '#1d1430 #ffffff #6b3f1f #a86a24 #dca238 #ffe38a #6e5a74 #c4ac94 #f4e4c0 #fffaea #1c2457 #2f428c #4a6cc0 #94bcf0 #ee3c48'


# Boussolin : une petite boussole de poche inquiète, couvercle ouvert, qui marche de travers en se rongeant la question.
def boussolin():
    a = Dessin(LAITON)
    # les jambes qui hésitent : un pied posé, un pied en l'air
    a.l([(27, 52), (25, 59)], 1.8, 1.6, 'A')
    a.e(22.6, 60.4, 4.6, 2.6, 'C')
    a.l([(40, 52), (47, 55), (48, 51)], 1.8, 1.6, 'A')
    a.e(50.6, 50, 4.4, 2.6, 'C', rot=-30)
    # le couvercle ouvert, rejeté en arrière comme une capuche, avec sa carte griffonnée
    a.e(44, 22, 15, 17, 'A', rot=28, tex='metal')
    a.e(43, 23, 11.6, 13.6, 'B', rot=28, tex='papier')
    for pts in ([(42, 13), (48, 17), (45, 21), (52, 24)], [(48, 29), (53, 30)]):
        pointilles(a, pts, 11, pas=2.6)
    trait(a, [(50.6, 14), (54, 18)], 15, 0.7)
    trait(a, [(54, 14), (50.6, 18)], 15, 0.7)
    a.e(47.6, 36.6, 3.4, 3, 'A')
    # le boîtier penché, l'anneau et la charnière
    anneau(a, 11.5, 24.5, 3.6, 3.6, 1.0, 5)
    a.e(29, 39, 18, 17.6, 'A', tex='metal')
    a.e(28.6, 39.4, 14.6, 14.4, 'B')
    anneau(a, 28.6, 39.4, 14.4, 14.2, 0.45, 3)
    for k in range(16):
        d = math.pi / 8 * k
        trait(a, [(28.6 + 11.6 * math.cos(d), 39.4 + 11.4 * math.sin(d)), (28.6 + 13 * math.cos(d), 39.4 + 12.8 * math.sin(d))],
              3 if k % 4 else 11, 0.45, face=1)  # fmt: skip
    # le N, qui le travaille
    trait(a, [(14.6, 45), (14.6, 40), (18, 45), (18, 40)], 12, 0.55, face=1)
    # l'aiguille : une houppette rouge qui file obstinément au nord, hors du verre
    a.p([(24.6, 31), (26, 8), (31.6, 31)], 1)
    a.p([(26, 29), (26.4, 12), (30, 29)], 15, noline=1)
    trait(a, [(27, 27), (26.6, 16)], 2, 0.4)
    a.p([(25, 47), (31, 47), (29, 54)], 12, face=1)
    a.e(28.2, 31, 2.6, 2.4, 'A')
    # le regard de travers et la mine inquiète
    oeil(a, 23, 39, 3.2, sens=1, iris=12)
    oeil(a, 35, 39, 3.2, sens=1, iris=12)
    trait(a, [(18.6, 35.4), (25, 32.6)], 1, 0.7, face=1)
    trait(a, [(33, 32.6), (39.4, 35.4)], 1, 0.7, face=1)
    trait(a, courbe([(25, 46.6), (27, 45), (29, 46.8), (31, 45.2), (33, 46.4)]), 1, 0.6, face=1)
    a.b([(8.4, 30), (11, 35), (8.4, 37), (6, 35)], 14)
    point(a, 7.4, 33.6, 2)
    # les petits bras qui se tordent
    a.l([(13, 44), (10, 51), (19, 52)], 1.8, 1.6, 'A', face=1)
    a.l([(44, 44), (42, 52), (33, 53)], 1.8, 1.6, 'A', face=1)
    a.e(21, 52, 3, 2.6, 'A', face=1)
    a.e(31, 53, 3, 2.6, 'A', face=1)
    # de dos : le couvercle de laiton gravé d'une rose des vents
    a.e(31, 37, 18, 18, 'A', back=1, tex='metal')
    anneau(a, 31, 37, 14, 14, 0.55, 3, back=1)
    for k in range(4):
        d = math.pi / 2 * k
        u, v = math.cos(d), math.sin(d)
        a.p([(31 + 13 * u, 37 + 13 * v), (31 - 3 * v, 37 + 3 * u), (31, 37), (31 + 3 * v, 37 - 3 * u)], 6, back=1)
    astre(a, 31, 37, 7, 3, 0.25, back=1)
    a.p([(31, 24), (34, 34), (28, 34)], 15, back=1)
    a.e(31, 37, 2.6, 2.6, 'A', back=1)
    return a


# Nordacle : l'oracle qui flotte, drapé de cartes anciennes, un seul oeil immense dont la pupille est l'aiguille.
def nordacle():
    a = Dessin(LAITON)
    cx, cy = 31, 22
    # la rose des vents, qui lui fait une auréole penchée
    for k in range(8):
        d = math.pi / 4 * k + 0.16
        L, w = (26, 5) if k % 2 == 0 else (19, 3.6)
        u, v = math.cos(d), math.sin(d)
        bout = (cx + L * u, cy + L * v * 0.9)
        a.p([bout, (cx + 9 * u - w * v, cy + 9 * v + w * u), (cx, cy)], 5)
        a.p([bout, (cx + 9 * u + w * v, cy + 9 * v - w * u), (cx, cy)], 4)
    anneau(a, cx, cy, 20, 18, 0.6, 6, rot=9)
    # la cape : un parchemin déchiré qui s'effile et ondule, sans pieds
    a.b([(21, 33), (31, 30), (42, 33), (52, 44), (57, 54), (49, 52), (48, 61), (41, 55), (38, 62), (32, 55), (23, 59),
         (22, 52), (10, 56), (13, 46)], 'B', tex='papier')  # fmt: skip
    a.p([(31, 34), (42, 33), (52, 44), (57, 54), (49, 52), (45, 45)], 8, noline=1)
    pointilles(a, [(16, 50), (22, 45), (28, 49), (34, 45), (38, 51), (47, 47)], 11, pas=3.2)
    for x, y in ((47, 47), (44, 56)):
        trait(a, [(x - 2, y - 2), (x + 2, y + 2)], 15, 0.7)
        trait(a, [(x + 2, y - 2), (x - 2, y + 2)], 15, 0.7)
    for pts in ([(14, 52), (19, 53), (24, 55)], [(26, 58), (30, 54), (27, 52)]):
        trait(a, pts, 13, 0.6)
    a.p([(16, 46), (19.4, 40.6), (22.8, 46)], 7)
    a.p([(20, 46), (23.2, 42), (26, 46)], 7)
    # la capuche bleu nuit
    a.b([(16, 24), (20, 12), (29, 5), (39, 2), (37, 8), (45, 15), (47, 27), (41, 38), (31, 41), (21, 36)], 'C', tex='tissu')
    a.e(39.6, 2.6, 2.2, 2.2, 15)
    trait(a, courbe([(19, 30), (20, 16), (31, 8), (42, 17), (43, 30)]), 5, 0.7, face=1)
    # l'oeil unique, et l'aiguille qui est son regard
    a.e(cx, cy + 2, 12.4, 11.4, 1, face=1)
    a.e(cx, cy + 2, 11, 10, 'A', face=1)
    if Art.paupieres:
        trait(a, courbe([(21, 24), (31, 29), (41, 24)]), 1, 1.0, face=1)
        for x, y in ((24, 27), (31, 29.4), (38, 27)):
            trait(a, [(x, y), (x + (x - 31) * 0.2, y + 3)], 1, 0.6, face=1)
    else:
        a.b([(21.6, 24), (31, 16), (40.4, 24), (31, 32)], 2, face=1)
        a.e(cx, cy + 2, 6.6, 7.4, 13, face=1, noline=1)
        a.e(cx, cy + 2, 4.6, 5.6, 11, face=1, noline=1)
        a.p([(31, 14.6), (34, 24), (28, 24)], 15, face=1)
        a.p([(28, 24), (34, 24), (31, 33.4)], 10, face=1)
        a.e(cx, cy + 2, 1.6, 1.6, 1, face=1, noline=1)
        point(a, 27.4, 20.4, 2, face=1)
        point(a, 28.4, 20.4, 2, face=1)
    # deux mains détachées qui devinent, et le petit caillou que tu cherchais
    for x, y, s in ((9, 37, 1), (53, 33, -1)):
        a.e(x, y, 4, 3.6, 'A')
        for k in (-2.6, 0, 2.6):
            a.l([(x + k * s, y - 2), (x + k * s * 1.5, y - 6.4)], 1.1, 0.9, 'A')
    astre(a, 9, 25, 3.4, 14)
    astre(a, 55, 22, 2.4, 2)
    astre(a, 5, 46, 2, 15)
    # de dos : la capuche retombante et la grande carte du monde
    a.b([(14, 36), (31, 31), (48, 36), (55, 54), (46, 51), (40, 60), (31, 54), (22, 60), (16, 51), (7, 54)], 'B',
        back=1, tex='papier')  # fmt: skip
    for pts in ([(18, 42), (24, 40), (27, 44), (23, 48), (18, 46), (18, 42)], [(36, 45), (43, 42), (46, 48), (40, 51), (36, 45)]):
        a.p(pts, 14, back=1)
        trait(a, pts, 11, 0.5, back=1)
    pointilles(a, [(25, 45), (31, 50), (37, 46)], 15, pas=3, back=1)
    a.b([(18, 18), (31, 8), (44, 18), (42, 32), (31, 43), (20, 32)], 'C', back=1, tex='tissu')
    astre(a, 31, 23, 7, 5, 0.25, back=1)
    point(a, 30.5, 22.5, 2, back=1)
    return a


# ---------------------------------------------------------------- le compteur de sable
SABLE = '#1d1430 #ffffff #7a2c24 #b4522c #e4813a #ffbc68 #806050 #c8a070 #ecd096 #fff0c4 #155462 #248c96 #4cc8c0 #c0f4e4 #ff5a5a'


# Calculot : un crabe au boulier sur le dos, qui lève un seul grain de sable devant son oeil et tire la langue.
def calculot():
    a = Dessin(SABLE)
    # le tas de sable déjà compté, et la marée qui revient tout effacer
    a.b([(2, 62), (9, 55), (16, 58), (22, 62)], 'B', tex='pierre')
    a.b([(34, 62), (44, 59), (52, 61), (58, 55), (63, 58), (63, 63), (34, 63)], 'C', tex='eau')
    trait(a, courbe([(44, 59.4), (51, 61), (56, 56.4), (60, 55)]), 2, 0.7)
    for x, y in ((55, 50), (61, 49), (49, 56)):
        a.e(x, y, 1.3, 1.3, 14)
    # les pattes pointues
    for pts in ([(20, 49), (11, 49), (8, 57)], [(22, 52), (16, 55), (16, 61)], [(42, 50), (51, 47), (56, 53)],
                [(40, 52), (47, 54), (49, 61)]):  # fmt: skip
        a.l(pts, 2.2, 1.0, 'A')
    # le boulier qu'il porte sur le dos, de travers
    a.p([(24, 10), (56, 5), (60, 36), (28, 41)], 'B', tex='bois')
    a.p([(27.6, 13.4), (53, 9.4), (56.4, 33), (31, 37)], 3)
    for k, perles in enumerate(((0.06, 0.2, 0.34, 0.82), (0.08, 0.6, 0.74, 0.88), (0.12, 0.26, 0.66), (0.1, 0.56, 0.7, 0.9))):
        x0, y0, x1, y1 = 28.4 + k * 0.8, 17 + k * 5.4, 53.6 + k * 0.8, 13 + k * 5.4
        trait(a, [(x0, y0), (x1, y1)], 9, 0.45)
        for t in perles:
            a.e(x0 + (x1 - x0) * t + 1, y0 + (y1 - y0) * t, 2, 2.4, 15 if k % 2 == 0 else 13)
            point(a, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 1.6, 2)
    # la carapace large, ses bâtons de comptage et son ventre clair
    a.b([(14, 41), (22, 33), (36, 33), (46, 40), (44, 52), (32, 57), (19, 53)], 'A', tex='pierre')
    a.b([(19, 49), (31, 51), (42, 48), (37, 55), (25, 55)], 'B')
    for k in range(4):
        trait(a, [(36 + k * 2.2, 40.5), (35.4 + k * 2.2, 45.5)], 10, 0.5)
    trait(a, [(34.4, 44.4), (44, 41.4)], 10, 0.5)
    # les yeux au bout de leurs tiges : l'un énorme d'attention, l'autre plissé
    a.l([(21, 37), (18, 27)], 2.2, 1.8, 'A')
    a.l([(31, 36), (32, 28)], 2.2, 1.8, 'A')
    a.e(18, 24, 6, 6.2, 'A')
    a.e(33, 26, 4.6, 4.8, 'A')
    oeil(a, 18, 24, 3.6, sens=-1, iris=12)
    a.e(33, 26.4, 3.8, 3, 2, face=1)
    a.b([(29, 23), (37, 23), (37.4, 26.4), (28.6, 25.4)], 5, face=1)
    trait(a, [(29, 25.6), (37, 26.4)], 1, 0.7, face=1)
    a.e(33.4, 27.8, 1.4, 1.4, 1, face=1, noline=1)
    trait(a, [(29, 21.6), (37, 22.6)], 3, 0.8, face=1)
    bouche(a, 27, 44, 4, 2)
    a.e(30, 46.4, 2.2, 1.8, 15, face=1)
    # la grosse pince qui tient LE grain, sous l'oeil
    a.l([(17, 47), (8, 45), (8, 39)], 3, 2.6, 'A')
    a.b([(2, 37), (3, 29), (7, 27), (7, 33), (10, 35), (14, 31), (14, 39), (9, 43)], 'A', tex='pierre')
    a.e(9, 30.6, 2.4, 2.4, 10)
    point(a, 8, 29.4, 2)
    astre(a, 12, 27, 2.4, 2)
    # la petite pince, qui fait avancer une perle
    a.l([(43, 47), (52, 42)], 2.6, 2.2, 'A', face=1)
    a.b([(49, 40), (52, 34), (55, 39), (58, 36), (57, 43), (52, 45)], 'A', face=1)
    # de dos : l'envers du boulier, sa planchette et ses comptes à la craie
    a.p([(20, 8), (54, 9), (50, 40), (19, 39)], 'B', back=1, tex='bois')
    trait(a, [(23, 11.6), (50.6, 12.4), (47.4, 36.6), (22, 35.8), (23, 11.6)], 7, 0.7, back=1)
    for i, (x, y) in enumerate(((26, 16), (37, 16.4), (26, 26), (37, 26.4))):
        for k in range(4 if i < 3 else 2):
            trait(a, [(x + k * 2, y), (x + k * 2 - 0.4, y + 6)], 2, 0.45, back=1)
        if i < 3:
            trait(a, [(x - 1.4, y + 4.6), (x + 7.4, y + 1.4)], 2, 0.45, back=1)
    for x, y in ((21.6, 10), (52, 11), (20.6, 37.6), (48.6, 38.6)):
        a.e(x, y, 1.6, 1.6, 'A', back=1)
    return a


# ---------------------------------------------------------------- le miroir complaisant
MIROIR = '#1d1430 #ffffff #35204e #573378 #8456a8 #bc90d8 #3c6890 #7cb0d0 #bce4f0 #eefcff #8a3468 #cc4c92 #ff84bc #ffc8e0 #ffd450'


def sourire(a, x, y, w, **o):
    """Le même sourire d'accord sur chaque vantail."""
    for sens in (-1, 1):
        cx = x + sens * w * 0.5
        haut = y - 8 if Art.paupieres else y - 11  # il « cligne » : ses yeux rieurs se plissent à plat
        trait(a, courbe([(cx - w * 0.26, y - 8), (cx, haut), (cx + w * 0.26, y - 8)]), 3, 0.8, **o)
    a.b([(x - w, y - 1), (x, y + 1), (x + w, y - 1), (x + w * 0.5, y + 6), (x - w * 0.5, y + 6)], 1, **o)
    a.p([(x - w * 0.72, y + 0.4), (x + w * 0.72, y + 0.4), (x + w * 0.55, y + 2.4), (x - w * 0.55, y + 2.4)], 2, noline=1, **o)
    a.e(x, y + 4.6, w * 0.34, 1.2, 13, noline=1, **o)


# Ouiroir : un miroir à trois vantaux qui sourit trois fois ; il est d'accord avec lui-même avant tout le monde.
def ouiroir():
    a = Dessin(MIROIR)
    # les pieds en griffes et le socle
    for x, s in ((16, -1), (48, 1)):
        a.l([(x, 54), (x + s * 3, 58), (x + s * 6, 61)], 2.6, 1.6, 'A')
    # les deux vantaux, tournés vers le centre
    for m in (lambda p: p, lambda p: [(64 - x, y) for x, y in p]):
        a.p(m([(2, 17), (8, 12), (17, 16), (17, 55), (2, 49)]), 'A', tex='bois')
        a.p(m([(4.6, 19), (8.6, 16), (14.6, 18.6), (14.6, 51), (4.6, 46.6)]), 'B')
        a.p(m([(4.6, 30), (14.6, 21), (14.6, 26), (4.6, 36)]), 10, noline=1)
    # le vantail du milieu, haut et cintré, incliné en courbette
    a.b([(16, 20), (22, 9), (32, 6), (42, 9), (48, 20), (48, 40), (47, 56), (32, 58), (17, 56), (16, 40)], 'A', tex='bois')
    a.b([(20, 22), (24, 13), (32, 10), (40, 13), (44, 22), (44, 40), (43, 52), (32, 54), (21, 52), (20, 40)], 'B')
    a.p([(21, 36), (41, 14), (43, 19), (21, 42)], 10, noline=1)
    a.p([(30, 52), (43, 38), (43, 42), (34, 52.4)], 10, noline=1)
    # le fronton : un noeud rose et sa pierre
    a.b([(31, 6), (21, 1), (19, 7), (24, 10)], 'C')
    a.b([(33, 6), (43, 1), (45, 7), (40, 10)], 'C')
    a.e(32, 6.4, 3.6, 3.6, 15)
    point(a, 30.6, 5, 2)
    # le grand sourire du milieu et les deux échos sur les côtés
    sourire(a, 32, 34, 9, face=1)
    for x, o in ((23.4, 0), (40.6, 0)):
        a.e(x, 33, 2.4, 1.4, 13, noline=1, face=1, flat=1)
    for x in (9.6, 54.4):
        for dx in (-2.4, 2.4):
            trait(a, [(x + dx - 1.6, 30), (x + dx, 28.4), (x + dx + 1.6, 30)], 3, 0.6, face=1)
        a.b([(x - 4, 36), (x, 37), (x + 4, 36), (x + 2, 40), (x - 2, 40)], 1, face=1)
        trait(a, [(x - 2.4, 37), (x + 2.4, 37)], 2, 0.6, face=1)
    # les deux pouces levés, au bout de bras qui sortent du cadre
    for x, k in ((10, -1), (54, 1)):
        a.l([(32 + k * 14, 46), (x - k * 2, 56), (x, 52)], 2.4, 2.2, 'A', face=1)
        a.b([(x - 6, 46), (x + 6, 46), (x + 6, 55), (x - 6, 55)], 1, face=1)
        a.l([(x - k * 2.4, 47), (x - k * 2.4, 39.6)], 3.0, 2.8, 1, face=1)
        a.b([(x - 4.8, 47), (x + 4.8, 47), (x + 4.8, 54), (x - 4.8, 54)], 13, face=1)
        a.l([(x - k * 2.4, 48), (x - k * 2.4, 40)], 1.9, 1.6, 13, noline=1, face=1)
        a.l([(x - k * 2.8, 46), (x - k * 2.8, 40)], 0.6, 0.6, 14, noline=1, face=1)
        for y in (49.6, 52):
            trait(a, [(x - 4, y), (x + 4, y)], 11, 0.45, face=1)
    # les « oui oui » qui scintillent
    astre(a, 57, 7, 3.6, 15)
    astre(a, 7, 6, 2.6, 2)
    astre(a, 39, 16, 2.8, 2, face=1)
    # de dos : le bois peint, les charnières et l'étiquette qu'il n'a jamais lue
    a.b([(20, 22), (24, 13), (32, 10), (40, 13), (44, 22), (44, 40), (43, 52), (32, 54), (21, 52), (20, 40)], 'A', back=1,
        tex='bois')  # fmt: skip
    trait(a, [(23, 24), (32, 15), (41, 24), (41, 48), (23, 48), (23, 24)], 6, 0.7, back=1)
    a.p([(25, 29), (39, 28), (40, 40), (26, 41)], 9, back=1)
    trait(a, courbe([(28, 33), (32, 37), (37, 32)]), 3, 0.8, back=1)
    trait(a, [(29, 31), (29, 32)], 3, 0.8, back=1)
    trait(a, [(35, 30.6), (35, 31.6)], 3, 0.8, back=1)
    for x in (16.6, 47.4):
        for y in (25, 46):
            a.p([(x - 1.6, y - 3), (x + 1.6, y - 3), (x + 1.6, y + 3), (x - 1.6, y + 3)], 15, back=1)
    for x in (9.6, 54.4):
        trait(a, [(x - 4, 22), (x + 4, 44)], 6, 0.6, back=1)
        trait(a, [(x + 4, 22), (x - 4, 44)], 6, 0.6, back=1)
    return a


# ---------------------------------------------------------------- le monsieur qui bat la mesure
MESURE = '#1d1430 #ffffff #3e1c24 #6c2e2a #a04a30 #d27c44 #6e5668 #c4a48c #f0dcb4 #fff6dc #1e2048 #303670 #4c5aa4 #94a4e0 #ffc83c'


# Métronhomme : un monsieur en pyramide, moustachu, les yeux clos sur sa mesure, le balancier penché et le pied qui bat.
def metronhomme():
    a = Dessin(MESURE)
    # les souliers vernis : l'un posé, l'autre levé qui bat
    a.l([(24, 52), (22, 58)], 2.4, 2.2, 'C')
    a.e(19, 60, 6, 2.8, 'C')
    a.l([(41, 52), (46, 55)], 2.4, 2.2, 'C')
    a.e(49.6, 53.6, 5.6, 2.8, 'C', rot=-30)
    point(a, 17, 58.6, 2)
    trait(a, [(48, 59), (53, 61)], 1, 0.5)
    trait(a, [(54, 56), (58, 57)], 1, 0.5)
    # la caisse en pyramide, un flanc dans l'ombre
    a.p([(26, 10), (38, 10), (50, 54), (14, 54)], 'A', tex='bois')
    a.p([(38, 10), (42, 12), (54, 51), (50, 54)], 3)
    a.p([(26, 10), (38, 10), (42, 8), (30, 8)], 'A')
    trait(a, [(26.4, 11), (15, 52.6)], 6, 0.6)
    # la plaque graduée
    a.p([(28, 13), (36, 13), (39, 33), (25, 33)], 9, face=1)
    for y in (16, 19.4, 22.8, 26.2, 29.6):
        trait(a, [(29, y), (31.4, y)], 3, 0.4, face=1)
        trait(a, [(33, y), (35, y)], 3, 0.4, face=1)
    # le balancier, tout penché, avec son poids
    a.l([(32, 33), (49, 2)], 1.4, 1.2, 1, face=1)
    a.l([(32, 33), (49, 2)], 0.6, 0.5, 9, noline=1, face=1)
    a.p([(40.4, 9), (49.4, 14), (46, 19.6), (39.6, 16)], 15, face=1)
    trait(a, [(41.4, 11), (48, 14.6)], 2, 0.45, face=1)
    a.e(32, 33, 2.4, 2.4, 15, face=1)
    anneau(a, 32, 33, 33, 33, 0.45, 2, de=-84, a_=-66, face=1)
    anneau(a, 32, 33, 29, 29, 0.45, 2, de=-116, a_=-100, face=1)
    # le chapeau melon, de travers
    a.b([(20, 11), (22, 3), (30, 1), (35, 4), (35, 10)], 'C')
    a.l([(16, 13), (37, 8)], 1.8, 1.8, 'C')
    trait(a, [(22.6, 9.4), (33.6, 7)], 15, 0.9)
    # les yeux clos de mélomane (il les ouvre d'un cran quand il ne savoure pas), la moustache en guidon
    a.b([(20, 33), (31, 31), (42, 33), (45, 41), (40, 49), (31, 50), (22, 49), (17, 41)], 9, face=1)
    for x, sens in ((24, -1), (38, 1)):
        a.e(x, 37.6, 4.4, 3.6, 10, face=1, noline=1)
        trait(a, courbe([(x - 3, 37), (x, 39.4 if Art.paupieres else 34.8), (x + 3, 37)]), 1, 0.8, face=1)
        trait(a, [(x - 4, 33 - sens * 0.8), (x + 4, 33 + sens * 0.8)], 3, 0.9, face=1)
    for x in (20, 42):
        a.e(x, 42, 2, 1.2, 8, noline=1, face=1, flat=1)
    a.b([(31, 42), (24, 41), (19, 43), (16, 39), (16, 46), (23, 47.6), (31, 45)], 3, face=1)
    a.b([(31, 42), (38, 41), (43, 43), (46, 39), (46, 46), (39, 47.6), (31, 45)], 3, face=1)
    trait(a, courbe([(20, 45), (26, 43.6), (30, 44)]), 5, 0.5, face=1)
    trait(a, courbe([(42, 45), (36, 43.6), (32, 44)]), 5, 0.5, face=1)
    a.e(31, 42, 2.4, 2, 'A', face=1)
    # le col cassé et le noeud papillon
    a.p([(31, 51), (24, 47.6), (24, 54.4)], 'C', face=1)
    a.p([(31, 51), (38, 47.6), (38, 54.4)], 'C', face=1)
    a.e(31, 51, 2.2, 2.2, 15, face=1)
    # les gants blancs : une main sur le coeur, l'autre avec la baguette
    a.l([(16, 42), (6, 39), (8, 31)], 2.2, 2, 'C')
    a.e(8.4, 29, 3.6, 3.6, 'B')
    trait(a, [(8, 28), (2, 15)], 2, 0.7)
    a.l([(48, 44), (53, 50), (43, 50)], 2.2, 2, 'C', face=1)
    a.e(41.6, 49.6, 3.4, 3, 'B', face=1)
    # les notes muettes du silence gênant
    for x in (52, 56, 60):
        a.e(x, 28, 1.3, 1.3, 2)
    # de dos : la queue-de-pie et la grosse clé de remontage
    a.p([(20, 32), (44, 32), (50, 54), (38, 54), (32, 44), (26, 54), (14, 54)], 'C', back=1, tex='tissu')
    trait(a, [(32, 30), (32, 44)], 11, 0.7, back=1)
    for x in (28, 36):
        a.e(x, 43, 1.6, 1.6, 15, back=1)
    a.e(32, 23, 2.6, 2.6, 'B', back=1)
    for x in (25, 39):
        a.e(x, 23, 5.4, 4.4, 15, back=1)
        a.e(x, 23, 2.2, 1.8, 3, back=1)
    a.l([(32, 33), (15, 2)], 1.4, 1.2, 1, back=1)
    a.l([(32, 33), (15, 2)], 0.6, 0.5, 9, noline=1, back=1)
    a.p([(23.6, 9), (14.6, 14), (18, 19.6), (24.4, 16)], 15, back=1)
    return a


# ---------------------------------------------------------------- le gardien du secret
OR = '#1d1430 #ffffff #7a4418 #b47418 #eab028 #ffe470 #4c5478 #8690b0 #c4ccdc #f6f8ff #8a2c1c #d0481c #ff8024 #ffb850 #5ad0d8'


# Cadenard : un canard-cadenas tout rond, l'aile sur le bec et le regard en coin : il ne dira rien, il ne sait plus quoi.
def cadenard():
    a = Dessin(OR)
    # les pattes palmées, en canard
    for x, s in ((23, -1), (40, 1)):
        a.l([(x, 53), (x + s, 58)], 2, 2, 'C')
        a.p([(x + s - 2, 56.6), (x + s + 2, 56.6), (x + s + 7, 62), (x + s + 3, 60.6), (x + s, 62.4), (x + s - 3, 60.6),
             (x + s - 6, 62)], 'C')  # fmt: skip
    # l'anse d'acier : son cou de cadenas, un peu entrouvert
    a.l(courbe([(19, 30), (17, 14), (24, 4), (36, 4), (43, 12), (43, 21)]), 3.6, 3.6, 'B', tex='metal')
    trait(a, courbe([(17.6, 24), (17.6, 13), (24, 5.6), (34, 4.6)]), 10, 0.7)
    a.p([(39, 20), (47, 20), (47, 23), (39, 23)], 'B')
    # la clé en guise de queue : il ne peut pas l'atteindre
    a.l([(48, 45), (56, 36)], 1.6, 1.6, 'B')
    anneau(a, 58, 32.6, 3.8, 3.8, 1.4, 9)
    a.l([(52, 40), (55.4, 43.4)], 1.1, 1.1, 8)
    # le corps : un gros cadenas bombé, la queue retroussée
    a.b([(12, 34), (20, 25), (36, 24), (47, 29), (53, 26), (51, 39), (48, 50), (38, 56), (22, 55), (13, 47)], 'A',
        tex='metal')  # fmt: skip
    trait(a, courbe([(14, 36), (21, 28), (34, 26.6), (44, 29.4)]), 6, 0.8)
    for x, y in ((17, 49), (45, 49), (46, 33)):
        a.e(x, y, 1.6, 1.6, 'A')
        point(a, x - 1, y - 1, 2)
    # le trou de serrure sur le ventre
    a.e(29, 48, 3.2, 3.2, 1, face=1)
    a.p([(27.6, 49), (30.4, 49), (32, 54), (26, 54)], 1, face=1)
    point(a, 28.4, 46.6, 6, face=1)
    # le regard en coin sous des paupières lourdes
    for x in (22, 37):
        oeil(a, x, 34, 3.6, sens=1, iris=15)
        if not Art.paupieres:
            a.p([(x - 5, 28.6), (x + 5, 28.6), (x + 5, 32), (x - 5, 33)], 5, face=1, noline=1)
            trait(a, [(x - 4.8, 33), (x + 4.8, 31.8)], 1, 0.7, face=1)
    # le bec large, cousu d'un silence
    a.b([(21, 40), (29, 37), (37, 40), (43, 41.6), (34, 45.4), (24, 45)], 'C', face=1)
    trait(a, courbe([(22, 42), (30, 43), (38, 41.4)]), 11, 0.6, face=1)
    point(a, 27, 38.8, 11, face=1)
    point(a, 31, 38.8, 11, face=1)
    # l'aile repliée devant le bec : « chut » ; ses rémiges barrent la moitié du bec
    aile = [(53, 43), (47, 52), (37, 51), (30, 46), (26.6, 39.6), (31, 39), (31.4, 36.6), (36, 38.6), (37.6, 36), (43, 39.4),
            (50, 39)]  # fmt: skip
    a.p([(x + (x - 40) * 0.08, y + (y - 44) * 0.14) for x, y in aile], 1, face=1)
    a.p(aile, 5, face=1)
    a.p([(29, 41), (38, 41), (50, 40.6), (46, 44), (34, 45)], 6, face=1, noline=1)
    for pts in ([(31, 41.6), (37, 45), (47, 45)], [(33, 45.4), (39, 48.4), (46, 48)], [(31.6, 38.6), (36, 42)]):
        trait(a, pts, 3, 0.6, face=1)
    a.b([(14, 40), (11, 47), (16, 51), (19, 46)], 'A', face=1)
    # de dos : les deux ailes croisées sur la plaque du secret
    a.p([(22, 31), (42, 31), (42, 43), (22, 43)], 6, back=1)
    for y in (34.6, 39):
        x = 25
        for lo in (3, 5, 2):
            trait(a, [(x, y), (x + lo, y)], 3, 0.7, back=1)
            x += lo + 2
    for x, y in ((23.6, 32.6), (40.4, 32.6), (23.6, 41.4), (40.4, 41.4)):
        point(a, x - 0.5, y - 0.5, 2, back=1)
    a.b([(13, 36), (22, 46), (36, 51), (26, 54), (15, 47)], 'A', back=1, tex='plume')
    a.b([(51, 36), (42, 46), (28, 51), (38, 54), (49, 47)], 'A', back=1, tex='plume')
    return a


ARTS = {
    'Gravillon': gravillon,
    'Éboulis': eboulis,
    'Montagrave': montagrave,
    'Méandrin': meandrin,
    'Labyrinthon': labyrinthon,
    'Lutrain': lutrain,
    'Pupitroll': pupitroll,
    'Scorilège': scorilege,
    'Magmage': magmage,
    'Cailloche': cailloche,
    'Monomuet': monomuet,
    'Bugule': bugule,
    'Erratum': erratum,
    'Boussolin': boussolin,
    'Nordacle': nordacle,
    'Calculot': calculot,
    'Ouiroir': ouiroir,
    'Métronhomme': metronhomme,
    'Cadenard': cadenard,
}
