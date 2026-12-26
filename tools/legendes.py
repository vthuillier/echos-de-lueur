"""Les six Premiers Mots : de grandes figures, dessinées à part des autres Échos.

Chacun remplit presque tout son carré de 64 pixels, a sa silhouette à lui, sa palette de quinze couleurs choisies
une à une, et une icône de 32 pixels dessinée exprès (réduire le grand dessin n'en laisserait qu'une tache).

ARTS : {nom : fabrique d'un Art de 64x64}, lu par tools/bestiaire.py.
"""

import math

import numpy as np

from pix import Art, hexc


class Mot(Art):
    """Un Art dont l'icône est un autre dessin, de 32 pixels, avec les mêmes couleurs."""

    def __init__(s, couleurs, icone):
        super().__init__('#000', '#000', '#000')
        # 1 contour, 2 blanc, 3-6, 7-10 et 11-14 trois rampes du sombre au clair, 15 la lumière
        s.pal = [(255, 0, 255)] + [hexc(c) for c in couleurs.split()]
        assert len(s.pal) == 16
        s.icone = icone

    def render(s, back=False, zoom=1.0, ox=0, oy=0):
        if zoom >= 1:
            return super().render(back, zoom, ox, oy)
        petit = Art('#000', '#000', '#000', w=32, h=32)
        petit.pal = s.pal
        s.icone(petit)
        im = np.zeros((64, 64), np.uint8)
        im[16:48, 16:48] = petit.render()
        return im


def courbe(pts, n=6):
    """Une courbe douce par les points donnés, ouverte."""
    q = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(q) - 2):
        a, b, d, e = (np.array(q[i + k], float) for k in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, n)[:-1]:
            out.append(
                tuple(
                    0.5
                    * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t**3)
                )
            )
    return out + [tuple(pts[-1])]


def astre(a, x, y, r, c=15, k=0.32, **o):
    """une étoile à quatre branches"""
    a.p([(x, y - r), (x + r * k, y - r * k), (x + r, y), (x + r * k, y + r * k), (x, y + r), (x - r * k, y + r * k),
         (x - r, y), (x - r * k, y - r * k)], c, noline=1, **o)  # fmt: skip


def point(a, x, y, c, **o):
    """un seul pixel"""
    a.p([(x, y), (x + 1.02, y), (x + 1.02, y + 1.02), (x, y + 1.02)], c, noline=1, **o)


def anneau(a, x, y, rx, ry, e, c, de=0, a_=360, rot=0, **o):
    """un arc d'ellipse"""
    r = math.radians(rot)
    pts = []
    for d in np.linspace(math.radians(de), math.radians(a_), 40):
        u, v = rx * math.cos(d), ry * math.sin(d)
        pts.append((x + u * math.cos(r) - v * math.sin(r), y + u * math.sin(r) + v * math.cos(r)))
    a.l(pts, e, e, c, noline=1, **o)


def pareil(a, f):
    """dessine deux fois, en miroir : f reçoit la fonction qui retourne une liste de points"""
    f(lambda p: p)
    f(lambda p: [(64 - x, y) for x, y in p])


# ---------------------------------------------------------------- Axiarque, la Raison : « Pourquoi »
# Un grand cerf taillé comme un solide, dont les bois sont des compas qui relient des étoiles.
def axiarque():
    a = Mot(
        '#141030 #ffffff '
        '#1d2560 #2f459c #4a70d0 #86b4f4 '  # la robe : bleu d'encre
        '#7a6a86 #b9a8a8 #e8dcc4 #fff8e4 '  # le poitrail : ivoire
        '#7c3e24 #c07a24 #f0b838 #ffe684 '  # les bois et les sabots : laiton
        '#7ff4ff',
        axiarque_icone,
    )

    def bois(m):
        # le grand bras du compas, qui monte et s'ouvre
        a.l(m([(27, 17), (19, 14), (13, 9), (11, 2)]), 1.9, 0.8, 'C', noline=1)
        a.l(m([(19, 14), (10, 16), (3, 12), (2, 5)]), 1.5, 0.7, 'C', noline=1)
        a.l(m([(13, 9), (17, 5), (19, 1)]), 1.0, 0.5, 'C', noline=1)
        a.l(m([(10, 16), (6, 21), (2, 22)]), 1.0, 0.5, 'C', noline=1)
        # les constellations qu'il mesure
        a.l(m([(2, 4), (11, 1.6), (19, 1)]), 0.45, 0.45, 9, noline=1)
        a.l(m([(2, 5), (2, 22)]), 0.45, 0.45, 9, noline=1)

    pareil(a, bois)
    for x, y, r in ((11, 2, 2.8), (2.5, 4.5, 2.4), (19, 1.5, 1.8), (2.5, 22, 1.8)):
        astre(a, x, y, r, 15)
        astre(a, 64 - x, y, r, 15)
    # l'astrolabe, derrière la tête
    anneau(a, 32, 13, 10.5, 10.5, 0.7, 13)
    anneau(a, 32, 13, 7, 10.5, 0.5, 12, rot=0)
    astre(a, 32, 4.5, 4.2, 15, 0.22)
    astre(a, 32, 4.5, 2.0, 2, 0.3)

    # la queue : un panache qui se relève, achevé par une étoile
    a.l(courbe([(52, 36), (59, 33), (61, 27), (58, 23)]), 3.2, 1.0, 'B')
    astre(a, 58, 22, 3.2, 15)
    # les jambes du fond, plus sombres
    a.p([(39, 43), (44, 43), (42, 52), (44, 61), (40, 61), (38, 52)], 4)
    a.p([(39.5, 59), (44.5, 59), (45.5, 63), (38.5, 63)], 'C')
    a.p([(49, 39), (58, 40), (60, 47), (55, 53), (58, 61), (52, 61), (49, 53), (52, 47)], 3)
    a.p([(52, 59), (58, 59), (60, 63), (51, 63)], 11)
    # le corps, de trois quarts : le flanc part vers la droite, taillé en facettes
    a.p([(18, 34), (29, 31), (46, 33), (56, 34), (59, 41), (52, 48), (42, 46), (30, 49), (19, 46)], 'A')
    a.p([(29, 31), (46, 33), (56, 34), (50, 38), (36, 38)], 5, noline=1)
    a.p([(36, 38), (50, 38), (59, 41), (52, 48), (45, 42)], 3, noline=1)
    a.p([(30, 49), (42, 46), (45, 42), (36, 45)], 3, noline=1)
    a.l([(36, 38), (50, 38), (45, 43), (36, 38)], 0.45, 0.45, 9, noline=1)  # la constellation du flanc
    for x, y in ((36, 38), (50, 38), (45, 43)):
        astre(a, x, y, 2.0, 15, 0.3)
    # la jambe droite, plantée comme un trait de règle
    a.p([(18, 42), (27, 44), (25, 53), (24.5, 60), (19.5, 60), (20, 52)], 'A')
    a.p([(20, 46), (22, 46), (21.6, 59), (20, 59)], 6, noline=1)
    a.p([(19.5, 58), (24.5, 58), (26, 63), (18, 63)], 'C')
    a.l([(19, 55.5), (25, 55.5)], 0.7, 0.7, 15, noline=1)
    # la jambe levée, pliée : il réfléchit avant de la poser
    a.p([(29, 43), (37, 44), (38, 52), (34, 55), (31.5, 51), (32, 49)], 'A')
    a.p([(33, 50), (37.5, 51), (33, 58), (29, 56)], 'A')
    a.p([(29, 54.5), (34, 57), (31, 61), (26, 59.5)], 'C')
    a.l([(31, 53.5), (35, 55.5)], 0.7, 0.7, 15, noline=1)
    # le cou dressé
    a.p([(26, 23), (38, 23), (37, 32), (40, 40), (30, 46), (19, 40), (25, 31)], 'A')
    a.p([(26, 23), (30, 26), (27, 34), (20, 39), (25, 31)], 5, noline=1)
    # le plastron : des plaques d'ivoire en pointes, et le prisme du coeur
    a.p([(20, 33), (30, 37), (40, 31), (39, 40), (34, 40), (30, 49), (26, 40), (21, 41)], 'B')
    a.p([(30, 37), (40, 31), (39, 40), (34, 40), (30, 49)], 8)
    a.p([(20, 33), (30, 37), (30, 40), (21, 37)], 10, noline=1)
    a.p([(30, 37), (40, 31), (39.5, 35), (30, 40)], 9, noline=1)
    a.p([(30, 37.5), (34, 43), (30, 49.5), (26, 43)], 1)
    a.p([(30, 39), (32.6, 43), (30, 48), (27.4, 43)], 15, noline=1)
    a.p([(30, 39), (30, 43.5), (27.4, 43)], 2, noline=1)
    # la crête : des lames de laiton en éventail le long de l'encolure, comme des aiguilles de boussole
    for x0, y0, x1, y1 in ((37, 25, 47, 21), (37, 29, 50, 28), (38, 34, 48, 36)):
        a.p([(x0 - 1, y0 - 1.5), (x1, y1), (x0, y0 + 3.5)], 'C')
    # la tête : un masque taillé, large au front, fin au museau
    pareil(a, lambda m: a.p(m([(16.5, 14), (25, 18), (26, 23.5), (20.5, 20.5)]), 'A'))  # oreilles
    a.p([(18.5, 15.5), (24, 19), (23.5, 21)], 9, noline=1)
    a.p([(45.5, 15.5), (40, 19), (40.5, 21)], 8, noline=1)
    a.p([(26, 13), (32, 10.5), (38, 13), (43, 20), (39, 26), (35.5, 33.5), (32, 35), (28.5, 33.5), (25, 26), (21, 20)], 'A')
    a.p([(26, 13), (32, 10.5), (32, 20), (22, 20)], 5, face=1, noline=1)
    a.p([(32, 10.5), (38, 13), (42, 20), (32, 20)], 4, face=1, noline=1)
    a.p([(32, 21), (35, 25), (34, 29), (32, 31), (30, 29), (29, 25)], 'B', face=1)  # le chanfrein d'ivoire
    a.p([(32, 21), (35, 25), (34, 29), (32, 31)], 8, face=1, noline=1)
    a.p([(32, 12), (34.6, 16), (32, 21.5), (29.4, 16)], 1, face=1)  # la gemme du front
    a.p([(32, 13.4), (33.6, 16), (32, 20), (30.4, 16)], 15, face=1, noline=1)
    a.p([(32, 13.4), (32, 16.5), (30.4, 16)], 2, face=1, noline=1)
    pareil(
        a,
        lambda m: a.p(m([(23, 20), (31, 23.5), (29.5, 27), (25, 25.5)]), 1, face=1),
    )
    for x0, sens in ((0, 1), (64, -1)):
        a.p([(x0 + sens * u, v) for u, v in ((24.6, 21.6), (30, 24), (28.8, 25.8), (26, 24.6))], 3 if Art.paupieres else 15, face=1, noline=1)
        if not Art.paupieres:
            point(a, x0 + sens * 27.6 - (sens < 0), 23.4, 2, face=1)
    a.p([(29.8, 31.6), (34.2, 31.6), (32, 34.4)], 1, face=1, noline=1)
    # de dos : la crinière de plaques et la ligne des vertèbres
    a.p([(26, 14), (32, 11), (38, 14), (40, 22), (36, 28), (28, 28), (24, 22)], 'A', back=1)
    for y, w, c in ((24, 5, 'B'), (31, 4.4, 'B'), (38, 3.8, 'B'), (44, 3, 'B')):
        a.p([(32, y - 5), (32 + w, y + 1), (32, y + 4), (32 - w, y + 1)], c, back=1)
    for y in (24, 31, 38):
        astre(a, 32, y, 2.2, 15, back=1)
    a.p([(29, 46), (35, 46), (32, 57)], 'C', back=1)
    return a


def axiarque_icone(a):
    def bois(m):
        a.l([(x, y) for x, y in m([(13, 9), (8, 6), (6, 1)])], 1.1, 0.7, 13)
        a.l(m([(9, 7), (3, 8), (1, 4)]), 0.9, 0.6, 13)

    f = lambda g: (g(lambda p: p), g(lambda p: [(32 - x, y) for x, y in p]))
    f(bois)
    astre(a, 6.5, 2, 2.2, 15)
    astre(a, 25.5, 2, 2.2, 15)
    a.p([(7, 19), (11, 15), (21, 15), (25, 19), (23, 25), (9, 25)], 'A')
    f(lambda m: a.p(m([(10, 22), (14, 23), (13.5, 30), (10.5, 30)]), 'A'))
    f(lambda m: a.p(m([(10, 29), (14, 29), (14.5, 32), (9.5, 32)]), 'C'))
    a.p([(11, 17), (16, 19), (21, 17), (20, 22), (16, 27), (12, 22)], 'B')
    astre(a, 16, 22, 2.4, 15, 0.4)
    a.p([(12, 7), (16, 6), (20, 7), (22, 11), (18, 16), (17, 19), (15, 19), (14, 16), (10, 11)], 'A')
    f(lambda m: a.p(m([(8, 8), (12, 9), (12, 11)]), 'A'))
    a.p([(15, 11), (17, 11), (17, 17), (15, 17)], 9)
    f(lambda m: a.p(m([(11.5, 11), (15, 11.5), (15, 13), (13, 13)]), 15, noline=1))
    astre(a, 16, 8.5, 2, 15, 0.45)


# ---------------------------------------------------------------- Tourmalice, le Chaos : « Et si »
# Un dragon enroulé sur la toupie du monde. Rien n'y va par paires : une aile de verre, une aile de ruban,
# deux yeux qui ne sont pas d'accord, et des morceaux de tout qui tournent autour.
def bloc(a, x, y, r, rot, clair, moyen, sombre):
    """un morceau du monde qui flotte : un petit cube vu de biais"""
    c, s = math.cos(math.radians(rot)) * r, math.sin(math.radians(rot)) * r
    h = [(x - c, y - s), (x + s, y - c), (x + c, y + s), (x - s, y + c)]
    a.p(h, 1)
    a.p([h[0], h[1], (x, y)], clair, noline=1)
    a.p([h[1], h[2], (x, y)], moyen, noline=1)
    a.p([h[0], (x, y), h[2], h[3]], sombre, noline=1)


def tourmalice():
    a = Mot(
        '#1c0c2e #ffffff '
        '#56124e #a41f66 #e0447a #ff8f96 '  # les écailles : framboise
        '#8a5a7c #d89c8c #ffd8a8 #fff2d6 '  # le ventre et les cornes : crème
        '#14405e #14788a #2cc0ac #a4f4cc '  # le verre et le ruban : turquoise
        '#ffe63c',
        tourmalice_icone,
    )
    # l'aile de gauche : des éclats de verre qui ne se touchent pas
    a.p([(23, 33), (2, 6), (14, 14)], 12)
    a.p([(23, 33), (2, 6), (9, 17)], 13, noline=1)
    a.p([(22, 35), (1, 23), (13, 26)], 12)
    a.p([(22, 35), (1, 23), (9, 29)], 14, noline=1)
    a.p([(22, 37), (3, 39), (14, 33)], 11)
    a.p([(20, 28), (12, 2), (22, 14)], 12)
    a.p([(20, 28), (12, 2), (17, 16)], 14, noline=1)
    # l'aile de droite : un ruban qui n'en finit pas de se demander
    r = courbe([(38, 34), (48, 27), (59, 23), (61, 13), (54, 7), (48, 12), (52, 17), (56, 15)], 10)
    a.l(r, 5.2, 0.9, 'C')
    a.l(r[:36], 1.6, 0.6, 14, noline=1)
    a.l(courbe([(39, 39), (50, 36), (60, 38), (62, 31)]), 3, 0.6, 'C')
    # la queue, qui passe derrière la toupie et ressort avec sa foudre
    a.l(courbe([(37, 41), (50, 47), (55, 56), (49, 61), (43, 57)]), 5, 1.4, 'A')
    a.p([(46, 56), (40, 49), (42.5, 56), (36, 55), (44, 61)], 15)
    # la toupie : un cône à bandes, sur sa pointe
    a.p([(13, 45), (51, 45), (46, 51), (32, 63), (18, 51)], 'B')
    a.p([(15, 47), (49, 47), (46, 51), (18, 51)], 'C')
    a.p([(22.5, 54.5), (41.5, 54.5), (37, 58.5), (27, 58.5)], 'A')
    for x in (19, 28, 37):
        a.p([(x, 47), (x + 5, 47), (x + 2, 51), (x - 3, 51)], 1, noline=1)
        a.p([(x + 1, 47), (x + 4, 47), (x + 1, 51), (x - 2, 51)], 15, noline=1)
    a.p([(41, 51), (46, 51), (32, 63)], 8, noline=1)
    a.p([(29, 60.5), (35, 60.5), (32, 63)], 1, noline=1)
    a.e(32, 45, 19, 5.2, 'B')
    a.e(32, 44.4, 14.5, 3.4, 10, noline=1)
    anneau(a, 32, 45, 23, 7.5, 0.55, 2, de=12, a_=78)  # elle tourne
    anneau(a, 32, 45, 23, 7.5, 0.55, 2, de=112, a_=165)
    anneau(a, 32, 56, 15, 4, 0.45, 14, de=20, a_=160)
    # la tige de la toupie, et le corps qui s'y enroule en lacet : chaque boucle passe devant la précédente
    a.p([(29, 30), (35, 30), (35, 44), (29, 44)], 'C')
    boucles = (
        ([(36, 45), (46, 43), (48, 39), (43, 36)], 4.0, 3.8),
        ([(43, 36), (30, 41), (19, 42), (15, 37), (20, 33)], 3.8, 3.6),
        ([(20, 33), (32, 32), (42, 28), (41, 23), (31, 20)], 3.6, 4.8),
    )
    for k, (pts, w0, w1) in enumerate(boucles):
        c = courbe(pts, 8)
        a.l(c, w0, w1, 'A')
        a.l([(x, y + 1.6) for x, y in c[1:-4]], 1.4, 1.4, 'B', noline=1)
        for x, y in c[5:-6:5]:
            a.l([(x - 0.6, y + 0.6), (x + 0.8, y + 2.8)], 0.45, 0.45, 8, noline=1)
    for x, y in ((46.5, 36), (16.5, 34), (41, 24)):  # les épines, à chaque coude
        a.p([(x - 2.6, y + 1.5), (x + 0.6, y - 5), (x + 2.4, y + 2)], 15)
    # les cornes en éclair, jamais pareilles
    a.p([(20, 13), (13, 9), (17, 8), (9, 1), (22, 6), (20, 7.5), (27, 11)], 'B')
    a.p([(36, 10), (41, 2), (41, 5), (50, 1), (45, 8), (48, 8), (40, 15)], 15)
    # la tête, penchée
    a.p([(17, 15), (24, 9), (36, 9), (43, 15), (42, 23), (33, 26), (18, 25), (13, 21)], 'A')
    a.p([(24, 9), (36, 9), (42, 14), (30, 14), (19, 15)], 5, noline=1)
    a.p([(19, 15), (24, 9), (30, 8), (26, 13)], 6, noline=1)
    # la gueule, ouverte d'un côté : il rit
    a.p([(14, 21.5), (24, 22), (37, 20), (34, 27.5), (25, 30), (17, 27)], 1, face=1)
    a.p([(20, 26), (27, 25), (31, 27), (25, 29.4), (20.5, 28)], 4, face=1, noline=1)
    for x, y, h in ((16.5, 21.6, 3.4), (21, 22.2, 2.4), (30, 21.4, 2.6), (34.5, 20.4, 3.6)):
        a.p([(x - 1.3, y), (x + 1.3, y - 0.2), (x + 0.3, y + h)], 2, face=1, noline=1)
    for x, y in ((21, 28.6), (29, 27.8)):
        a.p([(x - 1.2, y + 0.4), (x + 1.2, y), (x, y - 2.6)], 2, face=1, noline=1)
    a.l([(17, 26), (25, 30.4), (34, 27.5), (38, 21)], 1.3, 1.3, 'B', face=1)  # la mâchoire
    point(a, 15.5, 18.5, 1, face=1)
    point(a, 18.5, 18, 1, face=1)
    # les yeux : un grand rond, un petit en fente
    if Art.paupieres:
        a.l([(19, 17), (23, 19), (27, 17)], 0.8, 0.8, 1, face=1, noline=1)
        a.l([(33, 15.5), (36, 17), (39, 15)], 0.8, 0.8, 1, face=1, noline=1)
    else:
        a.e(23, 16.5, 4.6, 4.2, 1, face=1).e(23, 16.5, 3.5, 3.1, 15, face=1, noline=1)
        a.e(23.6, 16.8, 1.1, 2.3, 1, face=1, noline=1).e(21.6, 15, 0.9, 0.9, 2, face=1, noline=1)
        a.p([(31.5, 16), (37, 12.6), (40.5, 15), (35.5, 18)], 1, face=1)
        a.p([(33, 15.7), (36.8, 13.6), (39, 15.2), (35.5, 17)], 13, face=1, noline=1)
        point(a, 35.4, 14.6, 2, face=1)
    a.p([(29, 9.5), (31.5, 13), (29, 16), (26.5, 13)], 1, face=1)
    a.p([(29, 11), (30.3, 13), (29, 14.8), (27.7, 13)], 13, face=1, noline=1)
    # de dos : la nuque et sa crête
    for y, h in ((10, 5), (15, 5.6), (20, 5.4), (26, 4.6)):
        a.p([(32 - 3, y + 3), (32, y - h + 1), (32 + 3, y + 3)], 15, back=1)
    # ce qui ne tient plus en place
    bloc(a, 6, 49, 4.2, 20, 14, 13, 11)
    bloc(a, 58, 46, 3.6, -30, 10, 9, 7)
    bloc(a, 9, 59, 2.6, 45, 6, 5, 3)
    bloc(a, 60, 29, 2.2, 10, 15, 8, 7)
    for x, y, r, c in ((31, 3, 2.6, 2), (4, 32, 2.2, 15), (56, 60, 2.4, 14), (15, 41, 1.6, 2)):
        astre(a, x, y, r, c)
    return a


def tourmalice_icone(a):
    a.p([(10, 16), (1, 4), (8, 8)], 13).p([(10, 17), (1, 13), (7, 14)], 14)
    a.l(courbe([(20, 17), (27, 13), (30, 7), (26, 3), (24, 7), (27, 8)]), 2.6, 0.6, 'C')
    a.p([(7, 22), (25, 22), (16, 31)], 'B')
    a.p([(9, 24), (23, 24), (21, 26), (11, 26)], 13)
    a.e(16, 22, 9.5, 2.6, 'B')
    a.l(courbe([(20, 21), (11, 19), (13, 16), (19, 16), (18, 12), (15, 11)]), 3, 2.6, 'A')
    a.p([(11, 6), (5, 1), (13, 4)], 'B').p([(18, 5), (23, 0), (21, 7)], 15)
    a.p([(8, 8), (12, 4), (19, 4), (22, 9), (20, 13), (10, 14), (6, 11)], 'A')
    a.p([(7, 11), (19, 10), (16, 15), (10, 15)], 1)
    a.p([(8.5, 11), (10.5, 11), (9.5, 13)], 2, noline=1).p([(15, 10.6), (17, 10.6), (16, 12.6)], 2, noline=1)
    a.e(11.5, 7.5, 2.2, 2, 15, noline=1)
    point(a, 11.5, 7, 1)
    a.p([(15.5, 7), (19, 6), (18.5, 8.4)], 15, noline=1)
    for x, y in ((2, 25), (29, 23)):
        a.p([(x, y - 2), (x + 2, y), (x, y + 2), (x - 2, y)], 13)


# ---------------------------------------------------------------- Onirelle, le Rêve : « Imagine »
# La dame de la lune, drapée d'une nuit entière : son voile est un ciel, elle tient le premier songe.
def onirelle():
    a = Mot(
        '#141034 #ffffff '
        '#4a3478 #7a5cb8 #aa8ee4 #dcc8ff '  # elle : lilas
        '#a8826c #e0bc84 #fbe4a8 #fff8dc '  # la lune
        '#181a4e #27307a #3c50a8 #6c8cdc '  # la nuit de son voile
        '#ffef7a',
        onirelle_icone,
    )
    # le croissant, immense, qui la couronne
    lune = [(34, 0.5), (48, 2), (58, 9), (63, 20), (61, 32), (54, 39), (43, 42), (52, 33), (54, 22), (50, 11), (43, 5)]
    a.b(lune, 'B')
    a.l(courbe([(40, 2.5), (52, 7), (59, 17), (59, 28), (53, 36), (48, 39)]), 0.9, 0.9, 10, noline=1)
    for x, y, r in ((56, 17, 1.6), (59, 26, 1.1), (50, 7, 1.0)):
        a.e(x, y, r, r, 8, noline=1)
    # le voile : deux grandes ailes de nuit, relevées par un vent qu'elle rêve
    gauche = [(27, 24), (18, 27), (9, 22), (1, 12), (4, 28), (1, 40), (8, 39), (3, 53), (13, 50), (11, 62),
              (22, 55), (26, 63), (32, 56)]  # fmt: skip
    droite = [(37, 24), (46, 30), (55, 39), (62, 43), (56, 47), (61, 56), (51, 54), (52, 63), (43, 57), (38, 63),
              (32, 56)]  # fmt: skip
    a.p(gauche + droite[::-1][1:], 'C')
    # la doublure claire et les plis
    a.p([(27, 25), (19, 29), (10, 25), (3, 15), (9, 29), (7, 37), (14, 35), (12, 46), (19, 42)], 12, noline=1)
    a.p([(37, 25), (45, 31), (53, 40), (59, 43), (52, 44), (52, 49), (46, 46), (45, 52)], 12, noline=1)
    for pli in ([(24, 32), (17, 43), (11, 60)], [(28, 38), (25, 50), (26, 61)], [(38, 36), (43, 48), (50, 61)],
                [(40, 32), (50, 42), (59, 54)], [(22, 30), (11, 34), (3, 40)]):  # fmt: skip
        a.l(courbe(pli), 1.2, 0.5, 11, noline=1)
    # le bord du voile brille, et le ciel dedans
    a.l(courbe([(1, 40), (8, 39), (3, 53), (13, 50), (11, 62)], 5), 0.55, 0.55, 14, noline=1)
    a.l([(61, 56), (51, 54), (52, 63)], 0.55, 0.55, 14, noline=1)
    for x, y, r in ((9, 31, 2.6), (15, 52, 3.2), (49, 47, 2.6), (20, 37, 1.6), (44, 60, 1.6), (6, 20, 1.6)):
        astre(a, x, y, r, 15)
    for x, y in ((13, 40), (22, 48), (8, 45), (17, 57), (42, 40), (54, 50), (47, 55), (25, 55), (11, 26), (50, 36)):
        point(a, x, y, 2)
    a.l([(13, 40), (20, 37), (22, 48), (15, 52)], 0.35, 0.35, 13, noline=1)
    # la robe, qui s'achève en brume
    a.p([(27, 30), (37, 30), (40, 45), (44, 55), (37, 53), (34, 61), (30, 54), (23, 56), (25, 44)], 'A')
    a.p([(32, 30), (37, 30), (40, 45), (44, 55), (37, 53), (34, 61), (33, 44)], 4, noline=1)
    a.p([(29, 33), (31, 33), (29, 52), (26, 53)], 6, noline=1)
    # les cheveux, longs, qui deviennent la nuit
    a.l(courbe([(26, 14), (19, 20), (17, 30), (10, 34), (12, 40)]), 4.6, 0.8, 'A')
    a.l(courbe([(38, 14), (45, 21), (43, 31), (49, 35), (47, 41)]), 4.2, 0.8, 'A')
    a.l(courbe([(25, 16), (20, 24), (20, 31)]), 1.4, 0.6, 6, noline=1, face=1)
    # le visage, les yeux clos
    a.p([(24, 12), (28, 7), (36, 7), (40, 12), (39.5, 21), (35, 27), (32, 29), (29, 27), (24.5, 21)], 'B')
    a.p([(24, 14), (25, 10), (30, 6), (34, 6), (39, 10), (40, 15), (34, 11), (30, 13), (26, 17)], 'A')
    a.l(courbe([(25, 13), (29, 9), (34, 8)]), 0.6, 0.6, 6, noline=1, face=1)
    for x0, bout in ((26, 0), (34, 4)):  # les paupières, longues et paisibles, un cil au coin
        for i, y in enumerate((17, 18, 18, 18, 17)):
            point(a, x0 + i, y, 1, face=1)
        point(a, x0 + bout + (1 if bout else -1), 18, 1, face=1)
    a.p([(31, 23.4), (33, 23.4), (32, 24.8)], 4, face=1, noline=1)
    a.p([(32, 9.5), (33.6, 12.5), (32, 15.5), (30.4, 12.5)], 15, face=1, noline=1)
    # son diadème : des cornes de lune
    a.p([(27, 8), (19, 2), (20, 8), (26, 12)], 'B')
    a.p([(36, 7), (39, 1), (40, 6), (39, 10)], 'B')
    # le premier songe, entre ses mains
    a.l([(27, 31), (21, 37), (26, 43)], 2.1, 1.3, 'A', face=1)
    a.l([(37, 31), (43, 37), (38, 43)], 2.1, 1.3, 'A', face=1)
    a.e(32, 41, 6.6, 6.6, 1, face=1)
    a.e(32, 41, 5.6, 5.6, 13, face=1, noline=1)
    a.e(32.6, 41.6, 4.2, 4.2, 14, face=1, noline=1)
    anneau(a, 32, 41, 8.6, 2.6, 0.45, 15, rot=-18, de=-20, a_=200, face=1)
    astre(a, 32, 41, 4.2, 15, 0.26, face=1)
    point(a, 31.5, 40.5, 2, face=1)
    point(a, 29, 38, 2, face=1)
    a.e(26.4, 43.6, 2.0, 1.7, 'B', face=1).e(37.6, 43.6, 2.0, 1.7, 'B', face=1)
    # de dos : la chevelure, et la lune au milieu du voile
    a.p([(25, 8), (39, 8), (43, 20), (40, 34), (44, 46), (36, 40), (32, 50), (28, 40), (20, 46), (24, 34), (21, 20)],
        'A', back=1)  # fmt: skip
    a.l(courbe([(29, 9), (27, 22), (31, 34), (32, 46)]), 1.3, 0.6, 6, noline=1, back=1)
    a.l(courbe([(36, 9), (38, 22), (35, 34)]), 1.1, 0.5, 4, noline=1, back=1)
    a.e(32, 17, 3.2, 3.2, 15, back=1, noline=1).e(33.6, 16, 2.8, 2.8, 'A', back=1, noline=1, flat=1)
    # ce qui s'échappe d'un rêve
    for x, y, r, c in ((10, 8, 2.8, 15), (15, 15, 1.4, 2), (47, 26, 2.2, 2), (4, 58, 1.8, 2), (60, 61, 2.0, 15)):
        astre(a, x, y, r, c)
    return a


def onirelle_icone(a):
    a.b([(20, 1), (27, 3), (30, 9), (30, 15), (26, 20), (27, 12), (25, 7)], 'B')
    a.p([(13, 13), (6, 14), (1, 7), (2, 18), (1, 23), (5, 22), (3, 29), (9, 27), (10, 31), (16, 28), (21, 31),
         (23, 27), (29, 30), (27, 24), (31, 22), (25, 18), (19, 13)], 'C')  # fmt: skip
    a.p([(13, 16), (19, 16), (22, 28), (17, 27), (16, 30), (14, 27), (11, 28)], 'A')
    a.l(courbe([(13, 8), (9, 13), (8, 17)]), 2.4, 0.6, 'A').l(courbe([(19, 8), (23, 13), (22, 17)]), 2.2, 0.6, 'A')
    a.p([(12, 6), (14, 3), (18, 3), (20, 6), (20, 11), (16, 15), (12, 11)], 'B')
    a.p([(12, 6), (15, 2.6), (19, 4), (20, 7), (16, 5.4), (13, 8)], 'A')
    a.p([(13.5, 3.6), (9, 0.6), (11, 6)], 'B')
    a.l([(13, 9.4), (15, 10)], 0.6, 0.6, 1, noline=1).l([(17, 10), (19, 9.4)], 0.6, 0.6, 1, noline=1)
    a.e(16, 20, 3.6, 3.6, 1).e(16, 20, 2.8, 2.8, 14, noline=1)
    astre(a, 16, 20, 2.6, 15, 0.3)
    for x, y in ((5, 25), (25, 24), (7, 17)):
        astre(a, x, y, 1.6, 15, 0.3)


# ---------------------------------------------------------------- Mutombre, le Silence : le premier
# Une montagne d'ombre assise, les poings posés au sol. Son visage est une pierre ancienne, et sa bouche est
# scellée par trois fils de lumière.
def mutombre():
    a = Mot(
        '#0a0818 #ffffff '
        '#191433 #2a2350 #423a72 #68609c '  # l'ombre
        '#55526a #86849a #b6b4c0 #e4e0dc '  # la pierre
        '#124450 #1c7884 #3cc0c0 #a0f8e8 '  # la lumière froide
        '#e8fff8',
        mutombre_icone,
    )
    # l'anneau brisé, derrière : un silence plus vieux que lui
    for de, a_ in ((148, 196), (206, 258), (282, 334), (344, 392)):
        anneau(a, 32, 22, 27, 21, 1.7, 'B', de=de, a_=a_)
    for x, y in ((6, 13), (19, 2.6), (45, 2.6), (58, 13)):
        astre(a, x, y, 2.6, 13, 0.28)
    # la masse : un capuchon, des épaules comme des collines
    a.b([(32, 3), (41, 7), (45, 16), (55, 21), (62, 31), (60, 42), (50, 46), (47, 63), (32, 60), (17, 63), (14, 46),
         (4, 42), (2, 31), (9, 21), (19, 16), (23, 7)], 'A')  # fmt: skip
    a.p([(32, 4), (24, 8), (20, 17), (25, 24), (25, 14)], 5, noline=1)
    a.p([(32, 4), (40, 8), (44, 17), (39, 24), (39, 14)], 3, noline=1)
    # le bas de son manteau se défait en fumée
    for pts in ([(20, 54), (17, 60), (20, 63)], [(27, 55), (27, 62)], [(38, 55), (36, 63)], [(44, 54), (47, 60), (44, 63)]):
        a.l(courbe(pts), 1.6, 0.5, 3, noline=1)
    # les bras, lourds, jusqu'à terre
    pareil(a, lambda m: a.b(m([(14, 25), (19, 32), (16, 42), (17, 50), (13, 55), (4, 53), (2, 43), (4, 32)]), 'A'))
    a.l(courbe([(9, 30), (6, 40), (7, 49)]), 1.0, 0.6, 5, noline=1)
    # les pierres posées sur ses épaules
    pareil(a, lambda m: a.p(m([(4, 27), (9, 19), (18, 17.5), (21, 25), (15, 30), (8, 31)]), 'B'))
    a.p([(4, 27), (9, 19), (18, 17.5), (15, 21), (10, 23)], 10, noline=1)
    a.p([(60, 27), (55, 19), (46, 17.5), (49, 21), (54, 23)], 9, noline=1)
    for x, s_ in ((12, 1), (52, -1)):  # une gravure sur chacune : une spirale qui se tait
        a.l([(x - 3 * s_, 26), (x - 3 * s_, 22.5), (x + 2 * s_, 22.5), (x + 2 * s_, 27), (x, 27), (x, 24.8)],
            0.55, 0.55, 13, noline=1)  # fmt: skip
    # les mains de pierre, à plat sur le sol
    def main_(m):
        a.p(m([(2, 50), (7, 46), (15, 47), (19, 53), (19, 62), (15, 63), (14, 58), (13, 63), (9, 63), (9, 58),
               (7.5, 63), (3.5, 62), (1, 56)]), 'B')  # fmt: skip
        a.l(m([(5, 49.5), (15, 50)]), 0.6, 0.6, 13, noline=1)
        a.l(m([(9, 54), (9, 58)]), 0.45, 0.45, 7, noline=1)
        a.l(m([(14, 54), (14, 58)]), 0.45, 0.45, 7, noline=1)

    pareil(a, main_)
    # le visage : une pierre levée, fendue par le temps
    a.p([(22, 14), (28, 10), (36, 10), (42, 14), (43, 27), (40, 36), (32, 41), (24, 36), (21, 27)], 'B', face=1)
    a.p([(22, 14), (28, 10), (32, 10), (30, 20), (23, 21)], 10, face=1, noline=1)
    a.p([(36, 10), (42, 14), (43, 27), (40, 36), (36, 33), (39, 24)], 8, face=1, noline=1)
    a.p([(22.5, 19), (31, 21.5), (33, 21.5), (41.5, 19), (41, 23), (33, 23.5), (31, 23.5), (23, 23)], 7, face=1,
        noline=1)  # fmt: skip  # l'arcade
    for x in (23.5, 34.5):  # les yeux clos, un filet de lumière dessous
        a.l([(x, 25), (x + 2, 26.4), (x + 4, 26.4), (x + 6, 25)], 0.55, 0.55, 1, face=1, noline=1)
        if not Art.paupieres:
            a.l([(x + 1.5, 27.6), (x + 4.5, 27.6)], 0.45, 0.45, 13, face=1, noline=1)
    a.p([(31, 22), (33, 22), (34, 30), (32, 31.5), (30, 30)], 9, face=1, noline=1)  # le nez
    a.l([(26, 34.5), (38, 34.5)], 0.6, 0.6, 1, face=1, noline=1)  # la bouche, scellée
    for x in (28, 32, 36):
        a.l([(x, 31.5 + (x == 32)), (x, 38 - (x != 32) * 0.5)], 0.9, 0.9, 13, face=1, noline=1)
        point(a, x - 0.5, 34, 15, face=1)
    a.l([(37, 11), (35, 15), (37, 18)], 0.4, 0.4, 7, face=1, noline=1)  # la fêlure
    a.l([(24, 30), (26, 32), (25, 35)], 0.4, 0.4, 7, face=1, noline=1)
    astre(a, 32, 15.5, 3.6, 13, 0.25, face=1)
    astre(a, 32, 15.5, 1.8, 15, 0.4, face=1)
    # sur sa poitrine, la lumière qu'il garde
    a.p([(32, 43), (36, 49), (32, 56), (28, 49)], 1, face=1)
    a.p([(32, 44.5), (34.8, 49), (32, 54.5), (29.2, 49)], 13, face=1, noline=1)
    a.p([(32, 44.5), (32, 49.5), (29.2, 49)], 14, face=1, noline=1)
    for x0, x1, y in ((22, 26, 47), (38, 42, 47), (23, 26, 52), (38, 41, 52)):
        a.l([(x0, y), (x1, y + 1)], 0.45, 0.45, 12, noline=1, face=1)
    # de dos : une échine de menhirs
    for y, w, h in ((13, 5, 9), (25, 6.4, 11), (38, 5.6, 10), (50, 4, 8)):
        a.p([(32 - w, y + 1), (32, y - h / 2), (32 + w, y + 1), (32 + w * 0.6, y + h / 2), (32 - w * 0.6, y + h / 2)],
            'B', back=1)  # fmt: skip
        a.l([(32, y - 2.4), (32, y + 2.4)], 0.6, 0.6, 13, noline=1, back=1)
        point(a, 31.5, y - 0.5, 15, back=1)
    return a


def mutombre_icone(a):
    anneau(a, 16, 11, 13, 10, 0.9, 9, de=150, a_=390)
    a.b([(16, 1), (21, 3), (23, 8), (29, 11), (31, 17), (29, 22), (24, 23), (23, 31), (16, 29), (9, 31), (8, 23),
         (3, 22), (1, 17), (3, 11), (9, 8), (11, 3)], 'A')  # fmt: skip
    for x0, s_ in ((0, 1), (32, -1)):
        a.p([(x0 + s_ * u, v) for u, v in ((2, 13), (5, 9), (10, 9), (11, 13), (6, 16))], 'B')
        a.p([(x0 + s_ * u, v) for u, v in ((1, 25), (5, 23), (9, 25), (9, 31), (2, 31))], 'B')
    a.p([(11, 7), (14, 5), (18, 5), (21, 7), (21, 15), (16, 20), (11, 15)], 'B')
    a.l([(12.5, 11.5), (15, 12)], 0.6, 0.6, 1, noline=1).l([(17, 12), (19.5, 11.5)], 0.6, 0.6, 1, noline=1)
    a.l([(14, 16), (18, 16)], 0.5, 0.5, 1, noline=1)
    for x in (14, 16, 18):
        point(a, x - 0.5, 15.5, 14)
    point(a, 15.5, 7.5, 15)
    a.p([(16, 22), (18, 25), (16, 28), (14, 25)], 14, noline=1)


# ---------------------------------------------------------------- Cordialion, le Coeur : « Reste »
# Un grand lion assis, qui ne s'en ira pas : sa crinière est le feu autour duquel on reste.
def flamme(a, cx, cy, langues, creux, c, monte=0.22, **o):
    """une couronne de flammes : des langues (angle, longueur, torsion) courbes, que la chaleur tire vers le haut"""
    pts = []
    n = len(langues)

    def pt(d, r):
        d = math.radians(d)
        x, y = cx + r * math.cos(d), cy + r * math.sin(d)
        return (x, y - max(0.0, r - creux) * monte * abs(math.cos(d)))

    for i, (ang, long, tord) in enumerate(langues):
        pas = (langues[(i + 1) % n][0] - ang) % 360
        h = long - creux
        cote = courbe(
            [pt(ang - pas * 0.5, creux), pt(ang - pas * 0.3 + tord * 0.2, creux + h * 0.5), pt(ang + tord * 0.3, creux + h * 0.7),
             pt(ang + tord, long)], 5)  # fmt: skip
        retour = courbe(
            [pt(ang + tord, long), pt(ang + tord * 0.2 + pas * 0.12, creux + h * 0.55), pt(ang + pas * 0.28, creux + h * 0.2),
             pt(ang + pas * 0.5, creux)], 5)  # fmt: skip
        pts += cote[:-1] + retour[:-1]
    a.p(pts, c, **o)


def cordialion():
    a = Mot(
        '#2a0c14 #ffffff '
        '#8a3a22 #c86a28 #f4a63c #ffd470 '  # le poil : or roux
        '#a86850 #e4a478 #ffd8a4 #fff0d0 '  # le museau et le poitrail
        '#96141e #e0342a #ff7a1e #ffc21e '  # le feu
        '#fff07a',
        cordialion_icone,
    )
    # la queue, finie par une flamme
    a.l(courbe([(44, 55), (55, 59), (61, 52), (56, 45), (58, 40)]), 3.2, 2.2, 'A')
    a.p([(58, 45), (52.5, 39), (55, 33), (55.5, 37), (60, 28), (59.5, 35), (63.5, 34), (63, 41), (60, 45)], 12)
    a.p([(58, 43), (55.5, 39), (59, 34), (59, 38), (61.5, 37), (61, 42)], 14, noline=1)
    # la crinière : trois feux l'un dans l'autre
    dehors_ = [(270, 30, 13), (302, 28, -11), (332, 34, -15), (4, 30, -13), (33, 31, -9), (62, 20, 6), (90, 19, 0),
               (118, 20, -6), (147, 31, 9), (176, 30, 14), (208, 34, 15), (238, 28, 11)]  # fmt: skip
    flamme(a, 32, 28, dehors_, 20, 11)
    flamme(a, 32, 28.5, [(g - 3, r - 3.4, p * 0.8) for g, r, p in dehors_], 18, 12, noline=1)
    flamme(a, 32, 29, [(g + 15, r - 7.6, -p * 0.7) for g, r, p in dehors_], 16, 13, noline=1)
    flamme(a, 32, 29, [(g, r - 12, p * 0.6) for g, r, p in dehors_], 13.6, 14, noline=1)
    # le corps assis
    a.b([(20, 38), (32, 36), (44, 38), (50, 50), (48, 61), (32, 62), (16, 61), (14, 50)], 'A')
    pareil(a, lambda m: a.b(m([(17, 46), (10, 51), (10, 60), (19, 62), (22, 54)]), 'A'))  # les cuisses
    a.p([(24, 38), (40, 38), (38, 48), (35, 46), (32, 55), (29, 46), (26, 48)], 'B')
    a.p([(32, 38), (40, 38), (38, 48), (35, 46), (32, 55)], 8, noline=1)
    # les pattes avant, puissantes
    pareil(a, lambda m: a.p(m([(19, 46), (27, 47), (27.5, 58), (20, 58)]), 'A'))
    pareil(a, lambda m: a.l(m([(21.5, 49), (21.8, 57)]), 0.8, 0.8, 6, noline=1))
    pareil(a, lambda m: a.b(m([(18, 57), (23.5, 55), (29, 57), (29.5, 62), (23, 63), (17, 62)]), 'A'))
    for x0, s_ in ((0, 1), (64, -1)):
        for x in (21, 24, 27):
            a.l([(x0 + s_ * x, 59.6), (x0 + s_ * x, 61.6)], 0.45, 0.45, 3, noline=1)
    # le coeur qui brûle au poitrail
    a.p([(32, 45), (34.5, 42.6), (37, 43.4), (37.4, 46.6), (32, 52.5), (26.6, 46.6), (27, 43.4), (29.5, 42.6)], 1,
        face=1)  # fmt: skip
    a.p([(32, 46.2), (34.5, 44), (36, 44.6), (36.2, 46.4), (32, 51), (27.8, 46.4), (28, 44.6), (29.5, 44)], 12,
        face=1, noline=1)  # fmt: skip
    a.p([(29, 45), (30.6, 45), (31, 47), (29.4, 46.8)], 15, face=1, noline=1)
    # les oreilles
    pareil(a, lambda m: a.p(m([(18, 20), (17, 11), (26, 16)]), 'A'))
    pareil(a, lambda m: a.p(m([(19.5, 17.5), (19, 13.6), (23.5, 16.4)]), 4, noline=1))
    # la face : large, grave et douce
    a.b([(22, 18), (27, 14), (37, 14), (42, 18), (44, 28), (40, 36), (32, 40), (24, 36), (20, 28)], 'A', face=1)
    a.p([(30, 15), (34, 15), (33.6, 28), (30.4, 28)], 6, face=1, noline=1)  # le front et le nez
    a.p([(23, 19), (28, 15.6), (30, 16), (27, 21), (22.5, 23)], 6, face=1, noline=1)
    for x0, s_ in ((0, 1), (64, -1)):
        f = lambda pts: [(x0 + s_ * u, v) for u, v in pts]
        a.l(f([(22, 24.4), (25.5, 23), (29.6, 24.4)]), 0.7, 0.9, 3, face=1, noline=1)  # le sourcil, paisible
        a.p(f([(23, 26.6), (26, 25.4), (29.4, 27), (28, 29), (24.4, 28.8)]), 1, face=1, noline=1)
        if not Art.paupieres:
            a.p(f([(24.6, 27), (26.4, 26.4), (28.2, 27.4), (27.2, 28.4), (25.4, 28.2)]), 14, face=1, noline=1)
            point(a, x0 + s_ * 26.8 - (s_ < 0), 26.6, 2, face=1)
    a.e(27.6, 34, 5, 4.2, 'B', face=1).e(36.4, 34, 5, 4.2, 'B', face=1)
    a.p([(28.6, 29.4), (35.4, 29.4), (33.4, 33), (30.6, 33)], 1, face=1)  # la truffe
    a.p([(30, 30), (33, 30), (32, 31.2)], 3, face=1, noline=1)
    a.l([(32, 33), (32, 36)], 0.55, 0.55, 1, face=1, noline=1)
    a.l([(27.6, 36), (29.6, 37.4), (32, 36), (34.4, 37.4), (36.4, 36)], 0.55, 0.55, 1, face=1, noline=1)
    for x, y in ((25, 33), (27, 35), (39, 33), (37, 35)):
        point(a, x - 0.5, y - 0.5, 7, face=1)
    a.p([(29, 39), (35, 39), (32, 44)], 'B', face=1)  # la barbe
    # de dos : la crinière descend en flammes le long de l'échine
    f = [(270, 24, 10), (324, 22, -12), (18, 20, -10), (55, 17, 6), (90, 20, 4), (125, 17, -6), (162, 20, 10), (216, 22, 12)]
    flamme(a, 32, 27, f, 14, 11, back=1)
    flamme(a, 32, 27, [(g, r - 4, p) for g, r, p in f], 12, 12, back=1, noline=1)
    flamme(a, 32, 27, [(g + 20, r - 9, -p) for g, r, p in f], 9, 13, back=1, noline=1)
    flamme(a, 32, 28, [(g, r - 14, p) for g, r, p in f], 6, 14, back=1, noline=1)
    # les braises
    for x, y, c in ((5, 57, 13), (9, 43, 14), (59, 58, 14), (4, 3, 13), (61, 8, 14), (54, 23, 15), (11, 2, 14)):
        astre(a, x, y, 1.6, c, 0.45)
    return a


def cordialion_icone(a):
    a.l(courbe([(22, 28), (28, 29), (29, 23)]), 1.6, 1.2, 'A')
    a.p([(29, 24), (26, 20), (28, 16), (30, 19), (31, 15), (31.6, 22)], 13)
    f = [(270, 14.6, 6), (312, 15.4, 8), (352, 15, -4), (34, 13, -6), (90, 12, 0), (146, 13, 6), (188, 15, 4),
         (228, 15.4, -8)]  # fmt: skip
    flamme(a, 16, 14, f, 10, 12)
    flamme(a, 16, 14, [(g + 16, r - 3.4, p) for g, r, p in f], 8, 14, noline=1)
    a.p([(9, 20), (23, 20), (25, 30), (7, 30)], 'A')
    a.p([(13, 21), (19, 21), (16, 27)], 'B')
    a.p([(8, 28), (13, 28), (13, 31), (7, 31)], 'A').p([(19, 28), (24, 28), (25, 31), (19, 31)], 'A')
    a.p([(10, 9), (13, 7), (19, 7), (22, 9), (23, 16), (16, 21), (9, 16)], 'A')
    a.p([(9, 10), (9, 5), (14, 8)], 'A').p([(23, 10), (23, 5), (18, 8)], 'A')
    a.l([(11, 11.5), (14, 13)], 0.7, 0.7, 1, noline=1).l([(21, 11.5), (18, 13)], 0.7, 0.7, 1, noline=1)
    a.e(16, 17.4, 4, 2.8, 'B')
    a.p([(14.4, 15), (17.6, 15), (16, 17.2)], 1, noline=1)
    a.p([(16, 24), (18, 22.6), (19, 24.2), (16, 27), (13, 24.2), (14, 22.6)], 12, noline=1)


# ---------------------------------------------------------------- Logorque, le Verbe : « Écoute »
# Une orque qui bondit hors d'une mer qu'elle écrit : sa queue trace les vagues, son chant s'en va en cercles,
# et les étoiles de son dos sont les premières lettres.
def logorque():
    a = Mot(
        '#0a0c24 #ffffff '
        '#141a48 #232e6e #36479c #5a72c8 '  # le dos : encre
        '#7a86b4 #b4c2e0 #e0eaf8 #ffffff '  # le ventre
        '#14507c #1e80b4 #3cb8d8 #a8ecf4 '  # la mer qu'elle écrit
        '#ffd35a',
        logorque_icone,
    )
    # la grande vague, tracée d'un seul trait depuis la queue
    trait = courbe([(55, 17), (62, 27), (60, 40), (50, 46), (48, 56), (56, 60), (62, 55), (58, 50), (55, 53)], 10)
    a.l(trait, 2.0, 0.8, 'C')
    a.l(courbe([(58, 44), (48, 54), (36, 60), (24, 56), (12, 62), (2, 58), (2, 52), (7, 52), (7, 55)], 8), 3.4, 0.7, 'C')
    a.l(courbe([(52, 52), (40, 63), (28, 61), (18, 63)]), 1.8, 0.7, 'C')
    a.l(courbe([(50, 46), (38, 55), (25, 52), (13, 58), (4, 56)]), 0.55, 0.55, 14, noline=1)
    a.l(courbe([(57, 26), (60, 36), (52, 43)]), 0.55, 0.55, 14, noline=1)
    # la nageoire dorsale, haute comme une voile
    a.b([(24, 22), (26, 10), (32, 2), (42, 0.5), (37, 7), (37, 14), (41, 21)], 'A')
    a.l(courbe([(27, 18), (29, 9), (35, 3), (40, 1.5)]), 0.7, 0.5, 6, noline=1)
    # la nageoire du fond
    a.b([(30, 40), (40, 44), (47, 52), (37, 51), (29, 45)], 3)
    # la queue
    a.l(courbe([(40, 28), (50, 29), (53, 21), (53, 16)]), 8.6, 2.6, 'A')
    a.b([(53, 17), (44, 13), (40, 4), (49, 8), (54, 11), (57, 5), (63, 1), (63, 10), (58, 17)], 'A')
    a.l([(52, 15), (45, 8)], 0.55, 0.55, 6, noline=1)
    a.l([(56, 14), (61, 5)], 0.55, 0.55, 6, noline=1)
    # le corps, arqué dans son bond
    corps = [(3, 40), (8, 29), (17, 21), (29, 18), (41, 21), (50, 27), (48, 35), (40, 43), (30, 50), (18, 53),
             (8, 50)]  # fmt: skip
    a.b(corps, 'A')
    a.l(courbe([(9, 30), (19, 22), (31, 20), (42, 24)]), 1.1, 0.6, 6, noline=1)
    # le ventre blanc, et la flamme qui remonte sur le flanc
    a.b([(4, 43), (13, 42), (22, 41), (30, 38), (36, 31), (46, 27), (42, 35), (45, 36), (38, 45), (29, 50), (18, 52),
         (9, 49)], 'B', face=1)  # fmt: skip
    for x0, y0, x1, y1 in ((13, 47, 24, 50), (15, 44.5, 29, 46), (20, 49.6, 29, 49)):  # les fanons du chant
        a.l([(x0, y0), (x1, y1)], 0.45, 0.45, 8, face=1, noline=1)
    # la tache de l'oeil, et l'oeil
    a.e(19, 30.5, 6.4, 3.4, 'B', rot=-28, face=1)
    a.e(14.2, 35.6, 3.3, 3.0, 1, face=1)
    if Art.paupieres:
        a.l([(12, 35.6), (14.4, 37), (16.8, 35.6)], 0.7, 0.7, 6, face=1, noline=1)
    else:
        a.e(14.2, 35.6, 2.3, 2.1, 15, face=1, noline=1)
        a.e(14.6, 35.9, 1.1, 1.5, 1, face=1, noline=1)
        point(a, 12.8, 34.2, 2, face=1)
    a.l([(10.6, 32), (14, 31.4), (18, 33)], 0.55, 0.55, 1, face=1, noline=1)
    a.l(courbe([(3.5, 41.5), (10, 43), (17, 42), (22, 39)]), 0.6, 0.6, 1, face=1, noline=1)  # la bouche
    # la nageoire de devant, grande ouverte
    a.b([(25, 40), (33, 43), (35, 54), (30, 61), (23, 57), (22, 47)], 'A')
    a.l(courbe([(26, 44), (31, 50), (30, 57)]), 0.6, 0.5, 6, noline=1)
    a.l(courbe([(24, 55), (28, 59.4), (31.5, 58)]), 0.9, 0.9, 9, noline=1, face=1)
    # les étoiles du dos, reliées comme une phrase
    ciel = ((17, 25), (27, 23), (34, 28), (43, 24), (49, 30))
    a.l(list(ciel), 0.35, 0.35, 12, noline=1)
    for (x, y), r in zip(ciel, (2.2, 2.8, 2.0, 2.6, 1.6)):
        astre(a, x, y, r, 15, 0.28)
    astre(a, 32, 9, 2.4, 15, 0.28)
    # de dos : l'épine claire et l'évent qui souffle
    a.e(14, 34, 3, 2, 1, back=1)
    a.l(courbe([(14, 30), (10, 24), (5, 25)]), 1.4, 0.6, 14, noline=1, back=1)
    a.l(courbe([(14, 30), (16, 21), (21, 19)]), 1.2, 0.6, 14, noline=1, back=1)
    a.e(30, 33, 8, 3.2, 8, back=1, rot=-12, noline=1)
    for x, y in ((24, 44), (37, 38), (14, 45)):
        astre(a, x, y, 2.2, 15, 0.28, back=1)
    # le chant : trois cercles qui s'en vont, et les gouttes du bond
    for r, c, e in ((4, 14, 0.6), (8, 13, 0.55)):
        anneau(a, 8, 17, r, r, e, c, de=140, a_=305, face=1)
    point(a, 7.5, 16.5, 15, face=1)
    for x, y, r in ((47, 62, 1.6), (38, 48, 1.3), (60, 33, 1.0), (4, 62, 1.2), (20, 10, 1.4), (55, 36, 1.3)):
        a.e(x, y, r, r, 14, noline=1)
    return a


def logorque_icone(a):
    a.l(courbe([(27, 9), (31, 15), (28, 22), (24, 25), (26, 29), (30, 27)]), 1.2, 0.8, 'C')
    a.l(courbe([(29, 21), (20, 30), (12, 28), (4, 31), (1, 27)]), 2.0, 0.6, 'C')
    a.b([(11, 12), (13, 3), (21, 0.5), (18, 6), (21, 11)], 'A')
    a.l(courbe([(20, 14), (26, 14), (27, 9)]), 3.8, 1.2, 'A')
    a.b([(27, 9), (22, 7), (21, 2), (27, 5), (31, 1), (31, 7)], 'A')
    a.b([(1, 19), (5, 13), (13, 10), (21, 11), (25, 15), (20, 22), (12, 27), (4, 25)], 'A')
    a.b([(2, 21), (9, 21), (15, 19), (20, 16), (23, 16), (18, 23), (11, 26), (5, 24)], 'B')
    a.p([(12, 21), (17, 22), (16, 29), (12, 26)], 'A')
    a.e(9, 15, 3.4, 1.9, 'B', rot=-28)
    a.e(7, 18, 1.6, 1.5, 15, noline=1)
    for x, y in ((14, 13), (19, 15)):
        astre(a, x, y, 1.8, 15, 0.3)
    anneau(a, 4, 8, 4, 4, 0.5, 13, de=140, a_=310)


ARTS = dict(Axiarque=axiarque, Tourmalice=tourmalice, Onirelle=onirelle, Mutombre=mutombre,
            Cordialion=cordialion, Logorque=logorque)
