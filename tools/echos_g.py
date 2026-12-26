"""Les Échos à carapace, à coquille et à antennes, et les deux boules de chaos (lettre g)."""

import math

from atelier import *


def ferme(a, x, y, r, c=1, bas=0, e=0.8):
    """Un oeil clos, en arc : souriant (bas=0) ou somnolent (bas=1)."""
    k = 0.7 if bas else -0.7
    a.l([(x - r, y), (x, y + r * k), (x + r, y)], e, e, c, face=1, noline=1)


# ---------------------------------------------------------------- Lumignon : la veilleuse, en bonnet de nuit
def lumignon():
    a = Dessin('#171434 #ffffff #262455 #3b3c86 #5b5fa8 #8b90d6 #7a3f6a #c4607a #f2a0a0 #ffd9c4 '
               '#c96a1e #f5a623 #ffd94a #fff6ae #8fe8ff')
    # la lueur, et le gros lampion du derrière qui remonte
    for x, y in ((55, 24), (60, 36), (54, 55), (33, 27)):
        astre(a, x, y, 2.4, 13)
    a.e(45, 44, 13.5, 13, 'C', rot=-25)
    a.e(43.5, 42.5, 9.5, 9, 13, noline=1)
    a.e(41.5, 40.5, 5.5, 5, 14, noline=1)
    for d in (0, 1, 2):
        a.l(courbe([(40 + d * 6, 32 + d * 2), (46 + d * 5, 43 + d * 2), (40 + d * 6, 55 - d)]), 0.6, 0.6, 12, noline=1)
    # petites ailes froissées
    a.e(36, 31, 9, 4.6, 6, rot=-35)
    a.l([(32, 34), (42, 27)], 0.5, 0.5, 4, noline=1)
    # corps et pattes
    a.e(28, 49, 10, 9, 'A', rot=12)
    a.e(26, 51, 5.5, 6, 'B', face=1)
    for y in (49, 52.5):
        a.l([(22, y), (30, y + 1)], 0.5, 0.5, 8, face=1, noline=1)
    a.e(19, 57, 5, 3.4, 'A', rot=-10)
    a.e(33, 58, 5, 3.4, 'A', rot=12)
    a.e(18, 49, 3, 4.4, 'A', rot=40)
    # la tête, penchée
    a.e(23, 32, 14.5, 13, 'A', rot=-10, tex='poil')
    a.e(22, 37, 11, 7, 6, face=1, noline=1)
    oeil(a, 16, 34, 3.4, iris=4, sens=1)
    oeil(a, 29, 32.5, 3.8, iris=4, sens=1)
    a.e(12.5, 39.5, 2.2, 1.3, 9, face=1, noline=1)
    a.e(32.5, 38, 2.2, 1.3, 9, face=1, noline=1)
    a.e(23, 41, 1.5, 1.8, 1, face=1, noline=1)
    # le bonnet de nuit, rayé, qui retombe avec son pompon
    bonnet = [(9, 26), (13, 17), (23, 13), (31, 16), (36, 24), (23, 22)]
    a.b(bonnet, 'B')
    a.b([(22, 14), (13, 14), (6, 20), (4, 31), (7.5, 31), (11, 24), (18, 20)], 'B')
    a.l(courbe([(10, 22), (17, 17), (29, 18)]), 1.0, 1.0, 10, noline=1)
    a.l([(5.5, 23), (10, 23.5)], 1.0, 1.0, 10, noline=1)
    a.l(courbe([(9, 27), (22, 22), (36, 25)]), 2.0, 2.0, 'B')
    a.l(courbe([(10, 26), (22, 21), (35, 24)]), 0.6, 0.6, 10, noline=1)
    a.e(6, 33, 3.6, 3.6, 'C')
    astre(a, 6, 33, 2, 2, 0.4)
    # de dos : le col, les ailes et les anneaux du lampion
    a.e(28, 49, 10, 9, 'A', back=1)
    for y in (46, 51):
        a.l(courbe([(19, y), (28, y + 3), (36, y)]), 0.8, 0.8, 3, back=1, noline=1)
    a.e(19, 45, 9, 4.6, 6, rot=30, back=1)
    a.e(37, 45, 9, 4.6, 6, rot=-30, back=1)
    a.l([(14, 42), (25, 48)], 0.5, 0.5, 4, back=1, noline=1)
    a.l([(42, 42), (31, 48)], 0.5, 0.5, 4, back=1, noline=1)
    a.e(30, 57, 8, 6.5, 'C', back=1)
    a.e(29, 56, 5, 3.6, 14, back=1, noline=1)
    a.b([(14, 29), (23, 24), (33, 27), (28, 33), (23, 40), (19, 33)], 'B', back=1)
    a.l([(18, 29), (29, 29)], 1.0, 1.0, 10, back=1, noline=1)
    a.l([(21, 34), (26, 34)], 1.0, 1.0, 10, back=1, noline=1)
    return a


# ---------------------------------------------------------------- Lanterlu : il marche devant avec sa lanterne
def lanterlu():
    a = Dessin('#171434 #ffffff #262455 #3b3c86 #5b5fa8 #8b90d6 #7a2f4a #b8434f #e8705a #ffc9a0 '
               '#c96a1e #f5a623 #ffd94a #fff6ae #8fe8ff')
    # la perche, crosse de berger, et sa lanterne de papier
    a.l(courbe([(20, 61), (17, 40), (14, 18), (11, 8), (6, 6), (4, 12), (8, 15)]), 1.3, 1.1, 8)
    a.l([(8, 14), (9, 20)], 0.6, 0.6, 1)
    for x, y in ((2.5, 24), (18, 24), (3, 40), (17, 39)):
        astre(a, x, y, 2.2, 14)
    a.e(10, 30, 8, 9, 'C')
    a.e(10, 30, 5, 6.5, 13, noline=1)
    a.e(9.5, 29, 2.4, 3.4, 14, noline=1)
    for dx in (-4.5, 4.5):
        a.l(courbe([(10, 21.5), (10 + dx, 30), (10, 38.5)]), 0.5, 0.5, 11, noline=1)
    a.p([(6, 19.5), (14, 19.5), (13, 22.5), (7, 22.5)], 'B')
    a.p([(7, 37.5), (13, 37.5), (12, 40), (8, 40)], 'B')
    a.l([(10, 40), (10, 45)], 1.2, 0.6, 9)
    # l'abdomen qui brille, en queue
    a.e(46, 47, 11.5, 7.5, 'C', rot=28)
    for x in (43, 48.5, 53.5):
        a.l([(x + 2, 40 + (x - 43) * 0.55), (x - 3, 52 + (x - 43) * 0.5)], 0.6, 0.6, 11, noline=1)
    a.e(44, 45, 5, 3, 14, rot=28, noline=1)
    # les longues ailes, en cape
    a.b([(35, 31), (48, 18), (60, 16), (56, 28), (42, 36)], 6)
    a.b([(36, 35), (52, 30), (61, 33), (52, 41), (41, 40)], 6)
    for p in ([(37, 32), (56, 19)], [(38, 36), (56, 33)]):
        a.l(p, 0.6, 0.5, 4, noline=1)
    a.e(55, 19, 1.6, 1.6, 15, noline=1)
    # jambes en marche
    a.l(courbe([(33, 48), (27, 53), (27, 60)]), 2.3, 1.7, 'A')
    a.l(courbe([(38, 49), (43, 54), (48, 58)]), 2.3, 1.7, 'A')
    a.e(25, 60.5, 4, 2.3, 'B')
    a.e(49.5, 59, 4, 2.3, 'B', rot=25)
    # le corps élancé
    a.b([(28, 27), (38, 29), (42, 40), (40, 50), (32, 52), (27, 42)], 'A', tex='poil')
    a.b([(28, 34), (33, 33), (36, 42), (34, 50), (30, 46)], 10, face=1)
    for y in (39, 43, 47):
        a.l([(29, y), (35, y - 1)], 0.5, 0.5, 8, face=1, noline=1)
    # le bras qui tient la perche
    a.l(courbe([(34, 34), (27, 39), (19, 37)]), 2.4, 1.8, 'A')
    a.e(17.5, 37, 2.8, 2.8, 'A')
    # l'écharpe
    a.l(courbe([(25, 29), (33, 32), (41, 29)]), 2.6, 2.6, 'B')
    a.b([(36, 30), (45, 33), (54, 26), (52, 34), (43, 37)], 'B')
    a.l([(45, 34), (51, 30)], 0.7, 0.7, 10, noline=1)
    # la tête, qui se retourne pour vérifier qu'on suit
    for p in ([(28, 12), (25, 4), (20, 3)], [(38, 12), (42, 4), (48, 4)]):
        a.l(courbe(p), 0.9, 0.7, 4)
        a.e(p[-1][0], p[-1][1], 2.2, 2.2, 'C')
    a.e(33, 19.5, 11.5, 10.5, 'A', tex='poil')
    a.e(32, 23.5, 8.5, 5.5, 6, face=1, noline=1)
    oeil(a, 28, 20, 3, iris=4, sens=1)
    oeil(a, 39, 20, 3, iris=4, sens=1)
    a.l(courbe([(30, 25.5), (33, 27), (36, 25.5)]), 0.7, 0.7, 1, face=1, noline=1)
    a.e(24.5, 24, 1.8, 1.1, 9, face=1, noline=1)
    a.e(42, 24, 1.8, 1.1, 9, face=1, noline=1)
    # le petit qui suit, avec sa bougie de rien du tout
    a.e(56.5, 58, 4, 3.6, 'B', face=1)
    a.e(56, 53.5, 4.2, 3.8, 6, face=1)
    a.e(55.5, 54.5, 3, 2.4, 10, face=1, noline=1)
    point(a, 54, 53.5, 1, face=1)
    point(a, 56.5, 53.5, 1, face=1)
    a.l([(57, 50), (60, 47)], 0.6, 0.6, 5, face=1)
    a.e(60.5, 46.5, 1.8, 1.8, 13, face=1)
    # de dos : les ailes repliées à plat et le noeud de l'écharpe
    a.b([(30, 30), (22, 40), (21, 52), (29, 49), (33, 34)], 6, back=1)
    a.b([(36, 30), (46, 38), (50, 50), (40, 49), (34, 35)], 6, back=1)
    a.l([(31, 33), (23, 49)], 0.6, 0.5, 4, back=1, noline=1)
    a.l([(36, 33), (47, 47)], 0.6, 0.5, 4, back=1, noline=1)
    a.e(33, 46, 5, 7, 'C', back=1)
    a.e(32, 44, 2.6, 3.4, 14, back=1, noline=1)
    a.b([(32, 29), (27, 40), (31, 39), (34, 31), (37, 39), (41, 40), (36, 29)], 'B', back=1)
    a.e(33.5, 30, 3, 2.6, 'B', back=1)
    a.b([(29, 13), (33, 8), (37, 13), (35, 18), (33, 15), (31, 18)], 6, back=1)
    for y in (18, 23):
        a.l([(29, y), (33, y + 2.5), (37, y)], 0.6, 0.6, 4, back=1, noline=1)
    return a


# ---------------------------------------------------------------- Phosphorêve : un lustre qui rêve tout haut
def phosphoreve():
    a = Dessin('#171434 #ffffff #262455 #3b3c86 #5b5fa8 #8b90d6 #1f6a78 #35a898 #84dcb4 #dcffe0 '
               '#c96a1e #f5a623 #ffd94a #fff6ae #ff9fd0')

    def gauche(m):
        # grandes ailes en vitrail du soir
        a.b(m([(27, 25), (16, 14), (3, 12), (2, 24), (10, 33), (26, 34)]), 'A')
        a.b(m([(26, 34), (12, 36), (6, 46), (13, 51), (23, 45), (28, 39)]), 'A')
        for p in ([(26, 28), (5, 15)], [(26, 30), (4, 24)], [(26, 32), (11, 32)], [(26, 36), (9, 46)]):
            a.l(m(p), 0.5, 0.5, 6, noline=1)
        # le bras du lustre et ses bougies
        a.l(courbe(m([(27, 33), (18, 41), (9, 40), (7, 33)])), 1.5, 1.3, 12)
        a.l(courbe(m([(18, 41), (17, 47), (13, 48)])), 0.9, 0.7, 12)
        a.p(m([(5, 29), (9, 29), (9, 34), (5, 34)]), 10)
        a.p(m([(7, 21), (10, 26), (7, 29), (4.5, 26)]), 'C')
        a.p(m([(7, 24), (8.5, 27), (7, 28), (6, 26.5)]), 14, noline=1)
        # pendeloques
        for x, y, h in ((11, 42, 7), (18, 42, 9), (13, 49, 4)):
            a.l(m([(x, y), (x, y + h - 3)]), 0.45, 0.45, 12, noline=1)
            a.p(m([(x, y + h - 4), (x + 2.2, y + h - 1), (x, y + h + 3), (x - 2.2, y + h - 1)]), 'B', tex='cristal')

    gauche(lambda p: p)
    gauche(lambda p: [(64 - x, y) for x, y in p])
    for x, y in ((9, 18), (15, 24), (52, 19), (48, 27), (13, 40), (55, 40)):
        astre(a, x, y, 1.8, 14)
    # antennes en volutes
    for s in (-1, 1):
        a.l(courbe([(32 + s * 4, 9), (32 + s * 9, 2), (32 + s * 16, 3), (32 + s * 15, 8), (32 + s * 12, 6)]), 1.0, 0.7, 12)
        astre(a, 32 + s * 12, 6.5, 2.6, 14)
    # le globe de verre : ce qui pourrait être (une maison sous un arbre en fleurs)
    a.l([(32, 34), (32, 40)], 3, 3, 'C')
    a.e(32, 50, 12.5, 12.5, 'B', tex=None)
    a.e(32, 50, 10.5, 10.5, 3, noline=1)
    a.p([(22, 55), (28, 53), (36, 56), (42, 53), (40, 58), (32, 60.5), (25, 58)], 8, noline=1)
    a.p([(25, 50), (29, 46.5), (33, 50), (32, 50), (32, 55), (26, 55), (26, 50)], 15, noline=1)
    a.p([(28, 51), (30, 51), (30, 55), (28, 55)], 13, noline=1)
    a.l([(37, 55), (37, 49)], 0.8, 0.8, 11, noline=1)
    a.e(37, 46.5, 4, 3.6, 9, noline=1)
    for x, y in ((35.5, 45), (39, 46), (36.5, 48)):
        point(a, x, y, 15)
    point(a, 27, 43, 2)
    point(a, 34, 42, 14)
    anneau(a, 32, 50, 10, 10, 0.8, 10, de=190, a_=250)
    a.p([(26, 39), (38, 39), (36, 42), (28, 42)], 'C')
    a.p([(29, 61), (35, 61), (32, 64)], 'C')
    # le corps et la fraise de duvet
    a.b([(27, 21), (37, 21), (38, 30), (32, 38), (26, 30)], 'A', tex='poil')
    for x, y in ((24.5, 24), (28, 27), (32, 28.5), (36, 27), (39.5, 24)):
        a.e(x, y, 3.2, 3.2, 'B')
    # la tête, yeux clos, elle rêve
    a.e(32, 15, 10, 9.5, 'A', tex='poil')
    a.e(32, 18, 7.5, 6, 10, face=1, noline=1)
    ferme(a, 28, 16.5, 2.8, bas=1)
    ferme(a, 36, 16.5, 2.8, bas=1)
    for x in (25.6, 38.4):
        a.e(x, 20, 1.6, 1.0, 15, face=1, noline=1)
    a.e(32, 21.5, 1.2, 0.9, 1, face=1, noline=1)
    a.p([(32, 4.5), (34.5, 9), (32, 13), (29.5, 9)], 'C')
    point(a, 31, 7, 2)
    # de dos : la nuque, le plumeau et la ligne de lumière
    a.b([(25, 24), (32, 20), (39, 24), (36, 36), (32, 44), (28, 36)], 'A', back=1, tex='plume')
    for y, r in ((26, 2.6), (31.5, 2.2), (37, 1.8)):
        a.e(32, y, r, r, 'C', back=1)
    astre(a, 32, 14, 4.5, 13, 0.25, back=1)
    point(a, 31.5, 13.5, 2, back=1)
    return a


# ---------------------------------------------------------------- Pincenez : un pince-nez sur des yeux à tiges
def pincenez():
    a = Dessin('#2a0f22 #ffffff #6e1f38 #a8303c #e0533f #ff8a5c #8a5a62 #d89a88 #ffd2b4 #fff0e0 '
               '#1c4a6a #2a8aa8 #5fd0e0 #c8f8ff #ffd24a')
    # la queue en éventail, derrière
    for x, y, r in ((49, 52, -30), (52, 46, -60), (46, 56, 0)):
        a.e(x, y, 7, 4, 'A', rot=r)
    a.l([(47, 51), (56, 49)], 0.5, 0.5, 3, noline=1)
    # pattes
    for p in ([(20, 51), (13, 55), (12, 60)], [(24, 54), (20, 59), (21, 62)], [(40, 54), (45, 58), (44, 62)]):
        a.l(courbe(p), 1.8, 1.0, 'A')
    # le petit corps rond
    a.e(32, 47, 15, 11.5, 'A', tex='ecaille')
    a.e(29, 51, 9, 6, 'B', face=1)
    for y in (50, 53.5):
        a.l(courbe([(22, y - 1), (29, y + 1), (36, y - 1)]), 0.5, 0.5, 8, face=1, noline=1)
    # la petite pince, sage
    a.l([(20, 46), (13, 48)], 2.2, 1.8, 'A')
    a.b([(6, 45), (12, 43), (16, 47), (13, 52), (7, 52), (10, 49)], 'A')
    # la grosse pince, levée, grande ouverte : prête à pincer
    a.l(courbe([(42, 45), (51, 41), (52, 33)]), 3, 2.6, 'A')
    a.e(52, 33, 3.4, 3.4, 'B')
    a.b([(46, 31), (44, 20), (49, 9), (55, 6), (52, 16), (55, 24), (53, 32)], 'A')
    a.b([(52, 31), (57, 25), (62, 14), (63, 24), (60, 33), (55, 35)], 'A')
    for x, y in ((48, 19), (49, 24), (59, 26)):
        a.e(x, y, 1.3, 1.3, 9, noline=1)
    a.l([(47, 27), (50, 12)], 0.6, 0.6, 6, noline=1)
    # deux antennes qui frisent
    for p in ([(27, 37), (20, 34), (11, 36), (8, 31)], [(37, 37), (40, 30), (37, 25), (41, 22)]):
        a.l(courbe(p), 0.8, 0.6, 5)
    # les yeux au bout de leurs tiges
    a.l([(27, 39), (22, 26)], 2.4, 2.0, 'A')
    a.l([(36, 39), (36, 22)], 2.4, 2.0, 'A')
    a.e(21, 24.5, 6, 6.2, 'A')
    a.e(35, 20.5, 6.6, 7, 'A')
    oeil(a, 21, 24, 4.6, sens=1, doux=1)
    oeil(a, 35, 20, 5.4, sens=-1)
    # le pince-nez d'or et son cordon
    anneau(a, 21, 24.5, 7, 7, 0.9, 15, face=1)
    anneau(a, 35, 20.5, 7.6, 7.6, 0.9, 15, face=1)
    a.l(courbe([(26, 19.5), (27, 17), (28.5, 18.5)]), 0.9, 0.9, 15, face=1, noline=1)
    a.l(courbe([(14, 25), (11, 36), (17, 45), (24, 43)]), 0.5, 0.5, 15, face=1, noline=1)
    a.e(24, 43, 1.4, 1.4, 15, face=1, noline=1)
    point(a, 16, 20, 14, face=1)
    point(a, 30, 15, 14, face=1)
    # la bouche pincée, les joues
    a.l([(27, 43.5), (30, 42.5), (33, 44)], 0.8, 0.8, 1, face=1, noline=1)
    a.e(21, 43, 2, 1.2, 8, face=1, noline=1)
    a.e(39, 42, 2, 1.2, 8, face=1, noline=1)
    # de dos : la carapace annelée et l'arrière des yeux
    for x, y in ((22, 25), (36, 21)):
        a.e(x, y, 5.6, 6, 'A', back=1)
        a.l([(x - 4, y - 4), (x + 4, y - 4)], 0.7, 0.7, 15, back=1, noline=1)
    a.e(32, 46, 15, 12, 'A', back=1, tex='ecaille')
    for y, w in ((43, 13), (49, 11), (54, 8)):
        a.l(courbe([(32 - w, y - 2), (32, y + 2), (32 + w, y - 2)]), 0.8, 0.8, 3, back=1, noline=1)
    for x, y in ((28, 40), (37, 41), (32, 50)):
        a.e(x, y, 2, 1.6, 9, back=1, noline=1)
    for x, r in ((26, 35), (32, 0), (38, -35)):
        a.e(x, 59, 4, 5.5, 'A', rot=r, back=1)
    return a


# ---------------------------------------------------------------- Homardeur : il croque la vie, serviette au cou
def homardeur():
    a = Dessin('#2a0f22 #ffffff #6e1f38 #a8303c #e0533f #ff8a5c #8a5a62 #d89a88 #ffd2b4 #fff6ea '
               '#2f6a34 #62a83c #a8d84a #fff29a #ff9c1e')
    # les antennes, deux mèches enflammées (l'ardeur)
    for p in ([(29, 13), (22, 8), (13, 12), (6, 8)], [(37, 13), (42, 4), (50, 3), (55, 7)]):
        a.l(courbe(p), 1.1, 0.8, 5)
        x, y = p[-1]
        a.b([(x - 3, y), (x - 1, y - 6), (x + 1, y - 2), (x + 3, y - 5), (x + 3, y + 1), (x, y + 3)], 15)
        a.e(x, y + 0.3, 1.4, 1.7, 14, noline=1)
    # la queue enroulée au sol, qui lui sert de siège
    a.b([(30, 44), (42, 45), (50, 51), (50, 58), (38, 61), (26, 58), (32, 53)], 'A')
    for p in ([(39, 46), (34, 53)], [(46, 49), (40, 58)], [(50, 55), (46, 60)]):
        a.l(p, 0.7, 0.7, 3, noline=1)
    for x, y, r in ((19, 57, 25), (21, 61, 0), (27, 62, -20)):
        a.e(x, y, 6, 3, 'A', rot=r)
    for p in ([(26, 42), (17, 45), (14, 51)], [(40, 41), (50, 43), (54, 49)]):
        a.l(courbe(p), 1.5, 0.9, 'A')
    # le buste dressé, penché de gourmandise
    a.b([(25, 22), (40, 22), (43, 36), (39, 49), (28, 50), (22, 36)], 'A', tex='ecaille')
    # la serviette à carreaux, nouée
    a.p([(23, 30), (43, 29), (39, 40), (32, 50), (26, 40)], 10, face=1)
    for p in ([(29, 31), (31, 47)], [(36, 31), (35, 46)], [(25, 36), (41, 35)], [(28, 42), (37, 42)]):
        a.l(p, 0.6, 0.6, 9, face=1, noline=1)
    for x, y in ((25, 30), (41, 29)):
        a.b([(x, y), (x + (x - 33) * 0.7, y - 4), (x + (x - 33) * 0.55, y + 2)], 10, face=1)
    # la pince gauche, brandit la pomme croquée
    a.l(courbe([(25, 31), (15, 34), (12, 27)]), 3.6, 3, 'A')
    a.e(12, 28, 3.6, 3.6, 'B')
    a.b([(8, 29), (2, 21), (5, 12), (9, 15), (7, 20), (12, 24), (19, 20), (20, 25), (14, 30)], 'A')
    a.b([(5, 14), (9, 9), (14, 12), (19, 10), (21, 17), (18, 23), (13, 24), (8, 21), (10, 18), (7, 17)], 'C')
    a.e(16.5, 15, 1.6, 2.6, 14, noline=1, rot=30)
    a.l([(13, 11), (15, 6)], 0.9, 0.7, 3)
    a.e(18, 6, 3, 1.7, 'C', rot=-30)
    a.b([(2, 21), (5, 13), (7, 17), (6, 20)], 'A')
    # la grosse pince droite, ouverte vers le ciel
    a.l(courbe([(40, 31), (50, 34), (53, 28)]), 3.8, 3.2, 'A')
    a.e(53, 29, 3.6, 3.6, 'B')
    a.b([(48, 28), (46, 18), (51, 11), (57, 11), (53, 17), (55, 22), (54, 29)], 'A')
    a.b([(53, 27), (58, 22), (60, 13), (63, 20), (62, 28), (57, 32)], 'A')
    for x, y in ((49, 19), (50, 23), (60, 25)):
        a.e(x, y, 1.3, 1.3, 9, noline=1)
    astre(a, 44, 12, 2.4, 14)
    # la tête, rostre pointu et grand appétit
    a.b([(24, 19), (27, 12), (33, 7), (39, 12), (42, 19), (38, 28), (28, 28)], 'A')
    a.p([(30, 11), (33, 3), (36, 11), (33, 15)], 'A')
    oeil(a, 28, 16.5, 3, iris=3, sens=-1)
    oeil(a, 38.5, 16.5, 3, iris=3, sens=-1)
    a.b([(27, 21.5), (33, 23), (39, 21.5), (37, 27), (33, 29), (29, 27)], 1, face=1)
    a.p([(29, 22.5), (37, 22.5), (36, 24), (30, 24)], 2, face=1, noline=1)
    a.e(33, 27, 2.6, 1.5, 6, face=1, noline=1)
    a.e(24.5, 22, 1.8, 1.2, 8, face=1, noline=1)
    a.e(41.5, 22, 1.8, 1.2, 8, face=1, noline=1)
    # de dos : la carapace en plaques, le noeud de la serviette et la queue
    a.b([(24, 20), (33, 14), (42, 20), (44, 36), (33, 50), (22, 36)], 'A', back=1, tex='ecaille')
    for y, w in ((31, 10), (37, 10), (43, 8)):
        a.l(courbe([(33 - w, y - 2), (33, y + 2), (33 + w, y - 2)]), 0.9, 0.9, 3, back=1, noline=1)
    a.l([(33, 16), (33, 47)], 0.7, 0.7, 6, back=1, noline=1)
    a.l(courbe([(23, 26), (33, 29), (43, 26)]), 1.3, 1.3, 10, back=1, noline=1)
    a.b([(33, 28), (24, 23), (25, 33)], 10, back=1)
    a.b([(33, 28), (42, 23), (41, 33)], 10, back=1)
    a.e(33, 28, 2.4, 2.4, 9, back=1)
    a.b([(27, 47), (39, 47), (44, 57), (33, 55), (22, 57)], 'A', back=1)
    a.l([(30, 49), (27, 55)], 0.6, 0.6, 3, back=1, noline=1)
    a.l([(36, 49), (39, 55)], 0.6, 0.6, 3, back=1, noline=1)
    return a


# ---------------------------------------------------------------- Libellune : sur la pointe, sans réveiller l'eau
def libellune():
    a = Dessin('#122a42 #ffffff #23486e #2f7a9a #4fb0c8 #9ce4ea #6a3a7a #b866a8 #ffb0e0 #ffe4f4 '
               '#2a3466 #46589a #9ab8ee #e4f4ff #ffe88a')
    # l'eau qui dort et la lune qui s'y mire
    anneau(a, 30, 59, 22, 4, 0.7, 13)
    anneau(a, 30, 59, 13, 2.4, 0.6, 12)
    a.p([(6, 58), (9, 57), (8, 59), (10, 60.5), (6, 60)], 15, noline=1)
    # quatre petites ailes rondes
    for x, y, rx, ry, r in ((14, 23, 11, 5.5, 32), (50, 20, 11, 5.5, -34), (15, 36, 8, 4, -12), (49, 34, 8, 4, 14)):
        a.e(x, y, rx, ry, 14, rot=r)
        a.e(x, y, rx - 2.5, ry - 2, 13, rot=r, noline=1)
    a.l([(6, 18), (22, 28)], 0.5, 0.5, 12, noline=1)
    a.l([(58, 14), (42, 27)], 0.5, 0.5, 12, noline=1)
    a.e(10, 21, 1.6, 1.6, 9)
    a.e(54, 18, 1.6, 1.6, 9)
    # la queue en croissant de lune, anneau par anneau
    q = [(34, 40), (42, 45), (49, 44), (53, 38), (52, 30)]
    a.l(courbe(q), 4.2, 1.2, 'A')
    for x, y in ((41, 45), (47, 45), (52, 40.5)):
        a.e(x, y, 1.5, 1.5, 9, noline=1)
    a.b([(52, 33), (45, 29), (47, 22), (54, 21), (50, 25), (51, 29), (57, 28), (57, 32)], 15)
    # le corps et les pattes, sur la pointe
    a.l(courbe([(27, 46), (24, 52), (26, 58)]), 1.6, 0.9, 'A')
    a.l(courbe([(33, 46), (37, 51), (35, 56)]), 1.6, 0.9, 'A')
    a.e(26, 58.5, 2.2, 1.2, 9)
    a.e(35, 56.5, 2.2, 1.2, 9)
    a.e(30, 42, 7, 7.5, 'A', rot=15, tex='ecaille')
    a.e(28.5, 43.5, 4, 5, 10, face=1)
    a.l([(25.5, 43), (31.5, 43)], 0.5, 0.5, 9, face=1, noline=1)
    a.l([(25.5, 46), (31, 46)], 0.5, 0.5, 9, face=1, noline=1)
    a.l(courbe([(25, 40), (20, 43), (21, 47)]), 1.3, 1.0, 'A')
    a.l(courbe([(35, 39), (39, 35), (37, 32)]), 1.3, 1.0, 'A')
    # antennes en points d'interrogation
    for p in ([(23, 17), (19, 9), (23, 6), (25, 9)], [(33, 16), (35, 8), (41, 8), (40, 11.5)]):
        a.l(courbe(p), 0.8, 0.7, 4)
        a.e(p[-1][0], p[-1][1], 1.6, 1.6, 9)
    # la grosse tête, penchée
    a.e(28, 27, 14, 12, 'A', rot=8)
    a.e(28, 32, 9.5, 6, 6, face=1, noline=1)
    a.e(19.5, 26, 6, 7, 'A', face=1)
    a.e(37, 28, 6, 7, 'A', face=1)
    oeil(a, 19.5, 26.5, 3.8, iris=4, sens=1)
    oeil(a, 37, 28.5, 3.8, iris=4, sens=-1)
    a.e(28, 34.5, 1.3, 1.1, 1, face=1, noline=1)
    for x, y in ((17, 34), (37.5, 36.5)):
        a.e(x, y, 2, 1.2, 9, face=1, noline=1)
    a.p([(29, 17), (26.5, 19), (26.5, 22), (29, 23.5), (28, 21), (28, 19)], 15, noline=1, face=1)
    # de dos : la nuque, les attaches des ailes, la ligne de perles
    a.e(28, 27, 14, 12, 'A', back=1, tex='ecaille')
    a.e(30, 42, 7.5, 8, 'A', back=1)
    for x, y, r in ((21, 40, 35), (40, 38, -35)):
        a.e(x, y, 9, 4, 14, rot=r, back=1)
        a.e(x, y, 6, 2, 13, rot=r, back=1, noline=1)
    for x, y, r in ((28, 17, 2.0), (30, 34, 1.6), (30, 39, 1.6), (31, 44, 1.6)):
        a.e(x, y, r, r, 9, back=1, noline=1)
    # sur la nuque, le même croissant que sa queue et deux yeux de libellule
    a.e(28, 24, 6, 6, 15, back=1)
    a.e(30.5, 22.5, 4.8, 4.8, 5, back=1, noline=1)
    for x, y in ((17.5, 27), (39, 29)):
        a.e(x, y, 4.2, 5, 3, back=1)
        a.e(x - 1, y - 1.5, 1.4, 1.8, 6, back=1, noline=1)
    a.l(courbe(q), 3.6, 1.2, 'A', back=1)
    for x, y in ((38, 43), (45, 45.5), (51, 42)):
        a.e(x, y, 1.6, 1.6, 9, back=1, noline=1)
    a.b([(52, 33), (45, 29), (47, 22), (54, 21), (50, 25), (51, 29), (57, 28), (57, 32)], 15, back=1)
    return a


# ---------------------------------------------------------------- Demoisaile : la révérence, et le reflet répond
def demoisaile():
    a = Dessin('#122a42 #ffffff #23486e #2f7a9a #4fb0c8 #9ce4ea #6a3a7a #b866a8 #ff9ad4 #ffe0f2 '
               '#2a3466 #46589a #88aaf0 #d4ecff #ffe88a')

    def vitrail(pts, verres, **o):
        a.b(pts, 1, **o)
        for v, c in verres:
            a.p(v, c, **o)

    # quatre grandes ailes de vitrail : le plomb d'abord, les verres ensuite
    for s in (-1, 1):
        m = lambda p: [(32 + s * (32 - x), y) for x, y in p]
        a.b(m([(28, 30), (18, 12), (6, 2), (2, 6), (3, 17), (13, 27), (26, 34)]), 'C')
        a.b(m([(27, 34), (13, 34), (3, 39), (4, 49), (12, 50), (21, 43), (28, 38)]), 'C')
        for v, c in (([(6, 5), (14, 11), (9, 14), (4, 10)], 9), ([(10, 15), (16, 13), (21, 21), (14, 23)], 14),
                     ([(5, 16), (9, 16), (13, 24), (9, 22)], 6), ([(17, 24), (22, 24), (25, 31), (20, 29)], 10),
                     ([(5, 40), (12, 37), (12, 42), (5, 45)], 14), ([(14, 37), (22, 36), (19, 41), (14, 42)], 9),
                     ([(6, 47), (12, 44), (13, 48)], 6)):  # fmt: skip
            a.p(m(v), c)
        for p in ([(28, 31), (8, 4)], [(27, 32), (4, 16)], [(27, 36), (4, 40)], [(27, 37), (10, 49)]):
            a.l(m(p), 0.5, 0.5, 1, noline=1)
    # le long abdomen de demoiselle
    a.l(courbe([(33, 38), (37, 45), (44, 49), (52, 46), (55, 39)]), 3, 1.3, 'A')
    for x, y in ((37, 45), (42, 48.5), (48, 48.5), (53, 44)):
        a.e(x, y, 1.4, 1.4, 9, noline=1)
    astre(a, 55, 38, 3, 15)
    # la jupe en corolle et la révérence
    a.b([(28, 34), (36, 34), (40, 42), (45, 48), (37, 47), (32, 51), (27, 47), (18, 49), (24, 41)], 'B')
    for x in (26, 32, 38):
        a.l([(32 + (x - 32) * 0.3, 38), (x, 47)], 0.6, 0.6, 8, noline=1)
    a.l(courbe([(29, 46), (27, 52), (30, 54)]), 1.2, 0.8, 'A')
    a.l(courbe([(35, 46), (38, 50), (34, 54)]), 1.2, 0.8, 'A')
    a.b([(28, 26), (36, 26), (35, 35), (32, 37), (29, 35)], 'A', tex='ecaille')
    for s in (-1, 1):
        a.l(courbe([(32 + s * 3, 29), (32 + s * 10, 36), (32 + s * 12, 43)]), 1.2, 0.9, 'A')
        a.e(32 + s * 12.3, 43, 1.7, 1.7, 'A')
    # la tête inclinée, les longues antennes en rubans
    for p in ([(27, 12), (24, 5), (17, 6), (18, 11)], [(37, 11), (42, 3), (50, 5), (48, 10)]):
        a.l(courbe(p), 0.8, 0.7, 4)
        a.e(p[-1][0], p[-1][1], 1.8, 1.8, 'B')
    a.e(31.5, 19, 10.5, 9.5, 'A', rot=-10)
    a.e(31.5, 22, 8, 5.5, 6, face=1, noline=1)
    a.e(22.5, 17, 4, 5, 'A', face=1)
    a.e(40.5, 15.5, 4, 5, 'A', face=1)
    ferme(a, 26, 20.5, 2.8)
    oeil(a, 36, 19, 3, iris=4, sens=-1)
    a.l(courbe([(29, 24), (31.5, 25.5), (34, 23.5)]), 0.7, 0.7, 1, face=1, noline=1)
    a.e(24.5, 24, 1.8, 1.1, 9, face=1, noline=1)
    a.e(38.5, 23, 1.8, 1.1, 9, face=1, noline=1)
    a.p([(31, 10), (33, 13), (31, 15.5), (29, 13)], 15, noline=1, face=1)
    # le reflet dans l'eau, qui lui rend son salut
    a.e(31, 59.5, 17, 4.5, 12)
    anneau(a, 31, 59.5, 13, 3, 0.6, 13)
    a.e(31, 59.5, 6.5, 3.6, 4, noline=1)
    a.l([(27.5, 59), (29, 60.3), (30.5, 59)], 0.6, 0.6, 14, noline=1)
    point(a, 33, 58.5, 2)
    point(a, 34, 58.5, 2)
    point(a, 44, 57, 15)
    # de dos : le thorax perlé, le noeud du ruban
    a.b([(27, 24), (37, 24), (36, 37), (32, 40), (28, 37)], 'A', back=1, tex='ecaille')
    a.e(31.5, 19, 10.5, 9.5, 'A', back=1)
    for y, r in ((14, 2.2), (20, 1.8), (30, 1.6), (34, 1.4)):
        a.e(32, y, r, r, 9, back=1, noline=1)
    a.b([(32, 27), (24, 24), (26, 31)], 'B', back=1)
    a.b([(32, 27), (40, 24), (38, 31)], 'B', back=1)
    a.b([(31, 28), (26, 39), (30, 38)], 'B', back=1)
    a.b([(33, 28), (38, 39), (34, 38)], 'B', back=1)
    a.e(32, 27, 2, 2, 15, back=1)
    return a


# ---------------------------------------------------------------- Chutmite : sur un livre, les ailes en coussins
def chutmite():
    a = Dessin('#1e1a30 #ffffff #4a4262 #6e6688 #968eac #c4bed4 #8a6a70 #bca098 #e4d2bc #fff6e2 '
               '#1f4a44 #2f7a66 #58a888 #a8dcb8 #e8a040')
    # le gros livre qui lui sert de banc, avec son marque-page
    a.p([(8, 52), (50, 50), (57, 55), (56, 61), (14, 62), (8, 58)], 'C')
    a.p([(14, 56), (56, 55), (55, 59), (15, 60)], 10)
    for y in (57, 58.5):
        a.l([(16, y + 0.2), (54, y - 0.6)], 0.4, 0.4, 8, noline=1)
    a.l([(14, 55), (57, 54)], 0.8, 0.8, 13, noline=1)
    a.p([(45, 58), (49, 58), (50, 64), (47.5, 61.5), (45, 64)], 15)
    a.l([(11, 53), (11, 59)], 0.8, 0.8, 15, noline=1)
    # deux ailes épaisses et molles, qui tombent comme des oreillers
    for s in (-1, 1):
        a.b([(32 + s * 8, 30), (32 + s * 21, 27), (32 + s * 27, 36), (32 + s * 25, 49), (32 + s * 16, 52), (32 + s * 9, 44)], 'A', tex='laine')
        # capitonnées : un bouton au milieu, des plis et des points de couture
        for x, y in ((14, 31), (24, 34), (23, 47), (14, 46)):
            a.l([(32 + s * 19, 39), (32 + s * x, y)], 0.6, 0.3, 4, noline=1)
        for d in range(-90, 100, 24):
            c, n = math.cos(math.radians(d)), math.sin(math.radians(d))
            point(a, 32 + s * (17 + 7.5 * c) - 0.5, 39 + 10 * n, 10)
        a.e(32 + s * 19, 39, 2.4, 2.4, 'C')
        point(a, 32 + s * 19 - 1, 38, 14)
    # antennes en plumeaux rabattus
    for s in (-1, 1):
        a.b([(32 + s * 4, 19), (32 + s * 10, 9), (32 + s * 19, 9), (32 + s * 23, 16), (32 + s * 15, 14), (32 + s * 9, 18)], 'B', tex='plume')
        a.l(courbe([(32 + s * 5, 19), (32 + s * 12, 11.5), (32 + s * 21, 13.5)]), 0.5, 0.5, 7, noline=1)
    # le petit corps de laine et ses pieds qui pendent
    a.e(32, 43, 11, 10, 'B', tex='laine')
    for s in (-1, 1):
        a.e(32 + s * 6, 52.5, 3.6, 3, 'A')
        a.e(32 + s * 6, 53.5, 1.8, 1.2, 9, noline=1, face=1)
    # la tête
    a.e(32, 29, 13, 11.5, 'A', tex='poil')
    a.e(32, 32.5, 10, 7, 10, face=1, noline=1)
    oeil(a, 26.5, 29.5, 3.6, iris=12)
    oeil(a, 37.5, 29.5, 3.6, iris=12)
    a.e(32, 36, 1.2, 1.5, 1, face=1, noline=1)
    for x in (23, 41):
        a.e(x, 35, 2, 1.2, 8, face=1, noline=1)
    # le col de duvet
    for x, y in ((23, 39), (27, 41), (32, 42), (37, 41), (41, 39)):
        a.e(x, y, 3.2, 2.8, 'B')
    # les petites mains qui tiennent le col
    for s in (-1, 1):
        a.e(32 + s * 6, 46, 2.6, 2.4, 'A', face=1)
    # de dos : les ailes repliées sur le dos, leurs motifs, la petite queue en pompon
    for s in (-1, 1):
        a.b([(32 + s * 1, 32), (32 + s * 14, 30), (32 + s * 20, 42), (32 + s * 14, 52), (32 + s * 2, 49)], 'A', back=1, tex='laine')
        a.e(32 + s * 10, 41, 4.5, 5.5, 9, back=1, rot=-s * 20)
        a.e(32 + s * 10, 41, 2.2, 2.8, 4, back=1)
    a.e(32, 49, 4, 3.6, 'B', back=1)
    for x, y in ((28, 24), (36, 24), (32, 28)):
        a.e(x, y, 2, 1.6, 9, back=1, noline=1)
    return a


# ---------------------------------------------------------------- Phalénuit : la nuit dans les ailes, un doigt sur la bouche
def phalenuit():
    a = Dessin('#140f28 #ffffff #4a4262 #6e6688 #968eac #cfc8de #141844 #232c6a #354a94 #5a78c0 '
               '#b88a48 #e8c468 #fff0a8 #fffbe0 #c89aff')
    for s in (-1, 1):
        m = lambda p: [(32 + s * (x - 32), y) for x, y in p]
        # l'aile haute : bord de fourrure grise, dedans la nuit
        a.b(m([(34, 25), (43, 9), (55, 2), (63, 7), (62, 22), (56, 34), (36, 36)]), 'A', tex='plume')
        a.b(m([(36, 26), (45, 12), (55, 6), (60, 10), (58, 22), (52, 31), (37, 33)]), 'B')
        # l'aile basse, qui traîne comme un rideau
        a.b(m([(35, 36), (54, 34), (61, 44), (57, 55), (53, 52), (50, 62), (44, 56), (39, 58), (34, 46)]), 'A', tex='plume')
        a.b(m([(37, 38), (52, 37), (57, 44), (53, 49), (49, 56), (45, 51), (39, 53), (36, 45)]), 'B')
    # les lunes : un croissant d'un côté, la pleine lune de l'autre, les phases en bas
    a.e(12, 17, 6.5, 6.5, 13)
    a.e(15, 15, 5.2, 5.4, 9, noline=1)
    a.e(52, 17, 6.5, 6.5, 13)
    a.e(50.5, 15.5, 4, 4, 14, noline=1)
    for x, y in ((54, 19), (50, 20)):
        a.e(x, y, 1.2, 1.2, 12, noline=1)
    a.e(14, 45, 3.6, 3.6, 12)
    a.e(16, 44, 2.8, 3, 8, noline=1)
    a.e(50, 45, 3.6, 3.6, 12)
    a.p([(50, 41.6), (54, 45), (50, 48.6)], 8, noline=1)
    for x, y, r in ((21, 9, 2.6), (43, 27, 2.2), (9, 28, 1.6), (56, 29, 1.6), (21, 29, 2.0), (45, 12, 1.4), (19, 52, 2.0), (46, 52, 1.6)):
        astre(a, x, y, r, 14)
    for x, y in ((8, 9), (17, 24), (48, 30), (55, 9), (41, 18), (24, 17), (11, 37), (53, 39), (25, 44), (40, 47)):
        point(a, x, y, 10)
    # antennes en grands plumeaux
    for s in (-1, 1):
        a.b([(32 + s * 3, 15), (32 + s * 5, 6), (32 + s * 10, 1), (32 + s * 16, 2), (32 + s * 10, 5), (32 + s * 7, 13)], 'A', tex='plume')
        a.l(courbe([(32 + s * 3.5, 16), (32 + s * 7, 6), (32 + s * 14, 2)]), 0.5, 0.4, 3, noline=1)
    # le corps drapé
    a.b([(25, 30), (39, 30), (41, 46), (36, 58), (32, 61), (28, 58), (23, 46)], 'A', tex='poil')
    for y in (46, 51, 56):
        a.l(courbe([(25, y - 2), (32, y + 1), (39, y - 2)]), 0.8, 0.8, 4, noline=1)
    # la collerette
    for x, y in ((23, 31), (27, 34), (32, 35.5), (37, 34), (41, 31)):
        a.e(x, y, 4, 3.6, 'A')
        a.e(x - 1, y - 1, 1.8, 1.4, 6, noline=1)
    # la tête
    a.e(32, 21.5, 10.5, 10, 'A', tex='poil')
    a.e(32, 24, 8, 6.5, 6, face=1, noline=1)
    oeil(a, 27.5, 21.5, 3, iris=15, doux=1)
    ferme(a, 37, 22, 2.8, bas=1)
    a.e(32.5, 27.5, 1.4, 1.2, 1, face=1, noline=1)
    a.p([(32, 12), (34.5, 15), (32, 18), (29.5, 15)], 13, noline=1, face=1)
    # le doigt sur la bouche : chut
    a.l(courbe([(42, 37), (41, 42), (35, 40)]), 2.4, 2.0, 'A', face=1)
    a.e(34.5, 37.5, 3.2, 3, 10, face=1)
    a.l([(33, 37), (32.8, 26.5)], 2.3, 1.9, 1, face=1, noline=1)
    a.l([(33, 37), (32.8, 27)], 1.3, 1.0, 10, face=1, noline=1)
    a.e(34.5, 37.5, 2.8, 2.6, 10, face=1, noline=1)
    for y in (37, 39):
        a.l([(33, y), (36.5, y - 0.3)], 0.45, 0.45, 7, face=1, noline=1)
    # de dos : la grande lune sur l'échine, la nuque de duvet
    a.b([(24, 26), (40, 26), (41, 46), (32, 60), (23, 46)], 'A', back=1, tex='plume')
    a.e(32, 42, 7, 7, 13, back=1)
    a.e(35, 40, 5.5, 5.8, 4, back=1, noline=1)
    astre(a, 36, 39, 2.4, 14, back=1)
    for x, y in ((25, 30), (32, 32), (39, 30)):
        a.e(x, y, 4.4, 4, 'A', back=1)
    return a


# ---------------------------------------------------------------- Scarabulle : assis, la bulle vide, il cherche
def scarabulle():
    a = Dessin('#10183a #ffffff #1d2a68 #2c4aa0 #4a78d0 #88b8f4 #8890b0 #c8d0e4 #eef2ff #ffffff '
               '#8a4a1e #c87a28 #f5b83a #ffe88a #ff8a9a')
    # la bulle vide, au bout de sa ficelle
    a.b([(33, 8), (40, 2), (53, 3), (61, 11), (58, 21), (48, 24), (40, 22), (33, 27), (35, 19), (31, 15)], 'B')
    for x in (42, 47.5, 53):
        a.e(x, 13.5, 1.3, 1.3, 8, noline=1)
    a.l([(52, 6), (57, 10)], 0.9, 0.9, 2, noline=1)
    # les élytres rondes, derrière
    a.e(35, 45, 17, 15, 'A', rot=-15, tex='metal')
    a.l(courbe([(30, 31), (42, 40), (46, 57)]), 0.8, 0.8, 1, noline=1)
    for x, y, r in ((43, 35, 2.6), (48, 46, 2.2), (39, 55, 1.6)):
        a.e(x, y, r, r, 13, noline=1)
    # pattes assises
    for p in ([(20, 49), (10, 52), (9, 59)], [(36, 52), (46, 55), (46, 61)]):
        a.l(courbe(p), 2.0, 1.6, 'C')
    a.e(8, 60, 3.4, 2.2, 'C')
    a.e(47.5, 61, 3.4, 2.2, 'C')
    # le ventre segmenté
    a.e(26, 48, 10.5, 11, 'C')
    for y in (46, 51, 55):
        a.l(courbe([(18, y - 1), (26, y + 2), (35, y - 1)]), 0.6, 0.6, 11, noline=1)
    # les bras : le menton dans la main
    a.l(courbe([(34, 45), (39, 49), (35, 53)]), 1.8, 1.5, 'A')
    # la tête
    a.e(24, 31, 13, 11.5, 'A', rot=-8)
    a.e(23, 35.5, 9.5, 6, 6, face=1, noline=1)
    oeil(a, 18.5, 32, 3.8, iris=12, sens=1)
    oeil(a, 30, 30.5, 4.2, iris=12, sens=1)
    a.e(25, 39, 1.3, 1.5, 1, face=1, noline=1)
    a.e(13.5, 37.5, 2, 1.2, 15, face=1, noline=1)
    a.e(34, 36, 2, 1.2, 15, face=1, noline=1)
    a.l(courbe([(17, 46), (16, 44), (19, 42)]), 1.8, 1.6, 'A', face=1)
    a.e(20.5, 41.5, 2.8, 2.4, 'C', face=1)
    # la corne et les antennes à massue
    a.p([(21, 22), (22, 13), (26, 18), (27, 22)], 'C')
    for p in ([(15, 23), (10, 17), (6, 19)], [(32, 22), (31, 16), (34, 14)]):
        a.l(courbe(p), 0.9, 0.8, 4)
        a.e(p[-1][0], p[-1][1], 2.6, 2, 'C', rot=25)
    # la ficelle de la bulle, nouée à la corne
    a.l(courbe([(23, 15), (27, 12), (30, 19), (35, 23)]), 0.5, 0.5, 1, noline=1)
    # de dos : les deux élytres, la suture et leurs points
    a.e(31, 45, 17, 16, 'A', back=1, tex='metal')
    a.l([(31, 30), (31, 61)], 0.9, 0.9, 1, back=1, noline=1)
    a.b([(27, 30), (35, 30), (31, 38)], 'C', back=1)
    for x, y, r in ((22, 40, 3.2), (40, 40, 3.2), (24, 52, 2.2), (38, 52, 2.2)):
        a.e(x, y, r, r, 13, back=1)
        a.e(x - 0.6, y - 0.6, r * 0.4, r * 0.4, 14, back=1, noline=1)
    a.l(courbe([(15, 38), (17, 52), (24, 58)]), 0.8, 0.8, 6, back=1, noline=1)
    return a


# ---------------------------------------------------------------- Lexicarabe : bousier des mots, il roule sa boule
def lexicarabe():
    a = Dessin('#10183a #ffffff #1d2a68 #2c4aa0 #4a78d0 #88b8f4 #9a7a58 #d0b48c #f4e4c4 #fffaec '
               '#8a4a1e #c87a28 #f5b83a #ffe88a #e8546a')
    # la boule de mots : des bandes de papier collées
    a.e(41, 25, 22, 22, 'B', tex='papier')
    bandes = (([(23, 14), (37, 5), (41, 11), (27, 20)], 10), ([(43, 5), (59, 13), (55, 20), (40, 12)], 15),
              ([(30, 22), (53, 18), (54, 26), (31, 30)], 10), ([(47, 30), (63, 25), (63, 33), (50, 38)], 13),
              ([(23, 31), (43, 33), (41, 41), (22, 38)], 9), ([(41, 40), (58, 36), (55, 44), (43, 47)], 10))  # fmt: skip
    for p, c in bandes:
        a.l(p + p[:1], 0.8, 0.8, 7, noline=1)
        a.p(p, c)
    # l'écriture : des mots en jambages
    for x, y, dx, dy, n in ((27, 14.5, 2.8, -1.7, 4), (43, 9.5, 3, 1.6, 4), (33, 26, 3.6, -0.7, 6), (50, 33, 3.2, -1, 4),
                            (26, 35, 3.2, 0.4, 5), (44, 42.5, 3, -0.8, 4)):  # fmt: skip
        for i in range(n):
            X, Y = x + dx * i, y + dy * i
            a.l([(X, Y - 1.8 + (i % 3 == 1)), (X, Y + 1.2), (X + 1.6, Y + 0.6 - (i % 2) * 1.6)], 0.55, 0.55, 1, noline=1)
    # quelques lettres qui dépassent et qui tombent
    for x, y in ((21, 9), (60, 44)):
        a.l([(x - 2.5, y + 3), (x, y - 3), (x + 2.5, y + 3)], 0.8, 0.8, 13)
        a.l([(x - 1.2, y + 0.8), (x + 1.2, y + 0.8)], 0.6, 0.6, 13, noline=1)
    a.l([(56, 54), (60, 54), (56, 60), (60, 60)], 0.8, 0.8, 13)
    # les pattes arrière, qui poussent la boule très haut
    a.l(courbe([(31, 46), (40, 36), (44, 45), (41, 46)]), 2.4, 1.6, 'C')
    a.l(courbe([(30, 50), (44, 52), (50, 45)]), 2.6, 1.6, 'C')
    a.e(50, 45, 3, 2.4, 'C', rot=-35)
    # le gros corps basculé, élytres en l'air
    a.e(27, 46, 14, 11, 'A', rot=-38, tex='metal')
    a.l(courbe([(19, 50), (27, 43), (37, 39)]), 0.8, 0.8, 1, noline=1)
    for x, y in ((24, 42), (31, 45), (33, 39)):
        a.e(x, y, 1.6, 1.6, 13, noline=1)
    # les pattes avant, plantées au sol
    a.l(courbe([(22, 53), (27, 58), (33, 61)]), 2.4, 1.8, 'C')
    a.l(courbe([(13, 52), (5, 55), (4, 61)]), 2.4, 1.8, 'C')
    a.e(5.5, 61.5, 4, 2.2, 'C')
    a.e(34.5, 61.5, 4, 2.2, 'C')
    # la tête, tournée vers nous, fière et essoufflée
    for p in ([(10, 36), (6, 28), (9, 24)], [(21, 35), (21, 26), (16, 22)]):
        a.l(courbe(p), 1.0, 0.9, 4)
        a.e(p[-1][0], p[-1][1], 3, 2.2, 'C', rot=-35)
    a.e(15, 45, 12.5, 11, 'A')
    a.p([(8, 36), (7, 31), (12, 34.5), (16, 30), (19, 35), (24, 33), (23, 39)], 'C')
    a.e(14.5, 49.5, 9, 5.5, 6, face=1, noline=1)
    oeil(a, 10, 45, 3.6, iris=12, sens=1)
    oeil(a, 21, 44, 3.6, iris=12, sens=1)
    # les lunettes de lecture, sur le bout du nez
    for x, y in ((10.5, 49), (21, 48)):
        anneau(a, x, y, 4.4, 2.6, 0.7, 13, de=0, a_=180, face=1)
        a.l([(x - 4.4, y), (x + 4.4, y)], 0.7, 0.7, 13, face=1, noline=1)
    a.l([(14.5, 49), (16.8, 48.5)], 0.6, 0.6, 13, face=1, noline=1)
    a.l(courbe([(13, 53.5), (15.5, 54.5), (18, 53)]), 0.7, 0.7, 1, face=1, noline=1)
    # de dos : la boule passe devant les élytres, on voit le pousseur dessous
    a.e(29, 48, 15, 13, 'A', back=1, tex='metal')
    a.l([(29, 36), (29, 60)], 0.9, 0.9, 1, back=1, noline=1)
    a.b([(24, 36), (34, 36), (29, 45)], 'C', back=1)
    for x, y in ((21, 45), (37, 45), (22, 54), (36, 54)):
        a.e(x, y, 2.4, 2.4, 13, back=1)
    return a


# ---------------------------------------------------------------- les escargots : des yeux au bout de tiges, et là seulement
def tige(a, pts, r, sens=0, **o):
    """Une vraie tige d'escargot, droite et charnue, avec son oeil qui cligne au bout."""
    a.l(courbe(pts), 1.9, 1.5, 'B')
    x, y = pts[-1]
    a.e(x, y, r + 1.4, r + 1.7, 'B')
    oeil(a, x, y, r, sens=sens, **o)


def tige_de_dos(a, pts, r):
    a.l(courbe(pts), 2.0, 1.6, 'B', back=1)
    x, y = pts[-1]
    a.e(x, y, r, r + 0.3, 'B', back=1)


def de_face_seulement(a):
    """Tout ce qui est déjà dessiné disparaît de dos : la vue de dos est ensuite dessinée entière, plus haut."""
    for forme in a.shapes:
        forme[3]['face'] = 1


# ---------------------------------------------------------------- Colimaçot : timide, à moitié rentré chez lui
def colimacot():
    a = Dessin('#331c22 #ffffff #6e3a34 #a05a48 #e09a5a #ffc888 #b89878 #e4cca0 #f8ecc8 #fffaea '
               '#1c5a62 #2e8a8c #7fd8d0 #d0fff4 #e85a6a')
    # le filet de bave, pointillé : un raisonnement par jour
    for x in (49, 55, 60):
        a.e(x, 61, 1.8, 1, 13, noline=1)
    # la coquille, un peu grande pour lui, avec sa seule fenêtre
    a.e(38, 42, 20, 19, 'A')
    anneau(a, 39, 42, 15, 14.5, 1.0, 4, de=-80, a_=200)
    anneau(a, 41, 43, 9.5, 9, 1.0, 4, de=0, a_=300)
    anneau(a, 42, 43, 4, 4, 0.9, 4, de=90, a_=360)
    anneau(a, 38, 42, 17.5, 16.5, 0.9, 6, de=190, a_=295)
    a.e(48, 34, 4.8, 4.8, 9)
    a.e(48, 34, 3.2, 3.2, 13, noline=1)
    a.l([(48, 31), (48, 37)], 0.5, 0.5, 9, noline=1)
    a.l([(45, 34), (51, 34)], 0.5, 0.5, 9, noline=1)
    # le pied, presque tout rentré
    a.b([(8, 57), (18, 53), (34, 55), (50, 58), (42, 62.5), (14, 62.5)], 'B')
    for x in (33, 40):
        a.e(x, 59, 1.2, 0.9, 8, noline=1)
    # l'ouverture sombre où il se cache
    a.e(23, 47, 13.5, 13, 3, rot=20)
    # la tête qui dépasse à peine, le menton rentré
    a.b([(9, 49), (14, 41), (24, 40), (31, 46), (29, 55), (18, 58), (11, 55)], 'B')
    a.l(courbe([(17, 52), (18.5, 50.8), (20, 52), (21.5, 50.8)]), 0.6, 0.6, 1, face=1, noline=1)
    for x in (13.5, 26):
        a.e(x, 49.5, 2.6, 1.6, 15, face=1, noline=1)
        a.l([(x - 1, 50.5), (x + 0.2, 48.6)], 0.35, 0.35, 9, face=1, noline=1)
    # le bord de la coquille qu'il tire sur lui comme une couverture
    anneau(a, 23, 47, 13.5, 13, 2.2, 5, de=200, a_=345, rot=20)
    anneau(a, 23, 47, 14.8, 14.3, 0.7, 3, de=200, a_=345, rot=20)
    # les deux tiges, l'une haute, l'autre qui n'ose pas
    tige(a, [(15, 43), (10, 32), (9, 21)], 3.8, sens=1)
    tige(a, [(24, 42), (25, 35), (23, 28)], 3.8, sens=1)
    de_face_seulement(a)
    # de dos : la nuque et les tiges d'un côté, la grande spirale vue de derrière
    tige_de_dos(a, [(16, 34), (11, 24), (9, 15)], 4.2)
    tige_de_dos(a, [(22, 33), (22, 23), (20, 17)], 4.2)
    a.e(19, 39, 10, 11, 'B', back=1)
    a.b([(8, 49), (20, 44), (46, 47), (58, 52), (36, 56), (12, 54)], 'B', back=1)
    for y in (36, 41):
        a.l(courbe([(11, y - 1), (15, y + 1.5), (20, y)]), 0.6, 0.6, 8, back=1, noline=1)
    a.e(37, 30, 19, 19, 'A', back=1)
    spire = [(37 + (16.5 - t * 1.45) * math.cos(t - 2.6), 30 + (16.5 - t * 1.45) * math.sin(t - 2.6))
             for t in [i * 0.22 for i in range(49)]]  # fmt: skip
    a.l(spire, 1.5, 0.9, 3, back=1, noline=1)
    a.l([(x - 1, y - 1.1) for x, y in spire[:30]], 0.7, 0.5, 6, back=1, noline=1)
    a.e(46, 20, 2.6, 2.6, 13, back=1)
    return a


# ---------------------------------------------------------------- Spiralente : dressé, étiré, le plan en main
def spiralente():
    a = Dessin('#331c22 #ffffff #6e3a34 #a05a48 #e09a5a #ffc888 #b89878 #e4cca0 #f8ecc8 #fffaea '
               '#16486a #24709a #58b8d8 #c8f0ff #e85a6a')

    def vrille(tours, **o):
        for x, y, rx, ry in tours:
            a.e(x, y, rx, ry, 'A', rot=-14, **o)
            a.l(courbe([(x - rx * 0.86, y - ry * 0.1), (x, y + ry * 0.5), (x + rx * 0.84, y - ry * 0.45)]), 0.6, 0.6, 9,
                noline=1, **o)  # fmt: skip

    def croix(x, y, c=15, r=1.5, **o):
        a.l([(x - r, y - r), (x + r, y + r)], 0.6, 0.6, c, noline=1, **o)
        a.l([(x - r, y + r), (x + r, y - r)], 0.6, 0.6, c, noline=1, **o)

    for x in (54, 60):
        a.e(x, 61.5, 1.8, 1, 13, noline=1)
    # la coquille : une haute vrille, presque droite
    vrille(((44, 46, 15, 12), (47.5, 34, 11.5, 9), (50.5, 24, 8.5, 7), (53, 16, 6, 5), (55, 10, 3.8, 3.4)))
    a.l([(55.5, 8), (58, 2)], 1.4, 0.5, 13)
    anneau(a, 45, 47, 8, 7, 0.8, 13, de=-60, a_=250)
    anneau(a, 46, 48, 3.8, 3.4, 0.7, 13, de=40, a_=330)
    croix(52, 34)
    croix(54, 52)
    # le pied, ramassé sur la pointe
    a.b([(14, 57), (22, 52), (36, 52), (50, 57), (44, 62.5), (18, 62.5)], 'B')
    # le cou, tout étiré
    a.b([(16, 24), (26, 24), (25, 34), (30, 46), (33, 57), (18, 58), (22, 45), (18, 34)], 'B')
    for y in (49, 53, 57):
        a.l([(23, y), (28, y + 0.6)], 0.6, 0.6, 8, noline=1)
    # la tête levée au bout, et les tiges aux aguets
    tige(a, [(17, 17), (12, 12), (9, 7)], 3.4, sens=1)
    tige(a, [(24, 16), (30, 12), (32, 7)], 3.4, sens=-1)
    a.e(20.5, 22, 10, 9.5, 'B')
    a.l(courbe([(16, 25.5), (18, 24.5), (20.5, 26), (23, 24.8)]), 0.7, 0.7, 1, face=1, noline=1)
    for x in (14, 27):
        a.e(x, 23, 2, 1.3, 15, face=1, noline=1)
    # le plan, déroulé à bout de bras
    a.p([(3, 33), (14, 30), (26, 33), (37, 30), (36, 46), (26, 49), (14, 46), (4, 49)], 'C')
    a.p([(14, 30), (26, 33), (26, 49), (14, 46)], 12)
    a.l([(7, 44), (7, 37), (12, 36), (12, 41), (19, 41), (19, 35), (23, 36), (23, 43), (31, 43), (31, 37)], 0.6, 0.6, 14, noline=1)
    for x in (14, 26):
        a.l([(x, 31 + (x > 20) * 2), (x, 46 + (x > 20) * 2)], 0.5, 0.5, 11, noline=1)
    astre(a, 9, 42, 2, 15)
    croix(31, 37)
    a.l([(4, 33), (5, 49)], 1.4, 1.4, 14)
    a.l([(36, 30), (35, 46)], 1.4, 1.4, 14)
    a.e(5, 42, 3, 2.8, 'B')
    a.e(34.5, 40, 3, 2.8, 'B')
    de_face_seulement(a)
    # de dos : le long cou, les tiges, les bords du plan qui dépassent, puis la vrille et son chemin
    tige_de_dos(a, [(15, 17), (10, 11), (8, 6)], 3.8)
    tige_de_dos(a, [(21, 16), (23, 9), (23, 5)], 3.8)
    a.p([(3, 31), (20, 34), (20, 48), (4, 46)], 'C', back=1)
    a.l([(3, 31), (4, 46)], 1.4, 1.4, 14, back=1)
    a.b([(12, 20), (23, 20), (22, 34), (30, 47), (18, 56), (16, 40)], 'B', back=1)
    a.e(18, 20, 10, 9.5, 'B', back=1)
    for y in (24, 29, 34):
        a.l(courbe([(14, y - 1), (18, y + 1.5), (22, y)]), 0.6, 0.6, 8, back=1, noline=1)
    vrille(((39, 41, 18, 13), (42, 28.5, 13.5, 10), (45, 18, 9.5, 7.5), (47.5, 10, 6, 5), (49, 5, 3.6, 3)), back=1)
    a.l([(30, 46), (37, 46), (37, 37), (45, 37), (45, 27), (48, 27), (48, 17)], 0.7, 0.7, 13, back=1, noline=1)
    croix(30, 46, 14, 2, back=1)
    croix(48, 16, 15, 2, back=1)
    return a


# ---------------------------------------------------------------- Labyrescargot : sa maison le dépasse, on y habite
def labyrescargot():
    a = Dessin('#2c1824 #ffffff #6e3a34 #a05a48 #e09a5a #ffc888 #a8866e #dcc098 #f8ecc8 #fffaea '
               '#1c5a62 #2e8a8c #7fd8d0 #d0fff4 #d8485a')

    def fenetre(x, y, **o):
        a.e(x, y, 2.8, 3.3, 3, **o)
        a.e(x, y, 1.7, 2.2, 13, noline=1, **o)
        a.l([(x, y - 2.3), (x, y + 2.3)], 0.4, 0.4, 3, noline=1, **o)

    def habitant(x, y, **o):
        # une grande fenêtre ouverte, et quelqu'un qui fait signe
        a.p([(x - 6, y - 6), (x + 6, y - 6), (x + 6, y + 6), (x - 6, y + 6)], 3, **o)
        a.p([(x - 4.8, y - 4.8), (x + 4.8, y - 4.8), (x + 4.8, y + 5), (x - 4.8, y + 5)], 13, noline=1, **o)
        a.e(x - 1, y + 4, 3.6, 3, 15, noline=1, **o)
        a.e(x - 1, y - 0.5, 3, 3, 4, noline=1, **o)
        a.e(x - 1, y + 0.3, 2.3, 2.3, 10, noline=1, **o)
        point(a, x - 2.5, y - 0.5, 1, **o)
        point(a, x - 0.2, y - 0.5, 1, **o)
        a.l([(x + 1.5, y + 3), (x + 4, y - 1)], 0.8, 0.8, 15, noline=1, **o)
        a.e(x + 4, y - 2, 1.2, 1.2, 10, noline=1, **o)
        a.l([(x - 7, y + 6.5), (x + 7, y + 6.5)], 1.1, 1.1, 9, **o)

    # la grande spirale, qui porte tout
    a.e(39, 46, 23, 15.5, 'A')
    anneau(a, 40, 46, 17, 11.5, 1.0, 3, de=-30, a_=250)
    anneau(a, 42, 47, 10, 7, 1.0, 3, de=60, a_=350)
    anneau(a, 39, 46, 20.5, 13.5, 0.8, 6, de=190, a_=300)
    # le premier étage, large, et sa corniche
    a.p([(20, 36), (23, 20), (58, 20), (61, 37)], 'B')
    a.p([(15, 23), (22, 15), (59, 15), (63.5, 23)], 15)
    for x in (26, 34, 42, 50):
        a.l([(x, 21.5), (x + 2.5, 17)], 0.5, 0.5, 3, noline=1)
    # le deuxième étage, de travers, et son toit pointu
    a.p([(29, 17), (30, 7), (47, 6), (48, 17)], 'A')
    a.p([(25, 9), (38, 0.5), (52, 8)], 'C')
    a.p([(45, 4), (45, 0.5), (48.5, 0.5), (48.5, 6)], 'B')
    for x, y, r in ((52, 2.5, 1.6), (58, 3.5, 2.2)):
        a.e(x, y, r, r, 10, noline=1)
    fenetre(34, 12)
    fenetre(43, 12)
    fenetre(28, 28)
    habitant(47, 28)
    # l'escalier et la porte d'en bas
    for i in range(5):
        a.p([(50 + i * 2.2, 38 + i * 2.8), (58 + i * 1.1, 38 + i * 2.8), (58 + i * 1.1, 40 + i * 2.8), (50 + i * 2.2, 40 + i * 2.8)], 9)
    a.b([(37, 45), (37.5, 40), (40.5, 37.5), (43.5, 40), (44, 45)], 12)
    point(a, 42, 42, 14)
    # le pied, énorme, étalé sous le poids
    a.b([(1, 57), (10, 50), (28, 53), (46, 56), (63, 58), (58, 63.5), (24, 63.5), (4, 63)], 'B')
    a.l(courbe([(8, 60.5), (28, 61.5), (56, 60.5)]), 0.7, 0.7, 8, noline=1)
    for x, y in ((31, 58), (39, 59), (47, 59.5), (55, 60)):
        a.e(x, y, 1.6, 1.1, 8, noline=1)
    # la tête, basse, sous tout ce monde
    tige(a, [(9, 45), (6, 36), (7, 27)], 4, sens=1)
    tige(a, [(20, 43), (21, 32), (18, 22)], 4.2, sens=1)
    a.b([(3, 50), (7, 42), (18, 40), (27, 46), (28, 57), (16, 60), (5, 58)], 'B')
    for x in (7, 24):
        a.e(x, 49, 2.2, 1.4, 15, face=1, noline=1)
    # la moustache de vieux guide
    for s in (-1, 1):
        m = [(15.5, 50), (15.5 + s * 6, 49), (15.5 + s * 13, 55), (15.5 + s * 7, 55), (15.5, 54)]
        a.l(m + m[:1], 0.8, 0.8, 3, face=1, noline=1)
        a.b(m, 10, face=1)
        a.l([(15.5 + s * 2, 51), (15.5 + s * 10, 54)], 0.5, 0.5, 2, face=1, noline=1)
    a.e(15.5, 50, 2.2, 1.8, 8, face=1)
    de_face_seulement(a)
    # de dos : la nuque et les tiges, puis la maison vue de derrière, habitée aussi, et le lierre
    tige_de_dos(a, [(12, 36), (8, 27), (7, 20)], 4)
    tige_de_dos(a, [(17, 34), (17, 25), (15, 18)], 4)
    a.e(14, 41, 10, 11, 'B', back=1)
    a.b([(4, 49), (20, 45), (52, 49), (60, 55), (30, 58), (8, 56)], 'B', back=1)
    a.e(37, 43, 22, 14, 'A', back=1)
    anneau(a, 37, 43, 17, 10.5, 1.1, 3, back=1, de=-60, a_=240)
    anneau(a, 38, 44, 10, 6, 1.1, 3, back=1, de=30, a_=330)
    a.p([(19, 33), (22, 18), (54, 18), (57, 34)], 'B', back=1)
    a.p([(15, 21), (21, 13), (55, 13), (60, 21)], 15, back=1)
    a.p([(28, 15), (29, 6), (45, 5), (46, 15)], 'A', back=1)
    a.p([(24, 8), (37, 0.5), (50, 7)], 'C', back=1)
    fenetre(33, 10, back=1)
    fenetre(46, 26, back=1)
    habitant(30, 26, back=1)
    a.l(courbe([(52, 52), (55, 43), (51, 35), (54, 25)]), 0.9, 0.7, 12, back=1, noline=1)
    for x, y in ((53, 47), (56, 41), (51, 36), (53, 28)):
        a.e(x, y, 2, 1.5, 13, back=1)
    return a


# ---------------------------------------------------------------- Fossilence : une pierre étiquetée qui se tait
def fossilence():
    a = Dessin('#201c2a #ffffff #3f3a52 #6a6478 #948ca0 #c2bcc8 #8a7660 #b8a88c #d8cfb8 #f6f0dc '
               '#1f5a58 #3a9080 #6cd0a8 #c8ffe4 #c8583a')
    # le bloc de roche dont il n'est jamais sorti, taillé à pans cassés
    bloc = [(17, 30), (26, 18), (42, 15), (48, 21), (55, 22), (60, 38), (56, 46), (59, 57), (30, 58), (20, 50)]
    a.p(bloc, 'A', tex='pierre')
    a.p([(26, 18), (42, 15), (48, 21), (36, 23), (28, 24), (17, 30)], 5, noline=1)
    a.p([(55, 22), (60, 38), (56, 46), (59, 57), (50, 57), (52, 40)], 3, noline=1)
    r = [(39 + (15 - t * 1.9) * math.cos(t - 0.3), 37 + (15 - t * 1.9) * math.sin(t - 0.3)) for t in [i * 0.25 for i in range(30)]]
    a.l(r, 1.6, 0.8, 3, noline=1)
    a.l([(x - 0.8, y - 1) for x, y in r[:22]], 0.6, 0.5, 6, noline=1)
    for d in range(-150, 90, 24):
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
        a.l([(39 + c * 16.5, 37 + s * 16), (39 + c * 11.5, 37 + s * 11)], 0.8, 0.5, 6, noline=1)
    a.l([(48, 21), (45, 27), (49, 30), (47, 35)], 0.6, 0.5, 1, noline=1)
    # le sable qui le retient
    a.b([(3, 61), (14, 55), (30, 57), (46, 54), (62, 60), (50, 63), (16, 63)], 'B')
    for x, y in ((12, 60), (24, 61), (40, 59), (52, 60)):
        point(a, x, y, 7)
    # la mousse et la pousse du temps
    a.b([(24, 21), (29, 17), (35, 19), (40, 18), (43, 22), (36, 23), (30, 24)], 'C', tex='feuille')
    a.l([(34, 19), (34, 12)], 0.6, 0.6, 12)
    a.e(31.5, 12, 3, 1.8, 'C', rot=25)
    a.e(37, 10.5, 3, 1.8, 'C', rot=-30)
    # le petit corps mou qui dépasse, à peine
    a.b([(9, 42), (19, 37), (27, 42), (30, 53), (20, 56), (8, 53)], 'B')
    for x, y in ((11, 54), (17, 56), (24, 55)):
        a.l(courbe([(x + 2, 51), (x, y), (x - 3, y - 0.5)]), 2.2, 1.0, 'B')
    a.b([(8, 43), (12, 34), (22, 33), (28, 40), (26, 39), (18, 38)], 'A')
    oeil(a, 13, 45, 3.2, iris=12, sens=1)
    oeil(a, 23, 45, 3.2, iris=12, sens=1)
    for x in (13, 23):
        a.l([(x - 4, 42.4), (x + 4, 42.4)], 1.6, 1.6, 8, face=1, noline=1)
        a.l([(x - 3.6, 43.6), (x + 3.6, 43.6)], 0.5, 0.5, 1, face=1, noline=1)
    # la bouche, scellée de silence
    a.l([(15, 50.5), (21, 50.5)], 0.7, 0.7, 1, face=1, noline=1)
    for x in (16, 18, 20):
        a.l([(x, 49.3), (x, 51.8)], 0.45, 0.45, 1, face=1, noline=1)
    # l'étiquette de musée, au bout de sa ficelle
    a.l(courbe([(50, 24), (57, 28), (55, 38), (56, 41)]), 0.5, 0.5, 15, noline=1)
    a.p([(52, 41), (61, 43), (59, 54), (50, 52)], 10)
    a.e(55.5, 43.5, 1, 1, 1, noline=1)
    for y in (47, 49.5):
        a.l([(53, y - 0.5), (58, y + 0.5)], 0.5, 0.5, 7, noline=1)
    # de dos : toute l'empreinte, les pans cassés et l'étiquette
    a.p([(8, 34), (16, 20), (34, 16), (43, 23), (52, 25), (56, 43), (50, 50), (53, 61), (12, 61), (6, 48)], 'A', back=1, tex='pierre')
    a.p([(16, 20), (34, 16), (43, 23), (26, 24), (8, 34)], 5, back=1, noline=1)
    a.l([(x - 8, y + 3) for x, y in r], 1.7, 0.8, 3, back=1, noline=1)
    a.l([(x - 8.8, y + 2) for x, y in r[:22]], 0.6, 0.5, 6, back=1, noline=1)
    for d in range(0, 360, 26):
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
        a.l([(31 + c * 18, 40 + s * 17), (31 + c * 13.5, 40 + s * 12.5)], 0.8, 0.5, 6, back=1, noline=1)
    a.b([(20, 24), (27, 20), (35, 23), (42, 22), (40, 27), (30, 27), (23, 29)], 'C', back=1, tex='feuille')
    a.l([(30, 23), (30, 15)], 0.6, 0.6, 12, back=1)
    a.e(27.5, 15, 3, 1.8, 'C', rot=25, back=1)
    a.e(33, 13.5, 3, 1.8, 'C', rot=-30, back=1)
    a.l([(45, 29), (51, 41)], 0.5, 0.5, 15, back=1, noline=1)
    a.p([(47, 40), (56, 42), (54, 52), (45, 50)], 10, back=1)
    a.e(50.5, 43, 1, 1, 1, back=1, noline=1)
    a.l([(48, 47), (53, 48)], 0.5, 0.5, 7, back=1, noline=1)
    return a


# ---------------------------------------------------------------- Ammonoir : l'abysse nacré, la mer dort dedans
def ammonoir():
    a = Dessin('#07060f #ffffff #171430 #2a2650 #443e78 #7068a8 #5a4a80 #9a84bc #d8c0e0 #fbeaf4 '
               '#145a6a #22948c #58dcb4 #c8ffe8 #ff9ac8')
    # les longs bras qui flottent
    for p, w in (([(16, 41), (8, 47), (5, 56), (10, 60), (12, 57)], 3.2), ([(20, 45), (16, 54), (20, 61), (26, 60)], 3),
                 ([(25, 46), (29, 53), (27, 58), (33, 63)], 2.8), ([(28, 45), (38, 52), (37, 58), (44, 61), (47, 57)], 2.6),
                 ([(13, 37), (4, 38), (2, 46), (5, 48)], 2.4)):  # fmt: skip
        a.l(courbe(p), w, 0.8, 'B')
        for x, y in p[1:-1]:
            a.e(x, y, 1, 1, 13, noline=1)
    # la grande coquille noire
    a.e(37, 26, 25, 24, 'A')
    # les cloisons nacrées, en rayons courbes
    for i, d in enumerate(range(-200, 100, 27)):
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
        c2, s2 = math.cos(math.radians(d + 16)), math.sin(math.radians(d + 16))
        a.l(courbe([(37 + c * 14, 26 + s * 13), (37 + c2 * 19, 26 + s2 * 18), (37 + c * 23.5, 26 + s * 22.5)]), 0.9, 0.7,
            (8, 12, 9, 6)[i % 4], noline=1)
    anneau(a, 37, 26, 23.5, 22.5, 0.8, 9, de=185, a_=262)
    # le coeur de la spirale : un hublot sur la mer disparue
    a.e(39, 25, 13, 12.5, 7)
    a.e(39, 25, 11, 10.5, 11, noline=1)
    a.p([(28.5, 27), (32, 24.5), (36, 27.5), (40, 25), (44, 28), (49.5, 25), (48, 32), (43, 35), (34, 34.5), (30, 31)], 12, noline=1)
    a.l(courbe([(29, 27), (32, 25), (36, 28), (40, 26), (44, 29), (49, 26)]), 0.6, 0.6, 14, noline=1)
    a.p([(37, 24), (44, 24), (42, 26.5), (39, 26.5)], 9, noline=1)
    a.p([(40.5, 17), (40.5, 23), (36.5, 23)], 10, noline=1)
    a.e(45, 19, 2, 2, 10, noline=1)
    point(a, 33, 19, 2)
    point(a, 35, 17, 14)
    # la capuche de nacre et la tête
    a.e(20, 40, 13, 11.5, 'A', rot=-15)
    a.b([(6, 36), (13, 27), (27, 28), (34, 36), (24, 33), (15, 33)], 'B')
    a.e(14, 31.5, 2, 1.2, 10, rot=-25, noline=1)
    for x, y in ((20, 30.5), (27, 33)):
        a.e(x, y, 1.6, 1.2, 12, noline=1)
    oeil(a, 16, 40, 5, iris=13, sens=-1, doux=-1)
    ferme(a, 28, 41, 2.8, c=13, bas=1)
    a.l(courbe([(19, 47.5), (22, 48.5), (25, 47)]), 0.6, 0.6, 13, face=1, noline=1)
    a.e(10, 46, 2, 1.2, 15, face=1, noline=1)
    # bulles et perle
    for x, y, r in ((5, 25, 2.4), (9, 14, 1.6), (6, 7, 1.0), (59, 55, 2.6), (54, 60, 1.4)):
        anneau(a, x, y, r, r, 0.6, 13, face=1)
        point(a, x - 1, y - 1, 2, face=1)
    # de dos : sous la coquille, la tête encapuchonnée et ses bras qui s'étalent ; reflets de nacre et bulles
    for p, w in (([(40, 34), (50, 36), (55, 43), (52, 48), (49, 45)], 3.2), ([(36, 38), (42, 45), (41, 51), (47, 52)], 3.2),
                 ([(30, 39), (30, 45), (34, 50), (31, 55)], 3.0), ([(24, 36), (18, 42), (20, 49), (15, 52)], 3.2),
                 ([(20, 31), (11, 33), (9, 41), (13, 45), (16, 42)], 3.2)):  # fmt: skip
        a.l(courbe(p), w, 1.0, 'B', back=1)
        for x, y in p[1:-1]:
            a.e(x, y, 1.2, 1.2, 13, back=1, noline=1)
    a.e(31, 34, 13, 9, 'B', back=1)
    for x, y in ((24, 37), (31, 39), (38, 37)):
        a.e(x, y, 1.8, 1.2, 13, back=1, noline=1)
    a.e(33, 19, 19, 18, 'A', back=1)
    s = [(33 + (17 - t * 1.8) * math.cos(t - 1.6), 19 + (16 - t * 1.7) * math.sin(t - 1.6)) for t in [i * 0.2 for i in range(44)]]
    a.l(s, 1.3, 0.7, 9, back=1, noline=1)
    for i, d in enumerate(range(0, 360, 30)):
        c, sn = math.cos(math.radians(d)), math.sin(math.radians(d))
        c2, s2 = math.cos(math.radians(d + 17)), math.sin(math.radians(d + 17))
        a.l(courbe([(33 + c * 11.5, 19 + sn * 11), (33 + c2 * 14.5, 19 + s2 * 14), (33 + c * 17.5, 19 + sn * 16.5)]), 0.8, 0.6,
            (8, 12, 6)[i % 3], back=1, noline=1)
    anneau(a, 33, 19, 16.5, 15.5, 1.2, 10, de=190, a_=260, back=1)
    a.e(24, 10, 2.4, 1.5, 10, rot=-38, back=1, noline=1)
    a.e(33, 19, 3.2, 3.2, 13, back=1)
    point(a, 32, 17, 2, back=1)
    for x, y, rr in ((10, 17, 2.8), (13, 8, 1.6), (54, 22, 2.2), (55, 10, 1.3), (9, 26, 1.1)):
        anneau(a, x, y, rr, rr, 0.6, 13, back=1)
        point(a, x - 1, y - 1, 2, back=1)
    return a


# ---------------------------------------------------------------- Souvenille : la coquille-éventail aux souvenirs
def souvenille():
    a = Dessin('#3a1430 #ffffff #7a3264 #b05a88 #e8a0b8 #ffd0d8 #a8786a #dcb498 #fff0e0 #fffaf2 '
               '#1f6a70 #3aa8a0 #8ce0c8 #e0fff0 #ffc83a')

    def coquille(cx, cy, pre, **o):
        # un éventail de Saint-Jacques : lobes au bord, côtes qui partent de la charnière
        bord = []
        for i in range(29):
            d = math.radians(190 + i * (160 / 28) * 1.0) - 0.05
            k = 1 + 0.07 * abs(math.sin(i * math.pi / 4))
            bord.append((cx + 27 * k * math.cos(d), cy + 37 * k * math.sin(d)))
        a.p(bord + [(cx + 12, cy + 2), (cx + 7, cy + 7), (cx - 7, cy + 7), (cx - 12, cy + 2)], 'A', **o)
        for d in (202, 225, 248, 270, 292, 315, 338):
            c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
            a.l([(cx, cy + 3), (cx + 25.5 * c, cy + 35 * s)], 0.5, 1.5, 6, noline=1, **o)
            a.l([(cx + 2 * c + 1.6, cy + 3), (cx + 25 * c + 1.8, cy + 34 * s + 1)], 0.4, 0.7, 4, noline=1, **o)

    def souvenirs(dx, dy, **o):
        P = lambda pts: [(x + dx, y + dy) for x, y in pts]
        # la photo, le coquelicot, la clé, le ticket, le bouton
        a.p(P([(9, 17), (22, 13), (25, 27), (12, 31)]), 10, **o)
        a.p(P([(11.5, 18), (20.5, 15.5), (22, 23.5), (13, 26)]), 13, noline=1, **o)
        a.p(P([(12, 24), (16, 20), (19, 23), (22, 22), (22, 23.5), (13, 26)]), 12, noline=1, **o)
        a.e(19 + dx, 18.5 + dy, 1.8, 1.8, 15, noline=1, **o)
        a.e(16 + dx, 15 + dy, 1.4, 1.4, 4, **o)
        a.p(P([(38, 8), (51, 13), (48, 22), (35, 17)]), 15, **o)
        a.l(P([(39, 12), (47, 15)]), 0.6, 0.6, 7, noline=1, **o)
        a.l(P([(38, 15), (43, 17)]), 0.6, 0.6, 7, noline=1, **o)
        anneau(a, 49 + dx, 27 + dy, 3, 3, 1.0, 15, **o)
        a.l(P([(49, 30), (49, 39)]), 0.9, 0.9, 15, **o)
        a.l(P([(49, 36), (52, 36)]), 0.7, 0.7, 15, **o)
        a.l(P([(49, 39), (52, 39)]), 0.7, 0.7, 15, **o)
        for x, y in ((30, 9), (34, 7), (34.5, 11), (30.5, 12.5)):
            a.e(x + dx, y + dy, 2.6, 2.6, 'C', **o)
        a.e(32 + dx, 10 + dy, 1.6, 1.6, 14, noline=1, **o)
        a.e(30 + dx, 22 + dy, 3.2, 3.2, 'B', **o)
        for x, y in ((29, 21), (31, 23)):
            point(a, x + dx - 0.5, y + dy - 0.5, 3, **o)

    coquille(34, 45, 0)
    souvenirs(2, 2)
    # la petite porteuse, qui se retourne avec tendresse
    for p, pied in (([(17, 52), (13, 57), (11, 60)], (9.5, 61)), ([(27, 52), (33, 55), (33, 60)], (35, 61))):
        a.l(courbe(p), 3, 2.4, 'B')
        a.e(pied[0], pied[1], 4.4, 2.4, 'A')
    a.b([(16, 48), (30, 47), (40, 52), (50, 49), (46, 57), (34, 58), (20, 57)], 'B')
    for x, y in ((38, 54), (44, 53)):
        a.e(x, y, 1.8, 1.3, 6, noline=1)
    for p in ([(15, 33), (10, 27), (6, 29)], [(25, 32), (30, 26), (34, 28)]):
        a.l(courbe(p), 1.2, 1.0, 'B')
        a.e(p[-1][0], p[-1][1], 2.2, 2.2, 'A')
    a.e(20, 44, 13, 12, 'B')
    ferme(a, 14.5, 43, 3, e=1)
    oeil(a, 26, 42.5, 3.8, iris=4, sens=-1)
    a.l(courbe([(17, 49), (20, 51), (23.5, 48.5)]), 0.8, 0.8, 1, face=1, noline=1)
    for x, y in ((11.5, 48), (29, 48)):
        a.e(x, y, 2.4, 1.6, 5, face=1, noline=1)
    a.p([(20, 34), (22.5, 36), (20, 39), (17.5, 36)], 15, face=1, noline=1)
    # de dos : le grand éventail et d'autres souvenirs épinglés
    coquille(32, 53, 0, back=1)
    souvenirs(-1, 12, back=1)
    a.b([(24, 56), (32, 53), (40, 56), (38, 63), (26, 63)], 'B', back=1)
    for x, y, sx in ((27, 56, -1), (37, 56, 1)):
        a.b([(32, 57), (x + sx * 3, y - 4), (x + sx * 3, y + 3)], 'C', back=1)
    a.e(32, 57, 2, 2, 'C', back=1)
    return a


# ---------------------------------------------------------------- Gribouï : un brouillon froissé, qui se cherche
def gribouii():
    a = Dessin('#241430 #ffffff #4a2a78 #6e42a8 #9a6ad0 #c8a0f0 #a86a20 #e0a028 #ffd448 #fff0a0 '
               '#8a92b0 #c4cce0 #eef0f8 #ffffff #ff6a5a')
    # le crayon rageur : des boucles qui cherchent une forme
    def trait(p, w=0.8, c=3):
        a.l(courbe(p, 8), w, w, c, noline=1)

    trait([(20, 30), (10, 22), (14, 14), (22, 20), (15, 26), (20, 13), (28, 17), (26, 26)], 0.9)
    trait([(44, 33), (56, 28), (58, 38), (48, 40), (55, 45)], 0.9)
    # jambes d'un seul trait, pas pareilles
    trait([(27, 50), (24, 56), (27, 60), (20, 61)], 1.2, 1)
    trait([(39, 49), (44, 54), (40, 57), (43, 62), (48, 61)], 1.2, 1)
    # la boule de papier jaune, de travers
    a.p([(17, 34), (24, 23), (33, 27), (40, 22), (50, 32), (48, 44), (42, 52), (30, 50), (22, 53), (15, 43)], 'B')
    a.p([(24, 23), (33, 27), (28, 33), (17, 34)], 10)
    a.p([(40, 22), (50, 32), (41, 33), (33, 27)], 9)
    a.p([(50, 32), (48, 44), (42, 52), (41, 40)], 8)
    a.p([(15, 43), (22, 53), (30, 50), (23, 44)], 8)
    for p in ([(24, 23), (28, 33), (17, 34)], [(28, 33), (33, 27), (41, 33), (50, 32)], [(41, 33), (41, 40), (48, 44)],
              [(23, 44), (30, 50)]):
        a.l(p, 0.45, 0.45, 7, noline=1)
    # les lignes du cahier
    for y in (46, 49):
        a.l([(26, y), (40, y - 2)], 0.4, 0.4, 12, noline=1)
    # la mèche : un point d'interrogation qu'il dessine tout seul
    trait([(33, 27), (30, 18), (33, 9), (41, 7), (45, 12), (42, 16), (38, 17), (38, 21)], 1.2)
    a.e(38.5, 25.5, 1.6, 1.6, 3)
    # deux yeux qui ne sont pas d'accord
    oeil(a, 24.5, 39, 4.4, sens=1)
    oeil(a, 37.5, 36, 3, sens=-1)
    a.l([(34, 30.5), (37, 29.5), (41, 31)], 0.8, 0.8, 1, face=1, noline=1)
    a.l([(27, 46), (30, 44.5), (32, 47), (35, 45)], 0.8, 0.8, 1, face=1, noline=1)
    for x, y in ((18, 45), (43, 41)):
        for i in range(3):
            a.l([(x + i * 1.8, y + 2), (x + i * 1.8 + 1.4, y - 1)], 0.45, 0.45, 15, face=1, noline=1)
    # les petits bras
    trait([(17, 42), (9, 44), (7, 39), (11, 37)], 1.0, 1)
    trait([(48, 41), (56, 49), (60, 46)], 1.0, 1)
    # de dos : le pli du papier et la rature
    trait([(22, 36), (32, 30), (42, 36), (28, 40), (44, 42), (26, 46), (38, 49)], 0.8)
    a.shapes[-1][3]['back'] = 1
    a.l([(25, 27), (33, 40), (28, 50)], 0.6, 0.6, 7, back=1, noline=1)
    a.l([(33, 40), (48, 35)], 0.6, 0.6, 7, back=1, noline=1)
    a.p([(36, 43), (46, 39), (47, 45), (41, 51)], 13, back=1)
    a.l([(38, 45), (44, 43)], 0.5, 0.5, 11, back=1, noline=1)
    return a


# ---------------------------------------------------------------- Tohubohu : mille ratures qui rient ensemble
def tohubohu():
    a = Dessin('#241430 #ffffff #4a2a78 #6e42a8 #9a6ad0 #c8a0f0 #a86a20 #e0a028 #ffd448 #fff0a0 '
               '#8a92b0 #c4cce0 #eef0f8 #ff9a9a #ff5a4a')

    def boucle(x, y, rx, ry, rot, c=3, w=0.8, **o):
        anneau(a, x, y, rx, ry, w, c, de=20, a_=350, rot=rot, **o)

    # la tornade de traits autour
    for x, y, rx, ry, r in ((13, 16, 11, 7, 30), (50, 14, 12, 7, -25), (9, 38, 8, 12, 10), (55, 40, 8, 13, -12),
                            (32, 9, 15, 6, 5), (16, 53, 11, 7, -30), (49, 54, 11, 7, 28)):  # fmt: skip
        boucle(x, y, rx, ry, r, 3, 0.9)
        boucle(x + 1.5, y + 1, rx * 0.75, ry * 0.7, r + 25, 4, 0.6)
    # le crayon planté et la gomme coincée
    a.p([(44, 16), (56, 3), (61, 8), (49, 21)], 15)
    a.l([(47, 19), (59, 6)], 0.7, 0.7, 14, noline=1)
    a.p([(56, 3), (58.5, 0.5), (63.5, 5.5), (61, 8)], 14)
    a.p([(54, 5), (56, 3), (61, 8), (59, 10)], 12, noline=1)
    # la grosse masse jaune, hérissée
    pts = []
    for i in range(30):
        d = i * math.pi / 15
        r = (1.0, 0.82)[i % 2] + 0.06 * math.sin(i * 2.3)
        pts.append((32 + 26 * r * math.cos(d), 35 + 25 * r * math.sin(d)))
    a.p(pts, 'B')
    for x, y, rx, ry, r in ((17, 24, 7, 4, 40), (47, 27, 6, 4, -30), (50, 46, 6, 4, 50), (14, 44, 5, 4, 0),
                            (33, 56, 9, 3, 0), (32, 15, 8, 3, -8)):  # fmt: skip
        boucle(x, y, rx, ry, r, 7, 0.7)
        boucle(x + 1, y, rx * 0.6, ry * 0.6, r - 40, 8, 0.6)
    # des yeux partout, personne ne les a comptés
    oeil(a, 22, 30, 5, sens=1)
    oeil(a, 37, 26, 6.4, sens=-1)
    oeil(a, 49, 35, 3, sens=-1)
    oeil(a, 12.5, 34, 2.4, sens=1)
    oeil(a, 29, 17.5, 2.6)
    ferme(a, 44, 16, 2)
    oeil(a, 17, 20, 1.6)
    ferme(a, 52, 45, 2.4)
    oeil(a, 45, 51, 1.6)
    # le grand rire
    a.b([(18, 41), (26, 42), (34, 41), (46, 39), (42, 49), (33, 54), (23, 50)], 1, face=1)
    a.p([(21, 42), (43, 40.5), (41, 43.5), (36, 42.5), (32, 44.5), (27, 43), (23, 44)], 2, face=1, noline=1)
    a.b([(26, 49), (32, 46.5), (39, 48), (36, 52), (31, 53)], 14, face=1)
    a.l([(32, 48), (33, 52)], 0.5, 0.5, 15, face=1, noline=1)
    # quatre mains-gribouillis et deux pieds
    for p in ([(10, 46), (3, 50), (6, 55), (10, 52), (5, 49)], [(54, 49), (61, 51), (59, 57), (55, 54), (61, 49)],
              [(22, 58), (19, 63), (27, 62)], [(42, 58), (45, 63), (37, 62)]):
        a.l(courbe(p, 8), 1.2, 0.9, 1, noline=1)
    # de dos : un dos entièrement gribouillé, avec une étiquette recollée et un oeil oublié
    for x, y, rx, ry, r, c in ((24, 28, 12, 8, 20, 3), (40, 34, 13, 9, -35, 4), (27, 45, 12, 7, -10, 3), (42, 49, 9, 6, 40, 4),
                               (33, 36, 8, 5, 70, 3)):  # fmt: skip
        boucle(x, y, rx, ry, r, c, 0.8, back=1)
        boucle(x + 2, y + 1, rx * 0.6, ry * 0.6, r + 60, 7, 0.6, back=1)
    a.p([(24, 34), (38, 31), (40, 42), (26, 45)], 13, back=1)
    a.l([(27, 37), (36, 35)], 0.6, 0.6, 11, back=1, noline=1)
    a.l([(28, 41), (34, 40)], 0.6, 0.6, 11, back=1, noline=1)
    a.e(46, 24, 4, 4.4, 2, back=1)
    a.e(47, 24.5, 2, 2.4, 1, back=1, noline=1)
    return a


ARTS = {
    'Lumignon': lumignon,
    'Lanterlu': lanterlu,
    'Phosphorêve': phosphoreve,
    'Pincenez': pincenez,
    'Homardeur': homardeur,
    'Libellune': libellune,
    'Demoisaile': demoisaile,
    'Chutmite': chutmite,
    'Phalénuit': phalenuit,
    'Scarabulle': scarabulle,
    'Lexicarabe': lexicarabe,
    'Colimaçot': colimacot,
    'Spiralente': spiralente,
    'Labyrescargot': labyrescargot,
    'Fossilence': fossilence,
    'Ammonoir': ammonoir,
    'Souvenille': souvenille,
    'Gribouï': gribouii,
    'Tohubohu': tohubohu,
}
