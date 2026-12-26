"""Les serpents et les créatures de l'eau : vingt Échos redessinés à la main."""

import math

from atelier import *

N = dict(noline=1)
FA = dict(face=1, flat=1, noline=1)
BK = dict(back=1)


def serrer(a, k, sol=62, cx=32):
    """Rapetisse tout le dessin vers son sol : les petits stades restent petits, et rien ne touche les bords."""
    X = lambda x: cx + (x - cx) * k
    Y = lambda y: sol + (y - sol) * k
    out = []
    for kind, d, c, o in a.shapes:
        if kind == 'e':
            d = (X(d[0]), Y(d[1]), max(0.75, d[2] * k), max(0.75, d[3] * k), d[4])
        elif kind == 'l':
            d = ([(X(x), Y(y)) for x, y in d[0]], max(0.55, d[1] * k), max(0.55, d[2] * k))
        elif len(d) == 4 and max(abs(x - d[0][0]) + abs(y - d[0][1]) for x, y in d) < 2.1:  # un pixel seul
            u, v = X(d[0][0]) - d[0][0], Y(d[0][1]) - d[0][1]
            d = [(x + round(u), y + round(v)) for x, y in d]
        else:
            d = [(X(x), Y(y)) for x, y in d]
        out.append((kind, d, c, o))
    a.shapes = out
    return a


def tube(a, pts, w0, w1, c, **o):
    """Un corps souple : une courbe douce, épaisse de w0 à w1."""
    return a.l(courbe(pts, 8), w0, w1, c, **o)


def trait(a, pts, w, c, **o):
    """Un trait fin, d'une couleur précise."""
    return a.l(courbe(pts, 8), w, w, c, noline=1, **o)


def le_long(pts, n):
    """n points régulièrement espacés sur la courbe, avec leur direction (x, y, tx, ty)."""
    q = np.array(courbe(pts, 16), float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    out = []
    for s in np.linspace(0, d[-1], n + 2)[1:-1]:
        i = min(max(int(np.searchsorted(d, s)), 1), len(q) - 1)
        t = (q[i] - q[i - 1]) / (np.linalg.norm(q[i] - q[i - 1]) + 1e-9)
        out.append((q[i][0], q[i][1], t[0], t[1]))
    return out


def nuage(a, boules, c='B', **o):
    """Un nuage : des boules ombrées, sans trait entre elles."""
    for x, y, r in boules:
        a.e(x, y, r, r * 0.86, c, noline=1, **o)


def sourire(a, x, y, w=2.5, creux=1.2, **o):
    a.l([(x - w, y), (x - w * 0.4, y + creux), (x + w * 0.4, y + creux), (x + w, y)], 0.7, 0.7, 1, **FA, **o)


def bulle(a, x, y, r, c=2, d=6, **o):
    """Une bulle : un cercle fin et son reflet."""
    anneau(a, x, y, r, r, 0.6, d, **o)
    point(a, x - r * 0.5 - 0.5, y - r * 0.5 - 0.5, c, **o)


# ================================================================ Nuaxo, Songaxo, Onirolotl
# A : la peau pervenche ; B : le nuage (ombre lilas à crème) ; C : les branchies corail ; 15 : l'or des idées
AXO = '#1c1440 #ffffff #4a3c96 #6a5cc4 #8e82e6 #bcb6fa  #8f86bc #bcb8e2 #e2e2f8 #fbfbff  #9c2f6a #d8508a #f67ca8 #ffb4cc #ffd84a'


def branchies(a, x, y, sens, long, ang, gros=1.5, c='C', **o):
    """Une branchie en plume : une palme dentelée et sa nervure."""
    r = math.radians(ang)
    dx, dy = math.cos(r) * sens, -math.sin(r)
    P = lambda t, k: (x + dx * long * t - dy * k, y + dy * long * t + dx * k)
    g = gros * 1.5
    a.p([P(0, 1.2), P(0.3, g * 1.3), P(0.42, g * 0.8), P(0.6, g * 1.35), P(0.72, g * 0.7), P(0.9, g), P(1.15, 0),
         P(0.9, -g), P(0.72, -g * 0.7), P(0.6, -g * 1.35), P(0.42, -g * 0.8), P(0.3, -g * 1.3), P(0, -1.2)], c, **o)
    a.l([P(0, 0), P(0.95, 0)], 0.7, 0.55, 14, noline=1, **o)


def crete(a, pts, n, t, c='C'):
    """La crête du dos : une rangée de petites voiles roses."""
    for x, y, tx, ty in le_long(pts, n):
        a.p([(x - ty * t, y + tx * t), (x + tx * t * 0.9, y + ty * t * 0.9), (x + ty * t, y - tx * t),
             (x - tx * t * 0.3, y - ty * t * 0.3)], c, **BK)
        point(a, x - 0.5, y - 0.5, 14, **BK)


def nuaxo():
    """Endormi sur son nuage, un oeil qui traîne : une bulle de sommeil devient un nuage neuf, avec une idée dedans."""
    a = Dessin(AXO)
    # le nuage tiède : un coussin large, tassé sous son menton
    nuage(a, [(12, 52, 8), (52, 51, 9), (21, 55, 9), (43, 56, 9), (32, 56, 10), (6, 56, 5), (58, 55, 5.5)])
    for x, y in ((14, 49), (50, 47), (28, 57)):
        anneau(a, x, y, 4, 3, 0.6, 8, 180, 330)
    # la queue : une nageoire qui dépasse, enroulée en l'air
    tube(a, [(42, 46), (51, 44), (55, 37), (51, 32), (47, 35)], 5, 1.6, 'A')
    trait(a, [(44, 43), (52, 41), (54, 36), (51, 33)], 0.8, 13)
    # le corps, à plat ventre
    a.e(38, 45, 12, 8.5, 'A')
    for x, y in ((40, 40), (45, 43), (41, 47)):
        a.e(x, y, 1.4, 1.1, 4, flat=1, **N)
    # les branchies, molles de sommeil
    for s, x in ((-1, 14), (1, 40)):
        branchies(a, x, 26, s, 9, 40, 1.7)
        branchies(a, x - s, 31, s, 10, 8, 1.7)
        branchies(a, x, 36, s, 9, -26, 1.6)
    # la grosse tête, penchée, le menton dans le nuage
    a.e(27, 34, 17, 14, 'A', rot=-7)
    a.e(27, 41, 11, 6, 6, rot=-7, face=1, flat=1, noline=1)
    # un oeil fermé, l'autre qui s'entrouvre
    a.l(courbe([(16, 33), (19.5, 35.5), (23, 33.5)]), 0.9, 0.9, 1, **FA)
    oeil(a, 34.5, 31.5, 3.6, sens=-1)
    if not Art.paupieres:
        a.p([(29.6, 27), (40, 26), (40, 29.6), (29.8, 30.8)], 'A', flat=1, face=1, noline=1)
        a.l([(30, 30.8), (39.6, 29.6)], 0.8, 0.8, 1, **FA)
    a.e(17, 39, 2.6, 1.6, 14, **FA)
    a.e(39, 37, 2.6, 1.6, 14, **FA)
    a.l(courbe([(25, 39), (27, 40.6), (28.5, 39.4), (30, 40.4), (32, 38.6)]), 0.7, 0.7, 1, **FA)
    # les petites mains posées sur le bord du coussin
    for x in (15, 38):
        a.e(x, 47, 5, 3.4, 'A')
        for k in (-2.4, 0, 2.4):
            a.e(x + k, 49, 1.4, 1.4, 6, flat=1, **N)
    # la bulle de sommeil : un tout petit nuage qui naît, avec une idée dedans
    a.e(43, 20, 1.3, 1.3, 9, **N)
    a.e(46, 16, 2.1, 2.1, 9, **N)
    nuage(a, [(52, 10, 5), (56, 12, 3.6), (48, 12, 3.4), (53, 13.5, 4)])
    astre(a, 52.5, 10.5, 3.6, 15, 0.3)
    # de dos : la crête tachetée
    crete(a, [(22, 22), (27, 31), (33, 40), (42, 46)], 6, 3.4)
    for x, y in ((18, 30), (16, 37), (34, 27), (37, 33), (22, 40)):
        a.e(x, y, 1.6, 1.3, 4, flat=1, **N, **BK)
    return a


def songaxo():
    """Dressé sur une volute, l'étoile allumée : il dessine en l'air une maison volante qui n'existe pas encore."""
    a = Dessin(AXO)
    # le nuage est devenu une monture en volute
    tube(a, [(30, 54), (18, 58), (8, 54), (8, 47), (13, 46), (15, 50)], 6, 1.6, 'B', noline=1)
    nuage(a, [(30, 54, 8), (40, 55, 7), (21, 56, 6), (47, 52, 5), (35, 57, 6)])
    for x, y in ((28, 53), (40, 53)):
        anneau(a, x, y, 4, 3, 0.6, 8, 180, 330)
    # le corps dressé en S, la queue en ruban derrière
    tube(a, [(32, 44), (44, 50), (55, 46), (58, 37), (53, 33)], 5, 1.2, 'A')
    trait(a, [(40, 46), (48, 48), (55, 44), (57, 37)], 0.8, 13)
    tube(a, [(27, 28), (26, 38), (33, 45), (31, 53)], 6.5, 7, 'A')
    tube(a, [(25, 30), (24, 39), (30, 45), (30, 52)], 3.2, 4, 6, face=1, flat=1, noline=1)
    for y in (37, 42, 47):
        trait(a, [(23 + (y - 37) * 0.45, y), (28 + (y - 37) * 0.4, y + 1.4), (32 + (y - 37) * 0.2, y)], 0.55, 5, face=1)
    # les branchies s'étirent en rubans vers le haut
    for x, y, sens, long, ang in ((17, 16, -1, 13, 55), (15, 21, -1, 13, 14), (16, 26, -1, 9, -26),
                                  (35, 15, 1, 12, 62), (37, 21, 1, 11, 24), (37, 26, 1, 9, -20)):
        branchies(a, x, y, sens, long, ang, 1.7)
        a.e(x + sens * long * math.cos(math.radians(ang)) * 1.1, y - long * math.sin(math.radians(ang)) * 1.1,
            1.4, 1.4, 15, flat=1, **N)
    a.e(26, 21, 13.5, 11.5, 'A', rot=8)
    a.e(25, 26.5, 9, 4.5, 6, rot=8, **FA)
    # l'étoile du front, allumée
    anneau(a, 27, 15, 4.6, 4.6, 0.55, 6, face=1)
    astre(a, 27, 15, 5.4, 15, 0.26, face=1)
    astre(a, 27, 15, 2, 2, 0.34, face=1)
    # les yeux grands ouverts, tournés vers l'idée
    oeil(a, 19, 22, 3.2, iris=12, sens=1)
    oeil(a, 32, 23.5, 3.4, iris=12, sens=1)
    a.e(15.5, 27, 2.2, 1.4, 13, **FA)
    a.e(35.5, 29, 2.2, 1.4, 13, **FA)
    a.e(25.5, 29, 1.8, 2.0, 1, **FA)
    a.e(25.5, 29.8, 1.1, 0.9, 12, **FA)
    # le bras tendu qui dessine en pointillés une chose qui n'existe pas encore
    tube(a, [(32, 37), (39, 39), (44, 35)], 3.2, 2.0, 'A', face=1)
    a.e(44.5, 34.5, 2.6, 2.4, 'A', face=1)
    for x, y in ((45.5, 32), (46.6, 34), (43.5, 32)):
        a.e(x, y, 1.0, 1.0, 6, **FA)
    # une petite maison à hélice, qui n'existe pas encore : le trait la suit depuis son doigt
    for x, y in ((47, 30), (50, 28), (52.5, 25.5)):
        point(a, x, y, 1, face=1)
    a.p([(50, 15), (60, 15), (59, 23), (51, 23)], 10, face=1)
    a.p([(48, 16), (55, 9), (62, 16)], 13, face=1)
    a.p([(53.5, 19), (56.5, 19), (56.5, 23), (53.5, 23)], 15, **FA)
    a.l([(55, 9), (55, 5)], 0.6, 0.6, 1, **FA)
    a.e(52, 5, 3.4, 1.4, 14, face=1)
    a.e(58, 5, 3.4, 1.4, 14, face=1)
    for x, y in ((45, 12), (47, 25), (63, 24), (46, 5)):
        point(a, x, y, 1, face=1)
    astre(a, 47, 30, 2.6, 15, face=1)
    # de dos : la crête, les taches, et l'étoile qui transparaît
    crete(a, [(27, 10), (27, 26), (28, 39), (36, 47), (46, 50)], 8, 3.2)
    for x, y, r in ((19, 18, 2), (35, 19, 1.7), (20, 27, 1.4), (34, 29, 1.8), (23, 37, 1.6), (33, 39, 1.3)):
        a.e(x, y, r, r * 0.8, 4, flat=1, **N, **BK)
        point(a, x - 1, y - 1, 6, **BK)
    return a


ONI = '#181046 #ffffff #46389a #6656c6 #8c7ee8 #bab2fc  #8a82b8 #b6b4e0 #dedff6 #fbfbff  #22605a #3c9a6a #e8609a #ffb0cc #ffd84a'


def onirolotl():
    """Enroulé autour d'une île qu'il rêve : phare, arbre, maison et cascade au creux de lui."""
    a = Dessin(ONI)
    # le grand nuage-berceau
    nuage(a, [(13, 53, 8), (24, 56, 9), (37, 56, 9), (49, 53, 9), (57, 47, 6), (6, 48, 5)])
    # le corps immense fait tout le tour du rêve : un croissant
    dos = [(24, 17), (40, 15), (53, 23), (57, 37), (50, 49), (36, 53), (22, 49), (14, 46)]
    tube(a, dos, 9.5, 3.5, 'A')
    for x, y, tx, ty in le_long(dos, 9):
        a.e(x - ty * 4.5, y + tx * 4.5, 1.8, 1.8, 6, flat=1, **N)
        a.e(x + ty * 5.5, y - tx * 5.5, 1.2, 1.2, 3, flat=1, **N)
        astre(a, x + ty * 1.5, y - tx * 1.5, 1.6, 15, back=1)
    # la nageoire de queue, voile d'aurore
    a.b([(15, 45), (5, 42), (2, 33), (8, 36), (12, 33), (16, 39)], 'C')
    trait(a, [(5, 37), (10, 40), (15, 44)], 0.7, 14)
    # l'île rêvée, qui flotte au creux de son corps
    a.p([(26, 34), (48, 34), (44, 39), (40, 39), (37, 46), (34, 40), (29, 39)], 8)
    a.p([(37, 34), (48, 34), (44, 39), (40, 39), (37, 46)], 7, **N)
    a.e(37, 34, 11.5, 3.4, 12)
    a.e(35, 33.3, 7, 1.8, 12, **N)
    a.p([(41, 33), (42, 25), (45, 25), (46, 33)], 9)  # le petit phare
    a.p([(41.7, 27.5), (45.4, 27.5), (45.6, 29.5), (41.5, 29.5)], 13, **N)
    a.p([(41, 25), (43.5, 21.5), (46, 25)], 13)
    a.e(43.5, 24.6, 1.4, 1.2, 15, **N)
    a.l([(31, 33), (31, 28)], 0.9, 0.7, 11, **N)
    a.e(31, 27, 3.8, 3.4, 12)
    a.e(30, 26, 2, 1.5, 12, **N)
    point(a, 30, 26, 15)
    point(a, 33, 28, 14)
    a.p([(35, 33), (35, 30.5), (37, 29), (39, 30.5), (39, 33)], 10)
    point(a, 36.6, 31.2, 1)
    trait(a, [(33, 41), (32, 46), (33.5, 50)], 0.7, 10)  # la cascade
    # les branchies : de grandes fougères roses
    for x, y, s, l, ang in ((12, 16, -1, 9, 62), (10, 22, -1, 8, 22), (10, 29, -1, 8, -20),
                            (26, 14, 1, 12, 62), (29, 20, 1, 12, 28), (29, 28, 1, 8, -8)):
        branchies(a, x, y, s, l, ang, 2.1, c=13)
    # la tête paisible, au premier plan en haut à gauche
    a.e(19, 24, 14, 12.5, 'A', rot=-14)
    a.e(19, 30.5, 9, 4.8, 6, rot=-14, **FA)
    for x in (12.5, 25):
        y = 25.5 - (x - 12.5) * 0.18
        if Art.paupieres:
            a.l(courbe([(x - 3.6, y), (x, y + 2), (x + 3.6, y)]), 0.9, 0.9, 1, **FA)
        else:
            oeil(a, x, y, 3.0, iris=15)
            a.p([(x - 4.6, y - 5), (x + 4.6, y - 5.4), (x + 4.4, y - 1.2), (x - 4.4, y - 0.6)], 'A', flat=1, face=1, noline=1)
            a.l(courbe([(x - 4, y - 0.6), (x, y - 1.6), (x + 4, y - 1.3)]), 0.8, 0.8, 1, **FA)
    sourire(a, 19.5, 31, 3.4, 1.4)
    a.e(8.5, 29, 2.2, 1.4, 14, **FA)
    a.e(29.5, 26.5, 2.2, 1.4, 14, **FA)
    astre(a, 17.5, 16, 4.6, 15, 0.28, face=1)
    astre(a, 17.5, 16, 1.7, 2, 0.34, face=1)
    # une petite main posée sur l'île, pour la retenir
    a.e(48, 36, 3.6, 3, 'A')
    for k in (-2.4, 0, 2.2):
        a.e(46.4 + k * 0.2, 36 + k, 1.4, 1.3, 6, flat=1, **N)
    for x, y, r in ((58, 9, 2.6), (50, 6, 1.6), (4, 9, 2), (60, 24, 1.4)):
        astre(a, x, y, r, 15)
    # de dos : la nuque étoilée
    crete(a, [(16, 12), (19, 22), (23, 34)], 4, 3.4, 13)
    for x, y, r in ((11, 22, 2.2), (27, 22, 2), (13, 30, 1.6)):
        astre(a, x, y, r, 15, back=1)
    return a




# ================================================================ Virgulin, Pointvirgule, Serpentexte
# A : le bleu d'écriture ; B : le papier crème ; C : l'encre nuit ; 15 : le jaune
ENC = '#12204a #ffffff #2a5c94 #3884bc #58b0d8 #9cdcee  #a8875e #d8bc88 #f6e6bc #fffaea  #1c2458 #33448a #e86a5a #ffa890 #ffcf4a'


def virgulin():
    """Une virgule vivante : une grosse tête ronde, une queue qui file vers le bas."""
    a = Dessin(ENC)
    queue = [(40, 25), (44, 36), (38, 47), (27, 54), (16, 56)]
    tube(a, queue, 10.5, 1.2, 'A')
    tube(a, [(36, 33), (37, 40), (31, 47), (23, 52)], 4.2, 0.8, 8, flat=1, noline=1)
    for x, y, tx, ty in le_long([(36, 33), (37, 40), (31, 47), (23, 52)], 4):
        trait(a, [(x - ty * 3.4, y + tx * 3.4), (x + ty * 3.0, y - tx * 3.0)], 0.55, 7)
    a.e(33, 24, 15.5, 14.5, 'A')
    a.e(31, 31, 10.5, 6.2, 9, **FA)
    # la mèche, une apostrophe
    a.p([(33, 12), (32, 5), (36, 2.5), (40, 4), (39, 7), (36, 6.5), (37, 11)], 'A')
    oeil(a, 25.5, 23, 3.8, sens=1)
    oeil(a, 40, 22, 3.6, sens=1)
    a.e(19.5, 29, 2.6, 1.6, 13, **FA)
    a.e(44.5, 28, 2.4, 1.6, 13, **FA)
    # il reprend son souffle : les joues rondes et la bouche en o
    a.e(32.5, 30.5, 2.3, 2.5, 1, **FA)
    a.e(32.5, 31.4, 1.3, 1.1, 13, **FA)
    # les trois petits points de sa respiration
    for x, y, r in ((45, 37, 2.2), (52, 35, 2.8), (60, 31, 3.3)):
        a.e(x, y, r + 0.3, r + 0.3, 9, face=1)
        point(a, x - 1, y - 1, 2, face=1)
    # de dos : la virgule tachée d'encre
    for x, y, r in ((26, 19, 3), (37, 16, 2), (37, 29, 2.4), (30, 36, 1.6), (44, 40, 2.2), (37, 48, 1.7)):
        a.e(x, y, r, r * 0.8, 11, flat=1, **N, **BK)
        point(a, x - 1, y - 1, 6, **BK)
    trait(a, [(33, 12), (37, 24), (42, 36), (36, 47), (24, 54)], 0.9, 15, **BK)
    return a


def pointvirgule():
    """Un point-virgule dressé : le nez en l'air, le point posé en équilibre au bout."""
    a = Dessin(ENC)
    # la queue : le crochet de la virgule, posé à terre
    corps = [(31, 24), (38, 33), (39, 43), (32, 52), (22, 58), (11, 55), (9, 49)]
    tube(a, corps, 7.5, 1.0, 'A')
    ventre = [(27, 27), (33, 35), (33.5, 43), (28, 50), (20, 54)]
    tube(a, ventre, 3.4, 0.9, 8, flat=1, noline=1)
    for x, y, tx, ty in le_long(ventre, 6):
        trait(a, [(x - ty * 3, y + tx * 3), (x + ty * 2.4, y - tx * 2.4)], 0.55, 7)
    # la tête, menton haut
    a.e(28, 24, 12.5, 11, 'A', rot=-22)
    a.e(34, 20, 8, 6.4, 'A', rot=-34)  # le museau pointé vers le ciel
    a.e(30, 27, 8.5, 4.2, 9, rot=-28, **FA)
    # les paupières du connaisseur
    for x, y in ((22, 22), (33, 17)):
        if Art.paupieres:
            a.l(courbe([(x - 3.4, y + 0.6), (x, y + 2.2), (x + 3.4, y - 0.4)]), 0.9, 0.9, 1, **FA)
        else:
            oeil(a, x, y, 2.9, sens=1)
            a.p([(x - 4.4, y - 5), (x + 4.4, y - 6.4), (x + 4.2, y - 1.6), (x - 4.2, y)], 'A', flat=1, face=1, noline=1)
            a.l([(x - 3.8, y), (x + 3.8, y - 1.6)], 0.9, 0.9, 1, **FA)
    sourire(a, 33.5, 25, 3.0, 1.0)
    point(a, 37, 16, 1, face=1)
    point(a, 40, 15, 1, face=1)
    # le noeud papillon
    a.p([(36, 33), (43, 29.5), (43, 37)], 13)
    a.p([(36, 33), (29, 30), (30, 37)], 13)
    a.e(36, 33, 1.8, 2, 14)
    # LE point, en équilibre
    a.e(45.5, 8.5, 6.2, 6.2, 'A')
    a.e(43.5, 6.5, 1.8, 1.6, 2, flat=1, **N)
    anneau(a, 45.5, 8.5, 9.2, 9.2, 0.55, 15, 300, 380)
    anneau(a, 45.5, 8.5, 9.2, 9.2, 0.55, 15, 140, 200)
    # de dos : la nuque et la ligne d'écriture
    crete(a, [(27, 15), (36, 30), (40, 42), (33, 52), (20, 57)], 7, 3.0, 'C')
    for x, y, r in ((20, 22, 2.2), (31, 29, 1.8), (22, 30, 1.4)):
        a.e(x, y, r, r * 0.8, 11, flat=1, **N, **BK)
    return a


def serpentexte():
    """Une phrase entière : le corps s'écrit en grandes boucles, et ne met jamais le point final."""
    a = Dessin(ENC)
    def ruban(pts, w0, w1, graine):
        """Un bout du corps : la peau bleue, la page crème au milieu, et les mots dessus."""
        pts = [(x, 60 - (60 - y) * 0.8) for x, y in pts]
        tube(a, pts, w0, w1, 'A')
        trait(a, pts, w1 * 0.56, 9)
        k = graine
        for x, y, tx, ty in le_long(pts, int(len(courbe(pts, 16)) and sum(math.dist(p, q) for p, q in zip(pts, pts[1:])) / 3.4)):
            k += 1
            if k % 4 == 0:
                continue
            a.l([(x - tx * 1.1, y - ty * 1.1), (x + tx * 1.1, y + ty * 1.1)], 0.6, 0.6, 11, noline=1)
            if k % 5 == 1:
                point(a, x - ty * 1.6 - 0.5, y + tx * 1.6 - 0.5, 11)

    # les boucles, comme une écriture liée : deux grandes lettres et un délié qui file
    ruban([(40, 34), (38.5, 45), (44, 54), (53, 54), (59, 47), (60, 40)], 5.2, 2.4, 1)
    ruban([(25, 46), (31, 55), (40, 51), (49, 39), (50, 28), (44, 25), (39, 29), (40, 36)], 5.6, 5.2, 2)
    ruban([(16, 56), (25, 52), (33, 40), (35, 30), (29, 26), (24, 31), (24, 40), (25.5, 47)], 6, 5.6, 0)
    ruban([(15, 14), (9, 31), (8, 45), (10, 54), (17, 56)], 6.2, 6, 3)
    # au bout de la queue, la plume et sa goutte d'encre
    a.p([(58.5, 46), (55.5, 37), (61.5, 34), (63, 41), (61.5, 46)], 'C')
    a.l([(60, 44), (59.5, 37)], 0.55, 0.55, 15, noline=1)
    # le point final, qu'il garde en l'air sans le poser
    a.e(55, 15, 3.6, 3.6, 'C')
    point(a, 53, 13, 2)
    # la tête sage, à lunettes sur le bout du nez
    a.e(26, 16.5, 13.5, 11, 'A', rot=10)
    a.e(29, 22.5, 9, 4.6, 10, rot=10, **FA)
    a.p([(15, 9), (13, 2), (18, 3), (21, 7)], 'C')  # la mèche, une plume
    a.l([(15, 4), (19, 8)], 0.55, 0.55, 12, noline=1)
    oeil(a, 22, 13.5, 3.2, sens=1, iris=15)
    oeil(a, 34.5, 15.5, 3.0, sens=1, iris=15)
    a.l([(17, 8), (25, 8.6)], 0.8, 0.8, 9, **FA)
    a.l([(31, 9.6), (38.5, 12)], 0.8, 0.8, 9, **FA)
    for x in (24, 35.5):
        y = 19.5 if x < 30 else 21
        anneau(a, x, y + 0.6, 4.4, 3.4, 0.55, 13, 0, 180, face=1)
        a.l([(x - 4.4, y + 0.6), (x + 4.4, y + 0.6)], 0.55, 0.55, 13, **FA)
    a.l([(28.4, 20.4), (31, 21)], 0.55, 0.55, 13, **FA)
    sourire(a, 30, 25.5, 2.4, 0.8)
    point(a, 36, 20, 1, face=1)
    # de dos : la nuque et sa marge rouge
    trait(a, [(24, 7), (18, 14), (13, 24), (10, 34), (11, 46)], 0.8, 13, **BK)
    for y in (11, 15, 19):
        a.l([(19, y), (33, y + 1.5)], 0.55, 0.55, 9, noline=1, **BK)
    return a


# ================================================================ Sablin, Dunard, Siroccobra
# A : le sable ; B : la crème ; C : la terre cuite ; 15 : turquoise
SAB = '#4a2a1c #ffffff #a8743a #c89248 #e4b862 #f8da90  #c8a070 #e8cc96 #fbeac0 #fffbe8  #6e2c20 #9c4428 #c8663a #ee9458 #48d8c8'


def grains(a, pts, c=9, **o):
    for x, y in pts:
        point(a, x, y, c, **o)


def sablin():
    """Un tout petit serpent qui ne sait pas de quel côté sortir : la tête par ici, la queue par là."""
    a = Dessin(SAB)
    # la queue ressortie plus loin, avec sa girouette qui montre les deux sens
    tube(a, [(46, 58), (50, 50), (46, 42), (49, 36)], 4, 1.4, 'A')
    for x, y in ((47.5, 53), (48.5, 47), (46.5, 41)):
        trait(a, [(x - 3.4, y - 0.6), (x + 3.4, y + 0.8)], 0.9, 12)
    a.l([(49, 36), (49, 29)], 0.7, 0.7, 1, **N)
    a.p([(40, 29), (46, 24.5), (46, 27.5), (53, 27.5), (53, 24.5), (58, 29), (53, 33.5), (53, 30.5), (46, 30.5), (46, 33.5)], 15)
    # le corps qui dépasse, penché
    tube(a, [(26, 57), (27, 48), (23, 40), (22, 34)], 7.5, 7, 'A')
    tube(a, [(29, 57), (30, 48), (27, 41)], 4, 3.6, 'B', noline=1)
    for y in (45, 49, 53):
        trait(a, [(26.5, y), (29.5, y + 1.2), (33, y)], 0.55, 7)
    # la tête, qui se retourne vers sa queue
    a.e(23, 29, 15, 13, 'A', rot=12)
    a.e(26, 36, 9.5, 5.5, 'B', rot=12, noline=1, face=1)
    oeil(a, 17.5, 27, 4.0, sens=1)
    oeil(a, 31.5, 28.5, 3.4, sens=1)
    a.l([(13, 20.5), (21, 21.5)], 0.9, 0.9, 1, **FA)
    a.l([(28, 20.5), (35.5, 18.5)], 0.9, 0.9, 1, **FA)
    a.l(courbe([(21, 37), (24, 35.8), (26, 37.2), (29, 36)]), 0.7, 0.7, 1, **FA)
    a.e(12.5, 33, 2.4, 1.5, 13, **FA)
    # un grain de sable sur la tête, comme un bonnet
    a.p([(14, 19), (18, 11), (24, 9), (29, 15), (22, 16)], 'C')
    trait(a, [(15, 18), (20, 15.5), (28, 14.6)], 0.8, 15)
    # les deux monticules
    a.b([(8, 62), (14, 55), (24, 53), (35, 56), (40, 62)], 'A', tex='pierre')
    a.b([(40, 62), (45, 57), (51, 55), (58, 58), (62, 62)], 'A', tex='pierre')
    grains(a, [(14, 59), (20, 57), (33, 59), (47, 59), (55, 60), (27, 60)])
    grains(a, [(17, 60), (29, 57), (51, 57), (38, 61)], 3)
    # une coquille oubliée
    a.b([(39, 60), (38, 54), (43, 51), (46, 56), (43, 61)], 'B')
    for x in (40, 42, 44):
        trait(a, [(41.5, 60), (x, 53.5)], 0.45, 12)
    # de dos : les rayures
    for x, y, w in ((19, 20, 8), (20, 27, 11), (21, 34, 9), (26, 43, 7), (27, 50, 7)):
        trait(a, [(x - w, y - 1), (x, y + 2), (x + w, y - 1)], 1.3, 12, **BK)
    return a


def dunard():
    """Un serpent-toupie : il tourne si vite qu'il se croit trois."""
    a = Dessin(SAB)
    # le tourbillon, de la pointe vers le haut
    tube(a, [(30, 61), (36, 58), (28, 55)], 1.6, 3, 'A')
    tube(a, [(28, 55), (20, 52), (30, 50), (43, 50)], 3, 4.4, 'A')
    tube(a, [(43, 50), (48, 44), (32, 43), (17, 44)], 4.4, 5.4, 'A')
    tube(a, [(17, 44), (13, 36), (30, 36), (46, 35)], 5.4, 6.2, 'A')
    for x, y, w in ((34, 57, 4), (30, 51, 8), (37, 45, 11), (25, 38, 13)):
        trait(a, [(x - w, y - 1), (x, y + 1.6), (x + w, y - 1)], 0.8, 9)
        trait(a, [(x - w * 0.5, y + 2.6), (x + w * 0.2, y + 3.6), (x + w * 0.8, y + 2)], 0.55, 3)
    # le cou qui sort du dessus
    tube(a, [(46, 35), (47, 28), (36, 24), (32, 19)], 6.2, 6.6, 'A')
    # les deux faux : des têtes de sable qui s'effritent
    for x, y, s in ((10.5, 27, -1), (53.5, 23, 1)):
        a.e(x, y, 7.6, 6.8, 8)
        a.e(x - s * 1.5, y - 2, 5, 3.6, 9, **N)
        tube(a, [(x - s * 2, y + 5), (x - s * 7, y + 9), (x - s * 9, y + 14)], 3.6, 1.0, 8, noline=1)
        for k in (-1, 1):
            a.e(x + k * 3 - 0.5, y + 0.5, 1.2, 1.7, 3, **FA)
        sourire(a, x, y + 3.6, 1.6, 0.8)
        grains(a, [(x + s * 8, y - 4), (x + s * 9.5, y), (x + s * 7, y + 6), (x + s * 3, y - 9)], 1)
    # la vraie tête, avec son foulard de voyageur
    a.e(32, 17, 14, 11.5, 'A', rot=-8)
    a.e(31, 23, 9, 4.8, 9, rot=-8, **FA)
    a.p([(19, 12), (24, 5), (35, 2.5), (43, 6), (46, 12), (33, 9.5)], 'C')
    a.p([(43, 7), (55, 3), (51, 8), (57, 11), (45, 11)], 'C')
    trait(a, [(20, 11.5), (32, 8), (45, 10.5)], 0.9, 15)
    oeil(a, 25, 15.5, 3.5, iris=12, sens=-1)
    oeil(a, 38, 14, 3.5, iris=12, sens=1)
    a.l(courbe([(26, 22), (31, 25), (37, 21)]), 0.8, 0.8, 1, **FA)
    a.p([(33, 23.8), (35.8, 22.6), (34.8, 26)], 2, **FA)
    grains(a, [(5, 44), (58, 41), (52, 55), (10, 53), (56, 49), (14, 59), (49, 61)], 1)
    for x, y in ((8, 48), (55, 45)):
        anneau(a, x, y, 5, 2.4, 0.6, 3, 20, 250)
    # de dos : le noeud du foulard et la nuque rayée
    a.p([(22, 8), (32, 11), (42, 8), (36, 16), (39, 26), (32, 19), (25, 27), (28, 16)], 'C', back=1)
    a.e(32, 11.5, 3, 2.6, 15, back=1)
    for x, y in ((33, 26), (40, 30)):
        trait(a, [(x - 5, y - 1), (x, y + 1.4), (x + 5, y - 2)], 1.0, 12, **BK)
    return a


def siroccobra():
    """Le vent chaud qui rit : sa coiffe est une rafale de sable."""
    a = Dessin(SAB)
    # la coiffe soulevée, toute emportée du même côté
    a.b([(28, 40), (13, 36), (8, 24), (13, 11), (24, 5), (33, 7), (40, 1), (44, 7), (55, 2), (55, 10), (63, 11), (56, 17),
         (63, 24), (53, 24), (57, 33), (46, 31), (45, 40)], 'C')  # fmt: skip
    a.b([(27, 37), (16, 32), (13, 22), (18, 13), (27, 10), (38, 9), (46, 11), (52, 8), (47, 15), (57, 16), (48, 21),
         (53, 28), (42, 28), (41, 37)], 'A', noline=1)  # fmt: skip
    for pts in ([(20, 29), (17, 20), (25, 12)], [(38, 9), (48, 8), (56, 3)], [(42, 17), (51, 13), (60, 12)],
                [(43, 24), (52, 22), (61, 23)], [(40, 31), (49, 30), (54, 32)]):
        trait(a, pts, 0.9, 9)
    grains(a, [(60, 6), (6, 16), (59, 30), (48, 36), (5, 30), (62, 18), (31, 2)], 1)
    # les anneaux posés en colimaçon
    tube(a, [(46, 55), (55, 52), (59, 45), (56, 39)], 4.4, 1.2, 'A')
    a.e(56.5, 38, 2.4, 3, 15)
    a.e(32, 56, 22, 6.5, 'A')
    a.e(31, 49, 17, 6, 'A')
    for x, y in ((14, 56), (23, 59), (34, 60), (45, 58), (52, 55)):
        a.p([(x - 2.6, y - 1), (x, y - 4), (x + 2.6, y - 1), (x, y + 1)], 12)
        point(a, x - 0.5, y - 1.5, 15)
    for x in (19, 27, 36, 43):
        trait(a, [(x, 45), (x + 1.5, 49), (x, 53)], 0.7, 3)
    # le poitrail en plaques
    tube(a, [(29, 48), (33, 40), (29, 32), (29, 24)], 8, 7, 'A')
    tube(a, [(29, 50), (32, 41), (29, 32)], 5, 4.4, 'B', face=1, noline=1)
    for y in (36, 41, 46):
        trait(a, [(25, y), (30.5, y + 2), (36, y)], 0.65, 12, face=1)
    # la tête renversée de rire
    a.e(28, 21, 14, 11.5, 'A', rot=-12)
    a.p([(17, 21), (40, 17), (39, 27), (32, 33), (23, 31)], 1, face=1)
    a.p([(20, 22), (37, 19), (36, 23), (22, 26)], 2, **FA)
    for x in (24.5, 29, 33.5):
        a.l([(x, 21.5), (x + 0.8, 25)], 0.45, 0.45, 8, **FA)
    a.b([(24, 30), (28, 26.5), (34, 27), (35, 30.5), (30, 32)], 13, face=1, flat=1, noline=1)
    a.p([(18.5, 25), (22, 25), (20.5, 30)], 2, **FA)
    a.p([(36.5, 22), (39.5, 21), (39, 26.5)], 2, **FA)
    # les yeux plissés de joie
    for x, y, s in ((21, 15, 1), (35, 12, -1)):
        if Art.paupieres:
            a.l(courbe([(x - 4, y + 2), (x, y - 1.6), (x + 4, y + 1.4)]), 1.0, 1.0, 1, **FA)
        else:
            a.e(x, y, 4.4, 3.6, 15, **FA)
            a.e(x + 0.8, y + 0.4, 1.5, 2.8, 1, **FA)
            point(a, x - 1, y - 1.6, 2, face=1)
            a.p([(x - 6, y - 5), (x + 6, y - 5), (x + 5.5, y - 1.6 - s), (x - 5.5, y - 1.6 + s)], 'A', flat=1, face=1, noline=1)
            a.l([(x - 4.8, y - 1.4 + s * 0.8), (x + 4.8, y - 1.4 - s * 0.8)], 0.9, 0.9, 1, **FA)
    a.e(13.5, 22, 2.2, 1.6, 13, **FA)
    # de dos : le motif de la coiffe, un grand oeil de vent
    anneau(a, 31, 21, 10, 9, 1.3, 9, back=1)
    anneau(a, 31, 21, 5.5, 5, 1.1, 12, back=1)
    a.e(31, 21, 2.6, 2.4, 15, **BK)
    for y in (33, 39, 45):
        a.p([(24, y), (31, y + 3), (38, y), (31, y + 5.4)], 'C', back=1)
    return a


# ================================================================ Anguillustre, Murénigme
# A : le vert d'eau ; B : le ventre nacré ; C : la roche bleue ; 15 : la lumière jaune
ANG = '#0c2a32 #ffffff #1f5e5c #347e70 #4fa890 #84d4b0  #8cb890 #c2e0a8 #e8f6c8 #fcffee  #22304e #35507a #5a7aa0 #92b0c8 #fff04a'


def lumiere(a, pts, w, graine=0, **o):
    """Un trait de lumière : il reste dans l'eau derrière sa queue."""
    a.l(courbe(pts, 10), w, w, 15, noline=1, **o)


def anguillustre():
    """Une anguille artiste : elle tire la langue et dessine à la lumière avec le bout de sa queue."""
    a = Dessin(ANG)
    # son dessin : une spirale que personne ne sait nommer, et ses trois points
    lumiere(a, [(50, 25), (55, 16), (49, 7), (38, 5), (31, 10), (33, 18), (40, 19), (43, 13)], 2.1)
    for x, y, r in ((59, 8, 2.6), (19, 5, 2.0), (22, 13, 1.4)):
        astre(a, x, y, r, 15)
    # le corps en boucle, la queue levée comme un pinceau
    corps = [(21, 34), (14, 45), (18, 56), (31, 59), (42, 53), (41, 44), (32, 43), (29, 50), (37, 57), (49, 54),
             (56, 44), (53, 34), (50, 27)]  # fmt: skip
    tube(a, corps, 8, 1.4, 'A')
    trait(a, corps[1:7], 1.6, 9)
    for x, y, tx, ty in le_long(corps, 12):
        point(a, x + ty * 2.5 - 0.5, y - tx * 2.5 - 0.5, 15)
    a.p([(45, 27), (50, 22), (55, 28), (50, 31)], 15)
    # la tête, penchée sur son ouvrage
    a.p([(12, 22), (6, 9), (15, 13), (18, 8), (23, 17)], 'A')  # la nageoire en béret
    trait(a, [(9, 12), (15, 20)], 0.55, 3)
    trait(a, [(17, 11), (18, 18)], 0.55, 3)
    a.e(22, 28, 14, 12, 'A', rot=-18)
    a.e(29, 31, 10, 7.5, 'A', rot=-24)
    a.e(29, 34, 8.5, 4.6, 9, rot=-24, **FA)
    oeil(a, 18, 24.5, 3.8, sens=1, iris=15)
    oeil(a, 30, 22, 3.6, sens=1, iris=15)
    a.l(courbe([(23, 34), (28, 34.6), (34, 31), (37, 28)]), 0.8, 0.8, 1, **FA)
    a.p([(30, 34.2), (32.6, 33.4), (32.2, 37.4)], 2, **FA)
    a.e(13.5, 31, 2.4, 1.5, 6, **FA)
    a.p([(10, 34), (3, 39), (6, 42), (13, 40)], 'B')  # la petite nageoire, tenue en palette
    for x, y, c in ((7, 39, 15), (10, 38, 13), (8, 41, 5)):
        point(a, x - 0.5, y - 0.5, c)
    # de dos : la crête et les constellations de ses essais
    crete(a, [(22, 17), (16, 36), (15, 49), (23, 57), (33, 58)], 8, 3.0, 'B')
    for x, y in ((15, 25), (28, 26), (24, 32), (45, 54), (52, 46)):
        astre(a, x, y, 2.0, 15, back=1)
    return a


def murenigme():
    """Son cou dessine le point d'interrogation ; le rocher où elle vit en est le point."""
    a = Dessin(ANG)
    # la corne de corail derrière le rocher
    for pts in ([(9, 52), (6, 42), (9, 34)], [(7, 45), (3, 39)], [(55, 52), (59, 43), (56, 37)], [(58, 45), (61, 41)]):
        tube(a, pts, 1.8, 1.1, 'B')
    # le long cou en point d'interrogation
    cou = [(31, 50), (31, 41), (38, 34), (47, 27), (47, 16), (38, 8), (25, 8), (18, 17), (19, 24)]
    tube(a, cou, 5.5, 7, 'A')
    tube(a, [(x + (1.5 if y > 25 else -0.5), y) for x, y in cou[:7]], 2.0, 2.2, 'B', face=1, noline=1)
    for x, y, tx, ty in le_long(cou[1:8], 9):
        a.e(x + ty * 2.4, y - tx * 2.4, 1.6, 1.6, 3, flat=1, **N)
        point(a, x + ty * 2.4 - 0.5, y - tx * 2.4 - 0.5, 15)
    # la nageoire dorsale en volants
    for x, y, tx, ty in le_long(cou[1:8], 7):
        a.p([(x - ty * 4.6 - tx * 2, y + tx * 4.6 - ty * 2), (x - ty * 9.4, y + tx * 9.4),
             (x - ty * 4.6 + tx * 2.4, y + tx * 4.6 + ty * 2.4)], 'B')  # fmt: skip
    # la tête, qui retombe au bout du crochet et te regarde
    a.e(20, 26, 13, 11, 'A', rot=16)
    a.e(19, 33, 10, 6.5, 'A', rot=8)
    a.e(19, 34.5, 8, 3.8, 9, rot=8, **FA)
    oeil(a, 13.5, 23.5, 3.6, sens=1, iris=15)
    oeil(a, 27, 25.5, 3.0, sens=-1, iris=15)
    a.l([(8.5, 18), (17, 17)], 1.0, 1.0, 1, **FA)  # un sourcil haut, l'autre bas
    a.l([(23, 21.6), (31.5, 20)], 1.0, 1.0, 1, **FA)
    a.l(courbe([(11, 33), (16, 36.6), (24, 36), (28, 32)]), 0.8, 0.8, 1, **FA)
    for x in (14, 23):
        a.p([(x, 35.4), (x + 2.8, 36), (x + 1.2, 39)], 2, **FA)
    a.l([(13, 29), (10, 30.6)], 0.7, 0.7, 1, **FA)
    a.l([(22, 30), (25, 32)], 0.7, 0.7, 1, **FA)
    # ses barbillons, deux petites antennes
    tube(a, [(12, 36), (8, 40), (10, 44)], 1.1, 0.8, 'B', face=1)
    tube(a, [(25, 38), (27, 42), (24, 45)], 1.1, 0.8, 'B', face=1)
    # le rocher et son trou
    a.b([(9, 62), (13, 49), (22, 45), (31, 47), (41, 44), (50, 49), (55, 62), (32, 63)], 'C', tex='pierre')
    a.e(31.5, 50, 9, 4.2, 1)
    tube(a, [(31, 51.5), (31, 45)], 5.4, 5.6, 'A', noline=1)
    a.b([(22, 50.5), (26, 53), (31.5, 54.5), (37, 53), (41, 50.5), (40, 56), (31, 58), (23, 56)], 'C', tex='pierre')
    for x, y, r in ((16, 55, 2.2), (46, 53, 1.7), (43, 58, 2.6)):
        a.e(x, y, r, r * 0.8, 14)
        point(a, x - 0.5, y - 0.5, 1)
    # le voisin : un tout petit crabe qui cherche la réponse
    a.e(50, 45, 3.8, 2.8, 15)
    for x in (48.4, 51.8):
        a.l([(x, 43), (x, 40.6)], 0.6, 0.6, 1, **N)
        point(a, x - 0.5, 39.5, 1)
    for x, y in ((45.5, 47), (46.5, 48.5), (54, 47), (53, 48.5)):
        point(a, x, y, 1)
    return a


# ================================================================ Plouffin, Ondulune, Marélune
# A : le bleu de marée ; B : l'écume ; C : le violet ; 15 : la lune
MAR = '#141a4a #ffffff #30489a #4468c0 #5f8fe0 #9cc4f6  #8aa4d4 #bcd4f4 #e4f0ff #ffffff  #3c2a7a #5c44a4 #8a6fd0 #bca4f0 #fff0a0'


def lune_en(a, x, y, r, phase, **o):
    """La lune à différentes heures : 0 un croissant, 1 un quartier, 2 pleine."""
    a.e(x, y, r, r, 15, **N, **o)
    if phase < 2:
        a.e(x + r * (0.55 if phase == 0 else 1.0), y - r * 0.2, r * 0.9, r * 0.95, 4, flat=1, **N, **o)


def plouffin():
    """Il pique du nez dans l'eau, queue en l'air, et il est ravi."""
    a = Dessin(MAR)
    # la queue en l'air
    a.b([(40, 19), (38, 5), (45, 9), (49, 3), (52, 11), (61, 9), (54, 20), (47, 23)], 'C')
    for x, y in ((40, 9), (49, 8), (56, 12)):
        trait(a, [(46, 20), (x, y)], 0.55, 11)
    # le corps, tête en bas
    tube(a, [(45, 20), (38, 27), (30, 35)], 4.5, 12, 'A')
    a.e(27, 37, 16, 15, 'A', rot=-35)
    a.b([(38, 27), (50, 31), (52, 40), (42, 38)], 'C')  # la nageoire
    for k in (33, 37):
        trait(a, [(41, 32), (49, k)], 0.55, 11)
    a.b([(14, 31), (3, 26), (2, 36), (12, 41)], 'C')
    a.e(24, 42, 11.5, 8.5, 9, rot=-25, face=1, flat=1, noline=1)
    for x, y in ((36, 37), (38, 43), (33, 45), (41, 27), (36, 24)):
        anneau(a, x, y, 2.4, 2.2, 0.5, 6, 10, 170)
    # la bosse et son pansement en croix
    a.p([(12, 23), (23, 17), (26, 22.5), (15, 28.5)], 13, face=1)
    a.p([(16.8, 21.4), (21, 19), (23, 22.6), (19, 25)], 10, **FA)
    for x, y in ((14.8, 24.6), (22.6, 20.4)):
        point(a, x, y, 12, face=1)
    oeil(a, 20, 34, 4.4, sens=-1)
    oeil(a, 34, 31, 4.0, sens=-1)
    a.p([(23, 42), (36, 37), (34, 44), (29, 47), (25, 46)], 1, face=1)
    a.e(29.5, 45, 3.2, 1.8, 13, rot=-22, **FA)
    a.e(14.5, 40, 2.4, 1.6, 13, **FA)
    a.e(39, 34.5, 2.2, 1.5, 13, **FA)
    # la gerbe d'eau
    a.b([(5, 63), (3, 49), (10, 55), (13, 46), (19, 56), (26, 53), (33, 57), (40, 50), (43, 58), (53, 48), (51, 58),
         (60, 55), (54, 63)], 'B')  # fmt: skip
    trait(a, [(10, 59), (22, 57), (32, 60), (44, 58), (52, 60)], 1.0, 5)
    for x, y, r in ((6, 41, 2.0), (54, 42, 2.4), (59, 36, 1.4), (13, 13, 1.6)):
        a.e(x, y, r, r * 1.25, 'B')
        point(a, x - 1, y - 1, 2)
    # de dos : la nageoire dorsale et la lune qu'il rêve d'avoir
    a.b([(27, 25), (31, 13), (35, 23), (41, 24), (37, 34), (31, 38)], 'C', back=1)
    for x, y in ((19, 30), (24, 44), (34, 42), (17, 40), (41, 36)):
        anneau(a, x, y, 2.6, 2.4, 0.7, 8, 10, 170, back=1)
    return a


def ondulune():
    """Une carpe-voile au saut arqué : sur son flanc, la lune d'hier en trois phases."""
    a = Dessin(MAR)
    # la traîne : deux longs voiles qui ondulent
    a.b([(46, 44), (57, 42), (62, 33), (60, 48), (63, 61), (53, 55), (46, 63), (43, 52)], 'C')
    for pts in ([(47, 47), (55, 46), (61, 36)], [(47, 50), (55, 52), (61, 59)], [(45, 51), (47, 55), (46, 61)]):
        trait(a, pts, 0.6, 14)
    corps = [(20, 24), (34, 18), (46, 24), (50, 36), (45, 50)]
    # la dorsale en croissant
    a.b([(27, 12), (37, 2), (50, 2), (59, 10), (50, 9), (45, 13), (46, 21), (35, 17)], 'C')
    for x, y in ((38, 6), (45, 6), (52, 7)):
        trait(a, [(36, 15), (x, y)], 0.55, 14)
    tube(a, corps, 11.5, 3.6, 'A')
    tube(a, [(17, 31), (31, 29), (40, 32), (42, 41), (43, 49)], 4.6, 1.4, 'B', face=1, noline=1)
    for x, y, tx, ty in le_long([(25, 29), (35, 29), (41, 36), (43, 47)], 6):
        anneau(a, x, y, 2.6, 2.6, 0.5, 7, 20, 160, face=1)
    lune_en(a, 33, 18.5, 3.8, 0)
    lune_en(a, 43.5, 26, 4.0, 1)
    lune_en(a, 46.5, 38, 3.4, 2)
    # la tête, les longs cils
    a.e(20, 26, 14.5, 13, 'A', rot=10)
    a.e(17, 33, 10, 5.6, 8, rot=10, **FA)
    oeil(a, 13.5, 23.5, 3.4, sens=-1, iris=12)
    oeil(a, 27, 24.5, 3.8, sens=-1, iris=12)
    for x, y, s in ((13.5, 23.5, -1), (27, 24.5, 1)):
        a.l([(x + s * 3, y - 3), (x + s * 6.6, y - 4.6)], 0.7, 0.55, 1, **FA)
        a.l([(x + s * 3.6, y - 1), (x + s * 7, y - 1.6)], 0.7, 0.55, 1, **FA)
    a.e(17.5, 33.6, 2.3, 1.9, 13, **FA)
    a.e(17.5, 33.6, 1.2, 0.9, 1, **FA)
    a.e(9, 30, 2.2, 1.5, 14, **FA)
    a.e(30.5, 31.5, 2.2, 1.5, 14, **FA)
    # ses barbillons de soie
    tube(a, [(11, 34), (5, 40), (8, 47), (4, 52)], 1.2, 0.7, 'B')
    tube(a, [(24, 36), (25, 44), (20, 50), (23, 56)], 1.2, 0.7, 'B')
    # la nageoire, un éventail
    a.b([(31, 35), (35, 46), (30, 52), (26, 46), (20, 46), (27, 37)], 'C')
    for x, y in ((31, 49), (27, 44), (23, 45)):
        trait(a, [(30, 37), (x, y)], 0.55, 14)
    for x, y, r in ((8, 9, 2.6), (17, 5, 1.6), (57, 22, 2)):
        astre(a, x, y, r, 15)
    # de dos : la crête et la grande lune d'hier
    crete(a, [(22, 14), (36, 17), (46, 25), (50, 38), (46, 50)], 8, 3.4)
    a.e(23, 27, 7, 7, 15, **N, **BK)
    a.e(26.5, 25.5, 6, 6.2, 4, flat=1, **N, **BK)
    return a


def marelune():
    """Une baleine-carpe immense qui porte la pleine lune et traîne la marée derrière elle ; elle soupire."""
    a = Dessin(MAR)
    # la lune, posée sur son dos
    a.e(38, 17, 16, 16, 15)
    for x, y, r in ((45, 11, 3.2), (33, 8, 2), (47, 22, 2), (31, 17, 1.4)):
        a.e(x, y, r, r * 0.9, 10, flat=1, **N)
        anneau(a, x, y, r, r * 0.9, 0.5, 9, 0, 180)
    # la queue relevée
    tube(a, [(46, 45), (55, 40), (56, 30)], 8, 3, 'A')
    a.b([(56, 32), (48, 24), (48, 17), (56, 23), (62, 15), (63, 24), (59, 32)], 'C')
    # le corps, large comme une anse
    a.b([(3, 40), (7, 29), (18, 25), (31, 27), (44, 31), (55, 40), (52, 51), (38, 56), (18, 55), (6, 50)], 'A')
    # les bras de l'ombre lunaire : ses écharpes qui tiennent l'astre
    tube(a, [(17, 27), (21, 16), (25, 8)], 3.2, 1.0, 'C')
    tube(a, [(46, 32), (54, 25), (52, 10)], 3.2, 1.0, 'C')
    # le ventre plissé
    a.b([(4, 43), (14, 45), (28, 46), (40, 49), (37, 55), (20, 55), (7, 50)], 'B', face=1, noline=1)
    for y, x in ((49, 8), (52, 13)):
        trait(a, [(x, y), (x + 13, y + 1.4), (x + 27, y)], 0.55, 7, face=1)
    # la tête : paupières lourdes, longues moustaches
    for x, y in ((13.5, 36), (31, 37)):
        if Art.paupieres:
            a.l(courbe([(x - 4, y), (x, y + 2.4), (x + 4, y)]), 1.0, 1.0, 1, **FA)
        else:
            oeil(a, x, y, 3.8, iris=15)
            a.p([(x - 6, y - 6), (x + 6, y - 6), (x + 5.4, y - 0.8), (x - 5.4, y - 0.8)], 'A', flat=1, face=1, noline=1)
            a.l([(x - 5, y - 0.8), (x + 5, y - 0.8)], 0.9, 0.9, 1, **FA)
        a.l(courbe([(x - 4.6, y - 3.6), (x, y - 5.4), (x + 4.6, y - 3.6)]), 0.7, 0.7, 3, **FA)
    a.l(courbe([(17, 44.6), (21, 43), (25, 43.4), (28, 45)]), 0.8, 0.8, 1, **FA)
    a.e(7.5, 41, 2.4, 1.5, 13, **FA)
    a.e(37.5, 42, 2.4, 1.5, 13, **FA)
    a.p([(22, 30), (24.5, 26.5), (27, 30), (24.5, 33)], 15, face=1)
    tube(a, [(8, 45), (2, 49), (5, 55)], 1.4, 0.7, 'C', face=1)
    tube(a, [(36, 46), (43, 49), (42, 55)], 1.4, 0.7, 'C', face=1)
    for x, y in ((40, 35), (46, 39), (43, 45), (49, 46)):
        anneau(a, x, y, 3, 2.6, 0.6, 6, 20, 160)
    # la nageoire-rame
    a.b([(36, 48), (47, 50), (54, 59), (44, 57)], 'C')
    trait(a, [(39, 50), (50, 57)], 0.6, 14)
    # la marée qu'elle tire : une grande vague à crêtes
    a.b([(1, 63), (4, 56), (12, 59), (22, 57), (33, 60), (44, 58), (52, 54), (56, 46), (63, 43), (63, 63)], 'B')
    tube(a, [(63, 45), (57, 43), (54, 47), (57, 50)], 2.4, 1.0, 'B')
    trait(a, [(8, 62), (22, 60), (36, 63), (50, 60), (58, 52), (62, 50)], 1.0, 5)
    for x, y in ((3, 22), (8, 13), (60, 4), (14, 19)):
        astre(a, x, y, 2.2, 15)
    # de dos : la dorsale et le collier de phases
    crete(a, [(10, 32), (22, 27), (34, 29), (47, 36), (55, 36)], 6, 4.0)
    for k, (x, y) in enumerate(((14, 40), (25, 37), (37, 41))):
        a.e(x, y, 4, 4, 15, **N, **BK)
        if k < 2:
            a.e(x + 2 + k * 2, y - 1, 3.6, 3.8, 4, flat=1, **N, **BK)
    return a


# ================================================================ Vagabulle, Raillerie
# A : le bleu d'eau ; B : l'écume ; C : le bleu profond ; 15 : le rose
RAI = '#14285a #ffffff #3a88c0 #54a4d8 #6fc0e8 #b0e4f8  #7aa0c8 #b4d8f0 #e4f6ff #ffffff  #22386e #2f5690 #3f7fc0 #74b0e4 #ff8cc0'


def vagabulle():
    """Un bébé raie vautré dans sa bulle : le courant l'emporte, et c'est lui qui l'a décidé."""
    a = Dessin(RAI)
    # la queue qui dépasse de la bulle
    tube(a, [(42, 44), (49, 52), (56, 52), (59, 46), (56, 43)], 2.4, 0.9, 'A')
    a.p([(56, 45), (51, 39), (58, 39), (60, 36), (61, 44)], 15)
    # les ailes molles : un losange aux coins ronds, une pointe retournée
    a.b([(31, 19), (40, 25), (51, 26), (55, 20), (55, 31), (45, 40), (32, 47), (19, 41), (10, 38), (8, 29), (16, 30), (22, 25)], 'A')
    for pts in ([(14, 33), (20, 34), (26, 39)], [(52, 27), (45, 31), (39, 38)]):
        trait(a, pts, 0.7, 6)
    a.e(31, 37, 11, 7.5, 9, face=1, flat=1, noline=1)
    # les deux petites cornes
    for x, s in ((25, -1), (38, 1)):
        tube(a, [(x, 23), (x + s * 2, 17), (x + s * 5, 16)], 2.4, 1.2, 'C')
    # l'air supérieur : paupières basses, menton levé
    for x, y in ((24, 30), (39, 29)):
        if Art.paupieres:
            a.l(courbe([(x - 4, y), (x, y + 2.2), (x + 4, y)]), 1.0, 1.0, 1, **FA)
        else:
            oeil(a, x, y, 3.6, sens=1)
            a.p([(x - 5.4, y - 6), (x + 5.4, y - 6), (x + 5, y - 0.8), (x - 5, y - 0.8)], 'A', flat=1, face=1, noline=1)
            a.l([(x - 4.6, y - 0.8), (x + 4.6, y - 0.8)], 0.9, 0.9, 1, **FA)
    a.l(courbe([(27, 37), (31, 39), (36, 38), (38, 35)]), 0.9, 0.9, 1, **FA)
    a.e(19, 35, 2.4, 1.5, 15, **FA)
    a.e(43.5, 34, 2.4, 1.5, 15, **FA)
    # la bulle
    anneau(a, 31, 32, 28, 27, 1.0, 9)
    anneau(a, 31, 32, 24, 23, 1.2, 10, 195, 250)
    a.e(13.5, 25, 1.4, 1.8, 2, **N)
    anneau(a, 31, 32, 24.5, 23.5, 0.8, 8, 30, 75)
    for x, y, r in ((56, 9, 3.6), (7, 57, 2.8), (50, 61, 1.8)):
        bulle(a, x, y, r, 2, 9)
    # de dos : les taches et la ligne du dos
    for x, y, r in ((22, 32, 2.6), (39, 30, 2.2), (30, 39, 1.8), (16, 34, 1.4), (46, 29, 1.6), (31, 27, 1.2)):
        a.e(x, y, r, r * 0.8, 10, flat=1, **N, **BK)
        point(a, x - 0.5, y - 0.5, 15, **BK)
    trait(a, [(31, 24), (33, 34), (38, 42), (45, 47)], 0.9, 3, **BK)
    return a


def raillerie():
    """Une grande raie plate qui te tire la langue : elle rit, et les vagues riront plus tard."""
    a = Dessin(RAI)
    # le fouet de la queue, qui finit en petite vague
    tube(a, [(36, 30), (46, 20), (48, 9), (40, 3), (33, 6), (35, 11), (40, 10)], 3.6, 0.9, 'A')
    for x, y in ((46.5, 17), (47, 11), (42, 5)):
        a.e(x, y, 1.2, 1.2, 15, **N)
    # les ailes immenses, de travers : une haute, une basse
    a.b([(32, 20), (44, 24), (54, 20), (63, 10), (62, 26), (54, 39), (42, 48), (34, 52), (24, 50), (13, 49), (3, 56),
         (2, 45), (8, 34), (19, 25)], 'A')  # fmt: skip
    for pts in ([(60, 15), (54, 28), (42, 40)], [(58, 27), (50, 36), (44, 44)], [(6, 50), (12, 39), (22, 32)],
                [(9, 46), (16, 43), (21, 43)]):
        trait(a, pts, 0.8, 4)
    trait(a, [(62, 11), (60, 24), (53, 36), (42, 46)], 1.1, 9)
    trait(a, [(3, 53), (4, 43), (11, 33), (20, 27)], 1.1, 6)
    for x, y, r in ((52, 29, 2), (56, 21, 1.3), (12, 43, 2), (16, 36, 1.3), (46, 33, 1.2)):
        a.e(x, y, r, r * 0.85, 6, flat=1, **N)
    a.b([(20, 32), (32, 27), (44, 32), (45, 42), (33, 50), (21, 43)], 9, face=1, flat=1, noline=1)
    # ses deux cornes en bonnet de farceur, à grelots
    for x, s in ((23, -1), (41, 1)):
        tube(a, [(x, 25), (x + s * 3, 17), (x + s * 9, 16), (x + s * 10, 21)], 3.4, 0.9, 'C')
        a.e(x + s * 10, 22.5, 2.4, 2.4, 15)
    # un oeil grand ouvert, un clin d'oeil
    oeil(a, 24, 30.5, 4.2, sens=1)
    a.l(courbe([(36, 31), (40.5, 27.5), (45, 30)]), 1.1, 1.1, 1, **FA)
    a.l([(18.5, 24.5), (28, 23.5)], 0.9, 0.9, 1, **FA)
    # le grand rire
    a.b([(19, 36), (26, 38.5), (33, 39), (41, 37), (46, 34), (43, 43), (35, 47), (27, 45)], 1, face=1)
    a.p([(23, 38.6), (30, 39.4), (38, 39), (43, 36.6), (41.5, 39.5), (31, 41.6), (24, 40.6)], 2, **FA)
    a.b([(30, 45), (36, 43), (40, 45), (40, 52), (36, 55), (32, 52)], 15, face=1, flat=1, noline=1)
    trait(a, [(35, 45), (36, 52)], 0.5, 1, face=1)
    a.e(17, 37, 2.4, 1.5, 15, **FA)
    a.e(47, 29.5, 2.2, 1.4, 15, **FA)
    # les éclaboussures de son rire
    for x, y in ((10, 14), (15, 9), (56, 50), (60, 45), (51, 57)):
        a.p([(x, y - 3), (x + 1.8, y + 1), (x, y + 2.4), (x - 1.8, y + 1)], 9)
    # de dos : un visage hilare dessiné sur son dos, pour ceux qui la suivent
    for x in (21, 43):
        anneau(a, x, 32, 5, 4.4, 1.3, 10, 190, 350, back=1)
    a.p([(20, 38), (44, 38), (40, 45), (32, 48), (24, 45)], 10, back=1)
    a.p([(23, 40), (41, 40), (37, 44), (32, 45.6), (27, 44)], 3, **N, **BK)
    a.e(32, 44, 4, 2.2, 15, **N, **BK)
    return a


# ================================================================ Encrillon, Encrevague, Kalligraken
# A : l'encre indigo ; B : le papier ; C : le violet ; 15 : l'or de la plume
KRA = '#100c30 #ffffff #262a5c #3b3f78 #5458a4 #7c84d4  #9a94c0 #c9d4ff #eef0ff #fffdf4  #3e2470 #6a4ab0 #9470d4 #c4a4f4 #ffd35a'


def tache(a, x, y, r, c=4, **o):
    """Une tache d'encre et ses éclaboussures."""
    a.e(x, y, r, r * 0.7, c, **N, **o)
    for d in range(5):
        t = d * 1.3 + x
        point(a, x + math.cos(t) * (r + 1.8) - 0.5, y + math.sin(t) * (r + 0.8) - 0.5, c, **o)


def encrillon():
    """Un calmar de poche dans son encrier : il signe tout ce qui passe, surtout ce qui n'est pas à lui."""
    a = Dessin(KRA)
    # le chapeau pointu du calmar : deux ailettes
    a.p([(22, 16), (8, 15), (19, 27)], 'C')
    a.p([(36, 12), (52, 13), (42, 25)], 'C')
    # la tête
    a.b([(29, 5), (37, 11), (44, 22), (44, 35), (30, 40), (16, 36), (16, 23), (22, 11)], 'A')
    for x, y, r in ((26, 12, 1.6), (33, 14, 1.0), (22, 18, 1.0)):
        a.e(x, y, r, r, 6, flat=1, **N)
    oeil(a, 23, 27, 4.4, sens=1)
    oeil(a, 37, 26, 4.2, sens=1)
    a.e(17, 33, 2.4, 1.5, 13, **FA)
    a.e(42.5, 31.5, 2.2, 1.5, 13, **FA)
    a.l(courbe([(26, 33.5), (30, 36), (34, 33)]), 0.8, 0.8, 1, **FA)
    a.p([(30, 34.6), (33, 34), (32, 37.6)], 13, **FA)  # la langue de l'appliqué
    # l'encrier de verre, et ses facettes
    a.b([(11, 45), (18, 39), (30, 38), (42, 39), (49, 45), (50, 58), (43, 62), (17, 62), (10, 58)], 'B')
    a.e(30, 40, 16, 3.6, 8)
    a.e(30, 40, 13, 2.2, 3, **N)
    a.p([(11, 50), (49, 50), (50, 57), (43, 61), (17, 61), (10, 57)], 'A', noline=1)
    trait(a, [(11, 50), (20, 51.6), (30, 49.6), (40, 51.6), (49, 50)], 1.0, 6)
    trait(a, [(14, 45), (13.5, 56)], 1.0, 10)
    a.p([(20, 51), (39, 51), (39, 58), (20, 58)], 10)  # l'étiquette
    trait(a, [(23, 55.5), (26, 52.6), (27, 56), (30, 53.5), (32, 55.6), (36, 53)], 0.6, 1)
    # deux bras par-dessus le bord ; l'un tamponne sa signature
    tube(a, [(20, 36), (13, 39), (10, 44), (12, 47)], 3.4, 2.0, 'A')
    tube(a, [(40, 36), (49, 34), (55, 39), (56, 47)], 3.4, 2.6, 'A')
    for x, y in ((12, 42), (52, 36), (55, 42)):
        point(a, x, y, 14)
    tache(a, 56, 54, 4.6, 4)
    point(a, 54, 52, 6)
    tache(a, 5, 61, 2.4, 4)
    a.e(48, 19, 1.8, 2.4, 'A')  # une goutte qui saute
    # de dos : sa signature, sur sa propre tête
    trait(a, [(20, 28), (25, 19), (28, 29), (33, 21), (36, 28), (42, 22)], 0.9, 15, **BK)
    trait(a, [(20, 32), (31, 34), (42, 30)], 0.6, 15, **BK)
    return a


def lettre(a, x, y, ang, **o):
    """Une enveloppe cachetée."""
    r = math.radians(ang)
    P = lambda u, v: (x + u * math.cos(r) - v * math.sin(r), y + u * math.sin(r) + v * math.cos(r))
    a.p([P(-5.4, -3.8), P(5.4, -3.8), P(5.4, 3.8), P(-5.4, 3.8)], 10, **o)
    a.l([P(-4.6, -3), P(0, 0.6), P(4.6, -3)], 0.5, 0.5, 7, noline=1, **o)
    X, Y = P(0, 1)
    a.e(X, Y, 1.3, 1.3, 15, **N, **o)


def encrevague():
    """Huit bras, huit lettres, huit destinataires : elle n'en a pas perdu une seule. Pas encore."""
    a = Dessin(KRA)
    bras = [
        ([(23, 34), (13, 29), (7, 18), (9, 11)], (9, 8, -14)),
        ([(21, 39), (11, 40), (6, 35), (7, 30)], (8, 28, 10)),
        ([(22, 43), (14, 50), (9, 49), (8, 45)], (8, 44, -18)),
        ([(27, 45), (25, 54), (18, 58), (15, 55)], (13, 55, 12)),
        ([(36, 45), (38, 55), (45, 59), (48, 55)], (50, 55, -10)),
        ([(42, 43), (50, 48), (56, 46), (56, 42)], (55, 42, 16)),
        ([(43, 38), (52, 38), (58, 32), (56, 27)], (55, 26, -12)),
        ([(41, 33), (51, 28), (56, 17), (53, 10)], (53, 8, 14)),
    ]
    for pts, _ in bras:
        tube(a, pts, 4.6, 1.8, 'A')
        for x, y, tx, ty in le_long(pts, 4):
            point(a, x - 0.5, y - 0.5, 14)
    for _, (x, y, ang) in bras:
        lettre(a, x, y, ang)
    # la tête penchée sur son courrier
    a.b([(29, 8), (40, 11), (47, 21), (45, 37), (33, 45), (20, 40), (16, 27), (19, 14)], 'A')
    a.b([(22, 12), (31, 8), (41, 12), (33, 15), (25, 18)], 'C', noline=1)
    # la mèche en vague
    tube(a, [(30, 10), (31, 3), (38, 2), (41, 6), (37, 8)], 2.8, 1.0, 'C')
    oeil(a, 24.5, 27, 4.2, sens=-1, iris=13)
    oeil(a, 38, 28, 4.0, sens=-1, iris=13)
    # la plume derrière l'oreille
    a.b([(43, 24), (44, 16), (49, 11), (49, 18), (45, 25)], 10)
    trait(a, [(42, 27), (48, 13)], 0.55, 15)
    a.e(19.5, 34, 2.4, 1.5, 13, **FA)
    a.e(43, 35, 2.2, 1.5, 13, **FA)
    sourire(a, 31, 35.5, 3.0, 1.6)
    # de dos : le ruban qui retient ses cheveux d'encre et le paquet de courrier en retard
    for x, y, r in ((23, 20, 2), (39, 19, 1.6), (26, 27, 1.2)):
        a.e(x, y, r, r, 6, flat=1, **N, **BK)
    a.p([(21, 28), (42, 28), (42, 40), (21, 40)], 10, back=1)
    a.l([(22, 29), (31.5, 35), (41, 29)], 0.6, 0.6, 7, noline=1, back=1)
    a.l([(21, 36), (42, 36)], 1.0, 1.0, 13, noline=1, back=1)
    a.l([(27, 28), (27, 40)], 1.0, 1.0, 13, noline=1, back=1)
    a.e(27, 36, 2.6, 2.0, 15, **BK)
    return a


def kalligraken():
    """Le grand calligraphe : un manteau taillé en bec de plume, et des bras qui écrivent tous à la fois."""
    a = Dessin(KRA)
    # les grands pleins et déliés : des bras en volutes
    for pts, w0, w1 in (
        ([(22, 40), (9, 40), (3, 30), (6, 21), (12, 21), (12, 26), (9, 27)], 5, 1.0),
        ([(42, 40), (53, 36), (57, 27), (55, 19), (52, 17)], 5, 1.6),
        ([(23, 46), (13, 52), (5, 50), (2, 44), (6, 41)], 5, 1.0),
        ([(41, 46), (51, 52), (59, 50), (62, 44), (58, 41)], 5, 1.0),
        ([(27, 48), (23, 58), (13, 62), (8, 58), (12, 55), (15, 57)], 5.6, 1.0),
        ([(37, 48), (41, 58), (51, 62), (57, 58), (53, 55), (49, 58)], 5.6, 1.0),
        ([(32, 48), (33, 56), (28, 61), (32, 63), (38, 61)], 5, 0.9),
    ):
        tube(a, pts, w0, w1, 'A')
        for x, y, tx, ty in le_long(pts[:4], 5):
            point(a, x - 0.5, y - 0.5, 14)
    # à gauche une plume, à droite il lève son grand pinceau et trace un paraphe dans l'eau
    a.l([(11, 31), (4, 14)], 0.9, 0.9, 1)
    a.b([(9, 26), (1, 18), (1, 7), (6, 2), (9, 12), (11, 24)], 10)
    trait(a, [(10, 25), (6, 14), (5, 5)], 0.55, 15)
    a.l([(49, 25), (58, 9)], 1.4, 1.4, 15)
    a.b([(55, 10), (56, 4), (62, 1), (62, 7), (60, 11)], 'C')
    trait(a, [(61, 2), (54, 1), (47, 4), (45, 9), (48, 12), (51, 10), (49, 7)], 1.1, 15)
    a.b([(9, 52), (2, 62), (1, 56), (5, 49)], 10)
    trait(a, [(11, 50), (3, 60)], 0.55, 15)
    a.b([(54, 52), (63, 61), (62, 54), (58, 49)], 10)
    trait(a, [(52, 50), (61, 59)], 0.55, 15)
    # le manteau : un grand bec de plume en métal doré
    a.b([(32, 0.5), (38, 8), (48, 20), (49, 34), (42, 39), (22, 39), (15, 34), (16, 20), (26, 8)], 'A')
    a.b([(32, 1), (37, 9), (41, 18), (32, 24), (23, 18), (27, 9)], 15)
    trait(a, [(32, 2), (32, 17)], 0.6, 1)
    a.e(32, 18, 2.4, 2.4, 1)
    for x, s in ((18, -1), (46, 1)):
        trait(a, [(x, 22), (x - s * 1, 30), (x - s * 4, 36)], 0.8, 6)
        for y in (21, 26, 31):
            point(a, x + (s > 0) * -2 + (s < 0) * 1, y, 14)
    # le visage : serein, les yeux mi-clos d'un maître
    a.e(32, 39, 15.5, 11, 'A')
    for x, y, s in ((24.5, 34, 1), (39.5, 34, -1)):
        if Art.paupieres:
            a.l(courbe([(x - 4.4, y), (x, y + 2.4), (x + 4.4, y)]), 1.0, 1.0, 1, **FA)
        else:
            oeil(a, x, y, 3.8, iris=15)
            a.p([(x - 6, y - 6), (x + 6, y - 6), (x + 5.4, y - 1.2 - s), (x - 5.4, y - 1.2 + s)], 'A', flat=1, face=1, noline=1)
            a.l([(x - 5, y - 1 + s), (x + 5, y - 1 - s)], 0.9, 0.9, 1, **FA)
    # la moustache à la plume
    for s in (-1, 1):
        a.l(courbe([(32, 42), (32 + s * 6, 44.5), (32 + s * 12, 43), (32 + s * 14, 39), (32 + s * 11.5, 39)]), 1.7, 0.6, 14, **FA)
    a.e(32, 46, 2.2, 1.6, 1, **FA)
    a.e(19, 39.5, 2, 1.4, 13, **FA)
    a.e(45, 39.5, 2, 1.4, 13, **FA)
    # de dos : le paraphe doré sur le manteau
    trait(a, [(20, 30), (26, 20), (32, 30), (38, 21), (36, 34), (29, 38), (22, 36), (28, 33), (44, 31)], 1.0, 15, **BK)
    trait(a, [(24, 42), (32, 45), (42, 41)], 0.7, 15, **BK)
    return a


# ================================================================ Médusonge
# A : le lilas ; B : l'aube dans les bocaux ; C : le bleu-vert des filaments ; 15 : la lueur
MED = '#22144a #ffffff #6a48b0 #8a68d0 #ae8cec #d8c4ff  #c87a9c #f4a8b0 #ffd8c0 #fff4e0  #1c5a74 #2c8a9c #52bcc0 #a4ecdc #fff08a'


def bocal(a, x, y, quoi):
    """Un rêve du matin, mis en bocal."""
    a.p([(x - 3, y - 6.4), (x + 3, y - 6.4), (x + 3, y - 4.4), (x - 3, y - 4.4)], 12)
    a.e(x, y, 5, 5.2, 9)
    a.e(x + 0.3, y + 1.2, 3.8, 3.4, 10, **N)
    if quoi == 'etoile':
        astre(a, x, y + 0.5, 3.6, 4, 0.36)
    elif quoi == 'poisson':
        a.e(x - 0.8, y + 0.6, 2.2, 1.5, 4, **N)
        a.p([(x + 0.6, y + 0.6), (x + 3, y - 1), (x + 3, y + 2.4)], 4, **N)
    else:
        a.p([(x - 2.6, y + 0.4), (x, y - 2.6), (x + 2.6, y + 0.4)], 7, **N)
        a.p([(x - 1.8, y + 0.4), (x + 1.8, y + 0.4), (x + 1.8, y + 3), (x - 1.8, y + 3)], 4, **N)
    point(a, x - 3, y - 2.6, 2)


def medusonge():
    """Une méduse en bonnet de nuit, qui promène les rêves du matin dans ses bocaux."""
    a = Dessin(MED)
    # les longs filaments, et les bocaux pendus au bout de trois d'entre eux
    for pts in ([(19, 33), (12, 40), (15, 48), (10, 55), (13, 62)], [(27, 36), (31, 43), (25, 50), (29, 57), (26, 62)],
                [(38, 36), (36, 45), (43, 50), (38, 60)], [(46, 33), (55, 37), (52, 45), (59, 50), (55, 58)]):
        tube(a, pts, 2.2, 0.8, 'C')
    for pts, (x, y), q in (
        ([(16, 33), (7, 36), (8, 43)], (8, 48), 'etoile'),
        ([(33, 36), (35, 44), (32, 48)], (33, 54), 'maison'),
        ([(49, 31), (58, 31), (56, 37)], (55, 45), 'poisson'),
    ):
        tube(a, pts + [(x, y - 6)], 1.6, 1.2, 'C')
        bocal(a, x, y, q)
    # l'ombrelle, penchée
    a.b([(10, 30), (12, 17), (22, 9), (36, 8), (48, 14), (53, 27), (52, 34), (31, 35)], 'A')
    for x, y, r in ((11.5, 32, 4), (19, 35, 4.4), (28, 36, 4.8), (38, 36, 4.6), (47, 34.5, 4.2), (52.5, 31, 2.8)):
        a.e(x, y, r, r * 0.8, 'A')
        a.e(x, y + 1, r * 0.45, r * 0.35, 14, flat=1, **N)
    # le bonnet de nuit, qui retombe avec son pompon
    a.b([(16, 16), (22, 8), (34, 4), (46, 6), (56, 14), (60, 24), (56, 25), (50, 17), (43, 14), (30, 13)], 'C')
    trait(a, [(16, 16), (28, 12), (43, 13.6), (49, 17)], 1.2, 9)
    for x, y in ((28, 8), (39, 7.6), (50, 12), (55, 19)):
        astre(a, x, y, 1.9, 15, 0.34)
    a.e(58.5, 26, 3.6, 3.6, 'B')
    # le visage qui dort debout
    for x, y in ((22, 24), (37, 23)):
        if Art.paupieres:
            a.l(courbe([(x - 3.8, y), (x, y + 2.4), (x + 3.8, y)]), 1.0, 1.0, 1, **FA)
        else:
            oeil(a, x, y, 3.6, iris=12)
            a.p([(x - 5.6, y - 6), (x + 5.6, y - 6), (x + 5, y - 2), (x - 5, y - 2)], 'A', flat=1, face=1, noline=1)
            a.l([(x - 4.4, y - 2), (x + 4.4, y - 2)], 0.8, 0.8, 1, **FA)
    a.e(16.5, 28.5, 2.4, 1.5, 8, **FA)
    a.e(43, 27.5, 2.4, 1.5, 8, **FA)
    a.e(30, 29.5, 1.9, 2.1, 1, **FA)
    for x, y, r in ((6, 14, 2.4), (4, 25, 1.4), (10, 6, 1.6)):
        bulle(a, x, y, r, 2, 6)
    # de dos : le bonnet descend, les méridiens et les points de rosée
    for x in (20, 29, 39, 47):
        trait(a, [(30 + (x - 30) * 0.35, 14), (x, 22), (x + (x - 32) * 0.12, 31)], 0.7, 6, **BK)
    for x, y in ((16, 24), (25, 29), (34, 22), (43, 29)):
        astre(a, x, y, 2.2, 15, back=1)
    return a


def reduit(f, k, **o):
    return lambda: serrer(f(), k, **o)


ARTS = {'Nuaxo': nuaxo, 'Songaxo': reduit(songaxo, 0.93), 'Onirolotl': reduit(onirolotl, 0.97, sol=33),
        'Virgulin': reduit(virgulin, 0.83, sol=58), 'Pointvirgule': reduit(pointvirgule, 0.91), 'Serpentexte': serpentexte,
        'Sablin': reduit(sablin, 0.86), 'Dunard': reduit(dunard, 0.93), 'Siroccobra': siroccobra,
        'Anguillustre': anguillustre, 'Murénigme': reduit(murenigme, 0.96),
        'Plouffin': reduit(plouffin, 0.83, sol=60), 'Ondulune': reduit(ondulune, 0.93), 'Marélune': reduit(marelune, 0.97, sol=33),
        'Vagabulle': reduit(vagabulle, 0.81, sol=60), 'Raillerie': raillerie,
        'Encrillon': reduit(encrillon, 0.83), 'Encrevague': reduit(encrevague, 0.93), 'Kalligraken': reduit(kalligraken, 0.97, sol=32),
        'Médusonge': medusonge}
