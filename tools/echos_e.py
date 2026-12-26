"""Les objets vivants et les fantômes : livres, théières, cloches, parapluies, bougie, nuages, mirages, théâtre,
vent et Blanc. Chacun a son corps à lui."""

import itertools

from atelier import *


def ligne(a, pts, c, e=0.6, **o):
    """Un trait fin, sans contour."""
    a.l(pts, e, e, c, noline=1, **o)


def tirets(a, pts, c, e=0.5, plein=2, vide=2, **o):
    """Un trait en pointillés (ce qui n'est plus tout à fait là)."""
    q = []
    for (x0, y0), (x1, y1) in itertools.pairwise(pts):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0)))
        q += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
    for i, (x, y) in enumerate(q):
        if i % (plein + vide) < plein:
            a.e(x + 0.5, y + 0.5, e + 0.2, e + 0.2, c, noline=1, **o)


def bouche(a, x, y, r=2, c=1, **o):
    """Un petit sourire."""
    ligne(a, [(x - r, y), (x, y + r * 0.6), (x + r, y)], c, 0.55, face=1, **o)


def petit_oeil(a, x, y, **o):
    """Un oeil d'un trait, pour les tout petits compagnons : il cligne aussi."""
    if Art.paupieres:
        ligne(a, [(x - 1.1, y + 0.8), (x + 1.1, y + 0.8)], 1, 0.5, **o)
    else:
        ligne(a, [(x, y), (x, y + 1.5)], 1, 0.9, **o)


def tasser(a, k, dy=0.0):
    """Rapproche du haut tout ce qui est déjà dessiné, pour faire de la place dessous."""
    for i, (g, d, c, o) in enumerate(a.shapes):
        if g == 'e':
            d = (d[0], d[1] * k + dy, d[2], d[3] * k, d[4])
        elif g == 'p':
            d = [(x, y * k + dy) for x, y in d]
        else:
            d = ([(x, y * k + dy) for x, y in d[0]], d[1], d[2])
        a.shapes[i] = (g, d, c, o)


def joues(a, x, y, ecart, c, **o):
    for X in (x - ecart, x + ecart):
        a.e(X, y, 1.8, 1.0, c, noline=1, flat=1, face=1, **o)


# ================================================================ les livres
LIVRES = (
    '#2a1220 #ffffff '
    '#6d2434 #9c3a38 #c65a42 #ee8e5e '  # le cuir brique
    '#a8806c #d8ba92 #f4e2bc #fff8e6 '  # le papier
    '#28264e #3e4880 #5a80a8 #94bccc '  # l'encre
    '#ffd35a'
)


# Feuillard : une page arrachée, sur deux pattes d'encre, qui lève la main pour demander où est son livre.
def feuillard():
    a = Dessin(LIVRES)
    # les pattes, deux traits de plume avec leur pâté
    for pts in ([(27, 50), (25, 56), (24, 59)], [(37, 50), (40, 55), (43, 58)]):
        ligne(a, pts, 12, 1.0)
    a.e(23, 59.8, 3.4, 1.7, 'C')
    a.e(44, 58.8, 3.4, 1.7, 'C', rot=-12)
    # le bras levé, et l'autre qui tient le ruban
    a.l([(47, 36), (54, 33), (55, 24)], 1.2, 1.0, 12, noline=1)
    a.e(55.2, 22.5, 2.6, 2.8, 'C')
    a.l([(54, 21), (53, 18.5)], 0.8, 0.6, 12, noline=1)
    a.l([(17, 39), (11, 43), (10, 47)], 1.2, 1.0, 12, noline=1)
    a.e(10, 48, 2.3, 2.3, 'C')
    # la feuille : bord gauche déchiré, coin corné, bas qui ondule
    a.p([(18, 19), (24, 17), (31, 19), (40, 17), (48, 23), (47, 33), (49, 43), (47, 53), (41, 51), (34, 54),
         (26, 51), (18, 54), (19, 49), (15.5, 46), (19, 43), (16, 39), (18, 35), (15, 31), (18, 28), (16, 24)], 9)  # fmt: skip
    # l'ombre et la lumière du papier
    a.p([(43, 22), (48, 23), (47, 33), (49, 43), (47, 53), (42, 51.5), (44.5, 43), (42.5, 33)], 8, clip=1)
    a.p([(18, 19), (24, 17), (31, 19), (22, 22), (19, 30), (16, 24)], 10, clip=1)
    a.p([(18, 54), (26, 51), (34, 54), (41, 51), (47, 53), (47, 50), (41, 48.5), (34, 51), (26, 48.5), (19, 51)], 8)
    # le coin qui se rabat
    a.p([(40, 17), (48, 23), (40.5, 25)], 7)
    a.p([(40.7, 18.4), (46.4, 22.8), (41.2, 23.8)], 10, noline=1)
    ligne(a, [(40, 17), (40.5, 25), (48, 23)], 1, 0.45)
    # le haut qui s'enroule
    a.b([(17, 13), (22, 11), (27, 13), (27, 19), (22, 18), (18, 21), (15.5, 17)], 10)
    anneau(a, 21, 15.8, 3.2, 3, 0.55, 7, de=-60, a_=230)
    point(a, 21, 15.5, 7)
    # la marge rouge et les trous de la reliure
    ligne(a, [(21.5, 23), (20.8, 36), (22, 50)], 5, face=1)
    for y in (26, 37, 47):
        a.e(18.8, y, 0.9, 1.1, 1, noline=1)
    # le visage
    oeil(a, 28, 30, 3.4, sens=1)
    oeil(a, 39.5, 29, 3.0, sens=1)
    ligne(a, [(25, 23.5), (28, 22.5), (31, 23.5)], 1, face=1)
    ligne(a, [(37, 22), (40, 20.8), (42.5, 22)], 1, face=1)
    a.e(34, 36.5, 1.6, 1.9, 1, face=1, noline=1)
    a.e(34, 37.4, 0.8, 0.8, 5, face=1, noline=1)
    joues(a, 33.5, 35, 9, 6)
    # son texte, qu'elle porte sur le ventre
    for y, x0, x1 in ((42, 25, 42), (44.5, 25, 36), (47, 27, 41)):
        x = x0
        while x < x1:
            l = 2 + (int(x + y) % 3)
            ligne(a, [(x, y + 0.5), (min(x + l, x1), y + 0.5)], 12, 0.6, face=1)
            x += l + 2
    a.e(25.5, 41.5, 1.3, 1.6, 4, face=1, noline=1)  # la lettrine
    # le point d'interrogation qui la suit
    ligne(a, [(52, 8), (53, 5.5), (56, 5), (58, 7), (57, 9.5), (55, 11), (55, 13)], 12, 0.9)
    a.e(55, 16, 1.2, 1.2, 12, noline=1)
    # de dos : des lignes serrées, un sceau et le numéro de page
    for i, y in enumerate((23, 26, 29, 32, 35, 38, 41)):
        ligne(a, [(23 + (i == 0) * 3, y), (44 - (i * 5) % 9, y)], 12, 0.45, back=1)
    a.e(25, 23, 2, 2.2, 'A', back=1)
    point(a, 24.5, 22.5, 15, back=1)
    anneau(a, 39, 46, 3, 3, 0.6, 5, back=1)
    ligne(a, [(39, 44.5), (39, 47.5)], 5, back=1)
    ligne(a, [(45, 23), (43, 36), (45.5, 48)], 7, 0.45, back=1)
    return a


# Grimoirin : un grimoire qui s'ouvre comme une palourde et claque dès qu'on saute un chapitre ; son marque-page
# lui sert de langue.
def grimoirin():
    a = Dessin(LIVRES)
    # les pieds de lutrin
    for x, s_ in ((19, -1), (44, 1)):
        a.l([(x, 50), (x + s_ * 2, 57)], 2.2, 1.8, 'C')
        a.e(x + s_ * 3.5, 59, 4.5, 2.4, 'C')
        point(a, x + s_ * 5, 58, 14)
    # le fond de la gueule
    a.p([(12, 36), (54, 20), (56, 47), (14, 46)], 1, face=1)
    a.p([(18, 39), (50, 30), (52, 44), (18, 43)], 3, face=1)
    a.p([(10, 36), (52, 23), (57, 28), (56, 44), (11, 45)], 'A', back=1, tex='ecaille')
    # le plat du dessous et sa tranche
    a.p([(9, 43), (55, 43), (58, 52), (55, 55), (12, 55), (8, 50)], 'A', tex='ecaille')
    a.p([(12, 41), (54, 41), (56, 47), (13, 47)], 9)
    for y in (43, 45):
        ligne(a, [(14, y), (54, y)], 7, 0.45)
    ligne(a, [(11, 52.5), (55, 52.5)], 15, 0.45)
    for x in (13, 52):  # coins de laiton
        a.p([(x - 3, 49), (x + 4, 55), (x - 3, 55)] if x < 30 else [(x + 4, 48), (x + 4, 55), (x - 3, 55)], 15)
    # la langue : un marque-page fourchu qui pend
    a.p([(29, 39), (38, 40), (40, 50), (41, 62), (37.5, 58), (34, 62), (33, 50)], 'C', face=1)
    ligne(a, [(33.5, 41), (36.5, 49), (37.5, 56)], 14, 0.6, face=1)
    # le plat du dessus, soulevé sur la charnière, et sa tranche frangée
    a.p([(8, 36), (53, 22), (55, 27), (12, 42)], 9)
    ligne(a, [(11, 39), (54, 24.5)], 7, 0.45)
    for x, y in ((18, 40.5), (26, 38), (43, 32), (50, 30)):
        a.p([(x - 2, y - 2), (x + 2, y - 3), (x + 0.5, y + 2.5)], 10, noline=1)
    a.b(
        [(6, 33), (8, 23), (22, 14), (40, 9), (52, 9), (57, 16), (56, 24), (40, 27), (22, 33), (9, 39)],
        'A',
        tex='ecaille',
    )
    ligne(a, [(10, 34), (25, 29), (40, 24), (54, 21.5)], 15, 0.5)
    a.p([(52, 9), (57, 16), (56.5, 19), (48, 9.5)], 15)
    a.p([(6, 33), (7.5, 26), (13, 36)], 15)
    # la charnière : un dos à nerfs
    a.b([(4, 35), (9, 32), (13, 43), (12, 52), (7, 52), (5, 45)], 'A')
    for y in (38, 44, 49):
        ligne(a, [(5, y), (11.5, y - 1)], 15, 0.55)
    # le fermoir qui bringuebale
    a.l([(55, 21), (59, 27), (58.5, 32)], 1.6, 1.4, 'C')
    a.e(58.5, 33.5, 2.6, 2.6, 15)
    a.e(58.5, 33.5, 0.9, 1.4, 1, noline=1)
    # les yeux sur la couverture, lourds et méfiants
    for x, y, r, f in ((25, 21.5, 3.8, 1), (41, 17, 3.6, -1)):
        a.e(x, y, r + 2.6, r + 2.8, 3, face=1, noline=1)
        oeil(a, x, y, r, iris=12, sens=1)
        ligne(a, [(x - r - 2, y - r - 1 - f * 1.3), (x + r + 2, y - r - 1 + f * 1.3 - 1.5)], 10, 1.2, face=1)
    # de dos : le titre doré, une serrure d'étoile, des éraflures
    a.p([(20, 24), (44, 15), (47, 21), (23, 29.5)], 4, back=1)
    ligne(a, [(20, 24), (44, 15), (47, 21), (23, 29.5), (20, 24)], 15, 0.5, back=1)
    for i in range(5):
        x, y = 25 + i * 4, 24.6 - i * 1.5
        ligne(a, [(x, y), (x + 1.5, y + 1.2 - (i % 2) * 2)], 15, 0.55, back=1)
    astre(a, 14, 28, 4, 15, back=1)
    for y in (29, 35, 40):  # les nerfs et le titre du quatrième plat
        ligne(a, [(13, y + 7.5), (54, y - 2.5)], 3 if y != 35 else 15, 0.6, back=1)
    a.e(33, 34, 6, 4.5, 4, rot=-15, back=1)
    astre(a, 33, 34, 4, 15, back=1)
    a.p([(30, 46), (36, 46), (36, 62), (33, 58), (30, 62)], 'C', back=1)
    return a


def grimoirin_icone(a):
    a.p([(6, 18), (27, 10), (28, 24), (7, 23)], 1)
    a.p([(4, 22), (28, 22), (29, 27), (6, 28)], 'A')
    a.p([(6, 21), (27, 21), (28, 23.5), (6, 23.5)], 9)
    a.p([(14, 20), (19, 20), (20, 31), (17.5, 29), (15, 31)], 'C')
    a.b([(2, 17), (5, 11), (14, 6), (26, 3), (29, 11), (21, 14), (6, 20)], 'A')
    for x, y in ((12, 11.5), (21.5, 9)):
        a.e(x, y, 3, 3.2, 2, noline=1)
        a.e(x + 0.5, y + 0.3, 1.6, 2.1, 1, noline=1)
    for x, y in ((28, 3), (3, 18)):
        a.e(x, y, 1.5, 1.5, 15)


# Encyclopage : une tour de volumes qui marche, à lunettes, avec son échelle... et la page perdue, enfin rangée
# dedans, qui fait coucou.
def encyclopage():
    a = Dessin(LIVRES, encyclopage_icone)
    # les grandes jambes et leurs souliers à boucle
    for x0, x1 in ((24, 20), (40, 45)):
        a.l([(x0, 48), ((x0 + x1) / 2 + (x1 - x0) * 0.4, 54), (x1, 59)], 2.0, 1.7, 'C')
        s_ = 1 if x1 > x0 else -1
        a.b(
            [(x1 - s_ * 2.5, 57), (x1 + s_ * 3, 58), (x1 + s_ * 8, 60.5), (x1 + s_ * 6, 62.5), (x1 - s_ * 2.5, 62)],
            'A',
        )
        point(a, x1 + s_ * 1.5, 59, 15)

    def volume(x0, y0, x1, y1, c, penche, dos, titre):
        a.p([(x0, y0 + penche), (x1, y0 - penche), (x1, y1 - penche), (x0, y1 + penche)], c)
        # la tranche à droite, le dos à nerfs
        a.p([(x1 - 6, y0 - penche * 0.7 + 1.5), (x1 - 0.8, y0 - penche + 1.5), (x1 - 0.8, y1 - penche - 1.5),
             (x1 - 6, y1 - penche * 0.7 - 1.5)], 9, noline=1)  # fmt: skip
        for k in (2.5, 4.8):
            ligne(a, [(x1 - 5.6, y0 - penche * 0.7 + k), (x1 - 1.4, y0 - penche + k)], 7, 0.45)
        for x in (x0 + 3, x0 + 7):
            ligne(a, [(x, y0 + penche * 0.8 + 0.8), (x, y1 + penche * 0.8 - 0.8)], 15, 0.6)
        xm = (x0 + x1) / 2 - 1
        ym = (y0 + y1) / 2
        a.p([(xm - 6, ym - 2.2), (xm + 5, ym - 2.8), (xm + 5, ym + 1.8), (xm - 6, ym + 2.4)], titre, noline=1)
        for k in range(4):
            point(a, xm - 4.5 + k * 2.4, ym - 0.8, dos)

    volume(11, 42, 55, 52, 'C', 0.5, 15, 11)
    volume(14, 33, 51, 42, 'A', -1.2, 15, 3)
    volume(10, 25.5, 49, 33, 7, 0.8, 1, 10)
    ligne(a, [(11, 27), (48, 25.5)], 8, 0.5)
    ligne(a, [(11, 32.5), (48, 31)], 3, 0.5)
    # la petite page rangée entre deux tomes, qui fait coucou
    a.p([(50, 31), (60, 28), (61, 39), (52, 41)], 10)
    ligne(a, [(50, 31), (60, 28), (61, 39), (52, 41)], 7, 0.45)
    for X in (54.2, 58):
        petit_oeil(a, X, 32.3, face=1)
    ligne(a, [(54.5, 36), (56, 37), (57.6, 35.6)], 1, 0.45, face=1)
    ligne(a, [(54, 37), (59, 36)], 7, 0.45, back=1)
    ligne(a, [(54, 34), (58, 33)], 7, 0.45, back=1)
    # l'échelle de bibliothèque, appuyée contre lui
    for x0, x1 in ((3, 10), (8, 15)):
        a.l([(x0, 61), (x1, 29)], 0.9, 0.9, 8, noline=1)
    for k in range(6):
        y = 57 - k * 5
        x = 3 + (61 - y) * 7 / 32
        ligne(a, [(x, y), (x + 5, y)], 7, 0.65)
    # un bras qui tient la loupe
    a.l([(48, 45), (56, 47), (57, 52)], 1.4, 1.2, 'C')
    anneau(a, 57, 55.5, 4, 4, 1.0, 15)
    a.e(57, 55.5, 3, 3, 14, noline=1)
    point(a, 55, 53.5, 2)
    # la tête : le dernier tome, grand ouvert
    a.p(
        [(8, 8), (20, 5), (31.5, 9), (43, 4), (55, 7), (52, 27), (41, 23.5), (31.5, 27), (22, 24), (11, 27)],
        'A',
        tex='ecaille',
    )
    a.p([(11, 8.5), (20, 6.5), (31, 10.5), (31, 25), (22, 21.5), (13, 24)], 10)
    a.p([(32, 10.5), (43, 6), (52, 8.5), (50, 24), (41, 21), (32, 25)], 9)
    a.p([(43, 6), (52, 8.5), (50, 24), (46.5, 22.5), (48, 10)], 8, noline=1)
    ligne(a, [(31.5, 10), (31.5, 25.5)], 7, 0.6)
    for y in (8.6, 10.4):
        ligne(a, [(15, y + 0.8), (22, y), (28, y + 2)], 8, 0.45, face=1)
        ligne(a, [(36, y + 1.6), (42, y - 0.6), (48, y)], 7, 0.45, face=1)
    # les besicles rondes et le regard ravi
    for x in (23, 41):
        oeil(a, x, 16, 2.7)
        anneau(a, x, 16, 5.6, 5.4, 0.65, 12, face=1)
    ligne(a, [(28.5, 15), (32, 13.6), (35.5, 15)], 12, 0.6, face=1)
    bouche(a, 32, 20.5, 3)
    joues(a, 32, 21, 11.5, 6)
    # le marque-page, en toupet qui retombe
    a.l([(34, 8), (38, 2), (45, 2), (48, 6)], 1.6, 1.4, 'C')
    a.p([(46, 5), (50.5, 5), (50, 12), (48.3, 9.5), (46.5, 12)], 'C')
    # de dos : les quatre dos de reliure, leurs nerfs et leurs lettres d'or
    a.p(
        [(8, 8), (20, 5), (31.5, 9), (43, 4), (55, 7), (52, 27), (41, 23.5), (31.5, 27), (22, 24), (11, 27)],
        'A',
        back=1,
        tex='ecaille',
    )
    a.p([(26, 7.5), (37, 7), (37, 26), (31.5, 27), (26, 25.5)], 'A', back=1)
    for y in (11, 21):
        ligne(a, [(26.5, y), (36.5, y)], 15, 0.65, back=1)
    astre(a, 31.5, 16, 4, 15, back=1)
    for x, y in ((14, 11), (49, 10), (15, 22), (47, 21)):
        astre(a, x, y, 1.8, 15, back=1)
    for y, x0, x1, c in ((27, 14, 45, 10), (35.5, 18, 46, 10), (45, 16, 49, 14)):
        for k in range(int((x1 - x0) / 4)):
            ligne(a, [(x0 + 3 + k * 4, y + 1), (x0 + 3 + k * 4 + k % 2, y + 4)], 15, 0.6, back=1)
    return a


def encyclopage_icone(a):
    for x in (12, 21):
        a.l([(x, 24), (x + (1 if x > 16 else -1), 29)], 1.2, 1.2, 'C')
        a.e(x + (2 if x > 16 else -2), 30, 2.8, 1.4, 'A')
    a.p([(5, 21), (27, 21), (27, 26), (5, 26)], 'C')
    a.p([(7, 16.5), (25, 16), (25, 21), (7, 21.5)], 'A')
    for y in (18, 23):
        a.p([(21, y - 0.5), (25, y - 0.5), (25, y + 1.5), (21, y + 1.5)], 9)
        a.l([(9, y - 0.5), (9, y + 1.5)], 0.6, 0.6, 15)
    a.p([(3, 3), (10, 2), (16, 4), (22, 2), (29, 3), (27, 17), (16, 16), (5, 17)], 'A')
    a.p([(5, 4), (15.5, 5.5), (15.5, 14.5), (7, 14.5)], 10)
    a.p([(16.5, 5.5), (27, 4), (25.5, 14.5), (16.5, 14.5)], 9)
    for x in (11, 21):
        anneau(a, x, 9.5, 3.6, 3.4, 0.55, 12)
        a.e(x, 9.8, 1.5, 2, 1, noline=1)
    ligne(a, [(13.5, 13), (16, 14), (18.5, 13)], 1, 0.5)


# ================================================================ le thé
THE = (
    '#1c2430 #ffffff '
    '#2e5466 #478488 #7cb8a6 #c2ead2 '  # l'émail vert d'eau
    '#a48a7c #d6c2a2 #f4e8cc #fffaea '  # la porcelaine
    '#6a2c30 #a6503a #da7c4a #f8b472 '  # le cuivre
    '#ffd35a'
)


def tasse(a, x, y, s=1.0, plein=13, **o):
    """Une petite tasse de porcelaine, à liseré."""
    anneau(a, x + 3.6 * s, y + 0.5, 2.1 * s, 2.1 * s, 0.7, 8, de=-100, a_=100, **o)
    a.p(
        [(x - 3.6 * s, y - 2 * s), (x + 3.6 * s, y - 2 * s), (x + 2.4 * s, y + 3 * s), (x - 2.4 * s, y + 3 * s)],
        'B',
        **o,
    )
    a.e(x, y - 2 * s, 3.6 * s, 1.3 * s, 10, noline=1, **o)
    a.e(x, y - 1.8 * s, 2.6 * s, 0.8 * s, plein, noline=1, **o)
    ligne(a, [(x - 3 * s, y + 0.6), (x + 3 * s, y + 0.6)], 5, 0.45, **o)


def vapeur(a, x, y, h=10, c=10, s_=1, **o):
    a.l(
        courbe([(x, y), (x + 2.5 * s_, y - h * 0.3), (x - 1.5 * s_, y - h * 0.65), (x + 1.5 * s_, y - h)]),
        1.3,
        0.5,
        c,
        noline=1,
        **o,
    )


# Théiron : une petite théière qui ne veut pas qu'on boive seul ; penchée, elle vous tend la première tasse.
def theiron():
    a = Dessin(THE)
    for x in (22, 40):
        a.e(x, 58.5, 5.5, 3, 'C')
        ligne(a, [(x, 58), (x, 61)], 11, 0.45)
    # l'anse
    anneau(a, 48, 40, 9, 9.5, 2.6, 4, de=-115, a_=115)
    anneau(a, 48, 40, 9.5, 10, 0.7, 6, de=-105, a_=10)
    # le bec, en trompe retroussée
    a.l(courbe([(19, 44), (11, 41), (9, 33), (6, 29)]), 5, 2.4, 'A')
    a.e(6, 28.3, 3.4, 1.8, 'C', rot=35)
    a.e(6, 28.2, 1.8, 0.8, 11, rot=35, noline=1)
    # le ventre
    a.b([(32, 25), (45, 28), (52, 40), (49, 51), (40, 57), (24, 57), (15, 51), (12, 40), (19, 28)], 'A')
    a.b([(23, 53.5), (32, 55), (41, 53.5), (39, 57.5), (25, 57.5)], 'C')
    # la frise peinte : des petites feuilles de thé
    ligne(a, [(13.5, 46), (22, 49.5), (32, 50.5), (42, 49.5), (50.5, 46)], 9, 1.0)
    for x, y in ((17, 47.3), (25, 50), (33, 50.7), (41, 49.8), (48, 47)):
        a.e(x, y, 1.9, 0.9, 3, rot=-30, noline=1)
        point(a, x - 0.5, y - 0.8, 15)
    a.e(19, 33, 3, 4.5, 6, rot=35, noline=1)  # le reflet de l'émail
    point(a, 16, 38, 2)
    point(a, 22, 29.5, 2)
    # le couvercle, soulevé comme un chapeau
    a.e(32, 26, 13, 3.5, 3)
    a.b(
        [(19, 22), (23, 15), (34, 12), (43, 15), (46, 21), (33, 25)],
        'A',
    )
    a.l([(20, 22.5), (33, 25), (45.5, 21)], 1.6, 1.6, 'C')
    a.e(33, 10.5, 3.4, 3, 'C')
    point(a, 31.5, 9, 14)
    for x, y in ((27, 17), (39, 17), (33, 19.5)):
        a.e(x, y, 1.6, 1.6, 9, noline=1)
        point(a, x - 0.5, y - 0.5, 15)
    # le sachet qui dépasse, avec son étiquette
    ligne(a, [(42, 24), (49, 24), (54, 28), (54, 33)], 10, 0.45)
    a.p([(51, 32.5), (58, 32), (58.5, 40), (51.5, 40.5)], 'B')
    a.e(54.8, 36.3, 2, 2.4, 5, noline=1)
    ligne(a, [(54.8, 34.5), (54.8, 38)], 3, 0.4)
    vapeur(a, 8, 24, 13)
    vapeur(a, 46, 13, 9, s_=-1)
    # le visage
    yeux(a, 31, 37, 8, 3.4)
    joues(a, 31, 42, 13, 13)
    a.p([(28, 42), (34, 42), (33, 45), (31, 45.8), (29, 45)], 1, face=1)
    a.e(31, 44.5, 1.6, 0.9, 13, face=1, noline=1)
    # la tasse tendue
    a.l(courbe([(42, 45), (48, 51), (53, 50)]), 2.4, 1.8, 'A', face=1)
    tasse(a, 54, 46, 1.55, 12, face=1)
    a.e(53, 50.5, 2.6, 2.2, 'A', face=1)
    vapeur(a, 55, 40, 8, face=1)
    # de dos : une grande fleur de thé peinte et l'attache de l'anse
    for k in range(5):
        d = math.radians(k * 72 - 90)
        a.e(33 + 6.5 * math.cos(d), 38 + 6.5 * math.sin(d), 4, 3.2, 'B', rot=k * 72 - 90, back=1)
    a.e(33, 38, 3.3, 3.3, 'C', back=1)
    point(a, 31.5, 36.5, 15, back=1)
    for x, y in ((21, 45), (45, 44), (44, 31)):
        a.e(x, y, 3.2, 1.6, 4, rot=-35, back=1, noline=1)
        ligne(a, [(x - 2, y + 1.3), (x + 2, y - 1.3)], 6, 0.45, back=1)
    return a


# Samovaste : un grand samovar qui reçoit tout le monde : plateau à la taille, tasses aux crochets, et Théiron
# tenu au chaud sur sa tête.
def samovaste():
    a = Dessin(THE, samovaste_icone)
    vapeur(a, 46, 15, 12, s_=-1)
    vapeur(a, 17, 16, 11)
    # les pieds à griffes
    for x, s_ in ((22, -1), (42, 1)):
        a.l([(x, 52), (x + s_ * 4, 56), (x + s_ * 4, 60)], 2.8, 2.2, 'C')
        a.e(x + s_ * 5, 60.3, 4, 2.2, 'C')
        for k in (-2, 0, 2):
            point(a, x + s_ * 5 + k - 0.5, 61, 11)
    a.p([(22, 49), (42, 49), (45, 55), (19, 55)], 'C', tex='metal')
    ligne(a, [(20.5, 53.5), (43.5, 53.5)], 14, 0.45)
    # les anses en volutes, d'où pendent des tasses
    for x, s_ in ((13, -1), (51, 1)):
        a.l(
            courbe([(x - s_ * 2, 29), (x + s_ * 5, 24), (x + s_ * 10, 28), (x + s_ * 7, 32), (x + s_ * 5, 29)]),
            2.0,
            1.3,
            'C',
        )
        ligne(a, [(x + s_ * 8, 31), (x + s_ * 8, 35)], 8, 0.45)
        tasse(a, x + s_ * 8, 38, 0.9, 12)
    # la grande urne
    a.b(
        [(32, 19), (45, 21), (51, 30), (50, 42), (43, 50), (32, 52), (21, 50), (14, 42), (13, 30), (19, 21)],
        'A',
        tex='metal',
    )
    a.l([(17, 23), (32, 20.5), (47, 23)], 1.5, 1.5, 'C')
    for x in (20, 26, 32, 38, 44):
        point(a, x - 0.5, 22.5 - (20 < x < 44) * 1.3, 15)
    a.e(19.5, 30, 2.4, 5, 6, rot=30, noline=1)
    point(a, 17, 35, 2)
    for x, s_ in ((16, -1), (48, 1)):
        ligne(a, courbe([(x, 42), (x - s_, 36), (x + s_, 29)]), 3, 0.6, face=1)
        for y, d in ((39, 1), (35, -1), (31, 1)):
            a.e(x + d * 1.8, y, 2, 1, 6, rot=d * -35, noline=1, face=1)
        point(a, x + s_ - 0.5, 27.5, 15, face=1)
    # le couvercle et la couronne de chauffe
    a.p([(23, 21), (25, 16), (39, 16), (41, 21)], 'C', tex='metal')
    a.e(32, 16, 9, 2.4, 'C')
    # Théiron, minuscule, au sommet
    anneau(a, 38, 9.5, 3, 3.2, 0.9, 4, de=-100, a_=100)
    a.l([(27, 11), (23, 9), (22, 6)], 1.7, 0.9, 'A')
    a.b([(32, 4.5), (37.5, 6.5), (38.5, 11), (35, 15), (29, 15), (25.5, 11), (26.5, 6.5)], 'A')
    a.e(32, 4.5, 4.5, 1.6, 'C')
    a.e(32, 2.6, 1.5, 1.5, 15)
    for X in (29.5, 34.5):
        petit_oeil(a, X, 8.5, face=1)
    ligne(a, [(30.8, 12), (32, 12.8), (33.2, 12)], 1, 0.45, face=1)
    ligne(a, [(27.5, 11), (36.5, 11)], 9, 0.5, back=1)
    point(a, 31.5, 10.5, 15, back=1)
    # le visage, paisible
    a.b([(32, 24), (42, 26), (45, 34), (40, 40), (32, 41), (24, 40), (19, 34), (22, 26)], 'B', face=1)
    for x, s_ in ((26, -1), (38, 1)):
        oeil(a, x, 31.5, 2.9, fond=2, sens=-s_)
        ligne(a, [(x - 3.5, 26.6 + (s_ < 0) * 0.4), (x, 25.6), (x + 3.5, 26.6 + (s_ > 0) * 0.4)], 11, 0.6, face=1)
    joues(a, 32, 36, 10, 13)
    # sa belle moustache de cuivre
    for s_ in (-1, 1):
        a.l(courbe([(32, 35.5), (32 + s_ * 4, 37.5), (32 + s_ * 8, 36.5), (32 + s_ * 9, 34)]), 1.9, 0.6, 'C', face=1)
    bouche(a, 32, 39, 1.8)
    # le plateau, et tout ce qu'il porte
    a.e(32, 46.5, 29, 5.5, 'C', tex='metal')
    a.e(32, 45.5, 26.5, 3.8, 14, noline=1)
    a.e(32, 45.8, 24, 2.8, 13, noline=1)
    ligne(a, [(5, 49), (18, 51.3), (32, 52), (46, 51.3), (59, 49)], 11, 0.55)
    tasse(a, 11, 43.5, 0.95)
    tasse(a, 21, 46, 0.95, 12)
    tasse(a, 53, 43.5, 0.95, 5)
    for x, y in ((43, 45), (47, 46.5)):  # deux biscuits
        a.e(x, y, 2.6, 1.9, 'B')
        point(a, x - 1, y - 0.5, 7)
        point(a, x + 0.5, y, 7)
    # le robinet à clef, qui goutte dans une tasse
    a.l([(32, 45), (32, 50)], 2.0, 2.0, 'C', face=1)
    ligne(a, [(29, 44), (35, 44)], 15, 0.9, face=1)
    point(a, 31.5, 52, 13, face=1)
    tasse(a, 32, 57, 1.0, 12, face=1)
    # de dos : la cheminée à braises, rivets et plaque
    a.p([(26, 27), (38, 27), (40, 40), (24, 40)], 'C', back=1, tex='metal')
    for y in (30, 33, 36):
        ligne(a, [(27.5, y), (36.5, y)], 1, 0.65, back=1)
        ligne(a, [(29, y), (34, y)], 15, 0.45, back=1)
    for x, y in ((25, 28.5), (39, 28.5), (24.5, 38.5), (39.5, 38.5)):
        point(a, x - 0.5, y - 0.5, 14, back=1)
    for x in (18, 46):
        for y in (27, 33, 39):
            point(a, x - 0.5, y, 6, back=1)
    return a


def samovaste_icone(a):
    for x, s_ in ((11, -1), (21, 1)):
        a.l([(x, 26), (x + s_ * 2, 30)], 1.6, 1.6, 'C')
    for x, s_ in ((7, -1), (25, 1)):
        anneau(a, x, 13, 3.5, 3.5, 1.0, 13)
    a.b([(16, 9), (23, 11), (26, 17), (22, 25), (16, 27), (10, 25), (6, 17), (9, 11)], 'A')
    a.p([(11, 11), (12, 8), (20, 8), (21, 11)], 'C')
    a.b([(16, 2), (19.5, 3.5), (19, 7), (16, 8), (13, 7), (12.5, 3.5)], 'A')
    a.e(16, 1.8, 1.3, 1.3, 15)
    a.e(16, 16, 7, 4.5, 'B')
    for x in (13, 19):
        a.e(x, 15.5, 1.3, 1.9, 1, noline=1)
    a.l([(12, 19), (16, 18.3), (20, 19)], 0.8, 0.8, 'C')
    a.e(16, 23, 14.5, 3, 'C')
    a.e(16, 22.4, 12.5, 1.8, 14, noline=1)
    for x in (5, 11, 22, 27):
        a.p([(x - 2, 19), (x + 2, 19), (x + 1.4, 23), (x - 1.4, 23)], 'B')


# ================================================================ les cloches
CLOCHES = (
    '#2a1620 #ffffff '
    '#8a4c22 #c4842c #ecb844 #ffe690 '  # le bronze doré
    '#4a3446 #745660 #a8876c #d8c094 '  # la pierre et le bois
    '#8c2c40 #c84850 #ff7f6a #ffbc9c '  # le corail
    '#9ce8e0'
)


# Clochin : une clochette qui sautille sur son battant et sonne de travers, ravie, un gros noeud sur la tête.
def clochin():
    a = Dessin(CLOCHES)
    # le battant, qui lui sert de pied
    a.l([(34, 44), (36, 53)], 2.4, 2.0, 'B')
    a.e(37, 56, 5.5, 5, 'B', tex='metal')
    point(a, 34.5, 53.5, 10)
    ligne(a, [(27, 61), (31, 62.5)], 1, 0.6)
    ligne(a, [(44, 62), (48, 60)], 1, 0.6)
    # les petites mains
    a.l([(17, 39), (11, 37), (9, 31)], 1.6, 1.4, 'A')
    a.e(9, 30, 3, 3, 'A')
    a.l([(47, 44), (53, 45), (55, 49)], 1.6, 1.4, 'A')
    a.e(55.5, 50, 3, 3, 'A')
    # la cloche, penchée en plein élan
    a.b([(29, 17), (38, 19), (45, 26), (46, 36), (50, 45), (56, 50), (50, 53), (36, 49), (22, 47), (11, 47), (8, 43),
         (15, 39), (17, 29), (21, 21)], 'A', tex='metal')  # fmt: skip
    a.l(courbe([(9, 43), (15, 46), (25, 46.5), (38, 49), (50, 52.5), (55, 50)]), 2.6, 2.6, 'A')
    ligne(a, courbe([(10, 42.5), (16, 44), (26, 44), (38, 46), (49, 50)]), 3, 0.6)
    ligne(a, courbe([(14, 47), (25, 48.5), (38, 51), (49, 53.5)]), 6, 0.45)
    # la frise gravée
    for x, y in ((17, 40.5), (23, 41.2), (29, 42), (35, 43), (41, 44.5)):
        a.p([(x, y - 1.8), (x + 1.8, y), (x, y + 1.8), (x - 1.8, y)], 4, noline=1)
        point(a, x - 0.5, y - 0.5, 6)
    a.e(21, 26, 2.2, 5.5, 6, rot=28, noline=1)
    point(a, 18, 34, 2)
    # l'anse et le gros noeud de travers
    anneau(a, 32, 15, 4.5, 4.5, 1.6, 4)
    for pts in ([(31, 14), (22, 6), (17, 9), (19, 16), (25, 16)], [(34, 14), (40, 5), (47, 6), (46, 13), (39, 16)]):
        a.b(pts, 'C', tex='tissu')
    a.p([(30, 15), (33, 16), (29, 27), (27, 23), (23, 25)], 'C')
    a.p([(35, 15), (38, 16), (44, 25), (40, 24), (38, 28)], 'C')
    a.e(33, 13.5, 3.6, 3.4, 'C')
    point(a, 21, 10, 14)
    point(a, 42, 8, 14)
    # le visage qui chante
    oeil(a, 26, 30, 3.6, iris=12, sens=1)
    oeil(a, 38.5, 32, 3.4, iris=12, sens=1)
    a.b([(29, 36.5), (32, 36), (35.5, 37.5), (34, 41), (31, 41.5), (29, 39.5)], 1, face=1)
    a.e(32, 40, 2, 1.1, 13, face=1, noline=1)
    joues(a, 32, 36, 11, 13)
    # les « ding » autour
    for r in (3, 6):
        anneau(a, 53, 23, r, r, 0.6, 15, de=-70, a_=30)
        anneau(a, 11, 21, r, r, 0.6, 15, de=165, a_=260)
    # de dos : le noeud retombe en longs rubans, et une note gravée
    for pts in ([(30, 16), (27, 26), (23, 36)], [(35, 16), (38, 27), (42, 34)]):
        a.l(courbe(pts), 2.2, 1.6, 'C', back=1)
    a.e(30, 38, 3, 2.3, 3, back=1, noline=1)
    ligne(a, [(32.5, 38), (32.5, 28), (37, 31)], 3, 0.9, back=1)
    return a


# Carillourd : un clocher entier qui marche à pas lourds. On l'entend à trois vallées, alors il s'est fabriqué un
# téléphone à ficelle pour parler au voisin.
def carillourd():
    a = Dessin(CLOCHES, carillourd_icone)
    # les pieds de pierre
    for x0 in (15, 37):
        a.p([(x0 + 1, 53), (x0 + 11, 53), (x0 + 13, 62), (x0 - 1, 62)], 'B', tex='pierre')
        ligne(a, [(x0 + 4, 59), (x0 + 4, 62)], 7, 0.45)
        ligne(a, [(x0 + 8, 59), (x0 + 8, 62)], 7, 0.45)
    # la tour
    a.p([(17, 22), (47, 22), (49, 55), (15, 55)], 'B', tex='pierre')
    for y in (27, 33, 39, 45, 51):
        ligne(a, [(17, y), (21, y)], 7, 0.45)
        ligne(a, [(43, y + 1), (48, y + 1)], 7, 0.45)
    # l'arche et la grande cloche qui est son visage
    a.p([(21, 53), (21, 32), (24, 27), (32, 24), (40, 27), (43, 32), (43, 53)], 1)
    for x, y in ((21, 30), (24.5, 25.5), (32, 23), (39.5, 25.5), (43, 30)):
        a.e(x, y, 2.6, 2.2, 10, noline=1)
    a.l([(32, 24), (32, 29)], 1.5, 1.5, 'B')
    a.b([(32, 28), (39, 31), (40.5, 40), (43, 46), (44.5, 50), (32, 51.5), (19.5, 50), (21, 46), (23.5, 40), (25, 31)],
        'A', tex='metal')  # fmt: skip
    a.l([(20, 49), (32, 50.5), (44, 49)], 1.6, 1.6, 'A')
    ligne(a, [(21.5, 47), (32, 48.3), (42.5, 47)], 3, 0.5)
    a.e(27.5, 33, 1.5, 3.5, 6, rot=20, noline=1)
    for x in (27.5, 36.5):
        oeil(a, x, 37, 2.8)
        ligne(a, [(x - 3.3, 32.6 + (x > 32) * 0.6), (x + 3.3, 32.6 + (x < 32) * 0.6)], 4, 0.6, face=1)
    a.p([(29, 42.5), (35, 42.5), (34, 45.5), (32, 46.3), (30, 45.5)], 1, face=1)
    a.e(32, 45, 1.6, 0.9, 13, face=1, noline=1)
    joues(a, 32, 42, 8, 13)
    a.e(32, 53.5, 2.8, 2.6, 4)  # le battant
    # la corniche, avec de la mousse et un nid
    a.p([(11, 19), (53, 19), (51, 23.5), (13, 23.5)], 'B')
    ligne(a, [(12, 20.5), (52, 20.5)], 10, 0.5)
    # le toit pointu à tuiles de corail
    a.p([(32, 2), (40, 8), (46, 14), (56, 20), (32, 18), (8, 20), (18, 14), (24, 8)], 'C')
    for y, x0, x1 in ((9, 25, 39), (13, 20, 44), (17, 14, 50)):
        x = x0 + 2
        while x < x1:
            anneau(a, x, y - 1.5, 2.2, 2.2, 0.5, 11, de=20, a_=160)
            x += 4.4
    ligne(a, [(31, 3), (24, 9), (17, 14.5), (10, 19)], 14, 0.5)
    # le coq-girouette (une note de musique)
    ligne(a, [(32, 3), (32, 0.8)], 1, 0.5)
    ligne(a, [(29, 2.6), (37, 2.6)], 15, 0.6)
    a.p([(36, 0.5), (39.5, 2.6), (36, 4.5)], 15)
    # les bras : deux poutres avec une petite cloche chacune
    for s_, x in ((-1, 16), (1, 48)):
        a.l([(x, 30), (x + s_ * 11, 27.5)], 1.8, 1.5, 7)
        ligne(a, [(x, 34.5), (x + s_ * 6, 29)], 7, 0.8)
        cx = x + s_ * 9.5
        ligne(a, [(cx, 28), (cx, 31)], 1, 0.55)
        a.b([(cx, 30), (cx + 3.4, 33), (cx + 3.8, 37), (cx + 5.5, 40), (cx, 41), (cx - 5.5, 40), (cx - 3.8, 37),
             (cx - 3.4, 33)], 'A')  # fmt: skip
        a.e(cx, 42.3, 1.7, 1.7, 4)
        ligne(a, [(cx - 3, 37.5), (cx + 3, 37.5)], 4, 0.45)
    # le pot de conserve et sa ficelle, qui file vers le voisin
    ligne(a, courbe([(55, 49), (60, 47), (62, 38), (59, 24), (59, 13)]), 2, 0.55)
    a.p([(55.5, 7), (62.5, 8), (61.5, 14), (56.5, 13.5)], 10)
    ligne(a, [(56, 10), (62, 11)], 12, 0.8)
    anneau(a, 59, 11, 6.5, 6, 0.5, 15, de=190, a_=250)
    a.p([(48, 47.5), (55, 46), (57, 53), (50, 55)], 10)
    a.e(51.5, 46.8, 3.7, 1.6, 7, rot=-12, noline=1)
    ligne(a, [(49.5, 51), (55.8, 49.5)], 12, 0.9)
    a.e(48.5, 53, 2.8, 2.4, 'B')
    # de dos : l'escalier en colimaçon, une petite fenêtre éclairée et du lierre
    a.p([(27, 33), (29, 29), (32, 27.5), (35, 29), (37, 33), (37, 42), (27, 42)], 1, back=1)
    a.p([(28.5, 33.5), (32, 29.5), (35.5, 33.5), (35.5, 40.5), (28.5, 40.5)], 6, back=1, noline=1)
    ligne(a, [(32, 29.5), (32, 41)], 3, 0.55, back=1)
    ligne(a, [(28, 36), (36, 36)], 3, 0.55, back=1)
    a.p([(25, 42), (39, 42), (38, 44.5), (26, 44.5)], 10, back=1)
    for x, y in ((28, 42), (32, 41.5), (36, 42)):
        a.e(x, y, 1.6, 1.4, 13, back=1, noline=1)
    ligne(a, courbe([(19, 54), (21, 47), (19, 40), (22, 33), (20, 26)]), 3, 0.6, back=1)
    for x, y in ((22, 50), (18, 44), (21.5, 37), (19, 30), (23, 28)):
        a.e(x, y, 2, 1.5, 6, rot=30, back=1, noline=1)
    return a


def carillourd_icone(a):
    for x in (8, 19):
        a.p([(x, 26), (x + 5, 26), (x + 6, 31), (x - 1, 31)], 'B')
    a.p([(8, 11), (24, 11), (25, 28), (7, 28)], 'B')
    a.p([(10, 27), (10, 16), (16, 12), (22, 16), (22, 27)], 1)
    a.b([(16, 13), (20, 16), (20.5, 22), (23, 26), (16, 27), (9, 26), (11.5, 22), (12, 16)], 'A')
    for x in (13.8, 18.2):
        a.e(x, 19, 1.3, 1.8, 1, noline=1)
    a.e(16, 23.5, 1.6, 1.1, 1, noline=1)
    a.p([(16, 1), (22, 6), (28, 11), (16, 10), (4, 11), (10, 6)], 'C')
    a.p([(5, 10), (27, 10), (26, 12), (6, 12)], 10)
    for x in (4, 28):
        a.p([(x - 2, 17), (x + 2, 17), (x + 3, 22), (x - 3, 22)], 'A')


# ================================================================ la pluie
PLUIE = (
    '#141834 #ffffff '
    '#2c3264 #414e8c #5a72b2 #90aadc '  # la toile bleu ardoise
    '#6c6e9c #aab2d2 #dce2f6 #f6f8ff '  # le gris de pluie
    '#6a3428 #a86034 #da9648 #f6cc80 '  # le bois
    '#7fe0f0'
)


def goutte(a, x, y, r=1.6, c=15, **o):
    a.p([(x, y - r * 2.2), (x + r, y - r * 0.2), (x - r, y - r * 0.2)], c, noline=1, **o)
    a.e(x, y, r, r, c, noline=1, **o)
    point(a, x - r * 0.6, y - r * 0.6, 2, **o)


# Parapluch : un petit parapluie oublié, à l'étiquette des objets trouvés, qui attend penché sur sa crosse qu'on
# revienne le chercher.
def parapluch():
    a = Dessin(PLUIE, parapluch_icone)
    a.e(31, 60, 20, 2.8, 8)  # la flaque
    a.e(31, 59.6, 15, 1.6, 15, noline=1)
    ligne(a, [(19, 60), (27, 60)], 10, 0.5)
    # le manche en crosse, sur quoi il tient
    a.l(courbe([(33, 38), (31, 48), (32, 55), (37, 58), (41, 55), (41, 51)]), 2.2, 2.0, 'C', tex='bois')
    a.l([(30.5, 46), (32.5, 46.5)], 2.6, 2.6, 'C')
    # la pointe
    a.l([(37, 13), (41, 5)], 1.4, 1.0, 'C')
    a.e(41.3, 4.6, 2.2, 2.2, 'C')
    # la toile, mi-ouverte et penchée ; une baleine est tordue
    a.p(courbe([(37, 11), (46, 14), (52, 22), (54, 32), (55, 43)], 6) + courbe([(55, 43), (47, 38), (42, 45)], 5)
        + courbe([(42, 45), (34, 39), (26, 43)], 5) + courbe([(26, 43), (20, 37), (9, 39)], 5)
        + courbe([(9, 39), (13, 27), (20, 17), (29, 12), (37, 11)], 6), 'A', tex='tissu')  # fmt: skip
    # les quartiers de toile
    a.p(courbe([(37, 11), (46, 15), (52, 24), (54, 34), (55, 43), (47, 38), (45, 25), (37, 11)], 4), 4)
    a.p(courbe([(37, 11), (28, 14), (19, 20), (13, 29), (9, 39), (20, 37), (24, 24), (37, 11)], 4), 6)
    for fin in ([(30, 21), (26, 43)], [(41, 21), (42, 45)], [(46, 22), (55, 43)], [(24, 18), (9, 39)]):
        ligne(a, courbe([(37, 11), fin[0], fin[1]]), 3, 0.55)
    for x, y in ((9, 39), (26, 43), (42, 45), (55, 43)):
        a.e(x, y, 1.5, 1.5, 'C')
    a.l([(55, 43), (58, 40), (60, 42)], 0.8, 0.8, 8, noline=1)  # la baleine tordue
    # la pièce recousue
    a.p([(43, 27), (50, 28), (49, 35), (43, 34)], 8)
    for x, y in ((43, 28), (43, 32), (46, 27), (50, 30), (49, 34), (45.5, 34.5)):
        point(a, x - 0.5, y - 0.5, 1)
    a.e(29, 28.5, 15, 7.5, 5, noline=1, face=1)
    a.e(27, 27, 11, 5.5, 6, noline=1, face=1)
    # le visage, qui guette
    yeux(a, 29, 28, 7, 3.6, sens=1)
    ligne(a, [(18.5, 23), (24.5, 20.5)], 1, 0.6, face=1)
    ligne(a, [(33.5, 20.5), (39, 23)], 1, 0.6, face=1)
    ligne(a, [(26.5, 35.5), (28.5, 34), (30.5, 35), (32, 34.5)], 1, 0.55, face=1)
    joues(a, 29, 33.5, 11.5, 14)
    # la sangle et son étiquette d'objet trouvé
    ligne(a, [(33, 44), (23, 47), (18, 46)], 10, 0.5)
    a.p([(8, 46), (12, 43), (18, 42), (20, 52), (10, 54)], 14)
    ligne(a, [(8, 46), (12, 43), (18, 42), (20, 52), (10, 54), (8, 46)], 11, 0.5)
    a.e(16.8, 45, 0.9, 0.9, 1, noline=1)
    for k in (0, 2.6):
        ligne(a, [(11, 49 + k), (17, 48 + k)], 11, 0.55, face=1)
    ligne(a, [(11.5, 47), (13.5, 46.6)], 5, 0.6, face=1)
    a.e(14, 49, 2.3, 2.3, 12, back=1, noline=1)
    goutte(a, 7, 20)
    goutte(a, 57, 14, 1.3)
    goutte(a, 53, 53, 1.4)
    goutte(a, 3, 33, 1.0)
    # de dos : la languette boutonnée qui sert à le fermer
    a.p([(9, 31), (30, 30), (32, 34), (30, 37), (10, 36)], 'B', back=1)
    a.e(28, 33.5, 2, 2, 'C', back=1)
    ligne(a, [(13, 33.5), (24, 33)], 7, 0.45, back=1)
    return a


def parapluch_icone(a):
    a.e(15, 30, 9, 1.6, 15)
    a.l(courbe([(17, 19), (16, 25), (17, 29), (21, 28), (21, 26)]), 1.3, 1.2, 'C')
    a.l([(19, 6), (21, 2)], 1.0, 0.8, 'C')
    a.p(courbe([(19, 5), (25, 8), (28, 15), (29, 22)], 5) + [(23, 19), (21, 22), (16, 19), (13, 22), (9, 19), (3, 20)]
        + courbe([(3, 20), (6, 12), (12, 7), (19, 5)], 5), 'A')  # fmt: skip
    a.e(15, 14, 8, 4.5, 6, noline=1)
    for x in (11.5, 18.5):
        a.e(x, 14, 2.4, 2.7, 2, noline=1)
        a.e(x + 0.5, 14.3, 1.4, 1.9, 1, noline=1)
    a.p([(2, 23), (8, 22), (9, 28), (3, 29)], 14)
    a.l([(4, 25.5), (7, 25)], 0.5, 0.5, 11)


# Averseau : un grand parapluie qui s'ouvre au-dessus d'un poussin en pleurs et regarde poliment ailleurs, son seau
# à la main pour recueillir l'averse.
def averseau():
    a = Dessin(PLUIE, averseau_icone)
    # la tige : un long corps qui se courbe jusqu'à la crosse
    a.l(courbe([(37, 26), (42, 36), (41, 47), (38, 55), (42, 60), (47, 58), (47, 54)]), 3.0, 2.4, 'C', tex='bois')
    # le dessous de la toile, dans l'ombre, et sa pluie à l'abri
    a.p([(3, 29), (16, 20), (34, 17), (52, 20), (62, 29), (48, 27), (34, 26), (18, 27)], 3)
    for x in (12, 22, 49):
        ligne(a, [(x, 27), (37, 19)], 8, 0.5)
    # la grande toile
    bord = (courbe([(2, 30), (9, 25), (15, 29)], 5) + courbe([(15, 29), (23, 23), (30, 28)], 5)
            + courbe([(30, 28), (39, 23), (47, 28)], 5) + courbe([(47, 28), (54, 25), (62, 31)], 5))  # fmt: skip
    haut = courbe([(62, 31), (57, 16), (46, 7), (33, 4), (20, 6), (9, 15), (2, 30)], 6)
    a.p(bord + haut, 'A', tex='tissu')
    a.p(courbe([(33, 4), (20, 7), (10, 15), (2, 30), (9, 25), (15, 29), (18, 16), (33, 4)], 4), 6)
    a.p(courbe([(33, 4), (46, 8), (56, 16), (62, 31), (54, 25), (47, 28), (46, 16), (33, 4)], 4), 4)
    for fin in ([(20, 12), (15, 29)], [(29, 14), (30, 28)], [(42, 13), (47, 28)]):
        ligne(a, courbe([(33, 4), fin[0], fin[1]]), 3, 0.55)
    a.l([(33, 4), (33, 0.5)], 1.2, 0.9, 'C')
    for x, y in ((2, 30), (15, 29), (30, 28), (47, 28), (62, 31)):
        a.e(x, y, 1.3, 1.3, 'C')
    # le visage, qui détourne les yeux
    a.e(39, 18, 14, 7, 6, noline=1, face=1)
    for x, r in ((33, 3.3), (44.5, 3.1)):
        oeil(a, x, 17.5, r, sens=1)
        ligne(a, [(x - r - 0.5, 14.5 - r), (x + r, 13.3 - r)], 3, 0.6, face=1)
    ligne(a, [(38, 22.5), (40, 23), (42, 22)], 1, 0.55, face=1)
    joues(a, 39, 21, 9.5, 14)
    # la pluie qui ruisselle des pointes
    for x, y in ((3, 37), (4, 47), (16, 36), (61, 38), (59, 49), (31, 34)):
        goutte(a, x, y, 1.3)
    # le bras et le seau, plein à ras bord
    a.l([(42, 36), (49, 36), (53, 40)], 1.5, 1.3, 'C')
    anneau(a, 53, 45, 5.5, 5.5, 0.6, 9, de=180, a_=360)
    a.p([(47, 45), (59.5, 45), (57.5, 55), (49, 55)], 'C', tex='bois')
    a.e(53.2, 45, 6.2, 2, 'C')
    a.e(53.2, 45, 4.8, 1.2, 15, noline=1)
    for y in (48, 52.5):
        ligne(a, [(47.8, y), (58.6, y)], 8, 0.7)
    point(a, 51.5, 44.5, 2)
    # le poussin abrité, qui lève la tête
    a.e(17, 61, 12, 2, 8)
    a.b([(17, 45), (23, 48), (25, 55), (21, 60), (13, 60), (10, 54), (12, 48)], 14)
    a.p([(20, 48), (23, 48), (25, 55), (21, 60), (17, 60), (21, 54)], 13, noline=1)
    a.e(21.5, 55, 3, 2.2, 12, rot=35)
    for x in (13.5, 19):
        ligne(a, [(x, 59.5), (x, 62)], 11, 0.6)
    ligne(a, [(16, 45), (15, 42), (17, 43)], 13, 0.7)
    oeil(a, 14.5, 51, 1.9)
    oeil(a, 21, 50.5, 1.9)
    a.p([(16.5, 53), (20, 52.5), (18.5, 56)], 12, face=1)
    point(a, 11.5, 54, 15, face=1)
    ligne(a, [(12, 55), (12, 57)], 15, 0.55, face=1)
    # de dos : un ciel de pluie brodé sur la toile
    for d in (0, 1, 2):
        anneau(a, 31, 24, 7 + d * 3.6, 6 + d * 3, 0.55, (9, 8, 15)[d], de=200, a_=340, back=1)
    for x, y in ((13, 21), (20, 15), (45, 13), (53, 21), (32, 22)):
        goutte(a, x, y, 1.2, back=1)
    return a


def averseau_icone(a):
    a.l([(18, 12), (21, 19), (19, 27), (22, 30), (24, 27)], 1.6, 1.4, 'C')
    a.p(courbe([(1, 15), (4, 7), (11, 2), (21, 2), (28, 7), (31, 15)], 5) + [(24, 13), (16, 15), (8, 13)], 'A')
    a.p([(1, 15), (6, 8), (15, 3), (9, 9), (8, 13)], 6, noline=1)
    for x in (16.5, 22.5):
        a.e(x, 8.5, 2, 2.3, 2, noline=1)
        a.e(x + 0.8, 8.8, 1.2, 1.7, 1, noline=1)
    a.p([(23, 21), (30, 21), (29, 27), (24, 27)], 'C')
    a.e(26.5, 21, 3, 1, 15, noline=1)
    a.b([(9, 20), (13, 24), (12, 30), (6, 30), (5, 24)], 14)
    for x in (7.5, 11):
        a.e(x, 24, 0.9, 1.3, 1, noline=1)
    a.p([(8, 26), (11, 26), (9.5, 28)], 12)
    for x, y in ((3, 20), (15, 19)):
        goutte(a, x, y, 1.1)


# ================================================================ la bougie froide
GIVRE = (
    '#171a3c #ffffff '
    '#40609a #74a4cc #acd2ee #e6f6ff '  # la cire de givre
    '#44406c #6c6c9c #a2a6c6 #dce0f0 '  # l'argent du bougeoir
    '#2c4cb0 #3c94e4 #8fe8ff #e4ffff '  # la flamme froide
    '#ffe6a0'
)


# Bougivre : une bougie ensommeillée à la flamme froide, où dort un croissant ; une souris rêve au creux de son
# bougeoir.
def bougivre():
    a = Dessin(GIVRE, bougivre_icone)
    # le halo, la flamme en virgule et le croissant qui dort dedans
    for x, y, r in ((45, 21, 1.2), (49, 17, 1.8), (16, 23, 1.0)):  # les bulles des rêves
        anneau(a, x, y, r + 0.4, r + 0.4, 0.55, 8)
    a.b([(36, 1), (36, 8), (41, 15), (39, 22), (31, 25), (23, 22), (22, 15), (27, 10), (32, 7)], 12)
    a.b([(34, 6), (33, 11), (37, 16), (35, 21), (30, 23), (26, 20), (26, 15), (31, 12)], 13)
    a.b([(31, 13), (34, 18), (31, 22), (27.5, 19), (28, 16)], 14)
    a.e(30.5, 18, 3.4, 3.6, 15)
    a.e(32.3, 16.8, 3, 3.2, 14, noline=1)
    ligne(a, [(31, 26), (31, 22.5)], 1, 0.8)
    for x, y, r in ((12, 14, 3.2), (50, 8, 2.6), (53, 23, 1.6), (17, 4, 1.6)):
        astre(a, x, y, r, 15)
    # la soucoupe et son anse
    anneau(a, 53, 52, 6.5, 6.5, 2.0, 9, de=-140, a_=130)
    a.e(31, 56, 26, 6, 'B', tex='metal')
    a.e(31, 54.5, 23, 3.8, 7, noline=1)
    a.e(31, 55, 20, 2.8, 8, noline=1)
    ligne(a, [(8, 58), (18, 61), (31, 62), (44, 61), (54, 58)], 10, 0.45)
    # le corps de cire et ses coulures qui ont gelé
    a.b([(31, 25), (41, 27), (43, 36), (42.5, 46), (45, 55), (31, 57), (18, 55), (20.5, 46), (19, 36), (21, 27)], 'A')
    a.e(31, 27, 11, 3.6, 6)
    a.e(31, 27.3, 7, 2, 4, noline=1)
    for x, l, e in ((22, 13, 2.4), (27, 6, 1.8), (38.5, 9, 2.2), (42, 16, 1.8)):
        a.l([(x, 27.5), (x, 27 + l)], e + 0.6, e * 0.75 + 0.6, 4, noline=1)
        a.l([(x, 27.5), (x, 27 + l)], e, e * 0.75, 6, noline=1)
        a.p([(x - e * 0.8, 27 + l), (x + e * 0.8, 27 + l), (x, 27 + l + 4)], 6)
        ligne(a, [(x + e * 0.7, 29), (x + e * 0.6, 26.5 + l)], 4, 0.45)
        point(a, x - 1, 26 + l, 2)
    ligne(a, [(22, 46), (24, 49), (23, 52)], 4, 0.45)
    for x, y in ((39, 46), (26, 52), (36, 53)):  # des cristaux de givre
        for d in (0, 60, 120):
            u, v = 2.4 * math.cos(math.radians(d)), 2.4 * math.sin(math.radians(d))
            ligne(a, [(x - u, y - v), (x + u, y + v)], 4, 0.4)
        point(a, x - 0.5, y - 0.5, 2)
    # le visage qui s'endort
    for x, s_ in ((25.5, -1), (37, 1)):
        oeil(a, x, 40, 3.1, iris=12)
        a.e(x, 37.4, 4.2, 2.3, 5, face=1, noline=1)
        ligne(a, [(x - 3.8, 39.2 + (s_ < 0) * 0.3), (x + 3.8, 39.2 + (s_ > 0) * 0.3)], 1, 0.65, face=1)
    a.e(31.5, 46, 1.5, 1.7, 1, face=1, noline=1)
    joues(a, 31.2, 44.5, 9, 9)
    # la souris qui dort contre lui, lovée
    a.l(courbe([(5, 53), (3, 57), (9, 59.5), (16, 58)]), 0.9, 0.5, 8, noline=1)
    a.b([(9, 48), (15, 47), (19, 51), (18, 57), (11, 58), (6, 54)], 'B', tex='poil')
    a.e(9.5, 47.5, 2.8, 2.8, 9)
    a.e(9.5, 47.7, 1.5, 1.5, 6, noline=1)
    a.e(15.5, 46.8, 2.6, 2.6, 9)
    a.e(15.5, 47, 1.3, 1.3, 6, noline=1)
    ligne(a, [(11, 52), (12, 53), (13.5, 52.2)], 1, 0.45)
    ligne(a, [(16, 52), (17, 53), (18.3, 52)], 1, 0.45)
    point(a, 18.5, 54.5, 1)
    ligne(a, [(5, 44), (7, 44), (5, 46), (7.5, 46)], 14, 0.4)  # son « z »
    # de dos : un col de givre en écharpe nouée
    a.l([(20, 43), (31, 47), (43, 43)], 3.0, 3.0, 'C', back=1)
    ligne(a, [(21, 43), (31, 46.5), (42, 43)], 14, 0.5, back=1)
    a.p([(28, 47), (33, 47), (32, 56), (27, 54)], 'C', back=1)
    a.p([(33, 47), (37, 46), (41, 53), (36, 54)], 'C', back=1)
    for x, y in ((29, 53), (37, 51)):
        ligne(a, [(x - 2, y), (x + 2, y)], 2, 0.45, back=1)
    return a


def bougivre_icone(a):
    a.b([(18, 1), (21, 7), (19, 12), (15, 13), (11, 10), (13, 6), (16, 5)], 12)
    a.e(15.5, 9, 2.6, 3, 14, noline=1)
    a.e(16, 27, 13, 3.5, 'B')
    anneau(a, 27, 26, 3.5, 3.5, 1.2, 9, de=-140, a_=130)
    a.b([(16, 12), (22, 14), (22, 20), (23, 27), (16, 28), (9, 27), (10, 20), (10, 14)], 'A')
    for x, l in ((11.5, 6), (20.5, 4)):
        a.l([(x, 14), (x, 14 + l)], 1.3, 0.7, 6, noline=1)
    for x in (13, 19):
        ligne(a, [(x - 1.8, 20), (x + 1.8, 20)], 1, 0.6)
        a.e(x, 21.3, 1.2, 1.1, 1, noline=1)
    a.b([(5, 24), (9, 23), (11, 27), (8, 29), (4, 28)], 'B')
    a.e(5.5, 23, 1.6, 1.6, 9)
    for x, y in ((5, 6), (26, 10)):
        astre(a, x, y, 2.5, 15)


# ================================================================ la buée et l'orage
NUEE = (
    '#1e2044 #ffffff '
    '#6a74b4 #94a6da #bcd0f2 #ecf4ff '  # la buée
    '#35386a #4e5690 #7682c0 #a6b2e0 '  # le ventre d'orage
    '#2e6c58 #4ea266 #d8688c #ffb4c4 '  # le jardin
    '#ffe67a'
)


def pluie(a, x, y, l=5, c=5, **o):
    ligne(a, [(x, y), (x - l * 0.35, y + l)], c, 0.65, **o)


def bouffees(a, boules, c, **o):
    for x, y, rx, ry in boules:
        a.e(x, y, rx, ry, c, **o)


# Vaporin : un soupir qui n'a pas voulu partir ; sa mèche s'enroule, et il dessine des coeurs dans la buée.
def vaporin():
    a = Dessin(NUEE)
    # la petite vitre embuée
    a.p([(42, 33), (60, 30), (61, 52), (43, 54)], 8)
    a.p([(44, 35), (58.5, 32.5), (59.5, 50), (45, 52)], 5, noline=1)
    ligne(a, [(45, 40), (50, 34.5)], 2, 0.6)
    anneau(a, 49.5, 41.5, 2.6, 2.6, 0.7, 8, de=160, a_=360)
    anneau(a, 54, 40.8, 2.6, 2.6, 0.7, 8, de=180, a_=380)
    ligne(a, [(47, 42.5), (52, 48), (56.5, 42)], 8, 0.7)
    ligne(a, [(56, 49), (56, 51.5)], 6, 0.7)
    # le corps : une bouffée qui finit en boucle
    a.l(courbe([(25, 29), (22, 20), (28, 13), (36, 14), (37, 20), (32, 22), (30, 19)]), 6, 1.2, 'A')
    a.b([(25, 24), (36, 29), (42, 39), (41, 49), (33, 55), (22, 56), (12, 51), (9, 41), (14, 30)], 'A')
    ligne(a, courbe([(21, 24), (25, 18), (31, 16), (34, 18)]), 6, 0.6)
    ligne(a, courbe([(13, 46), (18, 51), (27, 52)]), 4, 0.6)
    anneau(a, 16, 36, 4, 6, 0.6, 6, de=110, a_=250)
    # trois bulles de condensation sous lui : il ne touche pas terre
    for x, y, r in ((17, 60, 2.6), (26, 61, 1.6), (33, 59, 2.0)):
        a.e(x, y, r, r, 'A')
        point(a, x - 1, y - 1, 2)
    # le bras qui dessine
    a.l([(37, 45), (43, 45), (48, 47)], 2.4, 1.4, 'A', face=1)
    a.e(48.5, 47.3, 1.7, 1.6, 6, face=1)
    # le soupir : paupières lourdes, petite bouche ronde
    for x in (19.5, 32):
        oeil(a, x, 37, 3.3, iris=4, sens=1)
        a.e(x, 33.6, 4.6, 2.5, 5, face=1, noline=1)
        ligne(a, [(x - 4, 35.8), (x + 4, 35.8)], 3, 0.6, face=1)
    a.e(26.5, 45, 2, 2.2, 3, face=1, noline=1)
    a.e(26.5, 45.8, 1.1, 1, 13, face=1, noline=1)
    joues(a, 26, 42.5, 11, 14)
    for x, y, r in ((7, 26, 1.8), (10, 19, 1.1), (44, 24, 1.4)):
        goutte(a, x, y, r)
    # de dos : la spirale du soupir et des perles de rosée
    ligne(a, courbe([(26, 30), (16, 37), (18, 47), (28, 49), (34, 42), (29, 36), (23, 40), (25, 44)]), 4, 1.0, back=1)
    for x, y in ((34, 33), (14, 33), (36, 49), (20, 53)):
        a.e(x, y, 1.6, 1.8, 6, back=1, noline=1)
        point(a, x - 1, y - 1, 2, back=1)
    return a


# Nébulon : un nuage qui hésite : des oreilles de lapin, une coque de bateau, un fanion... non ?
def nebulon():
    a = Dessin(NUEE)
    # le mât et sa voile, à l'arrière
    ligne(a, [(47, 36), (47, 6)], 3, 0.9)
    a.p([(48.5, 7), (61, 27), (48.5, 29)], 6)
    a.p([(48.5, 18), (55, 18), (61, 27), (48.5, 29)], 5, noline=1)
    ligne(a, [(48.5, 13), (52.5, 13)], 8, 0.6)
    ligne(a, [(48.5, 22), (58, 22)], 8, 0.6)
    a.p([(47, 3), (37, 5.5), (47, 9)], 15)
    # une oreille dressée, l'autre qui retombe
    a.b([(17, 27), (13, 17), (14, 6), (19, 4), (23, 10), (24, 19), (25, 27)], 'A')
    a.b([(18, 22), (16, 13), (17.5, 8), (20, 11), (22, 22)], 14, noline=1)
    a.b([(27, 27), (31, 17), (38, 14), (42, 19), (40, 27), (37, 27), (36, 21), (33, 23), (32, 29)], 'A')
    ligne(a, courbe([(29.5, 25), (33, 19), (37, 18), (38.5, 22)]), 14, 1.0)
    # le corps moutonnant
    bouffees(a, ((22, 33, 13, 11), (35, 38, 12, 11), (12, 42, 9, 8), (47, 42, 10, 8), (56, 40, 6, 6)), 'A')
    a.e(23, 36, 13, 10, 'A', noline=1)
    # la coque du bateau, en dessous
    a.p([(3, 45), (62, 43), (55, 55), (45, 59), (19, 59), (9, 54)], 'B', tex='bois')
    ligne(a, [(4, 46), (61, 44)], 10, 0.9)
    ligne(a, [(9, 52), (57, 50.5)], 7, 0.6)
    for x in (41, 49):
        a.e(x, 50, 2.6, 2.6, 6, noline=1)
        a.e(x, 50, 1.5, 1.5, 15, noline=1)
    # l'écume, qui est encore du nuage
    bouffees(a, ((7, 58, 5, 3.6), (16, 61, 5, 2.6), (28, 60, 6, 3), (40, 62, 5, 2.4), (52, 59, 6, 3.4)), 'A')
    # le regard : un oeil grand, un petit
    oeil(a, 17, 36, 4.2, iris=8)
    oeil(a, 31, 35, 3.0, iris=8)
    ligne(a, [(12, 29.5), (17, 28), (21, 30)], 3, 0.7, face=1)
    ligne(a, [(27.5, 29), (31, 29.5), (34, 28)], 3, 0.7, face=1)
    a.e(24, 42.5, 1.5, 1.2, 14, face=1, noline=1)  # le museau
    ligne(a, [(24, 43.5), (24, 44.5)], 3, 0.5, face=1)
    ligne(a, [(21.5, 45), (24, 44.3), (26.5, 45)], 3, 0.5, face=1)
    a.p([(22.8, 45.3), (25.2, 45.3), (25.2, 47.5), (22.8, 47.5)], 2, face=1)
    joues(a, 24, 41, 12, 14)
    for x, y in ((5, 24), (57, 34)):
        goutte(a, x, y, 1.2)
    # de dos : la queue en pompon et le nom du bateau
    a.e(30, 39, 6.5, 6, 6, back=1)
    a.e(29, 38, 3.5, 3.2, 2, back=1, noline=1)
    anneau(a, 16, 36, 5, 4, 0.6, 4, de=20, a_=300, back=1)
    anneau(a, 44, 41, 4, 3.5, 0.6, 4, de=200, a_=480, back=1)
    ligne(a, courbe([(20, 52), (24, 50), (28, 52), (32, 50), (36, 52)]), 15, 0.6, back=1)
    ligne(a, [(50, 39), (50, 48)], 15, 0.7, back=1)
    ligne(a, [(48, 41), (52, 41)], 15, 0.6, back=1)
    anneau(a, 50, 45, 3.4, 3.4, 0.65, 15, de=20, a_=160, back=1)
    return a


# Cumulonimbe : une montagne d'orage habitée ; elle pleure pour un rien, et le jardin en dessous adore.
def cumulonimbe():
    a = Dessin(NUEE, cumulonimbe_icone)
    # l'enclume, étirée par le vent
    a.b(
        [
            (2, 17),
            (10, 12),
            (22, 13),
            (32, 11),
            (44, 12),
            (57, 9),
            (62, 13),
            (54, 18),
            (46, 24),
            (32, 24),
            (18, 24),
            (10, 20),
        ],
        'A',
    )
    # la maison qui vit là-haut
    a.p([(36, 6), (47, 6), (47, 14), (36, 14)], 10)
    a.p([(34, 7), (41.5, 0.5), (49, 7)], 13)
    ligne(a, [(34.5, 6.8), (48.5, 6.8)], 11, 0.6)
    a.p([(38, 8), (41.5, 8), (41.5, 12), (38, 12)], 15, noline=1)
    a.p([(43, 9), (45.5, 9), (45.5, 14), (43, 14)], 7, noline=1)
    a.e(32, 12, 4.5, 2.5, 'A')
    a.e(50, 12, 5, 2.5, 'A')
    ligne(a, courbe([(47, 3), (50, 1.5), (52, 3), (55, 2)]), 5, 0.9)
    # le corps : des tours de coton
    bouffees(a, ((19, 27, 12, 11), (45, 26, 13, 12), (32, 25, 12, 10), (10, 38, 9, 9), (54, 38, 9, 9)), 'A')
    a.e(32, 35, 21, 14, 'A', noline=1)
    for x, y, rx, ry in ((13, 25, 7, 6), (50, 23, 7, 6), (7, 36, 5, 5)):
        anneau(a, x, y, rx, ry, 0.6, 6, de=180, a_=290)
    anneau(a, 49, 36, 8, 8, 0.6, 4, de=-30, a_=80)
    anneau(a, 15, 36, 8, 8, 0.6, 4, de=100, a_=210)
    # le ventre noir et plat, gros d'averse
    a.b(
        [
            (3, 41),
            (14, 42),
            (24, 46),
            (33, 44),
            (43, 47),
            (52, 42),
            (62, 40),
            (59, 47),
            (48, 51),
            (32, 50),
            (16, 51),
            (6, 47),
        ],
        'B',
    )
    ligne(a, courbe([(9, 46), (16, 48), (24, 47.5)]), 10, 0.6)
    ligne(a, courbe([(38, 48), (48, 48.5), (55, 45)]), 10, 0.6)
    # la foudre, qu'il tient comme on tient un mouchoir
    a.p([(55, 38), (63, 37), (59, 45), (63, 45), (53, 58), (56, 48), (52, 48)], 15)
    ligne(a, [(58, 39), (56, 45.5), (59, 46)], 2, 0.5)
    a.e(55, 39, 3.6, 3.2, 'A')
    # le gros chagrin
    for x, s_ in ((22.5, -1), (40, 1)):
        oeil(a, x, 33, 4.4, iris=8)
        ligne(a, [(x - s_ * 5, 24.8), (x + s_ * 5, 27.8)], 3, 1.0, face=1)
        a.e(x, 38.6, 4.4, 1.2, 8, face=1, noline=1)
        for dx, dy in ((3.6, 40), (5.2, 44.5)):
            goutte(a, x + s_ * dx, dy, 2.3, 3, face=1)
            goutte(a, x + s_ * dx, dy, 1.3, 6, face=1)
    a.b([(28, 42.5), (31, 40), (35, 42.5), (33, 42), (31.5, 41.8), (30, 42)], 1, face=1)
    joues(a, 31.3, 39.5, 14.5, 14)
    tasser(a, 0.85, 1.2)
    for _, _, _, o in a.shapes:
        o['face'] = 1
    # la pluie, à grosses gouttes
    for x, y in ((10, 50), (17, 54), (25, 49), (32, 55), (39, 50), (47, 54), (54, 49)):
        goutte(a, x, y, 1.7, 10, face=1)
    # le jardin qui lui dit merci
    a.b([(3, 63), (12, 60), (24, 61), (36, 59.5), (50, 61), (61, 63)], 11)
    for x, y, c in ((8, 59.5, 14), (22, 60, 15), (34, 58.5, 13), (45, 59.5, 14)):
        ligne(a, [(x, 62), (x, y)], 12, 0.6)
        for dx, dy in ((-1.8, 0), (1.8, 0), (0, -1.8), (0, 1.8)):
            a.e(x + dx, y + dy, 1.4, 1.4, c, noline=1)
        point(a, x - 0.5, y - 0.5, 2 if c != 15 else 13)
    # de dos : un vrai dos de nuage, tout en bosses, la maison vue de derrière et l'averse dessous
    a.p([(36, 8), (46, 8), (46, 16), (36, 16)], 10, back=1)
    a.p([(34, 9), (41, 2), (48, 9)], 13, back=1)
    a.p([(39, 11), (43, 11), (43, 14), (39, 14)], 15, back=1, noline=1)
    bosses = ((18, 17, 8, 7), (30, 15, 9, 8), (45, 19, 9, 8), (13, 27, 6, 6), (51, 30, 6, 6), (20, 33, 9, 7),
              (33, 35, 9, 7), (44, 34, 9, 7))  # fmt: skip
    for x, y, rx, ry in bosses:
        a.e(x, y, rx, ry, 'A', back=1)
    a.e(32, 26, 18, 10, 'A', back=1, noline=1)
    for x, y, rx, ry in ((17, 17, 6, 5), (30, 16, 7, 6), (46, 20, 7, 6)):
        anneau(a, x, y, rx, ry, 0.6, 6, de=185, a_=300, back=1)
    a.p(
        [(14, 33), (21, 37), (27, 35), (33, 39), (40, 36), (47, 38), (51, 34), (42, 41), (33, 42), (23, 41)],
        'B',
        back=1,
    )
    a.p([(28, 20), (38, 20), (33, 27), (38, 27), (26, 39), (29, 30), (23, 30)], 15, back=1)
    ligne(a, [(29, 22), (26, 28), (31, 28)], 2, 0.6, back=1)
    for x, y in ((18, 47), (27, 46), (35, 49), (44, 46), (52, 43), (11, 43)):
        goutte(a, x, y, 1.6, 10, back=1)
    return a


def cumulonimbe_icone(a):
    a.b([(1, 9), (7, 6), (16, 7), (29, 4), (31, 8), (23, 12), (9, 12)], 'A')
    a.p([(18, 3), (23, 3), (23, 7), (18, 7)], 10)
    a.p([(17, 4), (20.5, 0.5), (24, 4)], 13)
    for x, y, rx, ry in ((10, 14, 7, 6), (22, 14, 7, 6), (5, 19, 4.5, 4.5), (27, 19, 4.5, 4.5), (16, 17, 11, 8)):
        a.e(x, y, rx, ry, 'A')
    a.p([(2, 22), (30, 21), (27, 25), (5, 25)], 'B')
    for x in (12, 20):
        a.e(x, 17, 2.4, 2.8, 2, noline=1)
        a.e(x, 17.4, 1.4, 2, 1, noline=1)
        a.l([(x, 20.5), (x, 23)], 0.6, 1.0, 6)
    a.l([(14, 22), (18, 22)], 0.6, 0.6, 1, noline=1)
    a.p([(26, 19), (31, 18), (28, 23), (31, 23), (25, 31), (27, 24), (25, 24)], 15)
    for x in (6, 11, 17):
        pluie(a, x, 26, 4)


# ================================================================ les mirages
SOURCE = (
    '#14303c #ffffff '
    '#267088 #48a4bc #8addd4 #d6fff0 '  # l'eau
    '#96604a #c8905c #ecc47e #ffe8b4 '  # le sable
    '#1c5848 #2c8656 #62ba60 #b6e276 '  # les palmes
    '#ffd98a'
)


def palme(a, x, y, pts, c=12, **o):
    """Une feuille de palmier : la nervure suit les points, les folioles retombent."""
    q = courbe([(x, y)] + pts, 8)
    n = len(q)
    haut, bas = [], []
    for i, (u, v) in enumerate(q):
        l = 3.6 * math.sin(math.pi * min(0.95, (i + 1) / n)) ** 0.7
        dent = 1.0 if i % 3 else 0.4
        haut.append((u, v - l * 0.45))
        bas.append((u + 0.3, v + l * dent + 0.6))
    a.p(haut + bas[::-1], c, noline=1, **o)
    ligne(a, q, 14, 0.5, **o)


# Mirageau : une goutte que la chaleur découpe en tranches ; elle n'est pas là, elle est là, elle hésite.
def mirageau():
    a = Dessin(SOURCE, mirageau_icone)
    # l'ombre qu'il fait quand même, et le sable qui tremble
    a.e(32, 60, 17, 2.6, 8)
    ligne(a, [(18, 59.5), (29, 59.5)], 9, 0.6)
    # les tranches du bas, qui flottent sans se toucher
    a.b([(11, 37), (30, 40), (52, 36), (51, 42), (32, 45), (13, 43)], 'A', tex='eau')
    a.b([(20, 47), (33, 48), (48, 46.5), (45, 51), (31, 52), (21, 50.5)], 'A')
    a.e(29, 55, 8, 1.8, 'A')
    a.e(43, 55.5, 2.6, 1.2, 5)
    ligne(a, [(5, 41), (9, 41)], 5, 0.7)
    ligne(a, [(53, 49), (59, 49)], 5, 0.7)
    ligne(a, [(11, 49), (16, 49)], 15, 0.7)
    # le haut, bien réel : une goutte dont la pointe hésite
    a.b([(32, 16), (42, 20), (48, 28), (47, 34), (32, 36), (17, 34), (16, 28), (22, 20)], 'A', tex='eau')
    a.l(courbe([(31, 18), (32, 11), (38, 8), (42, 11)]), 4.2, 0.8, 'A')
    a.e(22, 24, 2.2, 4, 6, rot=40, noline=1)
    point(a, 19, 30, 2)
    ligne(a, [(32, 17.5), (32, 22)], 4, 0.7)  # la palme qu'on voit à l'envers, au travers
    for dx, dy in ((-3.5, 0.5), (3.5, 0.5), (-2.5, 3), (2.5, 3)):
        ligne(a, [(32, 21), (32 + dx, 21 + dy)], 4, 0.55)
    for x, y in ((43, 23), (45.5, 28)):
        anneau(a, x, y, 1.3, 1.3, 0.45, 6)
    # une petite palme rêvée, à demi effacée
    tirets(a, [(42, 11), (48, 6), (55, 9)], 12, 0.6, 2, 1)
    tirets(a, [(42, 11), (47, 12), (50, 17)], 12, 0.6, 2, 1)
    tirets(a, [(42, 11), (41, 5), (45, 2)], 13, 0.6, 2, 1)
    # ses mains détachées : l'une pleine, l'autre en pointillé
    a.e(10, 30, 3.4, 3.8, 'A')
    for d in range(0, 360, 40):
        point(a, 54 + 3.4 * math.cos(math.radians(d)), 25 + 3.8 * math.sin(math.radians(d)), 4)
    # le regard qui n'ose pas
    oeil(a, 24.5, 27, 3.7, iris=4, sens=-1)
    oeil(a, 39.5, 27, 3.7, iris=4, sens=-1)
    ligne(a, [(20, 22.5), (25, 20.5), (28.5, 21)], 3, 0.6, face=1)
    ligne(a, [(35.5, 21), (39, 20.5), (44, 22.5)], 3, 0.6, face=1)
    ligne(a, [(29, 33), (30.5, 32), (32, 33), (33.5, 32), (35, 33)], 3, 0.6, face=1)
    joues(a, 32, 31.5, 12, 15)
    # de dos : des cercles sur l'eau
    for r in (3, 6.5, 10):
        anneau(a, 32, 27, r, r * 0.7, 0.55, 6 if r != 6.5 else 4, de=20 + r * 9, a_=320 + r * 9, back=1)
    point(a, 31.5, 26.5, 2, back=1)
    ligne(a, [(20, 39.5), (30, 42), (44, 39)], 15, 0.6, back=1)
    return a


def mirageau_icone(a):
    a.b([(16, 7), (22, 9), (25, 14), (24, 17), (16, 18), (8, 17), (7, 14), (10, 9)], 'A')
    a.l(courbe([(16, 8), (16, 4), (20, 2), (22, 4)]), 2.0, 0.6, 'A')
    for x in (12, 20):
        a.e(x, 12.5, 2.3, 2.7, 2, noline=1)
        a.e(x - 0.6, 12.8, 1.4, 1.9, 1, noline=1)
    a.b([(5, 20), (16, 21), (27, 20), (26, 23), (16, 24), (6, 23)], 'A')
    a.e(16, 27, 7, 1.4, 'A')
    a.e(16, 30, 9, 1.2, 8)


# Oasilence : le génie d'une source, deux palmiers en guise de coiffure, un doigt sur les lèvres ; dans son eau
# nage un petit poisson qui sait se taire.
def oasilence():
    a = Dessin(SOURCE, oasilence_icone)
    # les palmiers
    for pts, x, y in ((([(19, 17), (12, 11)]), 25, 22), (([(46, 15), (52, 8)]), 39, 21)):
        a.l(courbe([(x, y)] + pts), 2.6, 1.6, 'B', tex='ecorce')
        for u, v in courbe([(x, y)] + pts, 4)[1:-1:2]:
            ligne(a, [(u - 2, v + 1), (u + 2, v - 0.5)], 7, 0.45)
    for fin in ([(6, 7), (1, 17)], [(9, 3), (2, 4)], [(16, 4), (22, 2)], [(18, 10), (21, 17)]):
        palme(a, 12, 11, fin, 12)
    for fin in ([(46, 3), (40, 3)], [(56, 2), (62, 7)], [(58, 10), (61, 20)], [(49, 12), (45, 17)]):
        palme(a, 52, 8, fin, 11)
    for x, y in ((11, 13), (14.5, 12), (51, 10.5), (54.5, 9.5)):
        a.e(x, y, 2, 2.2, 7)
        point(a, x - 1, y - 1, 9)
    # la dune et son bassin
    a.b([(1, 57), (7, 50), (18, 52), (32, 53), (47, 49), (58, 50), (63, 58), (54, 63), (10, 63)], 'B')
    ligne(a, courbe([(4, 59), (14, 57), (24, 60)]), 9, 0.6)
    ligne(a, courbe([(42, 61), (50, 57), (60, 57)]), 9, 0.6)
    a.e(32, 55, 23, 4.6, 3)
    a.e(32, 55, 20, 3.2, 4, noline=1)
    # la colonne d'eau qui s'élève en corps
    a.b([(32, 19), (41, 22), (45, 31), (42, 39), (44, 47), (51, 54), (38, 57), (26, 57), (13, 54), (20, 47), (22, 39),
         (19, 31), (23, 22)], 'A', tex='eau')  # fmt: skip
    ligne(a, courbe([(23, 41), (22, 47), (18, 52)]), 6, 0.9)
    ligne(a, courbe([(41, 41), (43, 48), (47, 52)]), 3, 0.6)
    ligne(a, [(16, 56.5), (23, 56.5)], 6, 0.6)
    ligne(a, [(41, 56.5), (49, 56.5)], 6, 0.6)
    # le poisson, dans le ventre d'eau
    a.e(37, 49.5, 3.8, 2.4, 15)
    a.p([(40, 49.5), (43.5, 46.5), (43, 52.5)], 15, noline=1)
    point(a, 34.5, 48.5, 1)
    for x, y in ((31, 47), (29, 44.5)):
        anneau(a, x, y, 1.1, 1.1, 0.45, 6)
    # la paix sur son visage
    for x, s_ in ((25.5, -1), (38.5, 1)):
        oeil(a, x, 31, 3.0, iris=12)
        a.e(x, 28.3, 4.2, 2.2, 5, face=1, noline=1)
        ligne(a, [(x - 3.8, 30 + (s_ < 0) * 0.3), (x + 3.8, 30 + (s_ > 0) * 0.3)], 3, 0.6, face=1)
    joues(a, 32, 35.5, 10, 9)
    ligne(a, [(27.5, 36.5), (32, 38), (36.5, 36.5)], 3, 0.8, face=1)
    # chut : le doigt sur les lèvres
    a.l(courbe([(19, 40), (20, 47), (28, 46), (31, 42)]), 3.0, 2.0, 'A', face=1)
    a.e(32.5, 42.5, 4.4, 3.8, 3, face=1, noline=1)
    a.e(32.5, 42.5, 3.4, 2.8, 6, face=1, noline=1)
    a.l([(32.5, 41), (32.5, 33.5)], 2.3, 2.1, 3, noline=1, face=1)
    a.l([(32.5, 41.5), (32.5, 34)], 1.2, 1.1, 2, noline=1, face=1)
    ligne(a, [(30, 42), (35, 42)], 4, 0.45, face=1)
    ligne(a, [(30, 44), (34.5, 44)], 4, 0.45, face=1)
    # la perle au front
    a.p([(32, 21.5), (34, 24.5), (32, 27.5), (30, 24.5)], 15, face=1)
    point(a, 31, 23, 2, face=1)
    # de dos : la cascade de sa chevelure et des nénuphars
    for x0, x1 in ((27, 23), (32, 32), (37, 41)):
        ligne(a, courbe([(x0, 23), (x1, 33), (x0, 42), (x1, 50)]), 6, 1.0, back=1)
        ligne(a, courbe([(x0 + 2.5, 25), (x1 + 2.5, 35), (x0 + 2.5, 44)]), 4, 0.6, back=1)
    for x, y in ((21, 45), (43, 46)):
        a.e(x, y, 4, 2.2, 12, back=1)
        a.e(x, y - 1.2, 1.6, 1.4, 15, back=1)
    return a


def oasilence_icone(a):
    for x, c in ((6, 12), (26, 11)):
        a.l([(16 + (x - 16) * 0.3, 10), (x, 5)], 1.4, 1.0, 'B')
        for dx, dy in ((-5, 4), (-4, -3), (3, -3), (5, 4)):
            a.l([(x, 5), (x + dx * 0.6, 5 + dy * 0.3), (x + dx, 5 + dy)], 1.5, 0.6, c, noline=1)
    a.e(16, 28, 15, 4, 'B')
    a.e(16, 27, 11, 2, 4)
    a.b([(16, 8), (22, 11), (23, 17), (22, 22), (25, 27), (16, 28), (7, 27), (10, 22), (9, 17), (10, 11)], 'A')
    for x in (12.5, 19.5):
        a.l([(x - 1.8, 15), (x, 16), (x + 1.8, 15)], 0.6, 0.6, 1, noline=1)
    a.l([(16, 23), (16, 17.5)], 1.2, 1.0, 6)
    a.e(16, 11, 1.3, 1.6, 15)


# ================================================================ le théâtre
THEATRE = (
    '#1c0e28 #ffffff '
    '#321848 #5a2f6a #86489a #bc80c8 '  # le violet
    '#9c7c88 #d4bcb4 #fceedc #fffaf0 '  # le carton des masques
    '#6c1030 #a42440 #da485a #f68a78 '  # le rideau
    '#ffd35a'
)


# Spectaclou : le clou du spectacle, sur la pointe, qui cache son trac derrière un masque au bout d'un bâton.
def spectaclou():
    a = Dessin(THEATRE)
    # le rond de lumière
    a.e(30, 60.5, 20, 3, 15)
    a.e(30, 60.3, 14, 1.8, 10, noline=1)
    # le corps : un clou de théâtre, effilé jusqu'à la pointe, en collant à losanges
    a.b([(21, 33), (32, 31), (42, 34), (39, 45), (33, 53), (30, 61), (27, 53), (23, 45)], 'A')
    for x, y in ((28, 40), (35, 40), (31.5, 45), (28, 50)):
        a.p([(x, y - 3), (x + 2.2, y), (x, y + 3), (x - 2.2, y)], 'C', clip=1, noline=1)
    a.e(26, 40, 1.2, 4, 6, rot=20, noline=1)
    # la collerette
    for x, y in ((19, 34), (25, 36.5), (32, 37), (39, 36), (44, 33)):
        a.e(x, y, 4.6, 3, 'B', tex='tissu')
    # la tête de clou, ronde et plate
    a.b([(18, 25), (20, 17), (31, 13), (42, 17), (45, 25), (40, 32), (31, 34), (22, 31)], 'A')
    a.e(30.5, 14.6, 18, 3.8, 1, rot=-7, noline=1)
    a.e(30.5, 14, 17, 3, 7, rot=-7, noline=1)
    a.e(30.5, 11.8, 17, 3.4, 8, rot=-7, noline=1)
    for k in range(-3, 4):  # le quadrillage de la tête de clou
        ligne(a, [(29 + k * 3.6, 10.5 - k * 0.45), (32 + k * 3.6, 13.3 - k * 0.45)], 7, 0.45)
        ligne(a, [(32 + k * 3.6, 9.8 - k * 0.45), (29 + k * 3.6, 12.8 - k * 0.45)], 7, 0.45)
    ligne(a, [(16, 13), (22, 10), (30, 8.8)], 2, 0.6)
    astre(a, 45, 5, 5, 15)
    # le vrai visage, tout intimidé
    a.b([(21, 22), (31, 19), (42, 22), (42, 28), (36, 32), (26, 32), (21, 28)], 9, face=1)
    oeil(a, 27, 24.5, 3.4, iris=4, sens=-1)
    ligne(a, [(22.5, 21), (26, 19.6), (30, 20)], 3, 0.6, face=1)
    ligne(a, [(27, 30), (28.5, 29.2), (30, 30), (31.5, 29.4)], 3, 0.6, face=1)
    joues(a, 27, 28.5, 4.8, 14)
    goutte(a, 18, 19, 1.2, face=1)
    # le masque tenu devant la moitié du visage, qui, lui, rit
    a.l([(43, 30), (48, 49)], 1.1, 1.1, 15, noline=1)
    a.b([(33, 18), (43, 16), (50, 20), (49, 29), (43, 35), (36, 32), (33, 25)], 'B', face=1)
    ligne(a, [(36.5, 24), (39, 21.8), (41.5, 24)], 1, 0.9, face=1)
    ligne(a, [(44, 23.3), (46, 21.5), (48, 23)], 1, 0.9, face=1)
    a.p([(37, 27.5), (48, 26.5), (45, 31.5), (41, 32)], 11, face=1)
    ligne(a, [(38.5, 28.3), (46.5, 27.5)], 2, 0.6, face=1)
    a.e(37.5, 26, 1.6, 1.2, 13, face=1, noline=1)
    a.p([(48, 17), (55, 10), (54, 18), (59, 17), (50, 23)], 'C', face=1)
    # les bras : l'un tient le bâton, l'autre salue
    a.l([(38, 39), (45, 44), (47.5, 45)], 1.8, 1.5, 'A', face=1)
    a.e(47.5, 45.5, 2.6, 2.6, 'B', face=1)
    a.l(courbe([(23, 39), (15, 42), (9, 36)]), 1.8, 1.5, 'A')
    a.e(8.5, 34.5, 2.8, 2.8, 'B')
    # de dos : le masque n'est que carton et ficelle ; la couture du costume et un pompon
    ligne(a, [(31, 18), (31, 33)], 3, 0.6, back=1)
    for y in (20, 24, 28):
        ligne(a, [(29, y), (33, y + 1.5)], 15, 0.6, back=1)
    for y in (40, 45, 50):
        ligne(a, [(29.5, y), (33.5, y + 2)], 14, 0.6, back=1)
        ligne(a, [(33.5, y), (29.5, y + 2)], 14, 0.6, back=1)
    a.e(31.5, 37, 3.2, 3, 15, back=1)
    return a


def masque(a, x, y, s=1.0, rit=1, c='B', **o):
    """Un masque de théâtre, qui rit ou qui pleure."""
    a.b([(x - 6 * s, y - 6 * s), (x, y - 7.5 * s), (x + 6 * s, y - 6 * s), (x + 5.5 * s, y + 2 * s), (x, y + 7.5 * s),
         (x - 5.5 * s, y + 2 * s)], c, **o)  # fmt: skip
    for d in (-1, 1):
        X = x + d * 2.8 * s
        ligne(a, [(X - 1.6 * s, y - 2 * s + (not rit) * 0.3), (X, y - 2 * s - rit * 1.5 * s + (not rit) * d * 0),
                  (X + 1.6 * s, y - 2 * s)], 1, 0.75, **o)  # fmt: skip
    if rit:
        a.p([(x - 3.5 * s, y + 1.2 * s), (x + 3.5 * s, y + 1.2 * s), (x, y + 4.8 * s)], 1, **o)
    else:
        a.p([(x - 3 * s, y + 4.6 * s), (x, y + 1.6 * s), (x + 3 * s, y + 4.6 * s), (x, y + 3.4 * s)], 1, **o)


# Masquarade : toute une scène à lui seul, rideau, rampe et masques ; derrière le décor, un petit trac.
def masquarade():
    a = Dessin(THEATRE, masquarade_icone)
    # le fond de scène, en arche
    a.p(courbe([(13, 56), (13, 22), (20, 11), (32, 7), (44, 11), (51, 22), (51, 56)], 6), 3, face=1)
    for x, y in ((18, 20), (46, 19), (15, 33), (49, 36)):
        astre(a, x, y, 1.8, 15, face=1)
    # l'avant-scène arrondie et sa rampe
    a.p([(12, 54), (52, 54), (56, 57), (50, 61), (32, 62), (14, 61), (8, 57)], 7, tex='bois')
    ligne(a, [(10, 56), (54, 56)], 9, 0.6)
    for x in (19, 32, 45):
        ligne(a, [(x, 56), (x + (x - 32) * 0.1, 61)], 1, 0.5)
    for x, y in ((14, 59), (23, 60.3), (32, 60.5), (41, 60.3), (50, 59)):
        a.e(x, y, 2.4, 1.6, 'C')
        a.e(x, y - 0.8, 1.3, 1, 15, noline=1)
    # la grande cape du comédien
    a.p(
        [(32, 27), (41, 36), (49, 55), (41, 52), (37, 57), (32, 53), (27, 57), (23, 52), (15, 55), (23, 36)],
        'A',
        face=1,
        tex='tissu',
    )
    a.p([(32, 32), (37, 53), (32, 50), (27, 53)], 'C', face=1)
    for y in (38, 43, 48):
        point(a, 31.5, y, 15, face=1)
    # son masque, immense et ravi, et le troisième oeil du trac qui dépasse
    a.p([(20, 16), (26, 18), (32, 12), (38, 18), (44, 16), (43, 24), (21, 24)], 'C', face=1)
    for x, y in ((20, 15.5), (32, 11.5), (44, 15.5)):
        a.e(x, y, 2, 2, 15, face=1)
    masque_art = [(21, 21), (32, 18.5), (43, 21), (43, 31), (38, 38), (32, 41), (26, 38), (21, 31)]
    a.b(masque_art, 'B', face=1)
    for x in (26.5, 37.5):
        a.e(x, 27, 4.4, 3.6, 4, rot=12 if x < 32 else -12, face=1, noline=1)
        oeil(a, x, 27, 2.6, iris=4, sens=1)
    a.p([(25, 33), (39, 33), (36, 37.5), (32, 38.5), (28, 37.5)], 1, face=1)
    ligne(a, [(27, 34), (37, 34)], 2, 0.6, face=1)
    a.e(32, 37, 2.6, 1.0, 13, face=1, noline=1)
    joues(a, 32, 32, 9.5, 14)
    a.p([(32, 41), (27, 44), (32, 45), (37, 44)], 15, face=1)
    # les deux masques qu'il jongle : la comédie et la tragédie
    # de dos : l'envers du décor, ses traverses, et le vrai lui, tout petit, qui a le trac
    a.p(courbe([(13, 56), (13, 22), (20, 11), (32, 7), (44, 11), (51, 22), (51, 56)], 6), 8, back=1, tex='bois')
    a.p(courbe([(17, 52), (17, 24), (23, 15), (32, 12), (41, 15), (47, 24), (47, 52)], 6), 7, back=1, tex='bois')
    for pts in ([(15, 20), (49, 54)], [(13, 34), (51, 34)]):
        a.l(pts, 1.6, 1.6, 9, noline=1, back=1)
    for x, y in ((17, 21), (47, 21), (14, 34), (50, 34), (32, 34)):
        point(a, x - 0.5, y - 0.5, 1, back=1)
    a.b([(30, 35), (37, 28), (44, 33), (45, 45), (48, 54), (37, 51), (27, 54), (30, 45)], 'A', back=1)
    a.b([(31, 33), (37, 30), (43, 34), (42, 40), (37, 42), (32, 39)], 9, back=1)
    for x in (34.5, 40):
        oeil_dos(a, x, 36)
    ligne(a, [(36, 40), (37.3, 39.3), (38.6, 40)], 3, 0.6, back=1)
    goutte(a, 46, 29, 1.3, back=1)
    a.b([(28, 44), (33, 42), (35, 47), (31, 50)], 'B', back=1)  # le masque qu'il vient d'ôter
    # les drapés, retenus haut puis qui s'évasent en plis inégaux
    gauche = (courbe([(12, 11), (23, 11), (19, 22), (13, 32)], 5) + courbe([(13, 32), (16, 41), (19, 54)], 5)
              + [(15, 51), (12, 56), (10, 50), (5, 53)] + courbe([(5, 53), (9, 42), (11, 33), (9, 22), (12, 11)], 5))  # fmt: skip
    a.p(gauche, 'C', tex='tissu')
    a.p([(64 - x, y) for x, y in gauche], 'C', tex='tissu')
    for s_, X in ((1, 0), (-1, 64)):
        cote = [[(X + s_ * x, y) for x, y in pts] for pts in (
            [(14, 14), (15, 23), (11.5, 31)], [(12, 36), (14.5, 44), (15, 51)], [(18, 13), (16.5, 21), (14, 28)],
            [(9, 32), (15.5, 33)], [(10.5, 34), (10, 40)])]  # fmt: skip
        ligne(a, courbe(cote[0]), 11, 0.8)
        ligne(a, courbe(cote[1]), 11, 0.8)
        ligne(a, courbe(cote[2]), 14, 0.6)
        a.l(cote[3], 1.6, 1.6, 15)
        a.l(cote[4], 0.7, 1.5, 15, noline=1)
    # la tringle qui dépasse des deux côtés
    a.l([(4, 10), (60, 10)], 1.1, 1.1, 15, noline=1)
    for x in (4, 60):
        a.e(x, 10, 1.8, 1.8, 15)
    # le fronton bombé à festons, couronné d'une étoile
    fronton = courbe([(8, 13), (15, 6), (24, 3), (32, 2), (40, 3), (49, 6), (56, 13)], 6) + [
        (56 - 48 * i / 24, 13 - 6 * math.sin(math.pi * i / 24) + 3.5 * abs(math.sin(math.pi * i / 6)))
        for i in range(25)]  # fmt: skip
    a.p(fronton, 'C', tex='tissu')
    ligne(a, courbe([(10, 11), (16, 6.5), (24, 4), (32, 3.5), (40, 4), (48, 6.5), (54, 11)]), 15, 0.6)
    astre(a, 32, 4.5, 4.2, 15)
    # les lampions pendus au bout
    for x, y in ((6, 22), (58, 19)):
        ligne(a, [(x, 11), (x, y - 5)], 1, 0.6)
        a.e(x, y, 3.3, 4.2, 15)
        a.p([(x - 2, y - 5), (x + 2, y - 5), (x + 2, y - 3.2), (x - 2, y - 3.2)], 11)
        a.p([(x - 2, y + 3.2), (x + 2, y + 3.2), (x + 2, y + 5), (x - 2, y + 5)], 11)
        ligne(a, [(x, y - 3), (x, y + 3)], 13, 0.6)
        ligne(a, [(x, y + 5), (x, y + 8)], 13, 0.7)
    # la comédie et la tragédie, qui volent hors du cadre
    masque(a, 8.2, 42, 0.95, 1, face=1)
    masque(a, 55.8, 36, 0.95, 0, face=1)
    ligne(a, courbe([(9, 49), (7, 52), (10, 55)]), 13, 0.7, face=1)
    ligne(a, courbe([(55, 43), (58, 47), (55, 51)]), 13, 0.7, face=1)
    return a


def oeil_dos(a, x, y):
    """Un oeil visible de dos (le trac caché), qui sait cligner."""
    if Art.paupieres:
        ligne(a, [(x - 2.2, y), (x, y + 1.4), (x + 2.2, y)], 1, 0.6, back=1)
        return
    a.e(x, y, 2.6, 3, 2, back=1, noline=1)
    a.e(x, y + 0.4, 1.6, 2, 1, back=1, noline=1)
    point(a, x - 1, y - 1, 2, back=1)


def masquarade_icone(a):
    a.p([(6, 7), (26, 7), (26, 28), (6, 28)], 3)
    a.p([(3, 27), (29, 27), (31, 31), (1, 31)], 7)
    a.b([(16, 16), (22, 22), (24, 28), (16, 26), (8, 28), (10, 22)], 'A')
    a.b([(9, 10), (16, 8), (23, 10), (22, 17), (16, 22), (10, 17)], 'B')
    for x in (12.8, 19.2):
        a.e(x, 13.5, 1.4, 1.8, 1, noline=1)
    a.p([(12.5, 17), (19.5, 17), (16, 20)], 1)
    a.p([(1, 3), (10, 3), (7, 13), (5, 17), (8, 27), (1, 28)], 'C')
    a.p([(31, 3), (22, 3), (25, 13), (27, 17), (24, 27), (31, 28)], 'C')
    a.p([(1, 1), (31, 1), (31, 5), (26, 7), (21, 5), (16, 7), (11, 5), (6, 7), (1, 5)], 'C')
    a.l([(2, 2), (30, 2)], 0.6, 0.6, 15)
    for x in (4, 28):
        a.e(x, 17, 2, 1.2, 15)


# ================================================================ le vent
BRISE = (
    '#16303a #ffffff '
    '#32747c #5caea0 #a4e2c6 #e6fff0 '  # le vent
    '#9890b0 #ccc4dc #f4f0fa #ffffff '  # le papier et les bulles
    '#a44478 #de7498 #ffb0c0 #ffdee6 '  # le rose
    '#ffe9a0'
)


def bulle(a, x, y, r, **o):
    anneau(a, x, y, r, r, 0.65, 4, **o)
    anneau(a, x, y, r - 1, r - 1, 0.45, 13, de=20, a_=110, **o)
    ligne(a, [(x - r * 0.55, y - r * 0.1), (x - r * 0.35, y - r * 0.5), (x, y - r * 0.6)], 2, 0.6, **o)


# Zéphibulle : un petit vent en tire-bouchon qui jongle avec des bulles ; l'une porte un mot doux, qu'il ne lit
# pas. Presque.
def zephibulle():
    a = Dessin(BRISE, zephibulle_icone)
    # le tourbillon qui lui sert de corps
    a.l(courbe([(26, 31), (37, 38), (39, 47), (29, 52), (17, 49), (17, 42), (26, 40.5)]), 7.5, 0.8, 'A')
    a.l(courbe([(36, 46), (38, 55), (30, 60), (21, 59)]), 4, 0.6, 'A')
    ligne(a, courbe([(31, 36), (38, 42), (36, 48), (28, 50), (22, 47)]), 6, 0.8)
    ligne(a, courbe([(27, 36), (33, 42), (31, 45), (26, 45)]), 4, 0.7)
    for pts in ([(4, 44), (9, 47), (14, 45)], [(7, 54), (13, 56), (19, 54)], [(42, 58), (50, 60), (57, 57)]):
        ligne(a, courbe(pts), 5, 0.8)
    # la houppe décoiffée
    a.l(courbe([(22, 12), (19, 5), (26, 3), (28, 7)]), 3.6, 0.8, 'A')
    a.l(courbe([(27, 12), (33, 4), (40, 6)]), 2.8, 0.6, 'A')
    # la tête, joues gonflées
    a.e(24, 23, 15, 13.5, 'A')
    a.e(12, 28, 5, 4.4, 'A')
    anneau(a, 24, 23, 12, 10.5, 0.6, 6, de=185, a_=250)
    # l'écharpe rose qui claque au vent
    a.p(courbe([(34, 31), (44, 30), (52, 35), (61, 31), (58, 39), (50, 42), (42, 37), (33, 36)], 5), 'C', tex='tissu')
    a.l(courbe([(13, 32), (23, 37), (35, 33)]), 2.8, 2.8, 'C')
    ligne(a, courbe([(14, 32), (23, 36.3), (34, 32.5)]), 14, 0.5)
    ligne(a, courbe([(42, 34), (51, 38.5), (58, 35)]), 11, 0.6)
    # la grande bulle et sa lettre
    a.e(50, 17, 11.5, 11.5, 6)
    a.e(50, 17, 10, 10, 9, noline=1)
    a.p([(42.5, 13), (57, 11), (58.5, 21), (44, 23)], 10)
    ligne(a, [(43, 13.5), (51, 18), (56.8, 11.5)], 7, 0.6)
    ligne(a, [(44, 22.5), (49, 17), (58, 21)], 8, 0.5)
    a.e(51, 17.8, 2.1, 2.1, 13, noline=1)
    bulle(a, 50, 17, 11.5)
    # les autres bulles
    for x, y, r in ((7, 11, 4.5), (41, 3.5, 2.5), (55, 49, 5), (8, 61, 2.4), (46, 51, 2)):
        bulle(a, x, y, r)
    # un oeil fermé sagement... et l'autre qui lorgne
    ligne(a, [(13.5, 22), (17, 19.8), (20.5, 22)], 1, 0.9, face=1)
    oeil(a, 29.5, 21.5, 4.4, iris=4, sens=1)
    ligne(a, [(25, 14.5), (30, 13), (35, 15)], 3, 0.7, face=1)
    a.e(23, 29.5, 2, 2.2, 3, face=1, noline=1)
    a.e(23, 29.8, 1, 1.2, 1, face=1, noline=1)
    joues(a, 22, 27, 9.5, 13)
    # les petits bras qui jonglent
    a.l(courbe([(33, 36), (40, 31), (43, 26)]), 2.0, 1.4, 'A', face=1)
    a.e(43.5, 25, 2.2, 2.2, 'A', face=1)
    # de dos : la spirale du vent et le noeud de l'écharpe
    ligne(
        a,
        courbe([(24, 24), (28, 20), (24, 16), (17, 19), (17, 27), (26, 31), (34, 25), (33, 16), (25, 11)]),
        4,
        1.0,
        back=1,
    )
    a.p([(27, 34), (35, 31), (37, 39), (31, 38), (28, 43)], 'C', back=1)
    a.e(30, 35, 3, 2.8, 'C', back=1)
    return a


def zephibulle_icone(a):
    a.l(courbe([(13, 16), (19, 20), (19, 26), (13, 28), (8, 25), (11, 22)]), 4.2, 0.8, 'A')
    a.l(courbe([(11, 8), (10, 3), (15, 3)]), 2.0, 0.6, 'A')
    a.e(12, 13, 8.5, 8, 'A')
    a.p([(17, 17), (24, 17), (30, 19), (27, 23), (18, 20)], 'C')
    a.l([(6, 18), (12, 21), (18, 18)], 1.6, 1.6, 'C')
    a.l([(6.5, 12), (8.5, 10.8), (10.5, 12)], 0.6, 0.6, 1, noline=1)
    a.e(15.5, 11.8, 2.6, 2.9, 2, noline=1)
    a.e(16, 12, 1.5, 2, 1, noline=1)
    a.e(12, 16, 1, 1.2, 1, noline=1)
    a.e(25, 8, 6.5, 6.5, 'B')
    a.p([(21, 6), (29, 5), (29.5, 11), (21.5, 12)], 10)
    a.l([(21.5, 6.5), (25.5, 9), (28.5, 5.5)], 0.5, 0.5, 7)
    a.e(25.3, 9, 1.1, 1.1, 13, noline=1)


# ================================================================ le Blanc
BLANC = (
    '#22203c #ffffff '
    '#565c86 #7e86ae #b2bad8 #f4f5fd '  # le blanc et ses ombres bleu-gris
    '#35325a #4e5078 #747a9e #a6acc8 '  # le crayon
    '#2e8a5c #d8415c #ff8a8c #ffd2b8 '  # les couleurs du dessin
    '#ffd040'
)


# Omblanc : haut et voûté, net d'un côté, l'autre qui s'en va en traits de gomme ; il serre contre lui un dessin
# d'enfant, tout ce qui reste en couleur. De dos, on voit au travers, et les noms sont barrés.
def omblanc():
    a = Dessin(BLANC, omblanc_icone)
    # le corps : une bosse très haute, la tête portée en avant ; lisse à gauche, en lambeaux à droite
    corps = courbe([(9, 62), (13, 50), (13, 40), (7, 28), (7, 16), (14, 8), (24, 7), (31, 9), (38, 2), (47, 1),
                    (54, 8), (55, 18)], 7) + [
        (62, 22), (53, 26), (52, 31), (60, 35), (49, 39), (48, 43), (57, 47), (47, 49), (49, 53), (61, 59),
        (47, 57), (46, 62), (39, 57), (32, 62), (25, 58), (17, 62)]  # fmt: skip
    a.p(corps, 4)
    # la lumière sur le bord net et sur la bosse, l'ombre sous elle
    a.p(courbe([(9, 62), (13, 50), (13, 40), (7, 28), (7, 16), (14, 8), (24, 7), (15, 12), (11, 20), (11, 28),
                (17, 39), (17, 50), (14, 62)], 5), 5, noline=1)  # fmt: skip
    a.p(courbe([(32, 9), (38, 2), (47, 1), (54, 8), (50, 8), (44, 5), (38, 6), (32, 9)], 5), 5, noline=1)
    a.p(courbe([(43, 8), (50, 14), (50, 26), (44, 38), (47, 52), (44, 59), (38, 55), (40, 40), (43, 26), (43, 8)], 5),
        3, noline=1)  # fmt: skip
    ligne(a, courbe([(33, 10), (41, 7), (48, 11), (51, 20)]), 3, 0.7)  # les plis de la bosse
    ligne(a, courbe([(40, 11), (45, 14), (46, 22)]), 5, 0.6)
    for k in range(4):  # hachures au crayon
        ligne(a, [(48 + k * 0.4, 27 + k * 3), (45 + k * 0.4, 30 + k * 3)], 8, 0.5, face=1)
        ligne(a, [(17 + k * 2.6, 58), (19 + k * 2.6, 55)], 3, 0.5, face=1)
    # les traits de gomme qui s'envolent : il s'efface par là
    for x0, x1, y, c in ((55, 61, 14, 4), (56, 62, 30, 5), (52, 57, 42, 4), (54, 62, 52, 5), (57, 62, 6, 3)):
        a.l([(x0, y), (x1, y - 1.5)], 1.2, 0.5, c, noline=1)
    for x, y in ((60, 11), (60, 26), (59, 41), (62, 47), (59, 3)):
        a.p([(x - 1.3, y), (x, y - 1.3), (x + 1.3, y), (x, y + 1.3)], 4, noline=1)
    # le visage : un creux d'ombre, et dedans une figure claire, toute simple
    a.e(24, 24, 15, 15.5, 3, face=1, noline=1)
    a.e(23, 23.5, 13, 13, 6, face=1, noline=1)
    a.p(courbe([(30, 12), (36, 19), (36, 29), (30, 35), (33, 27), (33, 20), (30, 12)], 5), 5, face=1, noline=1)
    for x, s_ in ((17.5, -1), (29.5, 1)):
        oeil(a, x, 24, 3.2, fond=6)
        # le sourcil relevé vers le milieu : la peine
        ligne(a, [(x + s_ * 4.3, 19), (x - s_ * 2.3, 16)], 1, 0.8, face=1)
    ligne(a, [(21, 32.5), (23.5, 31.2), (26, 32.5)], 1, 0.7, face=1)
    a.e(32, 29.5, 1.5, 2.1, 4, face=1, noline=1)  # la larme
    point(a, 31.3, 28.5, 2, face=1)
    # le dessin d'enfant : une maison, une fleur, un soleil
    feuille = [(16, 38), (40, 36), (42, 54), (18, 56)]
    a.p([(14.5, 36.5), (41.5, 34.5), (43.8, 55.5), (16.8, 57.8)], 1, face=1)
    a.p(feuille, 2, face=1)
    a.p([(19, 47), (24, 42), (29, 47)], 12, face=1)
    a.p([(20.5, 47), (27.5, 47), (27.5, 53), (20.5, 53)], 13, face=1)
    a.p([(23, 49), (25.5, 49), (25.5, 53), (23, 53)], 12, face=1)
    ligne(a, [(34.5, 53), (34.5, 46)], 11, 0.9, face=1)
    a.e(32.3, 50, 2, 1, 11, rot=30, noline=1, face=1)
    for dx, dy in ((-2.3, 0), (2.3, 0), (0, -2.3), (0, 2.3)):
        a.e(34.5 + dx, 45 + dy, 1.8, 1.8, 12, noline=1, face=1)
    a.e(34.5, 45, 1.5, 1.5, 15, noline=1, face=1)
    a.e(36.5, 39.5, 2.4, 2.4, 15, noline=1, face=1)
    ligne(a, [(18, 54.5), (40, 53)], 11, 0.7, face=1)
    # les deux bras qui le serrent, les petites mains posées sur les bords
    for pts, mx, s_ in (
        ([(12, 34), (8, 43), (10, 49), (15, 49)], 16, 1),
        ([(46, 26), (49, 38), (47, 46), (43, 46)], 42, -1),
    ):
        q = courbe(pts)
        my = pts[-1][1]
        a.l(q, 4.0, 3.0, 1, noline=1, face=1)
        a.l(q, 3.0, 2.0, 5, noline=1, face=1)
        a.e(mx - s_ * 0.5, my, 3.2, 3.8, 1, noline=1, face=1)
        a.e(mx - s_ * 0.5, my, 2.3, 2.9, 6, noline=1, face=1)
        for d in (-2, 1):  # les doigts
            ligne(a, [(mx - s_ * 0.5, my + d), (mx + s_ * 2, my + d)], 4, 0.5, face=1)
        a.e(mx + s_ * 1.5, my - 3.3, 1.6, 1.3, 6, face=1, noline=1)  # le pouce
    # les miettes de gomme
    for x, y, c in ((6, 61, 4), (55, 62, 3), (60, 34, 13), (52, 60, 5)):
        a.e(x, y, 1.5, 1.0, c, rot=x * 7)
    # de dos : un trou net par où l'on voit le décor, et tout autour les noms qu'on a barrés
    a.e(29, 27, 9.6, 10.6, 3, back=1, noline=1)
    a.e(29, 27, 8.4, 9.4, 1, back=1, noline=1)
    a.e(29, 27, 7.2, 8.2, 0, back=1, noline=1)
    for x, y in ((37.5, 20), (39.5, 30), (19, 34)):  # le bord s'effrite
        a.p([(x - 1.3, y), (x, y - 1.3), (x + 1.3, y), (x, y + 1.3)], 3, back=1, noline=1)
    # des noms tracés à la craie, en grand, puis barrés ; le troisième est déjà presque gommé
    lettres = {
        'L': [[(0, 0), (0, 1), (1, 1)]],
        'É': [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, 0.5), (0.7, 0.5)], [(0.4, -0.25), (0.8, -0.45)]],
        'A': [[(0, 1), (0.5, 0), (1, 1)], [(0.25, 0.6), (0.75, 0.6)]],
        'N': [[(0, 1), (0, 0), (1, 1), (1, 0)]],
        'O': [[(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]],
    }  # fmt: skip
    for x, y, nom, larg, haut in ((21, 40, 'LÉO', 4.8, 7), (23.5, 8.5, 'ANA', 3.6, 5.5)):
        for k, lettre in enumerate(nom):
            for trait in lettres[lettre]:
                # x est compté de dos : la vue est en miroir
                ligne(a, [(64 - x - k * (larg + 2.4) - u * larg, y + v * haut) for u, v in trait], 2, 0.6, back=1)
        ligne(a, [(66.5 - x, y + haut * 0.75), (64 - x - 3 * (larg + 2.4), y + haut * 0.25)], 1, 0.5, back=1)
    tirets(a, [(20, 49), (20, 45), (17, 45)], 6, 0.5, 2, 2, back=1)  # un quatrième, qu'on ne lira plus
    return a


def omblanc_icone(a):
    a.p(courbe([(5, 31), (7, 23), (3, 14), (6, 6), (12, 4), (17, 5), (21, 1), (26, 3), (27, 10)], 5)
        + [(31, 12), (26, 15), (31, 19), (25, 22), (30, 28), (23, 28), (21, 31), (16, 28), (10, 31)], 4)  # fmt: skip
    a.e(13.5, 10.5, 8, 8, 3, noline=1)
    a.e(13, 10.5, 6.8, 6.8, 6, noline=1)
    for x in (10, 16):
        a.e(x, 11, 1.4, 1.9, 1, noline=1)
    a.l([(8, 8), (11, 6.8)], 0.6, 0.6, 1, noline=1).l([(15, 6.8), (18, 8)], 0.6, 0.6, 1, noline=1)
    a.l([(11.5, 15), (13, 14.3), (14.5, 15)], 0.6, 0.6, 1, noline=1)
    a.p([(8, 19), (21, 18), (22, 28), (9, 29)], 2)
    a.p([(10, 24), (13, 21), (16, 24)], 12, noline=1)
    a.p([(11, 24), (15, 24), (15, 27), (11, 27)], 13, noline=1)
    a.e(18.5, 22.5, 1.8, 1.8, 15, noline=1)
    for x in (7, 22):
        a.e(x, 24, 2, 2, 6)


ARTS = {
    'Feuillard': feuillard,
    'Grimoirin': grimoirin,
    'Encyclopage': encyclopage,
    'Théiron': theiron,
    'Samovaste': samovaste,
    'Clochin': clochin,
    'Carillourd': carillourd,
    'Parapluch': parapluch,
    'Averseau': averseau,
    'Bougivre': bougivre,
    'Vaporin': vaporin,
    'Nébulon': nebulon,
    'Cumulonimbe': cumulonimbe,
    'Mirageau': mirageau,
    'Oasilence': oasilence,
    'Spectaclou': spectaclou,
    'Masquarade': masquarade,
    'Zéphibulle': zephibulle,
    'Omblanc': omblanc,
}
