"""Les Échos qui se tiennent debout, et les dragons : vingt dessins à la main.

ARTS : {nom : fabrique d'un dessin de 64x64}, lu par tools/bestiaire.py.
"""

import math

import numpy as np
from atelier import *


def morceau(pts, t0, t1):
    """La portion d'une ligne brisée entre les fractions t0 et t1 de sa longueur."""
    p = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    s = np.linspace(t0, t1, 9) * d[-1]
    return list(zip(np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])))


def rayures(a, pts, w0, w1, c, bandes, **o):
    """Des anneaux francs en travers d'une queue (la même ligne, la même épaisseur)."""
    for t0, t1 in bandes:
        bout = np.array(morceau(pts, t0, t1))
        d = np.gradient(bout, axis=0)
        n = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.hypot(*d.T), 1e-9)[:, None]
        r = np.linspace(w0 + (w1 - w0) * t0, w0 + (w1 - w0) * t1, len(bout))[:, None] - 0.3
        a.p([tuple(q) for q in bout + n * r] + [tuple(q) for q in (bout - n * r)[::-1]], c, noline=1, **o)


# ---------------------------------------------------------------- Câlinda, Pandamour, Titandre
# Le panda roux qui s'assied à côté de toi. Son écharpe grandit : un bout qu'il tend, une longue traîne, puis un pont.
ROUX = (
    '#2a1220 #ffffff '
    '#4a1c24 #9c3424 #dc5a30 #f89050 '  # A le poil roux (3 : les pattes brunes)
    '#a87068 #e4bc9c #fbe6c4 #fffbea '  # B la crème
    '#1c4660 #2c7888 #4cb0a4 #a8ecd0 '  # C l'écharpe
    '#ffd040'
)


def tete_panda(a, x, y, k=1.0, pench=0.0):
    """La tête, de face et de dos. pench : inclinaison (radians)."""
    co, si = math.cos(pench), math.sin(pench)
    R = lambda pts: [(x + (u * co - v * si) * k, y + (u * si + v * co) * k) for u, v in pts]
    for s in (-1, 1):  # les oreilles, grandes, au bord clair
        a.p(R([(s * 5, -9), (s * 13, -16), (s * 16, -13), (s * 15, -3)]), 'A', tex='poil')
        a.p(R([(s * 8, -9), (s * 13, -13.5), (s * 13.6, -6)]), 9, noline=1, face=1)
        a.p(R([(s * 10, -9), (s * 12.5, -11), (s * 12.6, -7.5)]), 8, noline=1, face=1)
        a.p(R([(s * 8, -10), (s * 13, -14), (s * 14, -7)]), 4, noline=1, back=1)
    a.b(R([(0, -12), (9, -10), (13.5, -3), (15.5, 4), (11, 7), (6, 10), (0, 10.5), (-6, 10), (-11, 7), (-15.5, 4),
           (-13.5, -3), (-9, -10)]), 'A', tex='poil')  # fmt: skip
    F = {'face': 1, 'noline': 1}
    for s in (-1, 1):
        a.p(R([(s * 15, 3.5), (s * 10, 1), (s * 7.5, 3), (s * 8, 8), (s * 11.5, 6.8)]), 'B', **F)  # joues
        a.p(R([(s * 2.6, -6.4), (s * 5.8, -8.2), (s * 8.6, -6), (s * 5.6, -5)]), 9, **F)  # sourcils clairs
        a.l(R([(s * 8.4, 1.6), (s * 7.4, 5), (s * 5.2, 7.8)]), 1.0, 1.6, 4, **F)  # la larme rousse
    a.b(R([(0, 0.5), (4.6, 3), (6.8, 6.8), (3.6, 9.6), (0, 10), (-3.6, 9.6), (-6.8, 6.8), (-4.6, 3)]), 'B', **F)
    a.p(R([(-2.3, 2.6), (2.3, 2.6), (0, 5.2)]), 1, face=1)
    a.l(R([(0, 4.5), (0, 6.6)]), 0.5, 0.5, 1, **F)
    a.l(R([(-2.6, 6.6), (-1.2, 7.9), (0, 6.6), (1.2, 7.9), (2.6, 6.6)]), 0.55, 0.55, 1, **F)
    for s in (-1, 1):
        ((X, Y),) = R([(s * 6.4, -0.8)])
        oeil(a, X, Y, 2.5 * k)
        a.p(R([(s * 1.4, -12), (s * 3.2, -10), (s * 0.6, -7)]), 6, noline=1, face=1)
    # de dos : la nuque, rayée d'un trait sombre et de deux touffes claires
    a.p(R([(-2, -12), (2, -12), (1, 2), (0, 6), (-1, 2)]), 4, back=1, noline=1)
    for s in (-1, 1):
        a.p(R([(s * 14.5, 4), (s * 9, 3), (s * 11, 7)]), 9, back=1, noline=1)
        a.l(R([(s * 4, -8), (s * 8, -4), (s * 10, 0)]), 0.6, 0.6, 6, back=1, noline=1)


def calinda():
    a = Dessin(ROUX)
    queue = courbe([(42, 55), (53, 57), (57.5, 49), (55, 41), (48, 39)])
    # le corps assis, la cuisse ronde
    a.b([(22, 36), (38, 36), (45, 45), (46, 56), (38, 61), (22, 61), (15, 55), (16, 45)], 'A', tex='poil')
    a.b([(25, 42), (35, 42), (37, 52), (30, 58), (23, 52)], 3, noline=1, face=1)  # le ventre sombre
    for x, y in ((29, 49), (31.5, 52), (28, 53.5)):
        a.l([(x, y), (x + 0.6, y + 2)], 0.5, 0.5, 4, noline=1, face=1)
    a.e(43, 53, 7, 7.5, 'A', tex='poil')
    a.e(44, 59.5, 4.6, 2.6, 3)
    # les pattes de devant, serrées
    for x in (24.5, 33):
        a.l([(x, 46), (x - 0.5, 59)], 3.0, 3.2, 3)
        a.l([(x - 1.2, 48), (x - 1.6, 56)], 0.7, 0.7, 4, noline=1)
        for d in (-1.3, 1.3):
            point(a, x + d - 0.5, 60, 9, face=1)
    # la queue annelée, ramenée devant les pattes
    a.l(queue, 4.2, 5.4, 'A', tex='poil')
    rayures(a, queue, 4.2, 5.4, 9, [(0.22, 0.29), (0.47, 0.54), (0.72, 0.79)])
    rayures(a, queue, 4.2, 5.4, 3, [(0.93, 1.0)])
    # de dos : l'échine rayée
    for y in (41, 46.5, 52):
        a.l([(22, y - 1), (30, y + 1.6), (38, y - 1)], 1.0, 1.0, 4, back=1, noline=1)
    # l'écharpe, et le bout qu'il tend à qui s'assied à côté
    a.l(courbe([(19, 41), (12, 43), (7, 48), (4, 54), (6, 58)]), 2.6, 3.4, 'C', tex='laine')
    for dx in (-2.4, 0, 2.4):
        a.l([(6 + dx * 0.6, 59), (6.6 + dx, 63)], 0.55, 0.55, 13, noline=1)
    a.l([(5, 50), (8.6, 52)], 0.7, 0.7, 15, noline=1)
    a.b([(16, 38), (23, 40.5), (32, 42.5), (41, 39), (43, 42), (37, 46), (27, 47), (18, 43.5)], 'C', tex='laine')
    a.l([(20, 42), (31, 45), (40, 41.5)], 0.55, 0.55, 14, noline=1)
    # de dos : la queue passe devant
    a.l(queue, 4.2, 5.4, 'A', tex='poil', back=1)
    rayures(a, queue, 4.2, 5.4, 9, [(0.22, 0.29), (0.47, 0.54), (0.72, 0.79)], back=1)
    rayures(a, queue, 4.2, 5.4, 3, [(0.93, 1.0)], back=1)
    tete_panda(a, 30.5, 27, 1.02, 0.14)
    # un petit coeur brodé au bout de l'écharpe
    for x in (5.2, 7):
        a.e(x, 55, 1.2, 1.2, 15, noline=1)
    a.p([(4, 55.4), (8.2, 55.4), (6.1, 58)], 15, noline=1)
    return a


def coeur(a, x, y, r, c=15, **o):
    a.e(x - r * 0.5, y - r * 0.2, r * 0.62, r * 0.6, c, noline=1, **o)
    a.e(x + r * 0.5, y - r * 0.2, r * 0.62, r * 0.6, c, noline=1, **o)
    a.p([(x - r * 1.1, y), (x + r * 1.1, y), (x, y + r * 1.15)], c, noline=1, **o)


def pandamour():
    a = Dessin(ROUX)
    queue = courbe([(38, 48), (50, 50), (58, 42), (59, 30), (54, 20), (46, 19)])
    a.l(queue, 3.4, 6.4, 'A', tex='poil')
    rayures(a, queue, 3.4, 6.4, 9, [(0.3, 0.38), (0.52, 0.6), (0.74, 0.82)])
    rayures(a, queue, 3.4, 6.4, 4, [(0.93, 1.0)])
    # la traîne de l'écharpe, qui flotte
    a.l(courbe([(24, 30), (13, 31), (7, 37), (2, 34)]), 2.6, 3.2, 'C', tex='laine')
    a.l([(3.4, 34), (1.6, 38)], 0.6, 0.6, 13, noline=1)
    a.l([(2, 32), (0.8, 30)], 0.6, 0.6, 13, noline=1)
    a.l([(11, 30.5), (10, 35)], 0.8, 0.8, 15, noline=1)
    # les jambes : un pas en avant
    a.l([(36, 45), (39, 54), (40, 59)], 4.2, 3.4, 3)
    a.e(42, 60, 5, 2.6, 3)
    a.l([(25, 45), (20, 52), (19, 58)], 4.6, 3.6, 3)
    a.e(17, 59.5, 5.6, 2.8, 3)
    a.l([(23, 47), (19.5, 52)], 0.8, 0.8, 4, noline=1)
    for x in (13.5, 16.5, 19.5, 40, 43, 46):
        point(a, x, 60.4, 9, face=1)
    # le torse élancé
    a.b([(23, 29), (39, 29), (42, 40), (39, 49), (30, 52), (21, 48), (20, 39)], 'A', tex='poil')
    a.b([(25, 40), (37, 40), (37, 46), (30, 50), (24, 46)], 3, noline=1, face=1)
    # de dos : l'échine, et un coeur dans le pelage
    for y in (37, 43):
        a.l([(22, y - 1), (30, y + 2), (40, y - 1)], 1.1, 1.1, 4, back=1, noline=1)
    coeur(a, 31, 47, 3.4, 9, back=1)
    # le bras ouvert : « viens là »
    a.l(courbe([(38, 33), (47, 35), (52, 31)]), 3.8, 3.0, 'A', tex='poil')
    a.e(53.5, 29.5, 3.8, 3.8, 3)
    a.e(53.8, 30, 1.6, 1.4, 9, noline=1, face=1)
    for x, y in ((51.4, 26.8), (54.2, 26.2), (56.6, 27.8)):
        point(a, x, y, 9, face=1)
    # le coeur doré qui bat
    a.e(30, 38.5, 8.6, 8, 'B', face=1, tex='poil')
    coeur(a, 30, 37.8, 5.6, 1, face=1)
    coeur(a, 30, 38, 4.4, 15, face=1)
    a.e(28, 36.6, 1.1, 1.1, 2, noline=1, face=1)
    for s in (-1, 1):
        anneau(a, 30, 39, 11, 9.5, 0.55, 15, 150 if s < 0 else -30, 205 if s < 0 else 30, face=1)
    # l'autre patte, posée sur le coeur
    a.l(courbe([(22, 33), (17, 40), (21, 45), (27, 45)]), 3.4, 2.6, 'A', tex='poil')
    a.e(27, 45, 3.6, 3, 3)
    for x in (25.5, 27.5, 29.5):
        point(a, x, 46.6, 9, face=1)
    # le col de l'écharpe
    a.b([(20, 27), (30, 30), (40, 26.5), (41, 30.5), (31, 34.5), (21, 31)], 'C', tex='laine')
    a.l([(23, 29.5), (31, 32), (38, 29.5)], 0.5, 0.5, 14, noline=1)
    tete_panda(a, 30, 17.5, 0.94, -0.12)
    return a


def titandre():
    a = Dessin(ROUX, titandre_icone)
    queue = courbe([(46, 54), (58, 56), (61, 46), (56, 39)])
    a.l(queue, 5, 5.4, 'A', tex='poil')
    rayures(a, queue, 5, 5.4, 9, [(0.35, 0.46), (0.65, 0.76)])
    # la montagne du dos, les épaules plus hautes que la tête ne le voudrait
    a.b(
        [(32, 11), (48, 15), (57, 27), (56, 44), (50, 56), (32, 58), (14, 56), (8, 44), (7, 27), (16, 15)],
        'A',
        tex='poil',
    )
    a.b([(20, 49), (32, 46), (44, 49), (41, 55), (32, 58), (23, 55)], 3, noline=1, face=1)
    # les pieds
    for s in (-1, 1):
        x = 32 + s * 15
        a.e(x, 58, 8.6, 5, 3)
        a.e(x + s * 1.5, 59, 3.4, 2.4, 9, noline=1, face=1)
        for d in (-4.5, -1.5, 1.5, 4.5):
            point(a, x + d - 0.5, 54.4 + abs(d) * 0.25, 9, face=1)
    coeur(a, 32, 37.6, 6.2, 1, face=1)
    coeur(a, 32, 37.8, 5.0, 15, face=1)
    a.e(30.2, 36.4, 1.2, 1.2, 2, noline=1, face=1)
    # les bras de bâtisseur
    for s in (-1, 1):
        m = lambda p, s=s: [(32 + s * (x - 32), y) for x, y in p]
        a.l(m(courbe([(48, 23), (57, 29), (58, 40), (53, 44)])), 6.4, 5.4, 'A', tex='poil')
        a.l(m([(52, 24), (58, 31), (59, 36)]), 0.8, 0.8, 6, noline=1)
    # le pont : deux cordes tressées de son écharpe, des planches, et un voyageur qui passe
    haut = courbe([(8, 39), (19, 45.5), (32, 47.5), (45, 45.5), (56, 39)], 8)
    for i, x in enumerate((15.5, 21, 26.5, 32, 37.5, 43, 48.5)):
        y = 51.6 - ((x - 32) / 11) ** 2 * 1.6
        a.p([(x - 3, y - 2.6), (x + 3, y - 2.6), (x + 3, y + 2.6), (x - 3, y + 2.6)], 1, face=1)
        a.p(
            [(x - 2.2, y - 1.9), (x + 2.2, y - 1.9), (x + 2.2, y + 1.9), (x - 2.2, y + 1.9)],
            9 if i % 2 else 8,
            face=1,
            noline=1,
        )
        a.l([(x - 0.8, y - 0.8), (x + 0.8, y - 0.8)], 0.5, 0.5, 10, noline=1, face=1)
    for i in (4, 9, 19, 24):
        x, y = haut[i]
        a.l([(x, y), (x, y + 6)], 0.5, 0.5, 13, noline=1, face=1)
    a.l(haut, 1.4, 1.4, 'C', face=1, tex='laine')
    # le voyageur : une petite bête à lanterne
    a.e(40, 49, 3.4, 3.2, 1, face=1)
    a.e(40, 49, 2.6, 2.4, 10, face=1, noline=1)
    point(a, 38.6, 48, 1, face=1)
    point(a, 40.6, 48, 1, face=1)
    a.l([(42, 49), (45, 47.4)], 0.5, 0.5, 1, noline=1, face=1)
    a.e(45.4, 49, 1.3, 1.6, 15, noline=1, face=1)
    # les poings qui tiennent le pont
    for x in (9, 55):
        a.e(x, 41, 5.4, 5.6, 3)
        for d in (-2.6, 0, 2.6):
            a.l([(x + d, 41), (x + d, 44)], 0.5, 0.5, 4, noline=1)
        point(a, x - 2, 36.6, 4)
    # l'écharpe au cou
    a.b([(17, 22), (32, 28), (47, 22), (46, 28), (32, 33), (18, 28)], 'C', tex='laine')
    a.l([(21, 26), (32, 30), (43, 26)], 0.55, 0.55, 14, noline=1)
    tete_panda(a, 32, 16.5, 0.86)
    # de dos : l'écharpe nouée qui tombe, le dos rayé, et la queue devant
    for y, w in ((31, 16), (39, 19), (47, 15)):
        a.l(courbe([(32 - w, y - 3), (32, y + 3), (32 + w, y - 3)]), 1.6, 1.6, 4, back=1, noline=1)
    a.l(courbe([(30, 27), (26, 36), (28, 46)]), 2.4, 3, 'C', back=1, tex='laine')
    a.l(courbe([(35, 27), (38, 34), (36, 40)]), 2.4, 2.8, 'C', back=1, tex='laine')
    a.e(32.5, 27.5, 3.6, 3, 'C', back=1)
    coeur(a, 28, 44, 2, 15, back=1)
    q = courbe([(36, 56), (48, 54), (55, 46), (52, 36)])
    a.l(q, 5, 5.6, 'A', tex='poil', back=1)
    rayures(a, q, 5, 5.6, 9, [(0.3, 0.42), (0.62, 0.74)], back=1)
    return a


def titandre_icone(a):
    a.b([(16, 4), (25, 8), (29, 17), (26, 28), (16, 30), (6, 28), (3, 17), (7, 8)], 'A')
    for s in (-1, 1):
        m = lambda p, s=s: [(16 + s * x, y) for x, y in p]
        a.e(16 + s * 8, 29, 4.4, 2.6, 3)
        a.p(m([(3, 4), (9, 1), (8, 8)]), 'A')
        a.p(m([(5, 4), (8, 2.6), (7, 6)]), 9, noline=1)
    a.b([(16, 3), (23, 7), (24, 13), (16, 15), (8, 13), (9, 7)], 'A')
    for s in (-1, 1):
        a.e(16 + s * 6, 11.6, 2.4, 2, 9, noline=1)
        oeil(a, 16 + s * 3.6, 8.4, 1.2, fond=1)
    a.e(16, 12, 2.8, 2.2, 9, noline=1)
    point(a, 15.5, 10.6, 1)
    a.l([(8, 15), (16, 17), (24, 15)], 1.4, 1.4, 'C')
    coeur(a, 16, 19, 2.6, 15)
    a.l([(4, 21), (10, 25), (16, 26), (22, 25), (28, 21)], 1.2, 1.2, 13)
    for x, y in ((10, 27), (13, 28), (16, 28.4), (19, 28), (22, 27)):
        a.p([(x - 1.2, y - 1.4), (x + 1.2, y - 1.4), (x + 1.2, y + 1.4), (x - 1.2, y + 1.4)], 8)
    for x in (4.5, 27.5):
        a.e(x, 21, 2.8, 2.8, 3)


# ---------------------------------------------------------------- Moussin, Matelou, Capitanoue
# Des loups de mer. Le mousse barbote dans l'écume (et verdit), le matelot fait des noeuds, le capitaine a sa barque.
MER = (
    '#141a34 #ffffff '
    '#202c5a #34528c #5a80c0 #94bce8 '  # A le pelage
    '#7484b4 #b4c6e4 #e4f0fc #ffffff '  # B l'écume et la toile
    '#4c2430 #8c4a30 #d0843c #f8c468 '  # C le bois, la corde, le cuivre
    '#9cd860'  # le vert du mal de mer
)


def tete_loup(a, x, y, k=1.0, pench=0.0, mine='', nuque=1):
    co, si = math.cos(pench), math.sin(pench)
    R = lambda pts: [(x + (u * co - v * si) * k, y + (u * si + v * co) * k) for u, v in pts]
    for s in (-1, 1):
        a.p(R([(s * 4, -8), (s * 12, -17), (s * 13.5, -2)]), 'A', tex='poil')
        a.p(R([(s * 7, -7.5), (s * 11, -12.5), (s * 11.5, -5)]), 8, noline=1, face=1)
        a.p(R([(s * 8, -11), (s * 12, -16), (s * 12.6, -8)]), 3, noline=1, back=1)
    a.b(R([(0, -11), (9, -9), (12.5, -2), (12, 3), (16, 7), (10, 7.5), (7, 11), (0, 12), (-7, 11), (-10, 7.5),
           (-16, 7), (-12, 3), (-12.5, -2), (-9, -9)]), 'A', tex='poil')  # fmt: skip
    F = {'face': 1, 'noline': 1}
    a.b(R([(0, -1), (2.6, 2), (7.5, 4), (12.5, 6.4), (6.6, 8.6), (3, 11), (0, 11.4), (-3, 11), (-6.6, 8.6),
           (-12.5, 6.4), (-7.5, 4), (-2.6, 2)]), 'B', **F)  # fmt: skip
    a.p(R([(-3.2, 2), (3.2, 2), (2.4, 4), (0.8, 5.6), (-0.8, 5.6), (-2.4, 4)]), 1, face=1)
    point(a, *R([(-1.6, 3)])[0], 5, face=1)
    a.l(R([(0, 5), (0, 7)]), 0.5, 0.5, 1, **F)
    if mine == 'malade':  # la bouche qui ondule
        a.l(R([(-3.6, 8), (-1.8, 7), (0, 8.2), (1.8, 7), (3.6, 8)]), 0.55, 0.55, 1, **F)
    elif mine == 'langue':  # la langue tirée de qui s'applique
        a.l(R([(-3, 7.2), (0, 8), (3, 7)]), 0.55, 0.55, 1, **F)
        a.e(*R([(2.2, 9)])[0], 1.5, 1.6, 14, face=1)
    else:
        a.l(R([(-3, 7.6), (0, 8.4), (3, 7.6)]), 0.55, 0.55, 1, **F)
    if nuque:
        a.p(R([(-3, -10), (3, -10), (1.4, 4), (0, 9), (-1.4, 4)]), 4, back=1, noline=1)
        for s in (-1, 1):
            a.p(R([(s * 15.6, 7), (s * 10, 3), (s * 9, 8)]), 8, back=1, noline=1)
            for u, v in ((8, -3), (6, 4)):  # des mèches ébouriffées par le vent du large
                a.l(
                    R([(s * (u - 2), v - 2), (s * u, v + 1), (s * (u + 2.6), v - 1.6)]), 0.6, 0.6, 3, back=1, noline=1
                )
        a.p(R([(-6, 9), (-3, 13), (0, 10), (3, 13), (6, 9)]), 5, back=1, noline=1)
    return R


def ecume(a, boules):
    for x, y, r in boules:
        a.e(x, y, r, r * 0.94, 'B')
        a.e(x - r * 0.35, y - r * 0.4, r * 0.22, r * 0.2, 2, noline=1)


def mariniere(a, pts, y0, y1, pas=4.2, **o):
    """Un tricot blanc rayé de bleu."""
    a.p(pts, 'B', tex='tissu', **o)
    y = y0
    while y < y1:
        # la rayure s'arrête aux bords du tricot
        cotes = []
        for (x1, v1), (x2, v2) in zip(pts, pts[1:] + pts[:1]):
            if (v1 > y) != (v2 > y):
                cotes.append(x1 + (x2 - x1) * (y - v1) / (v2 - v1))
        if len(cotes) >= 2 and max(cotes) - min(cotes) > 2:
            a.l([(min(cotes) + 0.8, y), (max(cotes) - 0.8, y)], 0.9, 0.9, 5, noline=1, **o)
        y += pas


def moussin():
    a = Dessin(MER)
    # la queue qui dépasse de la mousse
    a.l(courbe([(45, 48), (54, 44), (55, 35), (50, 33)]), 3.6, 2.2, 'A', tex='poil')
    a.e(50.4, 33, 2.6, 2.6, 9, noline=1)
    ecume(a, ((14, 46, 6.5), (50, 47, 6), (20, 41, 5), (45, 42, 4.6)))
    a.b([(21, 34), (41, 34), (45, 50), (32, 56), (19, 50)], 'A', tex='poil')
    mariniere(a, [(22, 38), (40, 38), (43, 52), (21, 52)], 41, 52, 3.8)
    R = tete_loup(a, 31, 30, 1.05, -0.12, 'malade')
    for s in (-1, 1):
        X, Y = R([(s * 5.6, -1)])[0]
        oeil(a, X, Y, 2.6)
        a.l([R([(s * 2.4, -7)])[0], R([(s * 8, -4.6)])[0]], 0.6, 0.6, 1, face=1, noline=1)  # les sourcils inquiets
        a.e(*R([(s * 8.6, 4)])[0], 1.9, 1.2, 15, noline=1, face=1)  # les joues vertes
    # une goutte au front
    a.p([(45, 24), (47, 28.4), (45, 30.4), (43, 28.4)], 6, face=1)
    point(a, 44, 27.6, 2, face=1)
    # le bachi à pompon, trop petit, de travers
    a.b([(20, 20), (24, 13.5), (34, 13), (38, 18), (30, 19.5)], 'B', tex='tissu')
    a.l([(20.5, 20), (29, 20), (37.5, 18)], 1.3, 1.3, 'A')
    a.e(28, 11.5, 3.6, 3.4, 'C', tex='laine')
    # la mousse de la traversée, et deux pattes agrippées au bord
    ecume(a, ((12, 55, 7), (52, 55, 7), (22, 54, 8.4), (42, 54, 8.4), (32, 57, 7.4)))
    for x in (22, 41):
        a.e(x, 47.5, 4, 3.2, 'A', tex='poil')
        for d in (-1.4, 1.2):
            a.l([(x + d, 48), (x + d, 50.4)], 0.5, 0.5, 3, noline=1)
    for x, y, r in ((8, 36, 2.4), (56, 25, 2), (12, 29, 1.4), (58, 41, 1.4)):
        anneau(a, x, y, r, r, 0.6, 8)
        point(a, x - r * 0.5, y - r * 0.6, 2)
    return a


def matelou():
    a = Dessin(MER)
    queue = courbe([(40, 45), (51, 47), (58, 40), (55, 29), (58, 22)])
    a.l(queue, 3, 4.6, 'A', tex='poil')
    rayures(a, queue, 3, 4.6, 8, [(0.82, 1.0)])
    # de longues jambes, un pantalon à pont
    for x0, x1 in ((27, 21), (36, 41)):
        a.l([(x0, 44), (x1, 56)], 4.2, 3.6, 3, tex='tissu')
        a.e(x1 + (x1 - 32) * 0.15, 59.4, 5, 2.8, 'A', tex='poil')
        a.l([(x1 - 3.4, 55), (x1 + 3.4, 55)], 0.7, 0.7, 4, noline=1)
    a.p([(23, 42), (40, 42), (42, 49), (33, 48), (31.5, 45), (29, 48), (21, 49)], 4)
    for x in (27, 36):
        a.e(x, 44.5, 0.9, 0.9, 14, noline=1, face=1)
    mariniere(a, [(24, 27), (39, 27), (42, 34), (40, 43), (23, 43), (21, 34)], 31, 43, 3.8)
    # le grand col, dans le dos
    a.p([(23, 26), (41, 26), (39, 37), (25, 37)], 'A', back=1)
    a.l([(25, 28), (26.6, 35), (37.4, 35), (39, 28)], 0.6, 0.6, 10, back=1, noline=1)
    R = tete_loup(a, 33, 18.5, 0.9, 0.16, 'langue')
    oeil(a, *R([(-5.4, -1.4)])[0], 2.4, sens=-1)
    a.l(R([(2.8, -2), (5.6, -0.6), (8.4, -2.2)]), 0.75, 0.75, 1, face=1, noline=1)  # un oeil plissé
    a.b([(33, 8), (35, 3), (46, 4.5), (47, 10), (41, 9)], 'B', tex='tissu')
    a.l([(33, 8), (40, 9.4), (47, 10.4)], 1.0, 1.0, 'A')
    a.e(42, 2.8, 2.4, 2.2, 'C', tex='laine')
    # les bras, et le grand noeud dont il est seul (avec ses amis) à connaître le secret
    a.l(courbe([(25, 30), (15, 31), (12, 39), (17, 42)]), 3.4, 2.8, 'B', tex='tissu')
    a.l(courbe([(38, 30), (47, 34), (46, 41), (41, 43)]), 3.4, 2.8, 'B', tex='tissu')
    for x, y in ((13.5, 33), (13, 36.5), (46.6, 36), (45.6, 39)):
        a.l([(x - 2.4, y - 0.6), (x + 2.4, y + 0.6)], 0.8, 0.8, 5, noline=1)

    def corde(pts):
        a.l(pts, 2.4, 2.4, 1, noline=1, face=1)
        a.l(pts, 1.5, 1.5, 'C', noline=1, face=1)
        for x, y in pts[2::4]:
            point(a, x, y, 12, face=1)

    # trois boucles qui se traversent, et un bout qui traîne jusqu'au pont
    corde(courbe([(19, 42), (24, 41), (27, 46), (25, 51), (21, 50), (23, 45), (31, 42), (37, 45), (38, 50), (34, 52),
                  (31, 49), (33, 44), (41, 42.5)], 8))  # fmt: skip
    corde(courbe([(29, 39.5), (35, 42), (32, 48), (27, 53), (30, 58), (24, 61.5), (15, 60.5)], 8))
    corde(courbe([(29, 39.5), (25, 43), (28, 47), (32, 47)], 8))
    for x, y in ((18, 41.5), (41.5, 43)):
        a.e(x, y, 3.4, 3.2, 'A', tex='poil')
    # de dos : les bouts de corde qui pendent
    a.l(courbe([(45, 42), (44, 50), (49, 55), (46, 61)]), 1.4, 1.4, 'C', back=1)
    return a


def capitanoue():
    a = Dessin(MER, capitanoue_icone)
    # le mât et la flamme nouée
    a.l([(52, 4), (52, 44)], 1.3, 1.6, 12)
    a.p([(52, 5), (63, 8), (57, 10), (63, 14), (52, 15)], 'A', tex='tissu')
    a.e(55.5, 9.6, 1.8, 1.8, 10, noline=1)
    a.l(courbe([(52, 16), (59, 26), (58, 38)]), 0.6, 0.6, 13, noline=1)
    # la queue, en panache par-dessus le bordage
    a.l(courbe([(40, 38), (50, 36), (51, 28), (46, 26)]), 3, 4, 'A', tex='poil')
    # la vareuse longue, à boutons de cuivre
    a.b([(21, 24), (40, 24), (45, 32), (44, 46), (18, 46), (17, 32)], 'A', tex='tissu')
    a.p([(26, 25), (35, 25), (34, 44), (28, 44)], 3, noline=1, face=1)
    for y in (33, 37.5, 42):
        for x in (24.5, 37):
            a.e(x, y, 1.3, 1.3, 14, face=1)
    for s in (-1, 1):  # les épaulettes de cordage
        x = 31 + s * 12
        a.e(x, 27, 4.6, 2.4, 'C')
        for d in (-3, -1, 1, 3):
            a.l([(x + d, 28), (x + d * 1.15, 32)], 0.55, 0.55, 13, noline=1)
    # de dos : une couture, et une ancre
    a.l([(31, 27), (31, 44)], 0.5, 0.5, 3, back=1, noline=1)
    a.l([(31, 30), (31, 41)], 1.1, 1.1, 14, back=1, noline=1)
    a.l([(27.5, 33), (34.5, 33)], 0.9, 0.9, 14, back=1, noline=1)
    anneau(a, 31, 35.5, 7, 6, 0.9, 14, 20, 160, back=1)
    anneau(a, 31, 28.6, 2, 2, 0.8, 14, back=1)
    R = tete_loup(a, 29.5, 19, 0.92, -0.08)
    # la barbe d'écume
    ecume(a, ((22, 26, 3.6), (37, 25, 3.6), (25.5, 29.6, 4), (34, 29, 4), (30, 31.6, 4.2)))
    a.p([(26.5, 22), (29, 23.6), (32, 23), (30, 26)], 8, face=1, noline=1)
    a.l(R([(-2.5, 9), (0, 10), (2.6, 9)]), 0.6, 0.6, 1, face=1, noline=1)
    oeil(a, *R([(-5.2, -1.6)])[0], 2.2)
    a.l(R([(-9, -6), (-2.6, -4.4)]), 1.5, 1.5, 10, face=1, noline=1)
    a.l(R([(2.6, -4.4), (9, -6.4)]), 1.5, 1.5, 10, face=1, noline=1)
    a.l(R([(2.6, -1.6), (5.6, -0.4), (8.6, -2)]), 0.75, 0.75, 1, face=1, noline=1)
    # la casquette de capitaine, à ancre
    a.b([(17, 9), (18, 2), (28, 0.6), (39, 1.4), (41, 7), (30, 6)], 'B', tex='tissu')
    a.p([(19, 7), (30, 5), (40, 6), (39.4, 9.4), (30, 8.4), (19.6, 10.4)], 3)
    a.p([(20, 9.8), (30, 8.4), (39, 9), (37, 11.6), (30, 10.4), (22, 12)], 1, face=1)
    a.l([(29.6, 1.8), (29.6, 7.4)], 0.8, 0.8, 13, noline=1, face=1)
    anneau(a, 29.6, 5.4, 3, 2.4, 0.7, 13, 20, 160, face=1)
    a.l([(27.6, 3), (31.6, 3)], 0.6, 0.6, 13, noline=1, face=1)
    # le bras et la longue-vue
    a.l(courbe([(19, 30), (12, 36), (13, 43)]), 3.6, 3, 'A', tex='tissu')
    a.l([(12, 41), (8.6, 34)], 2.2, 2.2, 'C', tex='metal')
    a.l([(9, 34.6), (6, 28.6)], 2.8, 2.8, 14)
    a.l([(6, 28.6), (4, 24.4)], 3.4, 3.6, 'C')
    a.e(3.8, 23.8, 2.4, 1.8, 6, rot=-25)
    point(a, 2.6, 22.8, 2)
    a.e(13.6, 43, 3.4, 3.2, 'A', tex='poil')
    a.l(courbe([(42, 31), (49, 36), (52, 36)]), 3.4, 2.8, 'A', tex='tissu')
    a.e(52, 36, 3, 3, 'A', tex='poil')
    # la barque : bordage, planches, rustine et bouée. Il n'a jamais coulé.
    coque = [(3, 43), (14, 46), (32, 47), (50, 45), (62, 39), (57, 53), (47, 60), (17, 60), (8, 54)]
    a.p(coque, 'C', tex='bois')
    a.l(courbe([(3, 43), (14, 46.5), (32, 47.5), (50, 45.5), (62, 39)]), 1.7, 1.7, 14, noline=1)
    a.l(courbe([(7, 51), (30, 54), (58, 48)]), 0.6, 0.6, 11, noline=1)
    a.l(courbe([(12, 56), (32, 58), (53, 54)]), 0.6, 0.6, 11, noline=1)
    a.p([(13, 49), (21, 50), (20, 55), (13, 54)], 'B', tex='tissu')
    for x, y in ((14.4, 50.2), (19.6, 50.8), (14.4, 53), (19, 53.8)):
        point(a, x - 0.5, y - 0.5, 1)
    a.e(45, 52, 6, 6, 'B')
    for d in (0, 90, 180, 270):
        anneau(a, 45, 52, 4.4, 4.4, 2.6, 13, d + 25, d + 65)
    a.e(45, 52, 2.4, 2.4, 11)
    # la vague qui le porte
    a.p(
        [(1, 58), (7, 55), (13, 59), (21, 56), (29, 60), (38, 56.6), (47, 60), (55, 55), (63, 57), (63, 63), (1, 63)],
        'A',
        tex='eau',
    )
    for x, y in ((7, 55.6), (21, 56.6), (38, 57.2), (55, 55.6)):
        a.l([(x - 3.6, y + 2), (x, y), (x + 3, y + 1.6)], 1.1, 0.7, 10, noline=1)
    return a


def capitanoue_icone(a):
    a.l([(27, 2), (27, 22)], 0.7, 0.7, 12)
    a.p([(27, 2), (31, 4), (27, 8)], 'A')
    a.p([(9, 12), (23, 12), (25, 23), (7, 23)], 'A')
    for s in (-1, 1):
        a.p([(16 + s * 4, 8), (16 + s * 9, 3), (16 + s * 8, 12)], 'A')
    a.b([(16, 6), (23, 10), (23, 15), (16, 19), (9, 15), (9, 10)], 'A')
    a.e(16, 18, 6, 3.6, 'B')
    a.e(16, 14.6, 3.6, 2.6, 10, noline=1)
    point(a, 15.5, 13.6, 1)
    point(a, 12.4, 11.4, 1)
    a.l([(18, 11.6), (20.6, 11.4)], 0.6, 0.6, 1)
    a.b([(8, 7), (10, 3), (17, 2), (23, 4), (23, 8), (16, 7)], 'B')
    a.l([(9, 8.4), (16, 8), (23, 8.6)], 1.2, 1.2, 3)
    point(a, 15.6, 4.6, 13)
    a.p([(1, 21), (16, 23), (31, 20), (27, 29), (6, 29)], 'C')
    a.l([(1, 21), (16, 23.4), (31, 20)], 0.8, 0.8, 14)
    a.e(22.5, 26, 3, 3, 'B')
    a.e(22.5, 26, 1.2, 1.2, 13)
    a.p([(1, 29), (8, 27), (14, 30), (22, 28), (31, 29), (31, 31), (1, 31)], 'A')


# ---------------------------------------------------------------- Grognon, Grommelours, Ourageux
# L'ourson emmitouflé sous son petit nuage, l'ours qui râle en portant tout, et l'orage qui cherche ses clés.
ORAGE = (
    '#231522 #ffffff '
    '#4a2a2c #6e4638 #96684c #c4946a '  # A le pelage
    '#9c6c58 #cc9c78 #e9c9a0 #fff0d0 '  # B le museau
    '#2e2850 #504678 #7c74a8 #bcb6de '  # C les nuées, la couverture
    '#ffd23f'
)


def tete_ours(a, x, y, k=1.0, pench=0.0, bouche='moue', tex='poil'):
    co, si = math.cos(pench), math.sin(pench)
    R = lambda pts: [(x + (u * co - v * si) * k, y + (u * si + v * co) * k) for u, v in pts]
    for s in (-1, 1):
        a.e(*R([(s * 10.5, -9)])[0], 5 * k, 5 * k, 'A', tex=tex)
        a.e(*R([(s * 10.5, -9)])[0], 2.4 * k, 2.4 * k, 8, noline=1, face=1)
    a.b(R([(0, -12), (9, -10), (13, -3), (13.5, 5), (8, 10), (0, 11.5), (-8, 10), (-13.5, 5), (-13, -3), (-9, -10)]),
        'A', tex=tex)  # fmt: skip
    a.b(R([(0, 0), (5.5, 1.6), (7.6, 6), (4.6, 10), (0, 10.6), (-4.6, 10), (-7.6, 6), (-5.5, 1.6)]), 'B', face=1)
    a.p(R([(-3.4, 1.6), (3.4, 1.6), (1, 5), (-1, 5)]), 1, face=1)
    point(a, *R([(-2, 2.4)])[0], 2, face=1)
    a.l(R([(0, 4.6), (0, 6.6)]), 0.5, 0.5, 1, face=1, noline=1)
    bouches = {'moue': [(-3.4, 8.8), (0, 6.8), (3.4, 8.8)], 'rale': [(-3.6, 7.4), (0, 7), (3.6, 7.4)]}
    if bouche == 'rale':  # il marmonne, la bouche de travers
        a.p(R([(-3, 7.2), (3.6, 6.8), (2.4, 9.2), (-1.4, 8.8)]), 1, face=1)
        a.p(R([(1, 7.1), (2.4, 7), (1.8, 8.4)]), 2, face=1, noline=1)
    else:
        a.l(R(bouches[bouche]), 0.65, 0.65, 1, face=1, noline=1)
    # de dos : l'épi et la nuque
    a.l(R([(-6, 3), (-2, 6), (0, 4), (2, 6), (6, 3)]), 0.7, 0.7, 3, back=1, noline=1)
    return R


def nuage(a, boules, c='C', **o):
    for x, y, r in boules:
        a.e(x, y, r, r * 0.9, c, **o)


def eclair(a, x, y, k=1.0, c=15, **o):
    a.p(
        [(x + u * k, y + v * k) for u, v in ((0, 0), (3.6, 0), (1.8, 3), (4, 3), (-1, 9), (0.6, 4.4), (-1.8, 4.4))],
        c,
        **o,
    )


def grognon():
    a = Dessin(ORAGE)
    # le petit nuage de mauvaise humeur, rien qu'à lui
    nuage(a, ((45, 15, 4.6), (51, 13, 5.6), (56.5, 16, 4), (50, 17.6, 4.4)))
    eclair(a, 49, 20.5, 0.8)
    for x, y in ((55, 22), (45, 21.6), (57, 26)):
        a.l([(x, y), (x - 1, y + 2.4)], 0.6, 0.6, 14, noline=1)
    # la couverture : on n'en sort pas avant midi
    drap = [(19, 36), (39, 36), (49, 45), (54, 58), (48, 61), (32, 59), (16, 61), (8, 57), (11, 46)]
    a.b(drap, 'C', tex='tissu')
    # des carrés rapiécés
    for pts, c in (([(11, 47), (19, 46), (20, 54), (10, 55)], 9), ([(42, 48), (49, 47), (52, 56), (43, 57)], 13),
                   ([(38, 40), (43, 41), (41, 47), (36, 45)], 9)):  # fmt: skip
        a.p(pts, c, noline=1)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            for t in (0.2, 0.55, 0.9):
                point(a, x0 + (x1 - x0) * t - 0.5, y0 + (y1 - y0) * t - 0.5, 1)
    for x, y in ((15, 51), (46, 52)):
        astre(a, x, y, 2.6, 15, 0.35)
    # de dos : d'autres pièces
    for pts, c in (([(21, 44), (31, 43), (32, 52), (22, 53)], 9), ([(33, 49), (43, 47), (45, 57), (35, 58)], 14)):
        a.p(pts, c, back=1)
    astre(a, 27, 48, 3, 15, 0.35, back=1)
    # les plantes de pieds qui dépassent
    for x in (20, 38):
        a.e(x, 58, 5.6, 4, 'A', tex='poil')
        a.e(x, 59, 2.8, 2.2, 9, noline=1, face=1)
        for d in (-2.8, 0, 2.8):
            point(a, x + d - 0.5, 55, 9, face=1)
    R = tete_ours(a, 29, 29, 1.12, -0.1)
    # l'épi du réveil
    a.l(R([(-1, -11), (-4, -17), (-8, -16)]), 1.6, 0.5, 'A')
    a.l(R([(1, -11.5), (3, -18)]), 1.4, 0.5, 'A')
    for s in (-1, 1):  # les paupières lourdes
        X, Y = R([(s * 6.4, -1.6)])[0]
        oeil(a, X, Y, 2.5)
        a.p(
            [(X - 4, Y - 4.6), (X + 4, Y - 4.6), (X + 4, Y - 0.8 - s * 0.6), (X - 4, Y - 0.8 + s * 0.6)],
            5,
            face=1,
            noline=1,
        )
        a.l([(X - 3.8, Y - 0.6 + s * 0.8), (X + 3.8, Y - 0.6 - s * 0.8)], 0.8, 0.8, 1, face=1, noline=1)
    # le bord de la couverture, serré sous le menton
    a.l(courbe([(15, 40), (22, 43.5), (31, 45), (40, 42)]), 3, 3, 'C', tex='tissu')
    a.l(courbe([(16, 41), (22, 44), (31, 45.4), (39, 42.6)]), 0.5, 0.5, 14, noline=1)
    a.e(31, 46.5, 4, 3.4, 'A', tex='poil')
    return a


def grommelours():
    a = Dessin(ORAGE)
    # le nuage, qu'il traîne maintenant au bout d'une ficelle
    a.l(courbe([(19, 36), (10, 28), (9, 17)]), 0.55, 0.55, 14, noline=1)
    nuage(a, ((5, 12, 4.4), (11, 9, 5.6), (17, 12.6, 4.2), (10, 14, 4.6)))
    eclair(a, 9, 16.6, 0.9)
    # le chargement, rendu en service : caisse, bûches, casserole, tapis roulé
    a.p([(37, 9), (55, 11), (54, 25), (36, 23)], 'A', tex='bois')
    a.l([(37, 9), (54, 25)], 0.8, 0.8, 3, noline=1)
    a.l([(55, 11), (36, 23)], 0.8, 0.8, 3, noline=1)
    a.l([(34, 27), (59, 29)], 4.6, 4.6, 'C', tex='tissu')
    for x in (42, 50):
        a.l([(x, 23), (x - 0.4, 33)], 0.7, 0.7, 15, noline=1)
    anneau(a, 59, 29, 2.6, 2.8, 1.0, 14)
    for x, y in ((52, 37), (56, 44), (50, 46)):
        a.l([(40, y - 2), (x, y)], 3.4, 3.4, 'A', tex='ecorce')
        a.e(x, y, 3, 3.3, 'B')
        anneau(a, x, y, 1.4, 1.6, 0.5, 8)
    a.e(58, 55, 4.4, 4, 'C', tex='metal')
    a.l([(56, 51), (55, 46)], 0.8, 0.8, 13)
    a.l([(54.6, 54), (61.4, 54)], 0.7, 0.7, 14, noline=1)
    # les jambes, en marche
    a.l([(39, 45), (45, 52), (46, 58)], 5, 4, 'A', tex='poil')
    a.e(45, 59.5, 5.6, 2.8, 3)
    a.l([(27, 46), (20, 52), (20, 58)], 5.4, 4.2, 'A', tex='poil')
    a.e(17.6, 59.5, 6.4, 3, 'A', tex='poil')
    for x in (13, 16, 19):
        point(a, x, 60.4, 9, face=1)
    # le dos voûté
    a.b([(23, 27), (38, 24), (48, 34), (47, 48), (35, 53), (22, 49), (18, 37)], 'A', tex='poil')
    a.b([(21, 36), (30, 37), (33, 48), (24, 48), (20, 43)], 'B', face=1, tex='poil')
    # les sangles
    a.l(courbe([(38, 24), (30, 33), (31, 42), (40, 48)]), 1.3, 1.3, 'C')
    a.e(31.6, 36, 1.6, 1.6, 15, face=1)
    a.p([(20, 40), (46, 24), (48, 27), (22, 43)], 'C', back=1)
    a.p([(20, 27), (24, 25), (47, 46), (44, 49)], 'C', back=1)
    a.e(33, 36, 3, 3, 15, back=1)
    R = tete_ours(a, 22, 27, 0.98, -0.16, 'rale')
    oeil(a, *R([(-6, -1.6)])[0], 2.3, sens=1)
    oeil(a, *R([(5.4, -1.6)])[0], 2.3, sens=1)
    a.l(R([(-10, -7.4), (-3, -4.6)]), 1.2, 1.2, 1, face=1, noline=1)
    a.l(R([(2.4, -5.4), (9.4, -6.6)]), 1.2, 1.2, 1, face=1, noline=1)  # un sourcil bas, l'autre résigné
    # le bras qui tient la sangle
    a.l(courbe([(33, 34), (36, 44), (30, 47)]), 4.4, 3.4, 'A', tex='poil')
    a.e(30.5, 45.5, 3.8, 3.8, 'A', tex='poil')
    for y in (43.6, 46.4):
        a.l([(27.4, y), (30, y + 0.4)], 0.5, 0.5, 3, noline=1)
    # des signes de bougonnement
    for x, y in ((3, 33), (5, 39), (2.6, 45)):
        a.l([(x, y), (x + 2, y - 1.4), (x + 3.6, y + 0.6), (x + 5.4, y - 0.8)], 0.55, 0.55, 1, noline=1, face=1)
    return a


def clef(a, x, y, k=1.0, rot=0, **o):
    co, si = math.cos(rot), math.sin(rot)
    R = lambda u, v: (x + (u * co - v * si) * k, y + (u * si + v * co) * k)
    a.e(x, y, 3 * k, 3 * k, 1, **o)
    a.l([R(0, 2), R(0, 10)], 1.9 * k, 1.9 * k, 1, **o)
    a.l([R(0, 9), R(3.6, 9)], 1.5 * k, 1.5 * k, 1, **o)
    a.e(x, y, 2.1 * k, 2.1 * k, 15, noline=1, **o)
    a.l([R(0, 2), R(0, 10)], 0.9 * k, 0.9 * k, 15, noline=1, **o)
    a.l([R(0, 9), R(3.4, 9)], 0.6 * k, 0.6 * k, 15, noline=1, **o)
    a.l([R(0, 6.4), R(2.6, 6.4)], 0.6 * k, 0.6 * k, 15, noline=1, **o)
    a.e(x, y, 0.9 * k, 0.9 * k, 1, noline=1, **o)


def ourageux():
    a = Dessin(ORAGE, ourageux_icone)
    # la queue en éclair
    a.p([(46, 46), (56, 43), (53, 49), (62, 47), (50, 59), (52, 52), (45, 54)], 15)
    # la pelisse d'orage : des nuées amoncelées sur les épaules
    nuage(
        a,
        ((16, 22, 9), (27, 14, 10), (42, 14, 9.6), (50, 24, 9), (54, 34, 7), (11, 32, 7), (33, 24, 14)),
        tex='laine',
    )
    # les jambes, des troncs
    for x0, x1 in ((25, 19), (41, 46)):
        a.l([(x0, 44), (x1, 56)], 6.4, 5.6, 'A', tex='poil')
        a.e(x1, 58.6, 7.4, 3.8, 'A', tex='poil')
        for d in (-4, 0, 4):
            a.p([(x1 + d - 1, 60), (x1 + d + 1, 60), (x1 + d, 63)], 10)
    a.b([(20, 28), (44, 27), (48, 40), (42, 52), (32, 55), (21, 51), (17, 40)], 'A', tex='poil')
    a.b([(25, 36), (39, 36), (40, 46), (32, 52), (24, 46)], 'B', face=1, tex='poil')
    eclair(a, 30.6, 38.5, 1.3, 15, face=1)
    # de dos : la pelisse descend, et les voilà, les clés
    nuage(a, ((22, 30, 8), (42, 30, 8), (32, 33, 10)), back=1, tex='laine')
    eclair(a, 20, 24, 1.2, 15, back=1)
    eclair(a, 42, 17, 1.0, 14, back=1)
    a.l([(28, 32), (33, 36)], 0.6, 0.6, 1, back=1, noline=1)
    anneau(a, 34, 37.4, 3.4, 3.4, 1.0, 14, back=1)
    clef(a, 31.6, 39.5, 1.0, 0.5, back=1)
    clef(a, 37, 38, 0.9, -0.4, back=1)
    # la main en visière : il les cherche
    R = tete_ours(a, 30, 25, 1.0, 0.14, 'moue')
    oeil(a, *R([(-5.6, -0.6)])[0], 2.6, iris=15, sens=-1)
    oeil(a, *R([(5.4, -0.6)])[0], 2.6, iris=15, sens=-1)
    a.l(courbe([(46, 32), (56, 30), (55, 19), (46, 17)]), 5, 3.4, 'A', tex='poil')
    # la patte à plat au-dessus des yeux, doigts serrés, qui fait de l'ombre
    a.b([(48, 13), (48, 19), (40, 19.4), (36, 18.4), (37, 15), (43, 12.6)], 'B', tex='poil')
    for y in (15.2, 17):
        a.l([(36.8, y), (42, y - 0.6)], 0.5, 0.5, 7, noline=1, face=1)
    # l'orage jusque dans le pelage
    for pts in ([(55, 22), (51, 25), (55, 26), (52, 30)], [(14, 34), (11, 38), (15, 38.6), (11, 43)],
                [(21, 45), (19, 49), (22, 49.4), (20, 53)], [(44, 46), (41, 50), (45, 50.4), (43, 54)]):  # fmt: skip
        a.l(pts, 0.8, 0.8, 15, noline=1)
    for x, y, r in ((27, 8, 4), (43, 9, 3.6), (13, 20, 3.4), (8, 31, 2.6)):  # les volutes des nuées
        anneau(a, x, y, r, r * 0.8, 0.6, 13, 170, 340)
    # l'autre patte, qui soulève une petite maison pour voir dessous
    a.l(courbe([(19, 33), (9, 38), (8, 45)]), 4.8, 3.8, 'A', tex='poil')
    a.p([(3, 45), (13, 44), (14, 52), (4, 53)], 'B')
    a.p([(1, 46), (7, 39), (15, 45)], 'C')
    a.p([(7, 48), (10, 48), (10, 52), (7, 52.4)], 1)
    point(a, 4.6, 47.4, 15)
    point(a, 11.6, 46.8, 15)
    a.e(8, 53.6, 4, 3, 'A', tex='poil')
    eclair(a, 56, 12, 1.0)
    eclair(a, 6, 17, 0.9)
    for x, y in ((12, 42), (58, 40), (55, 52), (3, 27)):
        a.l([(x, y), (x - 1.2, y + 3)], 0.65, 0.65, 14, noline=1)
    return a


def ourageux_icone(a):
    nuage(a, ((8, 11, 5), (13, 7, 5), (20, 7, 5), (25, 12, 5), (27, 18, 3.6), (5, 17, 3.6), (16, 12, 7)))
    for s in (-1, 1):
        a.l([(16 + s * 4, 22), (16 + s * 6, 29)], 3, 3, 'A')
    a.b([(9, 15), (23, 15), (23, 24), (16, 27), (9, 24)], 'A')
    eclair(a, 15, 21, 0.7)
    for s in (-1, 1):
        a.e(16 + s * 6, 8, 2.6, 2.6, 'A')
    a.b([(16, 7), (23, 10), (23, 17), (16, 20), (9, 17), (9, 10)], 'A')
    a.e(16, 16, 3.8, 3, 'B')
    a.e(16, 14.6, 1.6, 1.2, 1)
    for x in (12.6, 19.4):
        oeil(a, x, 12.4, 1.3, fond=15)
    a.l([(27, 17), (27, 10), (20, 8.6)], 2.2, 1.8, 'A')
    a.p([(25, 27), (31, 24), (28, 31)], 15)


# ---------------------------------------------------------------- Grelottin, Frimarmotte
# Une marmotte des neiges et son bonnet de nuit à grelot : trop grand sur le petit, porté en boa par la grande.
GIVRE = (
    '#1e2448 #ffffff '
    '#6a80b4 #98b8de #cce0f4 #f4faff '  # A le pelage de neige
    '#46245c #7c4290 #b86cb8 #f0b0dc '  # B le bonnet
    '#245080 #3494c0 #74d4ec #d4faff '  # C la glace
    '#ffc844'
)


def grelot(a, x, y, r, **o):
    a.e(x, y, r + 0.6, r + 0.6, 1, noline=1, **o)
    a.e(x, y, r, r, 15, noline=1, **o)
    a.e(x - r * 0.35, y - r * 0.4, r * 0.3, r * 0.3, 2, noline=1, **o)
    a.l([(x - r * 0.9, y + r * 0.25), (x + r * 0.9, y + r * 0.25)], 0.5, 0.5, 1, noline=1, **o)
    a.e(x, y + r * 0.62, r * 0.25, r * 0.25, 1, noline=1, **o)


def flocon(a, x, y, r, c=13, **o):
    for ang in (0, 60, 120):
        u, v = r * math.cos(math.radians(ang)), r * math.sin(math.radians(ang))
        a.l([(x - u, y - v), (x + u, y + v)], 0.5, 0.5, c, noline=1, **o)
    point(a, x - 0.5, y - 0.5, 2, **o)


def raies_bonnet(a, pts, w0, w1, pas, **o):
    rayures(a, pts, w0, w1, 10, [(t, t + pas * 0.45) for t in np.arange(0.08, 0.95, pas)], **o)


def grelottin():
    a = Dessin(GIVRE)
    # un tas de neige sous les fesses gelées
    a.b([(9, 58), (16, 54), (32, 55), (48, 53), (56, 59), (48, 62), (17, 62)], 'C')
    a.b([(21, 34), (41, 34), (47, 46), (45, 56), (32, 60), (19, 56), (17, 46)], 'A', tex='poil')
    a.e(52, 49, 4.4, 4, 'A', tex='poil')  # le pompon de la queue
    a.e(52, 49, 4.4, 4, 'A', tex='poil', back=1)
    # de dos : l'échine et deux raies
    for y in (44, 49):
        a.l([(23, y - 1.4), (31, y + 1.4), (39, y - 1.4)], 1.0, 1.0, 4, back=1, noline=1)
    for x in (24, 39):
        a.e(x, 58.4, 5, 3, 'A', tex='poil')
        point(a, x - 1.5, 59, 3, face=1)
        point(a, x + 1, 59, 3, face=1)
    # la tête, rentrée dans les épaules
    for sgn in (-1, 1):
        a.e(31 + sgn * 13, 28, 4.6, 4.6, 'A', tex='poil')
        a.e(31 + sgn * 13, 28, 2.2, 2.2, 10, noline=1, face=1)
    a.b([(31, 21), (43, 25), (46, 36), (40, 43), (31, 44), (22, 43), (16, 36), (19, 25)], 'A', tex='poil')
    a.b([(31, 33), (37, 35), (38.6, 40), (31, 42.6), (23.4, 40), (25, 35)], 6, face=1, noline=1)
    for sgn, x in ((-1, 24), (1, 38)):
        oeil(a, x, 31, 3.2)
        a.l([(x - sgn * 3.4, 24.6), (x + sgn * 3, 27)], 0.6, 0.6, 1, face=1, noline=1)  # sourcils transis
        a.e(x + sgn * 4.4, 37, 2.6, 1.6, 10, noline=1, face=1)  # le froid aux joues
    a.e(31, 35.6, 2.2, 1.6, 1, face=1)
    for dx in (-6, 0, 6):
        a.l([(31 + dx, 27), (31 + dx * 1.2, 37 - abs(dx) * 0.4)], 1.1, 0.6, 4, back=1, noline=1)
    a.l(courbe([(22, 39), (31, 43), (40, 39)]), 0.7, 0.7, 4, back=1, noline=1)
    # il claque des dents
    a.p([(27, 38.4), (35, 38.4), (34, 41.6), (28, 41.6)], 1, face=1)
    a.p([(28.4, 39), (30.8, 39), (30.8, 41), (28.6, 41)], 2, face=1, noline=1)
    a.p([(31.4, 39), (33.6, 39), (33.4, 41), (31.4, 41)], 2, face=1, noline=1)
    a.p([(33, 36.4), (35, 36.4), (34.4, 40)], 14, face=1)  # la goutte gelée
    # les pattes qui se serrent lui-même
    a.l(courbe([(19, 43), (22, 50), (33, 49)]), 3.6, 2.8, 'A', tex='poil')
    a.l(courbe([(43, 43), (40, 52), (29, 53)]), 3.6, 2.8, 'A', tex='poil')
    a.e(33.4, 49, 2.8, 2.6, 6)
    a.e(28.6, 53, 2.8, 2.6, 6)
    for x, y in ((35, 48), (26.4, 52)):
        point(a, x, y, 3, face=1)
        point(a, x, y + 1.6, 3, face=1)
    # le bonnet de nuit, bien trop grand
    bout = courbe([(34, 16), (45, 11), (53, 16), (54, 27)])
    a.l(bout, 6.6, 2.2, 'B', tex='laine')
    raies_bonnet(a, bout, 6.6, 2.2, 0.28)
    a.b([(18, 25), (20, 16), (29, 11), (39, 13), (44, 24), (31, 21)], 'B', tex='laine')
    a.l(courbe([(18, 25), (24, 21.6), (31, 20.6), (39, 21.6), (44, 25)]), 2.6, 2.6, 'C', tex='laine')
    grelot(a, 54.4, 31, 3.4)
    # il grelotte
    for x, y, d in ((11, 34, -1), (9, 44, -1), (51, 39, 1), (53.5, 56, 1)):
        a.l([(x, y - 4), (x + d * 1.6, y - 2), (x, y), (x + d * 1.6, y + 2)], 0.55, 0.55, 12, noline=1)
    flocon(a, 9, 17, 3.2, 12)
    flocon(a, 16, 8, 2)
    flocon(a, 59, 42, 2.2, 12)
    return a


def frimarmotte():
    a = Dessin(GIVRE)
    queue = courbe([(38, 52), (50, 55), (57, 48), (55, 40)])
    a.l(queue, 3.4, 6, 'A', tex='poil')
    rayures(a, queue, 3.4, 6, 4, [(0.55, 0.64), (0.78, 0.86)])
    # la hanche de côté, les jambes croisées
    a.l([(30, 47), (33, 58)], 4.2, 3.4, 'A', tex='poil')
    a.e(36, 59.6, 5, 2.8, 'A', tex='poil')
    a.l([(37, 47), (26, 58)], 4.4, 3.4, 'A', tex='poil')
    a.e(23, 59.6, 5.4, 2.8, 'A', tex='poil')
    a.b([(25, 30), (39, 30), (44, 40), (43, 49), (34, 52), (24, 49), (23, 40)], 'A', tex='poil')
    a.b([(28, 36), (37, 36), (39, 46), (33, 50), (27, 46)], 6, face=1, noline=1)
    # de dos : l'échine et des cristaux de givre
    for y, w in ((39, 8), (45, 7)):
        a.l([(33 - w, y - 2), (33, y + 1.6), (33 + w, y - 2)], 1.0, 1.0, 4, back=1, noline=1)
    flocon(a, 33, 36, 3.6, 13, back=1)
    # la tête, menton levé
    for sgn in (-1, 1):
        a.e(30 + sgn * 12, 12.5 - sgn * 1.6, 4.2, 4.2, 'A', tex='poil')
        a.e(30 + sgn * 12, 12.5 - sgn * 1.6, 2, 2, 10, noline=1, face=1)
    a.b([(30, 7), (40, 10), (43, 19), (38, 28), (30, 29), (21, 28), (17, 20), (20, 10)], 'A', tex='poil')
    a.b([(30, 18), (36, 20), (37.6, 25), (30, 27.6), (22.4, 26), (24, 20.6)], 6, face=1, noline=1)
    a.e(29.6, 20.4, 2.4, 1.6, 1, face=1)
    point(a, 28.4, 19.6, 2, face=1)
    a.l([(29.8, 21.6), (30, 23)], 0.5, 0.5, 1, face=1, noline=1)
    a.l(courbe([(25.6, 24.6), (30, 24), (34, 23.6), (36, 21.6)]), 0.6, 0.6, 1, face=1, noline=1)  # le sourire en coin
    a.p([(29.4, 24.2), (32.2, 24), (32, 26.8), (29.8, 27)], 2, face=1)
    for x, y in ((23.6, 17), (36, 16)):  # les paupières à mi-hauteur de qui sait tout
        oeil(a, x, y, 2.6, sens=1)
        a.p([(x - 4, y - 4.6), (x + 4, y - 4.6), (x + 4, y - 0.4), (x - 4, y - 0.4)], 5, face=1, noline=1)
        a.l([(x - 3.6, y - 0.2), (x + 3.6, y - 0.6)], 0.75, 0.75, 1, face=1, noline=1)
    for dx in (-5, 0, 5):
        a.l([(30 + dx, 14 + abs(dx) * 0.3), (30 + dx * 1.2, 22)], 1.0, 0.6, 4, back=1, noline=1)
    # le masque de sommeil relevé, avec ses faux yeux fermés
    a.l([(18.4, 12), (41.6, 10)], 0.8, 0.8, 8)
    a.b(
        [(20, 8), (26, 6), (30, 8.6), (34, 5.4), (40, 7), (39, 11.4), (33, 12.4), (30, 11), (26, 12.8), (21, 12)],
        'B',
        tex='tissu',
    )
    for x, y in ((24.6, 9), (35.4, 8.4)):
        a.l([(x - 2.4, y), (x, y + 1.6), (x + 2.4, y)], 0.55, 0.55, 14, noline=1, face=1)
    # le coussin de neige, sous le bras
    a.b([(42, 31), (56, 29), (58, 42), (50, 40), (44, 45)], 'C', tex='tissu')
    a.l([(45, 34), (54, 33)], 0.6, 0.6, 14, noline=1)
    flocon(a, 51, 36, 2.4, 14)
    a.l(courbe([(40, 33), (48, 42), (44, 44)]), 3.4, 2.6, 'A', tex='poil')
    # le bonnet devenu boa : trois tours et une traîne
    traine = courbe([(21, 31), (13, 37), (15, 47), (10, 54), (5, 51)])
    a.l(traine, 4.4, 1.6, 'B', tex='laine')
    raies_bonnet(a, traine, 4.4, 1.6, 0.22)
    col = courbe([(19, 29), (28, 33.6), (38, 32.6), (43, 28)])
    a.l(col, 3.8, 3.8, 'B', tex='laine')
    raies_bonnet(a, col, 3.8, 3.8, 0.24)
    a.l(courbe([(20, 26.6), (30, 30), (41, 26.6)]), 1.4, 1.4, 'C', tex='laine')
    grelot(a, 4.8, 49.4, 3.2)
    a.l(traine, 2.6, 2, 'B', tex='laine', back=1)
    raies_bonnet(a, traine, 2.6, 2, 0.22, back=1)
    # la patte ouverte, paume en l'air : « si tu veux mon avis... »
    a.l(courbe([(24, 37), (18, 43), (10, 36)]), 3.6, 2.6, 'A', tex='poil')
    a.b([(4, 32), (7, 34.6), (12, 34), (15, 31.6), (14.6, 36.6), (10, 38.6), (6, 37)], 6)
    for x in (6.4, 9, 11.6):
        a.e(x, 33.2, 1.3, 1.5, 6)
    a.e(9.6, 36, 2, 1.1, 10, noline=1, face=1)
    for x, y, r in ((6, 9, 3), (54, 9, 3.6), (59, 21, 2), (50, 19, 1.6), (58, 58, 2.4)):
        flocon(a, x, y, r, 12)
    return a


# ---------------------------------------------------------------- Coassin, Crapolémique
# La rainette à queue de têtard qui répond « coâ » à tout, puis le crapaud à la tribune, contre, forcément.
MARE = (
    '#142a26 #ffffff '
    '#245048 #3f8450 #7cbc4c #c4e874 '  # A la peau
    '#96a454 #ccd888 #f2f6c0 #fffff0 '  # B le ventre, les bulles
    '#4a2030 #943c34 #e06c38 #ffb464 '  # C le noeud, la souche
    '#ffdc50'
)


def bulle(a, pts, queue):
    bord = pts + [pts[0]]
    a.p(queue, 1, face=1)
    a.p(pts, 9, face=1)
    a.l(bord, 1.0, 1.0, 1, noline=1, face=1)
    a.p([(x * 0.86 + queue[1][0] * 0.14, y * 0.86 + queue[1][1] * 0.14) for x, y in queue], 9, face=1, noline=1)


def verrues(a, liste, **o):
    for x, y, r in liste:
        a.e(x, y, r, r * 0.9, 4, noline=1, **o)
        a.e(x - 0.3, y - 0.4, r * 0.55, r * 0.5, 6, noline=1, **o)


def coassin():
    a = Dessin(MARE)
    # la feuille de nénuphar
    a.p(
        [(8, 57), (20, 52.6), (40, 52), (56, 55), (58, 58), (46, 61.6), (20, 62), (9, 60), (28, 58)],
        'A',
        tex='feuille',
    )
    a.l([(28, 58), (50, 57)], 0.5, 0.5, 6, noline=1)
    a.l([(30, 58.6), (44, 60.6)], 0.5, 0.5, 6, noline=1)
    # la queue de têtard, pas encore tombée
    a.l(courbe([(40, 50), (50, 51), (57, 45), (54, 39), (58, 34)]), 4.6, 0.9, 'A')
    a.l(courbe([(48, 49.6), (55, 45), (53.6, 40)]), 0.6, 0.6, 6, noline=1)
    a.b([(20, 34), (40, 34), (46, 46), (42, 54), (30, 56), (18, 54), (14, 46)], 'A')
    # les cuisses pliées
    for s in (-1, 1):
        x = 30 + s * 16
        a.e(x, 49, 7.6, 6.4, 'A', rot=s * 25)
        a.l([(x + s * 3, 52), (x - s * 3, 56)], 2.4, 1.8, 'A')
        for dx in (-4, 0, 4):
            a.l([(x - s * 3, 56), (x + dx, 58.6)], 1.0, 1.2, 'A')
            a.e(x + dx, 58.8, 1.5, 1.3, 6, noline=1)
        verrues(a, ((x + s * 2, 47, 1.7), (x - s * 1, 51, 1.1)))
    # de dos : la ligne claire et les taches
    verrues(a, ((22, 42, 3), (38, 45, 2.6), (24, 50, 2), (37, 37, 1.6)), back=1)
    # la tête large, les yeux perchés
    for x in (18.5, 40.5):
        a.e(x, 22, 7.6, 7.6, 'A')
    a.b([(29.5, 22), (43, 25), (49, 33), (43, 40), (29.5, 42), (16, 40), (10, 33), (16, 25)], 'A')
    for x in (18.5, 40.5):
        oeil(a, x, 21.6, 4.2, iris=15)
    # de dos : deux bandes dorsales et les taches de rainette
    for x, s in ((21, -1), (38, 1)):
        a.l(courbe([(x + s * 2, 23), (x, 32), (x + s, 40), (x - s * 2, 50)]), 1.3, 0.6, 6, back=1, noline=1)
    verrues(a, ((29.5, 28, 3), (33, 34, 1.8), (26, 36, 1.4), (15, 32, 1.8), (44, 33, 1.6), (30, 45, 2.4)), back=1)
    # la bouche grande ouverte : il répond
    a.p([(20, 31), (30, 29.6), (40, 31), (36, 37), (30, 38.6), (24, 37)], 1, face=1)
    a.p([(25, 35), (30, 33.6), (35, 35.4), (30, 37.8)], 13, face=1, noline=1)
    a.l([(16, 30.4), (20, 31)], 0.6, 0.6, 1, face=1, noline=1)
    a.l([(40, 31), (44, 30)], 0.6, 0.6, 1, face=1, noline=1)
    for x in (14.6, 44.4):
        a.e(x, 34, 2.4, 1.5, 13, noline=1, face=1)
    # le sac vocal tout gonflé
    a.e(30, 45.6, 10.6, 8, 'B', face=1)
    for x in (24, 30, 36):
        anneau(a, x, 41, 3, 11, 0.45, 8, 55, 125, face=1)
    a.e(25, 42, 2, 1.4, 2, noline=1, face=1)
    for x in (20, 40):
        a.l([(x, 45), (x + (30 - x) * 0.15, 55)], 2.2, 2, 'A')
        for d in (-2.4, 0, 2.4):
            a.e(x + (30 - x) * 0.15 + d, 55.6, 1.3, 1.2, 6, noline=1)
    # sa réponse : un poisson. À quelle question ?
    bulle(a, [(45, 4), (55, 2.6), (61, 7), (60, 15), (52, 17), (44, 14), (42, 8)], [(46, 14), (41, 21), (51, 16)])
    a.e(50.6, 9.6, 4, 2.6, 13, face=1)
    a.p([(53.6, 9.6), (58, 6.6), (58, 12.6)], 13, face=1)
    point(a, 48, 8.6, 1, face=1)
    return a


def crapolemique():
    a = Dessin(MARE)
    # la souche qui lui sert de tribune
    a.p([(15, 44), (43, 44), (45, 58), (52, 62), (40, 60), (30, 62), (19, 60), (8, 62), (14, 57)], 'C', tex='ecorce')
    a.e(29, 44, 14.6, 3.6, 14)
    anneau(a, 29, 44, 9, 2.2, 0.5, 12)
    anneau(a, 29, 44, 4, 1.0, 0.5, 12)
    a.l([(38, 52), (43, 49)], 1.4, 0.8, 'C')
    a.p([(42.4, 49), (47, 45.6), (47.6, 49.4)], 'A')
    for x, y in ((19, 51), (32, 55)):
        a.l([(x, y), (x + 1, y + 4)], 0.7, 0.7, 11, noline=1)
    # le ventre en avant, debout sur ses pattes
    for s in (-1, 1):
        a.l([(29 + s * 7, 34), (29 + s * 12, 39), (29 + s * 7, 43)], 3.6, 2.6, 'A')
        for d in (-3.4, 0, 3.4):
            a.e(29 + s * 8 + d, 43.6, 1.7, 1.3, 6)
    a.b([(20, 22), (38, 22), (44, 32), (38, 40), (29, 42), (20, 40), (14, 32)], 'A')
    a.b([(22, 29), (36, 29), (38, 37), (29, 41), (20, 37)], 'B', face=1)
    for y in (34, 37.6):
        a.l([(23, y), (29, y + 1.2), (35, y)], 0.5, 0.5, 8, face=1, noline=1)
    verrues(a, ((21, 26, 2.6), (36, 28, 3), (27, 33, 2), (19, 34, 1.8), (38, 36, 1.6), (30, 25, 1.4)), back=1)
    a.l([(29, 24), (29, 40)], 0.7, 0.7, 4, back=1, noline=1)
    # la tête, de trois quarts, penchée sur l'adversaire
    for x, y in ((21, 9), (37, 11)):
        a.e(x, y, 6, 5.8, 'A')
    a.b([(29, 9), (40, 12), (47, 20), (41, 27), (28, 28), (15, 25), (12, 18), (18, 11)], 'A')
    verrues(a, ((28, 12, 1.8), (43, 18, 1.4), (16, 17, 1.6)))
    verrues(a, ((22, 17, 2.4), (33, 15, 2), (30, 22, 1.6)), back=1)
    oeil(a, 21.6, 9.6, 3.2, iris=15, sens=1)
    oeil(a, 36.6, 11.4, 3.2, iris=15, sens=1)
    for x, y, s in ((21.6, 9.6, 1), (36.6, 11.4, -1)):
        a.p(
            [(x - 5, y - 5.4), (x + 5, y - 5.4), (x + 5, y - 2.4 + s * 1.4), (x - 5, y - 2.4 - s * 1.4)],
            5,
            face=1,
            noline=1,
        )
        a.l([(x - 4.6, y - 2.2 - s * 1.4), (x + 4.6, y - 2.2 + s * 1.4)], 0.8, 0.8, 1, face=1, noline=1)
    anneau(a, 36.6, 11.6, 5.6, 5.8, 0.7, 15, face=1)  # le lorgnon
    a.l(courbe([(41, 15), (44, 24), (37, 31)]), 0.45, 0.45, 15, face=1, noline=1)
    a.p([(18, 21.6), (28, 19.6), (41, 21), (36, 25.6), (26, 25)], 1, face=1)  # « Objection ! »
    a.p([(24, 23.6), (31, 22.4), (35, 24), (29, 25)], 13, face=1, noline=1)
    a.l([(14, 21), (18, 21.6)], 0.6, 0.6, 1, face=1, noline=1)
    # le noeud papillon
    a.p([(20, 27), (27, 29.6), (20, 33)], 'C', face=1)
    a.p([(36, 27), (29, 29.6), (36, 33)], 'C', face=1)
    a.e(28, 29.8, 2.2, 2.2, 15, face=1)
    # un poing sur la tribune, un index qui désigne
    a.l(courbe([(17, 29), (9, 35), (14, 41)]), 3.2, 2.6, 'A')
    a.e(16, 42, 3.8, 3.4, 6)
    a.l(courbe([(40, 30), (48, 33), (52, 30)]), 3.2, 2.4, 'A')
    a.e(52.4, 29.6, 3, 3, 6)
    a.l([(53, 28.6), (60, 26.6)], 1.5, 1.3, 6)
    for x, y in ((9, 45), (11, 48)):
        a.l([(x, y), (x - 4, y + 1)], 0.6, 0.6, 1, noline=1, face=1)
    # la bulle hérissée, barrée d'un grand « non »
    bulle(a, [(46, 3), (50, 6), (55, 1.6), (56.4, 6.6), (62, 6), (59, 11), (62.4, 16), (56, 15), (54, 20), (50, 16),
              (44, 18), (46.4, 12.6), (42.6, 9), (47, 8)], [(48, 14), (45, 22), (54, 16)])  # fmt: skip
    a.l([(49.4, 8), (55.6, 14)], 1.3, 1.3, 12, face=1, noline=1)
    a.l([(55.6, 8), (49.4, 14)], 1.3, 1.3, 12, face=1, noline=1)
    return a


# ---------------------------------------------------------------- Barbotin, Castorchitecte
# Le castor qui emprunte ta chaussure pour son barrage, puis celui qui en tient les plans, la queue graduée.
BERGE = (
    '#26140f #ffffff '
    '#4a2820 #74442c #a46a3c #d49c60 '  # A le pelage, le bois
    '#a87c50 #d8ac74 #f0d4a4 #fff4d8 '  # B le ventre, le bois coupé
    '#1c3868 #2c64a4 #54a0d8 #b8e8f8 '  # C l'eau, le papier des plans, la botte
    '#ffd440'
)


def tete_castor(a, x, y, k=1.0, pench=0.0):
    co, si = math.cos(pench), math.sin(pench)
    R = lambda pts: [(x + (u * co - v * si) * k, y + (u * si + v * co) * k) for u, v in pts]
    for s in (-1, 1):
        a.e(*R([(s * 10.5, -9)])[0], 3.8 * k, 3.8 * k, 'A', tex='poil')
        a.e(*R([(s * 10.5, -9)])[0], 1.8 * k, 1.8 * k, 3, noline=1, face=1)
    a.b(R([(0, -12), (9, -10), (12.5, -3), (14, 4), (9, 9.5), (0, 10.5), (-9, 9.5), (-14, 4), (-12.5, -3), (-9, -10)]),
        'A', tex='poil')  # fmt: skip
    F = {'face': 1, 'noline': 1}
    for s in (-1, 1):
        a.e(*R([(s * 3.8, 4.6)])[0], 4.6 * k, 3.8 * k, 'B', face=1)
        for dx, dy in ((4, 4), (6, 5.4), (3.8, 6)):
            point(a, *R([(s * dx, dy)])[0], 7, face=1)
        a.l(R([(s * 7, 3.6), (s * 14, 2.4)]), 0.45, 0.45, 1, **F)
        a.l(R([(s * 7, 6), (s * 13.4, 7)]), 0.45, 0.45, 1, **F)
    a.p(R([(-3, 0.6), (3, 0.6), (1, 4), (-1, 4)]), 1, face=1)
    point(a, *R([(-1.6, 1.4)])[0], 2, face=1)
    a.p(R([(-3, 8), (3, 8), (2.8, 13), (-2.8, 13)]), 1, face=1)  # les deux dents
    a.p(R([(-2.2, 8.4), (-0.3, 8.4), (-0.3, 12.2), (-2.1, 12.2)]), 2, **F)
    a.p(R([(0.4, 8.4), (2.2, 8.4), (2.1, 12.2), (0.4, 12.2)]), 2, **F)
    # de dos : le toupet et deux mèches
    a.l(R([(0, -10), (0, 2)]), 2.0, 0.8, 3, back=1, noline=1)
    for s in (-1, 1):
        a.l(R([(s * 4, 5), (s * 6, 7.6), (s * 8.6, 5)]), 0.6, 0.6, 3, back=1, noline=1)
    return R


def queue_plate(a, x, y, rx, ry, rot, regle=0, **o):
    """La queue en battoir, quadrillée ; graduée quand elle sert de règle."""
    co, si = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    R = lambda u, v: (x + u * co - v * si, y + u * si + v * co)
    a.e(x, y, rx, ry, 4, rot=rot, **o)
    a.e(x, y, rx - 1.2, ry - 1.2, 3, rot=rot, noline=1, **o)
    for d in np.arange(-rx, rx, 4.4):
        for sens in (-1, 1):
            u0, u1 = d, d + sens * ry
            a.l(
                [R(max(-rx + 2, min(rx - 2, u0)), -ry * 0.62), R(max(-rx + 2, min(rx - 2, u1)), ry * 0.62)],
                0.45,
                0.45,
                5,
                noline=1,
                **o,
            )
    if regle:
        a.l([R(-rx + 2, -ry + 1.6), R(rx - 3, -ry + 1.6)], 1.5, 1.5, 15, noline=1, **o)
        for i, d in enumerate(np.arange(-rx + 3, rx - 3, 2.6)):
            a.l([R(d, -ry + 0.6), R(d, -ry + (3.8 if i % 3 == 0 else 2.4))], 0.45, 0.45, 1, noline=1, **o)


def botte(a, x, y, k=1.0, **o):
    R = lambda pts: [(x + u * k, y + v * k) for u, v in pts]
    a.p(R([(-4, -9), (4, -9), (4.6, 0), (11, 2), (11, 7), (-4.6, 7)]), 'C', tex='tissu', **o)
    a.p(R([(-4.6, 6), (11.4, 6), (11.4, 9), (-4.6, 9)]), 1, noline=1, **o)
    a.p(R([(-4, 7), (10.6, 7), (10.6, 8), (-4, 8)]), 8, noline=1, **o)
    a.l(R([(-4, -8), (4, -8)]), 1.2 * k, 1.2 * k, 14, noline=1, **o)
    for v in (-4.6, -1.8, 1):
        a.l(R([(-1, v), (3.4, v + 1.4)]), 0.5, 0.5, 15, noline=1, **o)
        a.l(R([(3.4, v), (-1, v + 1.4)]), 0.5, 0.5, 15, noline=1, **o)
    a.l(R([(2, -6), (6.4, -5), (7, -1.6)]), 0.55, 0.55, 15, noline=1, **o)


def barbotin():
    a = Dessin(BERGE)
    queue_plate(a, 49, 50, 10.5, 6, -28)
    a.b([(20, 36), (36, 36), (44, 46), (42, 55), (28, 58), (17, 54), (16, 44)], 'A', tex='poil')
    a.b([(21, 41), (33, 41), (36, 49), (28, 55), (20, 50)], 'B', face=1, tex='poil')
    for y in (43, 48):
        a.l([(24, y - 1), (31, y + 1.6), (39, y - 1)], 0.9, 0.9, 3, back=1, noline=1)
    a.e(40, 53, 6, 5, 'A', tex='poil')
    R = tete_castor(a, 30, 26, 1.1, -0.1)
    for s in (-1, 1):
        oeil(a, *R([(s * 6.4, -2.4)])[0], 2.8, iris=1)
    # une mèche trempée
    a.l(R([(-1, -11), (1, -17), (5, -16)]), 1.4, 0.6, 'A')
    # ta chaussure, serrée contre lui
    botte(a, 17, 47, 1.0)
    a.l([(14.6, 38), (11, 30)], 1.0, 0.7, 4)
    a.p([(11, 31), (6, 28), (9, 33)], 6)
    a.l(courbe([(33, 42), (28, 48), (21, 47)]), 3.0, 2.4, 'A', tex='poil')
    a.e(20.6, 46.6, 3, 2.8, 4)
    # il barbote
    a.p(
        [
            (3, 57),
            (10, 54),
            (17, 57),
            (25, 55),
            (33, 58.6),
            (42, 55.6),
            (50, 58),
            (58, 55),
            (62, 59),
            (52, 62),
            (30, 63),
            (10, 62),
        ],
        'C',
        tex='eau',
    )
    for x, y in ((10, 56), (33, 59), (50, 58.4)):
        a.l([(x - 4, y + 2), (x, y + 0.4), (x + 4, y + 2)], 0.6, 0.6, 14, noline=1)
    for x, y, r in ((6, 47, 1.8), (10, 40, 1.2), (55, 36, 1.6), (59, 43, 1.1), (50, 33, 0.9)):
        a.p([(x, y - r * 2), (x + r, y), (x, y + r), (x - r, y)], 13)
        point(a, x - 0.5, y - 0.8, 2)
    return a


def rondin(a, x0, y0, x1, y1, r):
    a.l([(x0, y0), (x1, y1)], r, r, 'A', tex='ecorce')
    a.e(x1, y1, r * 0.9, r, 'B')
    anneau(a, x1, y1, r * 0.4, r * 0.46, 0.5, 8)


def castorchitecte():
    a = Dessin(BERGE)
    # la queue dressée, qui sert de règle
    queue_plate(a, 51, 33, 19, 7.4, -76, regle=1)
    # le bout de barrage sous ses pieds, avec la fameuse chaussure dedans
    rondin(a, 8, 57, 48, 60, 3.6)
    rondin(a, 56, 54, 22, 55.6, 3.4)
    botte(a, 53, 52, 0.72)
    # debout, droit comme un fil à plomb
    for x in (24, 39):
        a.l([(x, 44), (x, 52)], 4.4, 3.8, 'A', tex='poil')
        a.e(x + (x - 31) * 0.14, 53.4, 5.2, 2.6, 4)
    a.b([(23, 26), (40, 26), (44, 37), (43, 47), (32, 50), (21, 47), (20, 36)], 'A', tex='poil')
    a.b([(26, 30), (38, 30), (39, 46), (32, 48.6), (25, 45)], 'B', face=1, tex='poil')
    # la ceinture à outils
    a.l(courbe([(21, 45), (32, 47.6), (43, 45)]), 1.7, 1.7, 13)
    a.p([(36, 45.6), (42, 45), (41.4, 52), (37, 52)], 'C', tex='tissu')
    a.l([(38, 46), (37.4, 41)], 0.9, 0.9, 15, noline=1)
    a.l([(40.6, 46), (41.6, 42)], 0.8, 0.8, 9, noline=1)
    # de dos : les bretelles croisées, l'équerre
    a.l([(25, 27), (39, 45)], 1.4, 1.4, 13, back=1)
    a.l([(39, 27), (25, 45)], 1.4, 1.4, 13, back=1)
    a.e(32, 36, 2.2, 2.2, 15, back=1)
    R = tete_castor(a, 29, 16.6, 0.96, 0.08)
    for s in (-1, 1):
        X, Y = R([(s * 5.6, -3)])[0]
        oeil(a, X, Y, 2.3)
        anneau(a, X, Y + 0.3, 4.3, 4.3, 0.6, 15, face=1)  # ses lunettes rondes
    a.l([R([(-1.4, -3.4)])[0], R([(1.4, -3.4)])[0]], 0.5, 0.5, 15, face=1, noline=1)
    # le crayon sur l'oreille
    a.l([(34, 3.6), (47, 11)], 1.7, 1.7, 15)
    a.p([(34.8, 2.2), (30, 1.6), (33.4, 5.6)], 9)
    point(a, 30.4, 1.6, 1)
    a.l([(45.4, 10), (47.6, 11.4)], 1.8, 1.8, 13)
    # le plan déroulé à deux pattes
    plan = [(9, 33), (35, 30), (37, 43), (11, 46)]
    a.p(plan, 'C', face=1, tex='papier')
    a.p([(11, 35), (33, 32.6), (34.6, 41), (12.6, 43.6)], 12, face=1, noline=1)
    a.l([(9, 33), (11, 46)], 2.2, 2.2, 14, face=1)
    a.l([(35, 30), (37, 43)], 2.2, 2.2, 14, face=1)
    F = {'face': 1, 'noline': 1}
    a.l([(14, 41), (18, 36.6), (22, 40), (26, 35.6), (30, 39.4)], 0.55, 0.55, 14, **F)  # la digue
    a.l([(14, 41.4), (31, 39.6)], 0.55, 0.55, 2, **F)
    a.p([(27, 33.6), (32, 33), (32.4, 36), (27.4, 36.6)], 14, **F)
    for x in (16, 20, 24, 28):
        point(a, x, 42 - (x - 16) * 0.12, 15, face=1)
    for x, y in ((10.6, 41), (36, 37)):
        a.e(x, y, 3.4, 3.4, 'A', tex='poil')
    a.l(courbe([(22, 30), (14, 33), (11, 39)]), 2.6, 2.4, 'A', tex='poil', face=1)
    a.l(courbe([(40, 30), (44, 35), (37, 37)]), 2.6, 2.4, 'A', tex='poil', face=1)
    for s in (-1, 1):  # de dos, les coudes écartés tiennent le plan
        a.l(courbe([(32 + s * 9, 30), (32 + s * 17, 37), (32 + s * 13, 42)]), 3, 2.4, 'A', tex='poil', back=1)
        a.p([(32 + s * 11, 40), (32 + s * 22, 37), (32 + s * 21, 44), (32 + s * 11, 45)], 'C', back=1)
    queue_plate(a, 39, 50, 11, 5.4, 36, regle=1, back=1)
    return a


# ---------------------------------------------------------------- Étincelin, Flambavard, Volcandide
# Le dragonnet qui s'excuse de son étincelle, le vantard qui saoule une braise, le volcan aux grands yeux naïfs.
FEU = (
    '#26101e #ffffff '
    '#68182c #ac2c34 #e8523c #ff9060 '  # A les écailles
    '#b47060 #e8ae82 #ffe0a8 #fff6dc '  # B le ventre, la coquille
    '#30182c #542a42 #80404e #b06a64 '  # C la roche, la corne
    '#ffd23f'
)


def flamme(a, x, y, r, pench=0.0, **o):
    for k, c in ((1.0, 4), (0.74, 5), (0.5, 15), (0.24, 10)):
        R = r * k
        Y = y + (r - R) * 0.7
        a.p(courbe([(x - R, Y), (x - R * 0.6, Y - R * 0.9), (x - R * 0.2 + pench * k, Y - R * 2.3), (x + R * 0.25, Y - R),
                    (x + R * 0.9 + pench * k * 0.5, Y - R * 1.5), (x + R, Y), (x + R * 0.55, Y + R * 0.8),
                    (x - R * 0.55, Y + R * 0.8)], 4, 1), c, noline=1, **o)  # fmt: skip


def braise(a, x, y, r, mine='lasse', **o):
    """La braise qui en a vu d'autres."""
    F = {} if o.get('back') else {'face': 1}
    flamme(a, x + 0.5, y - r * 0.9, r * 0.6, 1.0, **o)
    a.b([(x - r, y), (x - r * 0.6, y - r * 0.9), (x + r * 0.5, y - r), (x + r * 1.05, y), (x + r * 0.7, y + r * 0.8),
         (x - r * 0.7, y + r * 0.8)], 'C', tex='pierre', **o)  # fmt: skip
    a.l(
        [(x - r * 0.7, y + r * 0.45), (x - r * 0.2, y + r * 0.3), (x + r * 0.3, y + r * 0.6)],
        0.5,
        0.5,
        5,
        noline=1,
        **o,
    )
    for s in (-1, 1):
        X = x + s * r * 0.42
        a.e(X, y - r * 0.18, 1.3, 1.1, 2, noline=1, **F)
        point(a, X - 0.5, y - r * 0.18 - 0.2, 1, **F)
        if mine == 'lasse':
            a.l([(X - 1.6, y - r * 0.18 - 0.9), (X + 1.6, y - r * 0.18 - 0.9)], 0.75, 0.75, 13, noline=1, **F)
    a.l([(x - 1, y + r * 0.3), (x + 1, y + r * 0.3)], 0.45, 0.45, 10, noline=1, **F)


def cornes_dragon(a, x, y, k=1.0, ecart=8):
    for s in (-1, 1):
        a.l([(x + s * ecart * k, y), (x + s * (ecart + 3) * k, y - 5 * k), (x + s * (ecart + 2) * k, y - 9 * k)],
            2.4 * k, 0.5, 14, tex=None)  # fmt: skip
        a.l([(x + s * (ecart + 0.6) * k, y - 2.4 * k), (x + s * (ecart + 3) * k, y - 3 * k)], 0.5, 0.5, 12, noline=1)


def etincelin():
    a = Dessin(FEU)
    # la queue à flammèche, par-dessus le bord
    a.l(courbe([(42, 48), (53, 48), (57, 41), (54, 36)]), 3.6, 1.6, 'A', tex='ecaille')
    flamme(a, 54, 33, 4, 1.5)
    # les ailerons
    for s in (-1, 1):
        a.p(
            [
                (30 + s * 9, 39),
                (30 + s * 21, 31),
                (30 + s * 18, 37),
                (30 + s * 21, 40),
                (30 + s * 16, 40),
                (30 + s * 16, 45),
                (30 + s * 9, 45),
            ],
            'C',
            tex='tissu',
        )
        a.l([(30 + s * 10, 40), (30 + s * 20, 32)], 0.8, 0.6, 6, noline=1)
    a.b([(21, 34), (39, 34), (43, 47), (38, 54), (22, 54), (17, 47)], 'A', tex='ecaille')
    a.b([(24, 39), (36, 39), (37, 50), (30, 53), (23, 50)], 'B', face=1)
    for y in (42.5, 46):
        a.l([(25, y), (35, y)], 0.45, 0.45, 8, face=1, noline=1)
    for y, r in ((37, 3), (43, 3.2), (49, 2.6)):
        a.p([(30 - r, y + 2), (30, y - r), (30 + r, y + 2)], 15, back=1)
    cornes_dragon(a, 29, 18, 0.85, 7)
    # la tête, grosse et désolée
    a.b(
        [(29, 12), (40, 15), (44, 24), (42, 32), (34, 37), (24, 37), (16, 32), (14, 24), (18, 15)], 'A', tex='ecaille'
    )
    for s in (-1, 1):
        a.p([(29 + s * 14, 24), (29 + s * 21, 22), (29 + s * 19, 26), (29 + s * 22, 29), (29 + s * 13, 31)], 'C')
    a.b([(29, 28), (37, 30), (36, 35), (29, 36.4), (22, 35), (21, 30)], 6, face=1, noline=1)
    for s, x in ((-1, 22.4), (1, 35.6)):
        oeil(a, x, 23.6, 3.6, iris=15)
        a.l([(x - s * 3.6, 16.4), (x + s * 3, 19)], 0.8, 0.8, 1, face=1, noline=1)  # « oh, pardon »
    for x in (27, 31):
        point(a, x, 29.6, 1, face=1)
    a.e(30, 33.4, 2.2, 1.9, 1, face=1)  # la bouche en o
    point(a, 29, 34, 4, face=1)
    a.p([(27, 13), (29, 8), (31, 13)], 15)
    a.p([(29, 16), (30.6, 13), (32, 16.4)], 15, back=1)
    a.p([(27.6, 22), (29.4, 18), (31.2, 22)], 15, back=1)
    a.p([(27.6, 30), (29.4, 26), (31.2, 30)], 15, back=1)
    # la demi-coquille, roussie
    coque = [
        (11, 45),
        (16, 50),
        (20, 46),
        (25, 52),
        (30, 47),
        (35, 52),
        (40, 46),
        (45, 50),
        (49, 44),
        (47, 55),
        (40, 61),
        (30, 62.6),
        (19, 61),
        (13, 54),
    ]
    a.p(coque, 'B')
    for x, y, r in ((19, 55, 2.4), (39, 56, 1.8), (30, 58, 1.2)):
        a.e(x, y, r, r * 0.8, 8, noline=1)
    a.l([(44, 47), (41, 52), (43.6, 55)], 0.5, 0.5, 11, noline=1)
    a.p([(13, 55), (19, 61), (30, 62.6), (40, 61), (47, 55), (38, 59.4), (24, 59.4)], 12, noline=1)
    # les petites mains sur le bord
    for x in (21, 39):
        a.e(x, 49, 3.2, 3, 'A')
        for d in (-1.4, 1.2):
            point(a, x + d - 0.5, 50.6, 10, face=1)
    # le mot brûlant qui lui a échappé
    flamme(a, 11, 30, 5.4, -3.4)
    point(a, 5, 20, 15)
    point(a, 15, 17, 5)
    point(a, 4, 33, 5)
    return a


def flambavard():
    a = Dessin(FEU)
    # les ailes, grandes ouvertes comme les bras d'un conteur
    for pts, os_ in (([(30, 31), (38, 12), (50, 4), (62, 5), (57, 11), (62, 16), (55, 19), (58, 26), (49, 25), (48, 33), (40, 36)],
                      [(34, 30), (40, 14), (50, 5), (61, 5.6)]),
                     ([(27, 30), (17, 20), (6, 17), (1, 22), (7, 24), (3, 31), (11, 31), (11, 37), (24, 36)],
                      [(27, 31), (16, 21), (6, 18), (2, 22)])):  # fmt: skip
        a.p(pts, 'C', tex='tissu')
        a.l(os_, 1.6, 0.8, 'A')
        for q in (pts[5], pts[7]):
            a.l([os_[2], q], 0.5, 0.5, 6, noline=1)
    queue = courbe([(40, 49), (52, 54), (59, 49), (60, 40), (55, 36)])
    a.l(queue, 5, 1.4, 'A', tex='ecaille')
    flamme(a, 55, 32, 4.6, 2.0)
    # les pattes, campé sur une jambe
    a.l([(37, 46), (42, 53), (40, 59)], 5, 3, 'A', tex='ecaille')
    a.l([(28, 46), (24, 54), (27, 59)], 5, 3, 'A', tex='ecaille')
    for x in (43, 29):
        a.e(x, 60, 5, 2.4, 'A')
        for d in (0, 2.6, 4.6):
            point(a, x + d, 61, 10, face=1)
    a.b([(24, 31), (38, 29), (44, 39), (42, 49), (33, 52), (24, 48), (22, 40)], 'A', tex='ecaille')
    a.b([(24, 33), (33, 34), (35, 45), (31, 51), (25, 46)], 'B', face=1)
    for y in (37, 41, 45):
        a.l([(25, y), (34, y - 0.6)], 0.5, 0.5, 8, face=1, noline=1)
    # le long cou qui se dresse pour mieux raconter
    cou = courbe([(31, 37), (37, 29), (34, 21), (27, 17)])
    a.l(cou, 6, 4.4, 'A', tex='ecaille')
    a.l(courbe([(27.6, 37), (32.6, 29), (29.4, 22), (25, 20)]), 2.2, 1.6, 'B', face=1)
    for x, y in ((38, 36), (41, 29), (39.4, 21.6), (33, 40), (36, 46)):
        a.p([(x - 2, y + 1.6), (x + 2.4, y - 2.4), (x + 1.6, y + 2.4)], 15, noline=1)
    for x, y in ((31, 25), (32, 32), (33, 39), (32, 46)):
        a.p([(x - 2.4, y + 2), (x, y - 3), (x + 2.4, y + 2)], 15, back=1)
    cornes_dragon(a, 27, 9, 0.8, 6)
    # la tête, la mâchoire en pleine tirade
    a.b([(23, 17), (30, 18), (27, 25), (17, 28), (9, 26), (14, 21)], 'A')  # la mâchoire du bas
    a.p([(10, 19), (27, 16), (25, 22), (16, 25.6), (10.6, 24)], 1, face=1)
    a.p([(12, 24.4), (17, 22.4), (22, 22.6), (16, 25.6)], 13, face=1, noline=1)
    a.b([(27, 6), (34, 10), (34, 17), (27, 19), (18, 18), (7, 19), (6, 14), (12, 11), (18, 10)], 'A', tex='ecaille')
    for x in (12, 16.6, 21.2):
        a.p([(x, 18), (x + 2.6, 18), (x + 1.3, 21)], 2, face=1, noline=1)
    point(a, 8, 13.6, 1, face=1)
    oeil(a, 23, 11.6, 3, iris=15, sens=-1)
    a.l([(18.4, 7.4), (26.6, 6)], 0.8, 0.8, 1, face=1, noline=1)
    a.p([(30, 8), (37, 4), (34, 10), (39, 11), (33, 14)], 15)
    # le bras qui mime la taille de l'exploit
    a.l(courbe([(26, 36), (17, 41), (9, 36)]), 3.2, 2.2, 'A', tex='ecaille')
    for x, y in ((6, 33), (8.6, 31.6), (11.4, 33)):
        a.l([(9, 36), (x, y)], 1.1, 0.9, 6)
    a.l(courbe([(39, 36), (46, 40), (50, 36)]), 3, 2.2, 'A', tex='ecaille')
    for x, y in ((48.6, 32.6), (51.6, 32.4), (53.6, 35)):
        a.l([(50, 36), (x, y)], 1.0, 0.8, 6)
    # la braise, qui attend la fin
    braise(a, 10, 55, 6.4)
    return a


def volcandide():
    a = Dessin(FEU, volcandide_icone)
    # le panache, rond comme un nuage de dessin d'enfant
    for x, y, r in ((45, 8, 3.6), (52, 5.6, 4.4), (58, 9, 3.6), (50, 10, 3)):
        a.e(x, y, r, r * 0.9, 'B')
    queue = courbe([(46, 52), (60, 52), (61, 60), (48, 62), (34, 61)])
    a.l(queue, 5, 2.6, 'A', tex='ecaille')

    def montagne(**o):
        """Le volcan qu'il porte sur le dos."""
        a.p([(2, 57), (7, 46), (11, 37), (17, 26), (21, 12), (27, 14), (32, 10), (37, 14), (43, 12), (47, 26), (54, 38),
             (58, 47), (62, 56), (48, 59), (16, 59)], 'C', tex='pierre', **o)  # fmt: skip
        a.e(32, 12.6, 11.4, 3.6, 11, **o)
        a.e(32, 12.4, 9, 2.3, 15, noline=1, **o)
        for pts in ([(22, 13), (20, 23), (15, 33), (15.6, 41), (11, 47)], [(42, 13), (44, 21), (49, 29), (48.6, 38), (54, 45)],
                    [(26, 15), (25.4, 21)], [(38.6, 15), (39.4, 20)]):  # fmt: skip
            a.l(pts, 2.0, 1.0, 5, noline=1, **o)
            a.l(pts, 0.9, 0.4, 15, noline=1, **o)

    montagne()
    flamme(a, 38, 8, 3.8, 2.2)
    # les pattes, sagement posées
    for s in (-1, 1):
        x = 32 + s * 17
        a.e(x, 55, 8.4, 6.4, 'A', tex='ecaille')
        a.e(x + s * 1, 58.6, 7, 3.6, 'A')
        for d in (-3.6, 0, 3.6):
            a.p([(x + s + d - 1.2, 60.4), (x + s + d + 1.2, 60.4), (x + s + d, 63)], 10, face=1)
    # le poitrail, crevassé de lave
    a.b([(23, 43), (41, 43), (46, 52), (43, 60), (21, 60), (18, 52)], 'A', tex='ecaille')
    a.b([(25, 45), (39, 45), (41, 54), (37, 60), (27, 60), (23, 54)], 'B', face=1)
    for y in (50, 55.5):
        a.l([(25, y - 1), (32, y + 0.8), (39, y - 1)], 0.5, 0.5, 8, face=1, noline=1)
    a.l([(27, 47), (29.6, 51), (28.6, 54), (31, 57)], 0.7, 0.5, 5, face=1, noline=1)
    a.l([(37, 49), (35, 52), (37.4, 56)], 0.6, 0.4, 5, face=1, noline=1)
    cornes_dragon(a, 32, 30, 0.85, 9)
    # la tête ronde, les yeux immenses
    a.b(
        [(32, 26), (41, 28.6), (45.6, 35), (44, 42), (38, 46.4), (26, 46.4), (20, 42), (18.4, 35), (23, 28.6)],
        'A',
        tex='ecaille',
    )
    for s in (-1, 1):
        a.p([(32 + s * 13, 34), (32 + s * 20, 31), (32 + s * 17.6, 36), (32 + s * 21, 40), (32 + s * 12, 41)], 'C')
    a.b([(32, 38.6), (39, 40.4), (38, 44), (32, 45.8), (26, 44), (25, 40.4)], 6, face=1, noline=1)
    for x in (25.4, 38.6):
        oeil(a, x, 35.4, 3.9, iris=15)
        a.e(x + 1.5, 37.4, 0.8, 0.8, 2, noline=1, face=1)
    for x in (30, 33.4):
        point(a, x, 40.4, 1, face=1)
    a.l(courbe([(27.6, 42.4), (32, 44.2), (36.4, 42.4)]), 0.6, 0.6, 1, face=1, noline=1)
    for x in (22, 42):
        a.e(x, 41.4, 2.4, 1.4, 15, noline=1, face=1)
    a.p([(29.8, 30), (32, 27), (34.2, 30), (32, 32.2)], 15, face=1)
    # les mains jointes
    for s in (-1, 1):
        a.l(courbe([(32 + s * 13, 47), (32 + s * 13, 54), (32 + s * 4, 53.6)]), 3.4, 2.6, 'A', tex='ecaille')
        a.e(32 + s * 2.6, 53, 3, 3, 6, face=1)
    a.l([(32, 50.6), (32, 55.4)], 0.5, 0.5, 4, face=1, noline=1)
    # de dos : la montagne passe devant, ses coulées, et la braise qui a emménagé dans le cratère
    montagne(back=1)
    braise(a, 32, 12, 5.4, 'contente', back=1)
    a.p([(21, 12.6), (26, 16.6), (32, 17.4), (38, 16.6), (43, 12.6), (42, 18), (32, 20.6), (22, 18)], 'C', back=1)
    for pts in ([(29, 20), (28, 28), (23, 34), (24, 43)], [(36, 20), (38, 26), (36, 33), (42, 40), (41, 49)]):
        a.l(pts, 2.4, 1.2, 5, noline=1, back=1)
        a.l(pts, 1.1, 0.5, 15, noline=1, back=1)
    for y, r in ((29, 2.8), (37, 3.4), (46, 4)):
        a.p([(32 - r, y + 3), (32, y - r), (32 + r, y + 3)], 'A', back=1)
    a.l(courbe([(44, 50), (52, 46), (55, 37), (51, 32)]), 4.6, 1.4, 'A', tex='ecaille', back=1)
    flamme(a, 51, 29, 3.6, -1.6, back=1)
    for x, y in ((6, 24), (5, 34), (57, 25), (14, 9), (60, 38)):
        a.e(x, y, 1.3, 1.3, 15)
    return a


def volcandide_icone(a):
    for x, y, r in ((23, 4, 2.6), (27, 3, 2.8), (29, 7, 2)):
        a.e(x, y, r, r, 'B')
    a.p([(1, 29), (6, 17), (10, 8), (22, 8), (26, 17), (31, 29)], 'C')
    a.e(16, 9, 6.6, 2, 15)
    a.l([(11, 9), (8, 17)], 1, 0.6, 15)
    a.l([(21, 9), (25, 18)], 1, 0.6, 15)
    for s in (-1, 1):
        a.e(16 + s * 8, 28, 4.6, 3.4, 'A')
        a.l([(16 + s * 5, 14), (16 + s * 9, 9)], 1.4, 0.4, 14)
    a.b([(10, 23), (22, 23), (23, 31), (9, 31)], 'A')
    a.e(16, 27, 4.4, 4, 'B')
    a.b([(16, 12), (24, 15), (24, 21), (16, 25), (8, 21), (8, 15)], 'A')
    for x in (12.4, 19.6):
        oeil(a, x, 17.6, 2.1, iris=15)
    a.l([(14, 22.4), (16, 23.2), (18, 22.4)], 0.5, 0.5, 1)
    a.e(16, 27.6, 2.4, 2, 6)


# ---------------------------------------------------------------- Logosaure
# Le premier à avoir demandé pourquoi : un très vieux long-cou dont tout le corps est un point d'interrogation.
ANCIEN = (
    '#0c2028 #ffffff '
    '#1c4a50 #2c6e6c #46988e #8ad0b8 '  # A le cuir vert-de-gris
    '#a48c64 #d0bc8c #f0e6c8 #fffcec '  # B le parchemin
    '#5c3420 #9c6424 #e0a03f #fcd47c '  # C l'or vieux
    '#fff08c'
)


def logosaure():
    a = Dessin(ANCIEN, logosaure_icone)
    queue = courbe([(48, 49), (58, 47), (62, 38), (57, 32), (52, 35), (54, 39)])
    a.l(queue, 5.6, 1.2, 'A', tex='ecaille')
    # les pattes du fond
    for x in (33, 53):
        a.l([(x, 50), (x + 1, 59)], 3.6, 3.8, 3)
    cou = courbe([(31, 51), (25, 41), (29, 32), (41, 26), (46, 16), (39, 7), (27, 5.6), (18, 11), (16, 18)], 9)
    a.l(cou, 6.4, 4.2, 'A', tex='ecaille')
    # la bande de parchemin écrite, tout le long de la gorge
    gorge = courbe([(27, 50), (22.4, 41), (26, 31), (37.6, 24), (41.6, 16.6), (36.6, 11), (27.6, 9.8), (21.6, 14)], 9)
    a.l(gorge, 2.6, 1.6, 'B', tex='papier')
    for i in range(3, len(gorge) - 2, 4):
        x, y = gorge[i]
        a.l([(x - 1.4, y - 0.4), (x + 0.2, y + 0.6), (x + 1.4, y - 0.2)], 0.45, 0.45, 12, noline=1)
    # le corps, lourd et posé
    a.b([(24, 45), (37, 39), (50, 41), (57, 48), (53, 56), (38, 58), (27, 55)], 'A', tex='ecaille')
    a.b([(25, 49), (34, 50), (45, 53), (39, 57.4), (29, 55)], 'B', face=1)
    for x in (29, 34, 39):
        a.l([(x, 50.4), (x - 0.6, 56)], 0.5, 0.5, 8, face=1, noline=1)
    for x in (28, 46):
        a.l([(x, 50), (x - 0.4, 59)], 4.6, 4.4, 'A', tex='ecaille')
        a.e(x - 0.6, 60, 5.4, 2.8, 'A')
        for d in (-4, -0.8, 2.4):
            a.e(x + d, 61, 1.3, 1.3, 9, noline=1)
        a.l([(x - 4.4, 54), (x + 3.6, 54.6)], 1.1, 1.1, 13)
    # les tablettes d'or gravées de sa crête
    crete = [(45, 41, 4), (52, 45, 3.4), (37, 29, 2.6), (45.6, 22, 3), (47, 13, 3), (39, 4.6, 3), (29, 3.4, 2.4)]
    for x, y, r in crete:
        a.p(
            [(x - r, y + r * 0.6), (x - r * 0.4, y - r), (x + r, y - r * 0.6), (x + r * 0.8, y + r)], 'C', tex='metal'
        )
        point(a, x - 0.4, y - 0.2, 11)
    # de dos : la suite de l'écriture, et le premier signe
    for i in range(2, len(cou) - 6, 5):
        x, y = cou[i]
        a.p([(x, y - 3), (x + 3, y), (x, y + 3), (x - 3, y)], 'C', back=1)
        point(a, x - 0.5, y - 0.5, 15, back=1)
    anneau(a, 40, 46, 4.4, 3.4, 1.4, 15, -160, 70, back=1)
    a.l([(41, 49), (40, 51)], 0.8, 0.8, 15, back=1, noline=1)
    a.e(40, 54.4, 1.2, 1.2, 15, back=1, noline=1)
    # la tête penchée de qui demande
    for s, pts in ((-1, [(11, 16), (5, 9), (3, 3)]), (1, [(21, 15), (26, 14), (29, 17)])):
        a.l(pts, 2.0, 0.6, 'C')
    a.b([(9, 14), (17, 12), (24, 17), (23, 25), (16, 28), (10, 33), (4, 33), (3, 28), (7, 21)], 'A', tex='ecaille')
    a.b([(4, 28), (10, 27), (14, 29), (10, 32.6), (4.6, 32.4)], 'B', face=1)
    point(a, 5, 29, 1, face=1)
    point(a, 8.6, 28.4, 1, face=1)
    a.l([(5, 31.4), (9, 31), (12, 29.6)], 0.55, 0.55, 1, face=1, noline=1)
    oeil(a, 14.6, 20.6, 3.8, iris=15)
    a.l(
        courbe([(8.4, 16.4), (13, 13.6), (19.6, 15.4), (23.6, 20)]), 1.5, 0.6, 9, face=1, noline=1
    )  # le sourcil de l'âge
    # de dos : la coiffe de vieilles écailles et le diadème d'écriture
    for x, y, rr in ((13, 16, 2.6), (15, 21.6, 2.2), (11.6, 26, 1.8)):
        a.p([(x, y - rr), (x + rr, y), (x, y + rr), (x - rr, y)], 'C', back=1)
    for x0 in (7, 19):
        a.l([(x0, 20), (x0 + 1, 24), (x0 - 0.6, 27)], 0.6, 0.6, 6, back=1, noline=1)
    # la barbiche de vieux sage
    a.p([(8, 32), (14, 30), (13, 36), (11, 34.6), (10, 40), (8.4, 35)], 'B', tex='poil')
    # le point du « ? » : une goutte d'or qui flotte, la première question
    a.e(11.6, 53, 5.4, 5.4, 'C', tex='metal')
    a.e(11.6, 53, 2.6, 2.6, 15, noline=1)
    point(a, 9.4, 50.4, 2)
    for x, y, r in ((4, 46, 2.2), (20, 58, 1.6), (58, 14, 3), (55, 24, 1.8), (6, 60, 1.4)):
        astre(a, x, y, r, 15)
    return a


def logosaure_icone(a):
    a.l(courbe([(19, 26), (24, 27), (29, 23), (27, 18)]), 2.6, 0.8, 'A')
    a.l(courbe([(16, 26), (12, 20), (15, 15), (21, 11), (21, 5), (15, 3), (9, 6), (8, 10)], 8), 3.2, 2.4, 'A')
    a.l(courbe([(13.6, 24), (11, 19), (13, 15), (19, 10), (18, 6), (13, 5.6)]), 1.0, 0.8, 'B')
    a.e(19, 25, 8.6, 5, 'A')
    for x in (15, 23):
        a.l([(x, 26), (x, 30)], 2.2, 2.2, 'A')
    for x, y in ((22, 14), (23, 7), (17, 2), (25, 22)):
        a.p([(x - 2, y + 1), (x, y - 2), (x + 2, y), (x + 1, y + 2)], 'C')
    a.b([(5, 6), (10, 7), (12, 11), (8, 14), (4, 17), (1, 15), (3, 10)], 'A')
    oeil(a, 7.4, 10.4, 1.7, iris=15)
    a.p([(3, 16), (7, 15), (5, 20)], 9)
    a.e(6, 27, 3, 3, 'C')
    a.e(6, 27, 1.4, 1.4, 15, noline=1)


# ---------------------------------------------------------------- Aubéole
# La dragonne-ruban qui porte le soleil sur son dos, pas tout à fait réveillée (le réveil pend à sa queue).
AUBE = (
    '#341c48 #ffffff '
    '#8c3c6c #d0647c #ff9c90 #ffd0b4 '  # A les écailles d'aurore
    '#d09c90 #f4ceae #fff0d8 #fffcf2 '  # B les nuées claires
    '#463c8c #6c5cb8 #9c8ce8 #d0c4fc '  # C le reste de nuit
    '#ffe468'
)


def soleil(a, x, y, r, **o):
    for k in range(9):
        ang = math.radians(180 + k * 22.5)
        lon = r + (8.6 if k % 2 == 0 else 5.6)
        d = 0.21
        a.p([(x + math.cos(ang - d) * (r + 1), y + math.sin(ang - d) * (r + 1)), (x + math.cos(ang) * lon, y + math.sin(ang) * lon),
             (x + math.cos(ang + d) * (r + 1), y + math.sin(ang + d) * (r + 1))], 15, **o)  # fmt: skip
    a.e(x, y, r, r, 15, **o)
    a.e(x - 1, y - 1, r - 2.4, r - 2.4, 10, noline=1, **o)
    a.e(x - 2, y - 2.4, r - 6, r - 6, 2, noline=1, **o)


def aubeole():
    a = Dessin(AUBE, aubeole_icone)
    soleil(a, 35, 23, 13)
    # le corps : un berceau pour le soleil, et la queue qui remonte en boucle
    corps = courbe([(19, 36), (22, 45), (33, 48), (45, 45), (54, 36), (59, 25), (56, 16), (49, 15), (47, 21)], 10)
    a.l(corps, 8, 1.4, 'A', tex='ecaille')
    ventre = morceau(corps, 0.02, 0.62)
    a.l([(x + 0.6, y + 4) for x, y in ventre], 2.6, 1.6, 'B', face=1, noline=1)
    for x, y in ventre[2::3]:
        a.l([(x + 0.2, y + 2.4), (x + 1, y + 6)], 0.45, 0.45, 8, face=1, noline=1)
    # les plumets d'aurore le long de la queue
    for x, y, u, v in ((48, 47, 7, 5), (57, 38, 7, 2), (61, 26, 3, -5)):
        a.b([(x - 3, y - 1), (x + 1, y - 2), (x + u, y + v), (x - 1, y + 2.4)], 'C', tex='plume')
    # la houppe et le réveil, qui a sonné sans le moindre effet
    a.p([(47, 21), (43, 24), (45, 27), (47, 25), (49, 29), (50, 24), (53, 25), (50, 20)], 'C', tex='plume')
    a.l([(56, 18), (52.6, 30)], 0.45, 0.45, 1, noline=1)
    for x in (49.6, 55):
        a.e(x, 30.4, 1.7, 1.4, 15)
    a.e(52.3, 34, 4, 4, 'C', tex='metal')
    a.e(52.3, 34, 2.7, 2.7, 10, noline=1)
    a.l([(52.3, 34), (52.3, 32)], 0.45, 0.45, 1, noline=1)
    a.l([(52.3, 34), (54, 34.6)], 0.45, 0.45, 1, noline=1)
    # de dos : le soleil devant tout
    soleil(a, 35, 23, 13, back=1)
    a.l(morceau(corps, 0.06, 0.6), 2.0, 1.2, 10, back=1, noline=1)
    for x, y in morceau(corps, 0.1, 0.56)[::2]:
        a.p([(x - 2, y + 1), (x, y - 3), (x + 2, y + 1)], 15, back=1)
    # le matelas de nuage où elle traîne
    nuee = [
        (5, 56),
        (8, 51),
        (14, 52),
        (19, 47.6),
        (27, 52),
        (35, 49.6),
        (42, 53),
        (50, 49),
        (55, 53),
        (61, 54),
        (58, 59),
        (44, 61),
        (20, 61),
        (9, 60),
    ]
    a.p(courbe(nuee, 5, 1), 'B', tex='laine')
    for x, y, r in ((19, 53, 5), (35, 55, 5.6), (50, 54.6, 4.4)):
        anneau(a, x, y, r, r * 0.7, 0.6, 8, 190, 350)
    a.l([(14, 58.6), (30, 59.4), (50, 58)], 0.6, 0.6, 13, noline=1)
    # les petites pattes molles, posées sur le nuage
    for x in (27, 43):
        a.l([(x, 46), (x - 2, 51)], 2.8, 2.4, 'A')
        for d in (-2.6, 0, 2.4):
            a.e(x - 3 + d, 52, 1.3, 1.2, 10)
    # la tête, l'oeil encore collé
    for pts in (
        [(19, 23), (24, 15), (29, 14), (26.6, 18), (29, 20), (24, 26)],
        [(10, 22), (7, 14), (11, 8), (12.6, 15), (16, 21)],
    ):
        a.p(pts, 'C', tex='plume')
    a.b([(8, 23), (17, 20), (26, 25), (28, 35), (21, 41), (10, 42), (3, 39), (3, 33), (7, 30)], 'A', tex='ecaille')
    a.b([(3.6, 35.4), (11, 34), (16, 37), (11, 41.4), (4, 39.4)], 'B', face=1)
    point(a, 5, 35, 1, face=1)
    a.l([(5, 38.6), (8, 39.4), (12, 38)], 0.55, 0.55, 1, face=1, noline=1)
    oeil(a, 17, 30, 4, iris=13)
    a.p([(11.4, 23.6), (22.6, 23.6), (22.6, 29), (11.4, 29.6)], 5, face=1, noline=1)  # la paupière lourde
    a.l([(11.8, 29.6), (22.4, 28.8)], 0.85, 0.85, 1, face=1, noline=1)
    a.l([(22, 28.8), (24.6, 27.4)], 0.6, 0.6, 1, face=1, noline=1)
    a.e(21.6, 36.4, 2.6, 1.5, 15, noline=1, face=1)
    # l'épi du dimanche
    a.l(courbe([(16, 21), (19, 14), (25, 15), (24, 19)]), 1.2, 0.6, 'C')
    # de dos : la crinière du réveil, toute emmêlée
    a.p(
        [(8, 26), (14, 20), (17, 29), (23, 25), (24, 35), (18, 32), (15, 39), (13, 31), (6, 34)],
        'C',
        back=1,
        tex='plume',
    )
    a.l(courbe([(15, 23), (14, 30), (18, 35)]), 0.7, 0.7, 14, back=1, noline=1)
    # la rosée du matin
    for x, y, r in ((6, 13, 2.2), (15, 5, 1.4), (60, 45, 2.4), (3, 47, 1.6)):
        astre(a, x, y, r, 10)
    return a


def aubeole_icone(a):
    soleil_c = (19, 11)
    for k in range(7):
        ang = math.radians(180 + k * 30)
        x, y = soleil_c
        a.l(
            [(x + math.cos(ang) * 6, y + math.sin(ang) * 6), (x + math.cos(ang) * 10, y + math.sin(ang) * 10)],
            1.0,
            0.5,
            15,
        )
    a.e(19, 11, 6.6, 6.6, 15)
    a.e(18, 10, 3.4, 3.4, 10, noline=1)
    a.l(
        courbe([(8, 15), (10, 21), (17, 20), (25, 18), (28, 24), (22, 28), (14, 27), (6, 27), (3, 23)], 8),
        3.8,
        1.0,
        'A',
    )
    a.p([(21, 19), (31, 12), (28, 17), (31, 19), (25, 21)], 'C')
    a.p([(3, 24), (1, 20), (4, 22), (6, 19), (7, 24)], 'C')
    a.p(courbe([(2, 29), (6, 26), (11, 28), (17, 25.6), (23, 28), (30, 27), (27, 31), (6, 31)], 4, 1), 'B')
    a.p([(9, 8), (13, 2), (16, 4), (12, 12)], 'C')
    a.b([(4, 9), (10, 8), (13, 12), (12, 16), (6, 18), (1, 16), (2, 13)], 'A')
    a.l([(5, 12.6), (10, 12)], 0.6, 0.6, 1)
    point(a, 7, 13, 1)
    a.e(3.6, 16, 2, 1.4, 'B')


# ---------------------------------------------------------------- Tempêtrice
# Elle ne détruit rien, elle déplace : une dragonne née d'une trombe, avec ta chaussette et ta maison dedans.
TROMBE = (
    '#0e1230 #ffffff '
    '#222c58 #34447c #52689e #86a4d4 '  # A les écailles de gros temps
    '#6c84b8 #9cb4e0 #d0e2fc #f4faff '  # B le vent
    '#5c2438 #a0443c #e08050 #ffc890 '  # C ce qu'elle emporte
    '#ffe44a'
)


def vent(a, x, y, rx, ry, de, a_, c=9, e=0.8, **o):
    anneau(a, x, y, rx, ry, e, c, de, a_, **o)


def tempetrice():
    a = Dessin(TROMBE, tempetrice_icone)
    # les ailes, deux voiles déchirées par la vitesse, pas à la même hauteur
    for pts, os_ in (([(34, 27), (43, 12), (55, 4), (63, 2), (57, 9), (63, 12), (54, 16), (60, 22), (50, 22), (52, 30), (41, 30)],
                      [(36, 27), (45, 13), (55, 5), (62, 2.6)]),
                     ([(27, 29), (17, 24), (8, 14), (1, 12), (6, 20), (1, 24), (10, 26), (5, 33), (16, 31), (27, 36)],
                      [(29, 31), (18, 24), (9, 15), (2, 12.6)])):  # fmt: skip
        a.p(pts, 'A', tex='tissu')
        a.l(os_, 1.8, 0.7, 14)
        a.l([os_[1], pts[5]], 0.5, 0.5, 6, noline=1)
        a.l([os_[1], pts[7]], 0.5, 0.5, 6, noline=1)
    # la trombe, à la place des pattes
    trombe = [
        (15, 39),
        (51, 38),
        (45, 45),
        (47, 48),
        (38, 52),
        (40, 55),
        (32, 58),
        (34, 61),
        (26, 63),
        (26, 59),
        (23, 55),
        (25, 51),
        (19, 47),
        (21, 44),
    ]
    a.p(trombe, 'B', tex='eau')
    for x, y, rx in ((33, 39, 17), (33, 45, 12.6), (32, 50.6, 8), (30, 56, 4.6)):
        vent(a, x, y, rx, 3.6, 10, 175, 7, 1.0)
        vent(a, x + 1, y - 1.4, rx - 2, 2.6, 30, 120, 10, 0.6)
    # le buste, lancé en avant
    a.l(courbe([(35, 42), (37, 33), (30, 27), (24, 21)]), 7.4, 4.6, 'A', tex='ecaille')
    a.l(courbe([(31, 40), (31, 34), (26, 29), (22, 24)]), 3.2, 1.8, 'B', face=1)
    for y, x in ((28, 25), (32, 28.6), (36, 30.6), (39.6, 31)):
        a.l([(x - 3, y + 0.6), (x + 2.6, y - 1)], 0.45, 0.45, 8, face=1, noline=1)
    for x, y in ((33, 24.6), (39, 30), (41, 37)):
        a.p([(x - 1.6, y - 1), (x + 5, y - 3.6), (x + 1.6, y + 2.4)], 15)
    for x, y in ((28, 25), (34, 31), (36, 38)):
        a.p([(x - 2.6, y + 2), (x, y - 3.4), (x + 2.6, y + 2)], 15, back=1)
    # les bras qui attrapent tout ce qui passe
    a.l(courbe([(33, 33), (43, 36), (48, 31)]), 3, 2, 'A', tex='ecaille')
    for x, y in ((47, 27), (50.6, 27.4), (52, 31)):
        a.l([(48, 31), (x, y)], 0.9, 0.5, 10)
    a.l(courbe([(27, 33), (18, 37), (13, 34)]), 2.8, 1.8, 'A', tex='ecaille')
    for x, y in ((10, 30.6), (9, 34), (12, 37.6)):
        a.l([(13, 34), (x, y)], 0.9, 0.5, 10)
    # la chevelure d'éclairs, couchée par le vent
    a.p([(23, 9), (34, 4), (32, 9), (45, 8), (37, 14), (47, 17), (34, 18), (38, 23), (28, 20)], 15)
    a.p([(27, 10.6), (33, 8.6), (31, 12), (39, 12.4), (32, 15.4), (37, 18), (28, 17)], 10, noline=1)
    # la tête, qui rit de vitesse
    a.b([(13, 10), (23, 9), (29, 16), (27, 23), (19, 25), (10, 29), (4, 26), (6, 20), (8, 14)], 'A', tex='ecaille')
    a.p([(5, 22.6), (19, 21), (16, 26), (10, 28.4), (5.6, 26)], 1, face=1)
    a.p([(7, 22.6), (9.6, 22.4), (8.4, 25)], 2, face=1, noline=1)
    a.p([(12.6, 22), (15.2, 21.8), (14, 24.4)], 2, face=1, noline=1)
    a.p([(9, 27), (13, 25), (15, 25.6), (11, 27.8)], 13, face=1, noline=1)
    point(a, 6.4, 19.4, 1, face=1)
    oeil(a, 17, 15.6, 3.4, iris=15, sens=-1)
    a.l([(10.6, 11), (21.6, 11.6)], 1.1, 0.7, 1, face=1, noline=1)
    a.e(23, 20, 2, 1.3, 13, noline=1, face=1)
    a.l([(20, 10), (23, 3), (29, 1.6)], 1.8, 0.5, 10)
    # de dos : la foudre lui court sur la nuque
    a.p(
        [(12, 9), (18, 14), (15, 15), (22, 20), (19, 20.6), (24, 27), (14, 21), (17, 20), (10, 15), (13, 14.6)],
        15,
        back=1,
    )
    a.l([(12.6, 10.6), (16, 14.6), (20.6, 20), (22.6, 24.6)], 0.5, 0.5, 10, back=1, noline=1)
    for x, y in ((7, 17), (24, 14)):
        a.l([(x, y), (x + 1.6, y + 3), (x + 0.4, y + 5.6)], 0.7, 0.7, 6, back=1, noline=1)
    # ce qu'elle a déplacé, très vite, et beaucoup : ta maison,
    a.p([(48, 46), (59, 43), (61, 52), (50, 55)], 'B')
    a.p([(46, 46), (52, 39), (61, 43)], 'C', tex='bois')
    a.p([(52, 49), (55, 48.2), (55.8, 53), (52.8, 53.8)], 12, face=1)
    point(a, 57.4, 47.4, 15)
    # ta chaussette,
    a.p([(6, 41), (11, 40), (12.6, 48), (10, 52), (4, 53), (3, 50), (7.4, 47.6)], 'C', tex='laine')
    a.l([(6.4, 42.6), (11.2, 41.8)], 0.8, 0.8, 10, noline=1)
    a.l([(7, 45), (11.8, 44.4)], 0.8, 0.8, 10, noline=1)
    # une tasse,
    a.p([(13, 54), (21, 52), (21, 58), (17, 60), (14.4, 58.6)], 'C')
    anneau(a, 22, 55, 2.4, 2.2, 0.9, 13)
    a.l([(14, 54.4), (20, 53)], 0.7, 0.7, 10, noline=1)
    # et une feuille, une lettre
    a.p([(44, 57), (52, 58), (51, 63), (43, 62)], 10)
    a.l([(44, 57.4), (47.6, 60), (52, 58.4)], 0.45, 0.45, 7, noline=1)
    vent(a, 32, 50, 27, 8, 200, 245, 9, 0.8)
    vent(a, 32, 48, 28, 9, -60, -20, 9, 0.8)
    vent(a, 30, 57, 22, 5, 130, 170, 8, 0.7)
    return a


def tempetrice_icone(a):
    a.p([(17, 13), (23, 4), (31, 1), (28, 6), (31, 9), (26, 11), (27, 16), (19, 15)], 'A')
    a.p([(12, 16), (6, 9), (1, 7), (3, 12), (1, 15), (7, 17), (5, 21), (13, 19)], 'A')
    a.p([(8, 19), (25, 18), (21, 24), (19, 27), (15, 31), (13, 28), (11, 24)], 'B')
    for x, y, rx in ((16.6, 19, 8), (16, 23, 5.4), (15, 27, 3)):
        anneau(a, x, y, rx, 1.8, 0.6, 7, 10, 170)
    a.l(courbe([(17, 21), (19, 15), (14, 11)]), 3.8, 2.4, 'A')
    a.p([(11, 4), (17, 2), (16, 5), (23, 5), (18, 8), (22, 11), (14, 10)], 15)
    a.b([(7, 5), (13, 4), (16, 9), (13, 13), (6, 15), (2, 12), (4, 8)], 'A')
    a.p([(3, 11.6), (11, 11), (7, 14), (3.4, 13)], 1)
    point(a, 4.6, 11.4, 2)
    oeil(a, 9.4, 8, 1.6, iris=15)
    a.p([(23, 23), (29, 21), (30, 27), (24, 28)], 'B')
    a.p([(22, 23), (25, 19), (30, 21)], 'C')
    a.p([(3, 23), (6, 23), (6, 28), (2, 29), (2, 27)], 'C')


ARTS = {
    'Câlinda': calinda,
    'Pandamour': pandamour,
    'Titandre': titandre,
    'Moussin': moussin,
    'Matelou': matelou,
    'Capitanoue': capitanoue,
    'Grognon': grognon,
    'Grommelours': grommelours,
    'Ourageux': ourageux,
    'Grelottin': grelottin,
    'Frimarmotte': frimarmotte,
    'Coassin': coassin,
    'Crapolémique': crapolemique,
    'Barbotin': barbotin,
    'Castorchitecte': castorchitecte,
    'Étincelin': etincelin,
    'Flambavard': flambavard,
    'Volcandide': volcandide,
    'Logosaure': logosaure,
    'Aubéole': aubeole,
    'Tempêtrice': tempetrice,
}
