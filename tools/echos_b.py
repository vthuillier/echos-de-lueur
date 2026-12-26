"""Les quadrupèdes : vingt et un Échos, et pas deux fois le même corps."""

from atelier import *


def D(couleurs, tex=None, icone=None):
    return Dessin(couleurs, icone=icone, tex=tex)


def plat(a, pts, c, **o):
    """un aplat sans contour"""
    a.p(pts, c, noline=1, **o)


def trait(a, pts, c, w=0.6, w1=None, **o):
    a.l(pts, w, w if w1 is None else w1, c, noline=1, **o)


def feuille(a, x, y, long, ang, large=None, c='B', nerf=True, **o):
    """une feuille qui part de (x, y) dans la direction ang (en degrés)"""
    r = math.radians(ang)
    u, v = math.cos(r), math.sin(r)
    w = large or long * 0.36
    bout = (x + u * long, y + v * long)
    a.p(courbe([(x, y), (x + u * long * 0.45 - v * w, y + v * long * 0.45 + u * w), bout,
                (x + u * long * 0.45 + v * w, y + v * long * 0.45 - u * w), (x, y)]), c, **o)  # fmt: skip
    if nerf:
        sombre = {'A': 3, 'B': 7, 'C': 11}.get(c, 1)
        trait(a, [(x, y), (x + u * long * 0.8, y + v * long * 0.8)], sombre, 0.4, **o)


def coccinelle(a, x, y, **o):
    a.e(x, y, 2.2, 1.9, 15, **o)
    a.e(x - 1.8, y + 0.2, 1.1, 1.3, 1, noline=1, **o)
    point(a, x - 0.3, y - 0.9, 1, **o)
    point(a, x + 0.4, y + 0.3, 1, **o)


# ---------------------------------------------------------------- Brindouille, Broussaille, Sylvabri
ECORCE = '#2a1a1c #ffffff #4a2c26 #714732 #a9764a #d09c64 #8a6a50 #c0a074 #f0ddb0 #fff4d6 #1f4a34 #35784a #5dae5b #b4e06c #e8463c'


# Brindouille : un faon de brindilles sur des échasses, au tout premier pas, une coccinelle sur son bourgeon.
def brindouille():
    a = D(ECORCE, 'ecorce')
    # les pattes du fond
    a.l([(33, 44), (37, 51), (35, 60)], 1.7, 1.2, 3)
    a.l([(45, 42), (50, 50), (55, 58)], 1.7, 1.2, 3)
    # le corps : un bout de branche, coupé net à l'arrière (on voit ses cernes)
    a.l([(24, 40), (47, 37)], 6.2, 5.8, 'A')
    a.e(48.5, 37, 4.3, 5.8, 'B', rot=-8, face=1, tex='lisse')
    anneau(a, 48.6, 37, 2.6, 3.8, 0.45, 7, face=1)
    anneau(a, 48.6, 37, 0.9, 1.6, 0.4, 7, face=1)
    # la brindille-queue, avec sa feuille
    a.l([(47, 34), (52, 27), (51, 22)], 1.3, 0.7, 'A')
    a.l([(51, 28), (55, 26)], 0.8, 0.5, 4)
    feuille(a, 51, 23, 9, -55, c='C')
    # les pattes de devant : raides, écartées, noueuses
    a.l([(25, 43), (20, 50), (14, 57)], 2.0, 1.4, 'A')
    a.e(20, 50, 2.3, 2.1, 'A')
    a.l([(30, 44), (29, 52), (30, 60)], 2.0, 1.5, 'A')
    a.e(29.2, 52, 2.3, 2.1, 'A')
    for x, y in ((12.8, 58.5), (30, 60.5)):
        a.e(x, y, 2.8, 1.7, 'C', tex='lisse')
    a.e(35, 60, 2.2, 1.4, 11)
    a.e(55, 58.5, 2.2, 1.4, 11)
    # le pansement du premier faux pas
    a.l([(27.6, 55.2), (31.4, 54.4)], 1.3, 1.3, 9)
    point(a, 29, 54.3, 15)
    # le cou et la grosse tête, penchée de curiosité
    a.l([(26, 39), (23, 30)], 4.2, 3.6, 'A')
    feuille(a, 12, 17, 11, 195, 3.6, c='A', nerf=False)
    feuille(a, 31, 16, 11, -22, 3.6, c='A', nerf=False)
    feuille(a, 13, 17, 8, 195, 1.7, c=9, nerf=False, noline=1)
    feuille(a, 30, 16, 8, -22, 1.7, c=9, nerf=False, noline=1)
    a.b([(11, 19), (16, 12), (27, 12), (33, 19), (31, 28), (22, 33), (13, 29)], 'A', tex='lisse')
    a.b([(15, 26), (22, 23), (29, 25), (28, 30), (22, 32), (17, 30)], 'B', tex='lisse', face=1, noline=1)
    trait(a, [(20, 13), (19, 17)], 4, face=1)
    trait(a, [(23, 13), (23, 16)], 4, face=1)
    yeux(a, 22, 22, 6, 2.7)
    a.e(22, 26.8, 1.8, 1.3, 1, face=1)
    trait(a, [(19.5, 29), (21, 30), (22, 29), (23, 30), (24.5, 29)], 1, 0.5, face=1)
    a.e(24, 30.8, 1.2, 1.4, 15, face=1, noline=1)  # la langue : il se concentre
    plat(a, [(13.5, 26), (16, 26), (15.5, 27.5), (13.5, 27.5)], 15, face=1)
    plat(a, [(28, 26), (30.5, 26), (30.5, 27.5), (28.5, 27.5)], 15, face=1)
    # le bourgeon sur la tête, et son amie
    trait(a, [(22, 13), (21, 7), (23, 4)], 3, 1.1, 0.7)
    feuille(a, 21.5, 8, 9, 205, c='C')
    feuille(a, 22, 6, 8, -35, c='C')
    coccinelle(a, 28, 2.8)
    # de dos : les noeuds du bois et la ligne du dos
    a.b([(14, 18), (22, 14), (30, 18), (28, 27), (16, 27)], 'A', back=1)
    trait(a, [(22, 15), (23, 28), (28, 35), (44, 34)], 3, 0.8, back=1)
    for x, y in ((31, 40), (40, 38)):
        anneau(a, x, y, 2.6, 1.8, 0.5, 3, back=1)
    feuille(a, 36, 33, 7, -100, c='C', back=1)
    return a


# Broussaille : un buisson qui fait la révérence pour jouer, croupe en l'air ; des pousses naissent sous ses pas.
def broussaille():
    a = D(ECORCE, 'ecorce')
    # les pattes arrière, debout
    a.l([(44, 34), (49, 45), (46, 58)], 3.4, 2.2, 3)
    a.e(46, 59, 3.6, 2.2, 11)
    # la grosse broussaille
    for x, y, L, g in ((44, 24, 17, -100), (49, 25, 16, -62), (52, 30, 12, -22), (52, 36, 10, 12), (38, 24, 15, -128),
                       (32, 28, 13, -152)):  # fmt: skip
        feuille(a, x, y, L, g, L * 0.32, c='C')
    a.b([(27, 34), (32, 23), (44, 17), (55, 24), (57, 36), (49, 43), (36, 43)], 'C', tex='feuille')
    for x, y, g in ((35, 30, 200), (43, 24, 230), (51, 30, -40), (47, 36, 20), (38, 38, 160), (44, 31, -100), (32, 36, 180)):
        feuille(a, x, y, 7, g, c='C')
    for x, y in ((41, 21), (53, 34), (36, 34)):
        a.e(x, y, 1.6, 1.6, 15)
        point(a, x - 0.8, y - 0.8, 2)
    # la patte arrière de devant
    a.l([(48, 38), (56, 47), (52, 58)], 3.8, 2.4, 'A')
    a.e(52, 59.3, 4.2, 2.4, 'A', tex='lisse')
    # le torse plonge vers le sol
    a.p([(30, 29), (43, 36), (37, 48), (21, 53), (15, 44)], 'A')
    a.p([(17, 46), (29, 47), (35, 45), (26, 53), (20, 53)], 'B', tex='lisse', noline=1)
    # les pattes de devant couchées, à plat
    a.l([(30, 50), (22, 56), (13, 58)], 3.2, 2.6, 3)
    a.l([(24, 50), (15, 57), (6, 60)], 3.4, 3.0, 'A')
    a.e(6.5, 59.5, 4, 2.6, 'A', tex='lisse')
    a.e(13.5, 58, 3.2, 2.3, 4)
    for x in (4.5, 7, 9.5):
        trait(a, [(x, 60), (x, 62)], 1, 0.45)
    # la tête, au ras du sol, la truffe en avant
    a.p([(12, 34), (3, 27), (15, 29)], 'A')
    a.p([(29, 31), (39, 25), (36, 37)], 'A')
    plat(a, [(6, 29), (13, 31), (11, 34)], 9)
    plat(a, [(36, 28), (31, 32), (35, 35)], 9)
    a.b([(9, 38), (14, 30), (27, 30), (34, 39), (30, 47), (20, 52), (12, 47)], 'A', tex='lisse')
    a.b([(13, 45), (20, 41), (27, 45), (25, 50), (20, 52), (15, 49)], 'B', tex='lisse', face=1, noline=1)
    yeux(a, 20.5, 39, 6, 2.6)
    a.e(20, 45, 2.2, 1.6, 1, face=1)
    point(a, 19, 44, 2, face=1)
    a.p([(16, 47.5), (25, 47.5), (23, 51), (18, 51)], 1, face=1, noline=1)
    a.e(20.5, 50.5, 2.4, 1.8, 15, face=1, noline=1)
    # la frange de feuilles qui lui tombe dans les yeux, et les deux pousses
    for x, y, L, g in ((21, 29, 10, 112), (22, 29, 9, 75), (20, 30, 9, 155), (24, 30, 10, 28)):
        feuille(a, x, y, L, g, c='C')
    trait(a, [(22, 30), (21, 22), (17, 19)], 3, 1.0, 0.6)
    feuille(a, 17, 19, 7, 190, c='C')
    feuille(a, 18, 20, 8, -70, c='C')
    coccinelle(a, 24, 22)
    # le sentier de pousses derrière lui
    for x, y, h in ((61, 61, 7), (58.5, 63, 3.5), (37, 62, 4.5)):
        trait(a, [(x, y), (x, y - h)], 12, 0.7)
        feuille(a, x, y - h, 4.5, -150, 2, c='C', nerf=False)
        feuille(a, x, y - h, 4.5, -30, 2, c='C', nerf=False)
    # de dos : la nuque, et la queue en plumeau de brindilles
    a.b([(12, 35), (20, 30), (31, 35), (28, 44), (16, 45)], 'A', back=1)
    trait(a, [(21, 32), (27, 42)], 3, 0.8, back=1)
    a.l([(46, 36), (52, 30), (51, 23)], 2.2, 1.0, 'A', back=1)
    for g in (-150, -90, -35):
        feuille(a, 51, 24, 9, g, c='C', back=1)
    for x, y in ((38, 27), (45, 40), (54, 41)):
        a.e(x, y, 1.6, 1.6, 15, back=1)
    return a


# Sylvabri : un abri à quatre troncs ; sous ses bois, à l'ombre de sa barbe de mousse, quelqu'un dort au sec.
def sylvabri():
    a = D(ECORCE, 'ecorce', icone=sylvabri_icone)
    # les troncs du fond
    for x in (41, 55):
        a.p([(x - 3, 34), (x + 3, 34), (x + 2.5, 55), (x + 4.5, 59), (x - 4.5, 59), (x - 2.5, 55)], 3)
    # le corps : la voûte
    a.b([(14, 34), (24, 28), (48, 28), (61, 34), (60, 43), (48, 42), (36, 39), (20, 43)], 'A')
    plat(a, [(20, 40), (36, 37), (58, 40), (57, 43), (36, 40), (21, 43)], 3)
    for x, y in ((48, 32), (55, 36), (42, 35)):
        a.e(x, y, 3.2, 2, 'C', tex='feuille', noline=1)
    # la queue : une branche feuillue
    a.l([(58, 34), (62, 26)], 1.8, 1, 'A')
    feuille(a, 61, 28, 9, -110, c='C')
    # les troncs de devant, écartés comme des piliers, avec leurs racines
    for x, s in ((13, -1), (48, 1)):
        a.p([(x - 4, 36), (x + 4.5, 36), (x + 3.5, 54), (x + 7, 61), (x + 2, 60), (x, 62), (x - 2, 60), (x - 7, 61),
             (x - 3.5, 54)], 'A')  # fmt: skip
        trait(a, [(x - 1, 42), (x - 1, 55)], 3, 0.6)
        a.e(x + s * 2, 45, 1.3, 1.8, 3)
        a.e(x - s, 57, 3, 1.6, 'C', noline=1)
    # un champignon sur le pilier
    a.p([(50, 50), (57, 50), (55, 47.5), (52, 47.5)], 15)
    trait(a, [(53.5, 50), (53.5, 52)], 9, 1)
    point(a, 52.5, 48, 2)
    # la voûte de feuillage, portée par les bois
    for s in (-1, 1):
        X = lambda u: 30 + s * u
        a.l([(X(6), 19), (X(13), 15), (X(19), 9), (X(20), 5)], 2.2, 1.0, 'A')
        a.l([(X(13), 15), (X(22), 16), (X(27), 13)], 1.6, 0.8, 'A')
    for x, y, rx, ry in ((8, 13, 7, 6), (17, 7, 9, 6.5), (31, 5, 9, 5), (45, 7, 10, 6.5), (55, 13, 7.5, 6)):
        a.e(x, y, rx, ry, 'C', tex='feuille')
    for x, y, g in ((2, 14, 130), (7, 18, 100), (16, 12, 80), (23, 8, 100), (39, 9, 70), (47, 12, 95), (58, 17, 65),
                    (61, 12, 30), (12, 4, 225), (50, 3, -45)):  # fmt: skip
        feuille(a, x, y, 7, g, c='C')
    for x, y in ((10, 10), (20, 4), (47, 6), (56, 12)):
        for dx, dy in ((0, -1.6), (1.6, 0), (0, 1.6), (-1.6, 0)):
            a.e(x + dx, y + dy, 1.2, 1.2, 9, noline=1)
        point(a, x - 0.5, y - 0.5, 15)
    # la pluie, au-dehors
    for x, y in ((2, 27), (5, 37), (1, 48), (61, 49), (63, 56), (4, 56)):
        trait(a, [(x, y), (x - 1, y + 4)], 2, 0.5)
    # la tête, basse et paisible, et sa barbe de mousse
    a.b([(16, 22), (8, 19), (10, 25), (20, 28)], 'A')
    a.b([(44, 22), (52, 19), (50, 25), (40, 28)], 'A')
    plat(a, [(11, 21), (18, 24), (13, 25)], 9)
    plat(a, [(49, 21), (42, 24), (47, 25)], 9)
    a.b([(18, 20), (24, 15), (36, 15), (42, 20), (40, 30), (35, 38), (25, 38), (20, 30)], 'A', tex='lisse')
    a.b([(24, 29), (30, 26), (36, 29), (35, 36), (30, 39), (25, 36)], 'B', tex='lisse', face=1)
    trait(a, [(30, 17), (30, 26)], 6, 1.2, face=1)
    feuille(a, 30, 19, 7, -90, c='C', face=1)
    for x in (23.5, 36.5):
        trait(a, [(x - 3.4, 22), (x + 3.4, 22)], 3, 0.8, face=1)
    yeux(a, 30, 25.5, 7, 2.4)
    for x, s in ((23, 1), (37, -1)):  # les paupières lourdes
        plat(a, [(x - 4, 22), (x + 4, 22), (x + 4, 24.4 - s * 0.6), (x - 4, 24.4 + s * 0.6)], 4, face=1)
        trait(a, [(x - 3.6, 24.2 + s * 0.6), (x + 3.6, 24.2 - s * 0.6)], 1, 0.6, face=1)
    a.p([(26.5, 31), (33.5, 31), (30, 34.5)], 1, face=1)
    point(a, 28.5, 31.5, 2, face=1)
    for x, y, L, g in ((25, 36, 8, 115), (35, 36, 8, 65), (28, 37, 8, 98)):
        feuille(a, x, y, L, g, c='C')
    # le protégé : un petit rond blanc qui dort au sec, roulé contre une racine, un bonnet de feuille sur la tête
    plat(a, [(19, 61.5), (43, 61.5), (38, 63.5), (24, 63.5)], 3)
    a.e(31, 55.5, 8, 7, 10, face=1)
    a.e(31, 56.5, 7, 5.6, 2, face=1, noline=1)
    a.e(31, 55.5, 8, 7, 'B', back=1)
    for s in (-1, 1):
        trait(a, [(31 + s * 4.8, 55.5), (31 + s * 3.2, 57), (31 + s * 1.6, 55.5)], 1, 0.65, face=1)
        point(a, 31 + s * 5 - 0.5, 58, 15, face=1)
    a.e(31, 59.5, 1.2, 0.9, 1, face=1, noline=1)
    feuille(a, 23, 50.5, 17, -4, 5, c='C')
    trait(a, [(39.5, 49.5), (42, 46)], 12, 0.7)
    # de dos : le faîte du toit et le nid
    a.b([(17, 20), (30, 15), (43, 20), (40, 32), (20, 32)], 'A', back=1)
    trait(a, [(30, 17), (30, 40)], 3, 1.4, back=1)
    for y in (24, 31, 38):
        feuille(a, 30, y, 8, -30, c='C', back=1)
        feuille(a, 30, y, 8, 210, c='C', back=1)
    a.e(46, 30, 6.5, 3.6, 'A', back=1, tex='bois')
    for x in (43.5, 48):
        a.e(x, 27.5, 2.2, 2.7, 10, back=1)
    trait(a, [(40, 30), (52, 30)], 7, 0.7, back=1)
    return a


def sylvabri_icone(a):
    for x, y, rx, ry in ((5, 7, 4.5, 4), (11, 4, 5, 4), (21, 4, 5, 4), (27, 7, 4.5, 4), (16, 3, 4, 3)):
        a.e(x, y, rx, ry, 'C')
    for x in (7, 24):
        a.p([(x - 2.5, 17), (x + 2.5, 17), (x + 2, 27), (x + 3.5, 31), (x - 3.5, 31), (x - 2, 27)], 'A')
    a.b([(6, 16), (11, 13), (22, 13), (27, 17), (20, 20), (10, 20)], 'A')
    a.b([(9, 10), (16, 7), (23, 10), (21, 18), (16, 22), (11, 18)], 'A')
    a.e(16, 18.5, 3.6, 3, 'B', noline=1)
    for x in (12.5, 19.5):
        trait(a, [(x - 1.5, 14), (x + 1.5, 14)], 1, 0.7)
    point(a, 15.5, 17, 1)
    a.e(16, 27.5, 3.5, 3, 9)
    a.p([(11, 25), (16, 22), (21, 25)], 'C')
    point(a, 14.3, 27, 1)
    point(a, 17, 27, 1)
    point(a, 8, 3, 9)
    point(a, 24, 4, 9)


# ---------------------------------------------------------------- Fumignon, Brumeloup, Loubrouillard
BRUME = '#161a30 #ffffff #434c74 #66719c #8b97b8 #b9c6dc #8a98c2 #bac6e2 #e2e9f6 #fbfdff #252a46 #363d60 #4b5274 #737da4 #8ff2e0'


def bouffees(a, boules, c='B', **o):
    """un banc de brume : des boules, puis leurs ventres fondus ensemble"""
    for x, y, r in boules:
        a.e(x, y, r, r * 0.86, c, **o)


# Fumignon : un museau qui sort d'un petit banc de brume ; le bout de queue ressort bien plus loin. Il flaire un feu follet.
def fumignon():
    a = D(BRUME, 'poil')
    # la queue, ailleurs, toute seule, au bout de sa propre petite nappe
    a.l(courbe([(54, 53), (59, 46), (56, 38), (57, 31), (61, 29)]), 3.6, 1.8, 'A')
    a.l(courbe([(57, 34), (57.5, 31), (61, 29.5)]), 2.0, 1.4, 'B', noline=1)
    bouffees(a, ((53, 54, 6), (58, 57, 4.5)), tex='lisse')
    # la tête, curieuse, tendue de trois quarts
    a.p([(17, 31), (9, 9), (28, 23)], 'A')
    a.p([(31, 24), (46, 12), (44, 34)], 'A')
    plat(a, [(16, 27), (12, 15), (23, 23)], 13)
    plat(a, [(35, 24), (43, 18), (42, 30)], 13)
    a.b([(14, 34), (19, 23), (32, 20), (43, 28), (45, 42), (36, 51), (22, 50), (14, 43)], 'A')
    # le long museau, en avant, la truffe en l'air
    a.b([(5, 40), (10, 35), (22, 34), (30, 42), (27, 50), (16, 50), (8, 47)], 'B', face=1, tex='lisse')
    a.b([(4, 39), (9, 35), (14, 37), (12, 42), (6, 43)], 'C', face=1, tex='lisse')
    point(a, 6, 37, 2, face=1)
    point(a, 7, 37, 2, face=1)
    trait(a, [(10, 42.5), (12, 46), (21, 45)], 1, 0.6, face=1)
    for x, y in ((16, 41), (19, 42.5), (16.5, 43.5)):
        point(a, x, y, 5, face=1)
    oeil(a, 21.5, 30, 3.1, sens=-1, iris=15)
    oeil(a, 35, 32, 3.5, sens=-1, iris=15)
    trait(a, [(27, 22), (28.5, 29)], 6, 1.0, face=1)
    # la brume : il n'a pas fini d'arriver
    bouffees(a, ((11, 55, 7), (44, 53, 9), (53, 57, 6.5), (22, 58, 7), (34, 57, 8.5)), tex='lisse')
    a.e(32, 59, 23, 4.5, 'B', tex='lisse', noline=1)
    for x, y, r in ((34, 55, 4.5), (45, 52, 4), (11, 54, 3)):
        anneau(a, x, y, r, r * 0.8, 0.5, 8, de=190, a_=350)
    trait(a, courbe([(17, 60), (23, 62), (28, 59.5), (26, 58)]), 8, 0.6)
    trait(a, courbe([(40, 61), (47, 59), (52, 61)]), 8, 0.6)
    # les deux pattes posées sur le bord du nuage
    for x in (30, 42):
        a.e(x, 52, 4.6, 3.4, 'A', face=1)
        for d in (-1.6, 1.4):
            trait(a, [(x + d, 52.5), (x + d, 55)], 1, 0.45, face=1)
    # le feu follet qu'il flaire, et les volutes
    a.e(5, 27, 3.6, 3.6, 15)
    a.p([(2.5, 25), (4, 19), (7.5, 24)], 15)
    a.e(4.5, 27.5, 1.6, 1.8, 2, noline=1)
    trait(a, courbe([(8, 33), (4, 37), (5, 41)]), 9, 0.7)
    trait(a, courbe([(45, 17), (52, 10), (48, 7), (46, 10)]), 9, 0.9, 0.4)
    # de dos : la nuque, l'épi et le dos qui s'efface
    a.b([(19, 33), (32, 26), (46, 34), (43, 48), (22, 48)], 'A', back=1)
    for x, y in ((32, 30), (29, 37), (36, 40)):
        a.p([(x - 3, y), (x + 1, y - 5), (x + 2, y + 1), (x, y + 4)], 'C', back=1)
    bouffees(a, ((24, 49, 7), (34, 46, 7), (43, 49, 7)), back=1, tex='lisse')
    anneau(a, 34, 47, 3.5, 3, 0.55, 8, de=190, a_=440, back=1)
    return a


# Brumeloup : assis de profil, le menton au ciel et la gueule fermée ; c'est la brume qui monte hurler à sa place.
def brumeloup():
    a = D(BRUME, 'poil')
    # la queue en écharpe de brume, derrière
    a.l(courbe([(44, 54), (56, 54), (61, 45), (56, 40), (53, 44)]), 6, 1.2, 'B', tex='lisse')
    trait(a, courbe([(47, 55), (56, 53), (59, 46), (56, 43)]), 8, 0.7)
    # la patte avant du fond
    a.l([(29, 40), (30, 59)], 2.6, 1.8, 3)
    a.e(29, 59.5, 3.4, 2, 11)
    # le corps : long dos droit, hanche repliée
    a.b([(21, 27), (34, 27), (41, 38), (50, 47), (50, 58), (38, 60), (30, 48), (21, 40)], 'A')
    a.e(42, 50, 9, 9, 'A')
    anneau(a, 42, 50, 8, 8, 0.7, 4, de=150, a_=300)
    a.l([(45, 56), (33, 60)], 3.2, 2.4, 'A')
    a.e(33, 60, 3.8, 2.2, 'C', tex='lisse')
    # la patte avant, droite comme un i
    a.l([(23, 38), (21, 50), (21, 59)], 3.8, 2.2, 'A')
    a.e(19.5, 59.8, 4.2, 2.4, 'A', tex='lisse')
    for x in (17.5, 20):
        trait(a, [(x, 60.5), (x, 62.5)], 1, 0.45)
    # la tête renversée : le cou monte, le museau pointe en haut à gauche
    a.l([(27, 34), (27, 22)], 8, 6.5, 'A')
    a.p([(33, 16), (50, 14), (37, 27)], 'A')  # l'oreille couchée
    plat(a, [(36, 19), (45, 17), (37, 23)], 13)
    a.p([(28, 13), (40, 5), (35, 20)], 'A')
    plat(a, [(31, 13), (36.5, 9), (33, 17)], 13)
    a.b([(18, 17), (26, 12), (35, 16), (36, 26), (27, 30), (19, 27)], 'A')
    a.p([(23, 15), (7, 7), (5, 11), (9, 15), (19, 26), (25, 24)], 'A')
    a.p([(9, 15), (19, 26), (26, 27), (24, 20)], 'B', tex='lisse')
    a.e(6.5, 8.5, 2.8, 2.4, 1)
    point(a, 5.5, 7, 2)
    trait(a, [(9, 13), (15, 18), (20, 21), (23, 20.5)], 1, 0.6, face=1)
    # l'oeil mi-clos
    if Art.paupieres:
        trait(a, [(21, 17), (24.5, 19), (28, 17)], 1, 0.8, face=1)
    else:
        a.p([(20.5, 17.5), (24, 15.5), (29, 17), (25, 20)], 2, face=1)
        a.e(24.5, 17.8, 2.0, 1.9, 15, face=1, noline=1)
        a.e(24, 17.8, 0.9, 1.5, 1, face=1, noline=1)
        trait(a, [(20, 17), (24, 15.3), (29.5, 17)], 1, 0.9, face=1)
    trait(a, [(21, 13.5), (28, 12.5)], 3, 0.8, face=1)
    # le jabot de brume
    a.b([(19, 29), (28, 32), (35, 28), (33, 36), (36, 39), (29, 39), (28, 46), (24, 40), (18, 42), (21, 36), (17, 33)], 'B', tex='lisse')
    trait(a, [(23, 33), (25, 39)], 8, 0.7)
    trait(a, [(30, 33), (30, 37)], 8, 0.7)
    # les balafres de givre sur la hanche
    for x in (40, 43, 46):
        trait(a, [(x, 44), (x - 3, 50)], 5, 0.6)
    # le hurlement : une spirale de brume qui sort de sa truffe
    v = courbe([(5, 6), (3, 3), (9, 1.5), (19, 3), (24, 6)], 8)
    a.l(v, 0.6, 1.5, 'B', tex='lisse')
    a.l(courbe([(44, 8), (52, 2), (60, 5), (60, 13), (53, 15), (50, 10), (54, 8), (56, 10)]), 2.6, 0.6, 'B', tex='lisse')
    a.l(courbe([(24, 6), (33, 1.5), (44, 8)]), 1.5, 2.4, 'B', tex='lisse')
    astre(a, 49, 25, 3, 15)
    astre(a, 59, 24, 1.8, 2)
    astre(a, 8, 27, 2.2, 15)
    # les volutes aux pieds
    bouffees(a, ((11, 60, 4.5), (55, 59, 5.5), (48, 61, 4)), tex='lisse')
    # de dos : l'échine sombre
    trait(a, courbe([(29, 14), (31, 26), (37, 38), (45, 46), (48, 56)]), 4, 1.2, back=1)
    for x, y in ((31, 22), (34, 31), (40, 40), (46, 49)):
        a.p([(x, y - 3), (x + 6, y - 2), (x + 2, y + 2)], 'B', back=1, tex='lisse')
    bouffees(a, ((43, 44, 4.5), (46, 53, 4)), back=1, tex='lisse')
    return a


# Loubrouillard : un grand guide aux épaules de nuages qui finit en brouillard, une lanterne à la gueule pour les égarés.
def loubrouillard():
    a = D(BRUME, 'poil', icone=loubrouillard_icone)
    # le corps qui se défait en trois longues vagues
    a.l(courbe([(36, 36), (48, 30), (58, 34), (62, 26), (57, 22), (54, 26)]), 8, 1.0, 'B', tex='lisse')
    a.l(courbe([(36, 44), (50, 44), (57, 50), (63, 44)]), 8.5, 0.8, 'B', tex='lisse')
    a.l(courbe([(34, 50), (46, 58), (56, 61), (62, 56), (58, 54)]), 6, 0.7, 'B', tex='lisse')
    trait(a, courbe([(42, 33), (52, 31), (58, 35), (61, 29)]), 8, 0.8)
    trait(a, courbe([(42, 46), (52, 45), (58, 49)]), 8, 0.8)
    trait(a, courbe([(40, 54), (48, 58), (55, 59)]), 8, 0.8)
    # la crinière : un banc de brume haut comme une colline
    bouffees(a, ((14, 19, 8), (23, 11, 9), (36, 12, 9.5), (45, 21, 9), (46, 34, 8), (12, 31, 7)), tex='lisse')
    for x, y, r, d in ((23, 11, 5.5, 180), (37, 12, 6, 210), (46, 22, 5, 250), (47, 35, 4, 270)):
        anneau(a, x, y, r, r * 0.85, 0.6, 8, de=d, a_=d + 200)
    # les pattes : lourdes, puis en fumée
    a.l([(36, 42), (40, 56)], 4.5, 3, 3)
    a.e(40, 57.5, 4, 2.6, 11)
    for x, X in ((15, 12), (30, 31)):
        a.l([(x + 3, 38), (X, 57)], 5.8, 3.6, 'A')
        a.e(X - 1, 59.3, 5.6, 3.2, 'A', tex='lisse')
        for d in (-3, 0):
            trait(a, [(X + d - 1, 60), (X + d - 1, 63)], 1, 0.5)
        trait(a, courbe([(X - 2, 49), (X + 2, 52), (X - 1, 55)]), 15, 0.6)
    # la tête, grande et basse
    a.p([(12, 24), (8, 7), (23, 17)], 'A')
    a.p([(31, 17), (44, 9), (42, 27)], 'A')
    plat(a, [(13, 20), (11, 12), (19, 18)], 13)
    plat(a, [(34, 18), (41, 14), (39.5, 23)], 13)
    a.b([(9, 28), (14, 18), (27, 14), (40, 19), (45, 30), (40, 34), (42, 40), (33, 39), (27, 44), (16, 41), (8, 36), (11, 33)], 'A')
    a.p([(27, 15), (25, 21), (27, 29), (29.5, 21)], 'B', face=1, tex='lisse')
    a.b([(16, 33), (23, 30), (33, 32), (32, 42), (24, 46), (16, 42)], 'B', tex='lisse', face=1)
    a.p([(20, 32), (27, 32), (25, 36), (22, 36)], 1, face=1, noline=1)
    point(a, 21.5, 32.5, 2, face=1)
    trait(a, [(23.5, 36), (23.5, 39)], 1, 0.6, face=1)
    trait(a, [(17.5, 39), (23.5, 40), (31, 38.5)], 1, 0.8, face=1)
    a.p([(18, 40), (19.5, 44), (21, 40.3)], 2, face=1)
    for x, s in ((17.5, 1), (34, -1)):
        if Art.paupieres:
            trait(a, [(x - 4, 26), (x, 28.5), (x + 4, 26)], 1, 0.9, face=1)
        else:
            a.p([(x - 4.5, 25 - s), (x + 4.5, 25 + s), (x + 2.5, 28.5), (x - 2.5, 28.5)], 1, face=1)
            a.p([(x - 3, 25.6 - s * 0.5), (x + 3, 25.6 + s * 0.5), (x + 1.6, 27.6), (x - 1.6, 27.6)], 15, face=1, noline=1)
            point(a, x - 1.6, 25.6, 2, face=1)
        trait(a, [(x - 5, 23 - s * 1.5), (x + 5, 23 + s * 1.5)], 6, 1.1, face=1)
    # la lanterne, tenue par son anse
    anneau(a, 24, 46.5, 7, 6.5, 1.0, 1, de=5, a_=175, face=1)
    anneau(a, 24, 46.5, 7, 6.5, 0.5, 14, de=10, a_=170, face=1)
    a.p([(15.5, 50), (24, 44.5), (32.5, 50)], 'C', tex='lisse', face=1)
    a.p([(16.5, 50), (31.5, 50), (30, 61), (18, 61)], 1, face=1)
    a.p([(18, 51), (30, 51), (28.8, 60), (19.2, 60)], 15, face=1, noline=1)
    a.p([(24, 51.5), (26.6, 56), (24, 59), (21.4, 56)], 2, face=1, noline=1)
    for x in (21, 27):
        trait(a, [(x, 50), (x, 61)], 12, 0.55, face=1)
    a.p([(16, 60), (32, 60), (30, 63), (18, 63)], 'C', tex='lisse', face=1)
    for x, y in ((11, 49), (37, 53), (36, 46)):
        astre(a, x, y, 1.6, 2, face=1)
    # de dos : la nuque, la crinière en rouleaux et les étoiles des égarés
    bouffees(a, ((18, 24, 8.5), (30, 19, 9.5), (41, 25, 8.5), (24, 34, 8), (36, 34, 8.5)), back=1, tex='lisse')
    for x, y, r in ((30, 19, 5.5), (19, 27, 4.5), (38, 31, 5.5), (26, 38, 4)):
        anneau(a, x, y, r, r * 0.85, 0.65, 8, de=190, a_=470, back=1)
    for x, y in ((47, 31), (55, 45), (50, 56)):
        astre(a, x, y, 2.4, 15)
    astre(a, 5, 14, 2.6, 15)
    astre(a, 58, 12, 2, 2)
    return a


def loubrouillard_icone(a):
    a.l(courbe([(18, 19), (24, 15), (30, 17), (29, 10)]), 4, 0.6, 'B')
    a.l(courbe([(17, 24), (25, 30), (31, 26)]), 4, 0.5, 'B')
    for x, y, r in ((7, 9, 4.5), (13, 6, 5), (20, 10, 5), (22, 17, 4)):
        a.e(x, y, r, r, 'B')
    a.l([(8, 20), (6, 30)], 3, 2, 'A')
    a.l([(17, 21), (18, 30)], 3, 2, 'A')
    a.p([(5, 11), (3, 2), (11, 8)], 'A').p([(16, 8), (23, 4), (21, 13)], 'A')
    a.b([(3, 14), (8, 8), (16, 8), (22, 15), (16, 22), (8, 22)], 'A')
    a.e(12, 19.5, 4.5, 3.5, 9, noline=1)
    a.p([(10, 16.5), (14, 16.5), (12, 19)], 1)
    for x in (7, 16):
        a.p([(x - 2.5, 13), (x + 2.5, 13), (x + 1, 16), (x - 1, 16)], 1)
        point(a, x - 0.5, 13.6, 15)
        point(a, x + 0.5, 13.6, 15)
    a.p([(9, 24), (15, 24), (14, 30), (10, 30)], 15)
    point(a, 11.5, 26, 2)


# ---------------------------------------------------------------- Pelotin, Tricoton, Mailleureux
LAINE = '#2a1830 #ffffff #3a2842 #54405c #775c74 #a28398 #a8929e #d8cac8 #f6eee2 #fffdf6 #7c2744 #bc405e #ea728a #ffb6c0 #ffd35a'


def brin(a, pts, w=1.6, c='B', ombre=8):
    """un fil de laine"""
    a.l(courbe(pts), w, w, c, tex='lisse')


def mouton_tete(a, x, y, r, tombe=1, **o):
    """oreilles roses et museau doux ; le reste est à chacun"""
    for s in (-1, 1):
        a.p(courbe([(x + s * r * 0.7, y - r * 0.4), (x + s * r * 1.55, y - r * 0.1 * tombe),
                    (x + s * r * 1.5, y + r * 0.45 * tombe), (x + s * r * 0.75, y + r * 0.15), (x + s * r * 0.7, y - r * 0.4)]), 'A', **o)  # fmt: skip
        trait(a, [(x + s * r * 0.9, y - r * 0.1), (x + s * r * 1.35, y + r * 0.2 * tombe)], 13, r * 0.1, **o)
    a.e(x, y, r, r * 0.95, 'A', **o)


# Pelotin : une pelote qui dévale la pente, cul par-dessus tête, ravie ; son fil se dévide derrière lui.
def pelotin():
    a = D(LAINE, 'lisse')
    # le fil qui le suit depuis le haut de la colline
    brin(a, [(38, 28), (47, 17), (55, 22), (52, 30), (59, 34), (62, 24), (60, 14)], 1.2)
    a.e(60, 13, 2.2, 2.2, 'B')
    # les pattes en l'air
    for pts in (((40, 33), (52, 36)), ((38, 48), (49, 58)), ((20, 48), (10, 55))):
        a.l(list(pts), 3.2, 2.6, 'A')
        a.e(pts[1][0], pts[1][1], 3, 3, 13)
    # la pelote
    a.e(32, 39, 18.5, 18, 'B')
    for pts in (((17, 30), (32, 25), (46, 30)), ((14, 38), (30, 31), (50, 37)), ((15, 46), (30, 40), (50, 45)),
                ((21, 53), (32, 49), (45, 53))):  # fmt: skip
        trait(a, courbe(pts), 8, 0.65)
        trait(a, courbe([(x, y + 1.6) for x, y in pts]), 10, 0.55)
    for pts in (((40, 23), (47, 36), (43, 54)), ((34, 22), (42, 36), (36, 56)), ((47, 27), (51, 40), (47, 50))):
        trait(a, courbe(pts), 7, 0.55)
    # la tête, de travers, au milieu du tournis
    mouton_tete(a, 24, 33, 12, -1, face=1)
    for x, y, r in ((20, 22, 4), (26, 20, 5), (32, 23, 3.6)):
        a.e(x, y, r, r * 0.85, 'B', face=1)
    yeux(a, 24, 32, 5.6, 2.9)
    a.p([(21, 36.5), (27, 36.5), (26, 41), (22, 41)], 1, face=1, noline=1)
    a.e(24, 40, 2.2, 1.6, 13, face=1, noline=1)
    trait(a, [(22.5, 36.8), (24, 38), (25.5, 36.8)], 6, 0.5, face=1)
    a.e(24, 36, 1.6, 1.1, 13, face=1, noline=1)
    for x in (15, 33):
        a.e(x, 37, 2.2, 1.3, 13, face=1, noline=1)
    # la cinquième patte est la première : celle qui salue
    a.l([(17, 42), (7, 35)], 3.0, 2.6, 'A', face=1)
    a.e(6.5, 34.5, 3, 3, 13, face=1)
    # la vitesse, et le caillou qui saute
    for x0, y0, x1, y1 in ((3, 22, 9, 27), (2, 45, 7, 46), (8, 14, 13, 20)):
        trait(a, [(x0, y0), (x1, y1)], 2, 0.7)
    a.e(30, 61, 3, 2, 7)
    a.e(8, 62, 2, 1.3, 7)
    astre(a, 12, 6, 3, 15)
    astre(a, 49, 7, 2, 2)
    # de dos : les tours de fil, et un joli noeud rose pour ne pas se défaire
    for pts in (((22, 25), (36, 36), (42, 55)), ((40, 24), (28, 37), (20, 52)), ((15, 34), (32, 33), (50, 43))):
        trait(a, courbe(pts), 8, 1.1, back=1)
        trait(a, courbe([(x + 1.6, y) for x, y in pts]), 10, 0.55, back=1)
    for s_ in (-1, 1):
        anneau(a, 32 + s_ * 6, 32, 5.5, 3.6, 1.3, 13, rot=s_ * 18, back=1)
        a.l([(32, 34), (32 + s_ * 5, 44)], 1.5, 1.1, 13, back=1, noline=1)
    a.e(32, 33, 2.6, 2.6, 12, back=1)
    return a


# Tricoton : assis sur son derrière comme une mamie, lunettes au bout du nez, il tricote une écharpe qui n'en finit pas.
def tricoton():
    a = D(LAINE, 'laine', icone=tricoton_icone)
    # le dos laineux
    for x, y, r in ((37, 38, 11), (43, 45, 10), (25, 42, 10), (22, 50, 9), (42, 52, 9), (32, 48, 12), (31, 36, 10)):
        a.e(x, y, r, r * 0.9, 'B')
    # les pattes de derrière, tendues, les coussinets à l'air
    for x, s in ((15, -1), (46, 1)):
        a.l([(x - s * 6, 52), (x + s * 2, 57)], 4.5, 4.5, 'A', tex='lisse')
        a.e(x + s * 3, 57, 5, 5, 'A', tex='lisse', face=1)
        a.e(x + s * 3, 57.6, 2.6, 2.4, 13, face=1, noline=1)
        for d in (-2.6, 0, 2.6):
            a.e(x + s * 3 + d, 54, 1, 1, 14, face=1, noline=1)
    # la tête, penchée sur l'ouvrage
    mouton_tete(a, 29, 22, 11.5, 1)
    for x, y, r in ((22, 12, 4.5), (29, 9, 6), (36, 12, 4.5), (30, 14, 3.5)):
        a.e(x, y, r, r * 0.85, 'B')
    # les cornes en boucles de fil
    for s in (-1, 1):
        anneau(a, 29 + s * 10, 12, 4, 4, 1.5, 1)
        anneau(a, 29 + s * 10, 12, 4, 4, 0.8, 9)
    yeux(a, 29, 20.5, 5.4, 2.5)
    for x in (23.6, 34.4):  # les lunettes
        anneau(a, x, 23.4, 4.8, 3.6, 0.55, 15, de=-12, a_=192, face=1)
    trait(a, [(28, 23), (30, 23)], 15, 0.55, face=1)
    a.e(29, 27.5, 1.8, 1.2, 13, face=1, noline=1)
    trait(a, [(26.5, 29.5), (28, 30.5), (29, 29.6), (30, 30.5), (31.5, 29.5)], 1, 0.5, face=1)
    a.e(31, 31.5, 1.3, 1.5, 13, face=1, noline=1)
    # l'écharpe qui pend des aiguilles et serpente jusqu'à terre, rayée
    ech = courbe([(31, 41), (33, 49), (28, 56), (33, 60), (44, 59), (52, 62), (60, 59)], 8)
    a.p([(20, 38), (39, 38), (38, 46), (24, 46)], 'C', face=1, tex='tissu')
    for y in (40.5, 43.5):
        trait(a, [(22, y), (37.5, y)], 9, 0.7, face=1)
    a.l(ech, 6.2, 4.2, 1, face=1)
    a.l(ech, 5.2, 3.4, 13, face=1)
    for k in range(3, len(ech) - 2, 5):
        (x0, y0), (x1, y1) = ech[k], ech[k + 1]
        d = math.hypot(x1 - x0, y1 - y0) or 1
        u, v, w = -(y1 - y0) / d, (x1 - x0) / d, 4.8 - k / 30
        c = 9 if (k // 5) % 2 else 12
        trait(a, [(x0 + u * w, y0 + v * w), (x0 - u * w, y0 - v * w)], c, 1.1, face=1)
    for d in (-3, 0, 3):
        trait(a, [(60, 59 + d * 0.6), (63.5, 58.5 + d)], 13, 0.55, face=1)
    # les aiguilles croisées et les deux sabots qui les tiennent
    for p0, p1 in (((13, 30), (38, 42)), ((45, 29), (22, 42))):
        a.l([p0, p1], 1.5, 1.2, 1, face=1)
        a.l([p0, p1], 0.7, 0.5, 15, face=1)
        a.e(p0[0], p0[1], 2.2, 2.2, 15, face=1)
    for x in (18.5, 40):
        a.e(x, 41, 4.4, 3.8, 'A', face=1, tex='lisse')
        trait(a, [(x, 39), (x, 42)], 3, 0.5, face=1)
    # la pelote qui nourrit l'ouvrage
    brin(a, [(38, 40), (50, 38), (54, 46), (52, 51)], 0.7, 13)
    a.e(54, 50, 6, 5.6, 'C', tex='lisse')
    for d in (-2.5, 0.5, 3):
        trait(a, courbe([(49, 49 + d), (54, 46 + d), (59, 50 + d * 0.5)]), 12, 0.55)
    # de dos : le chignon, le châle en pointe et la queue
    for x, y, r in ((29, 22, 9), (22, 28, 6), (36, 28, 6), (29, 14, 7)):
        a.e(x, y, r, r * 0.85, 'B', back=1)
    a.p([(15, 34), (30, 39), (45, 34), (36, 47), (30, 52), (24, 46)], 'C', back=1, tex='tissu')
    trait(a, [(17, 36), (30, 42), (43, 36)], 14, 0.8, back=1)
    trait(a, [(21, 41), (30, 47), (39, 41)], 9, 0.8, back=1)
    for d in (-3, 0, 3):
        trait(a, [(30, 51), (30 + d, 57)], 13, 0.6, back=1)
    for s in (-1, 1):
        a.l([(30, 15), (30 + s * 11, 6)], 1.2, 0.9, 15, back=1)
        a.e(30 + s * 11, 6, 2, 2, 15, back=1)
    return a


def tricoton_icone(a):
    for x, y, r in ((10, 22, 6), (21, 22, 6), (16, 24, 7)):
        a.e(x, y, r, r, 'B')
    a.e(6, 28, 4, 3, 'A').e(24, 28, 4, 3, 'A')
    a.p([(3, 8), (8, 9), (8, 13)], 'A').p([(29, 8), (24, 9), (24, 13)], 'A')
    a.e(16, 11, 8, 7.5, 'A')
    for x, y, r in ((12, 5, 3.5), (16, 3.5, 4), (20, 5, 3.5)):
        a.e(x, y, r, r * 0.85, 'B')
    for x in (12.5, 19.5):
        a.e(x, 10.5, 2, 2.2, 2, noline=1)
        point(a, x - 0.5, 10.5, 1)
    a.l([(9, 14), (13, 15), (16, 14), (19, 15), (23, 14)], 0.5, 0.5, 15, noline=1)
    a.l(courbe([(16, 20), (18, 26), (14, 29), (22, 30), (30, 29)]), 2.8, 2, 13)
    a.l([(15, 25), (19, 25)], 1, 1, 9, noline=1)
    a.l([(5, 16), (21, 23)], 1.0, 0.8, 15)
    a.l([(27, 16), (11, 23)], 1.0, 0.8, 15)
    a.e(10, 21, 2.6, 2.4, 'A').e(22, 21, 2.6, 2.4, 'A')


def boulonne_icone(a):
    a.l([(5, 18), (2, 10)], 1.4, 0.9, 'B')
    a.e(8, 24, 5.5, 5, 'A')
    a.l([(9, 22), (15, 19)], 4, 4, 'A')
    a.l([(15, 24), (19, 29)], 1.8, 1.4, 'B')
    a.e(20, 30, 2.8, 1.6, 'C').e(10, 30, 3, 1.6, 'C')
    boulon(a, 8, 5, 3.5, 'C')
    boulon(a, 23, 3.5, 3, 'C')
    a.b([(8, 9), (12, 5), (20, 5), (24, 10), (23, 17), (17, 20), (10, 18), (7, 13)], 'A')
    a.e(21, 16.5, 4.5, 3.2, 'B')
    a.e(24, 14.8, 1.5, 1.3, 1)
    a.e(13, 12, 4.4, 4.4, 1)
    a.e(13, 12, 3.2, 3.2, 15, noline=1)
    a.e(13.3, 12.3, 1.4, 1.6, 1, noline=1)
    point(a, 11.4, 10.4, 2)
    point(a, 19.5, 9, 1)
    point(a, 19.5, 10, 1)
    a.p([(24, 27), (27, 27), (27, 23), (31, 23), (31, 31), (23, 31)], 'C')
    a.l([(20, 19), (25, 21), (28, 24)], 0.6, 0.6, 15, noline=1)


# Mailleureux : une colline de laine rapiécée ; dans le hamac de son écharpe dorment ceux qu'il n'a pas laissé tomber.
def mailleureux():
    a = D(LAINE, 'laine', icone=mailleureux_icone)
    # les pattes, des piliers courts
    for x in (13, 23, 43, 53):
        a.p([(x - 4, 45), (x + 4, 45), (x + 4, 58), (x - 4, 58)], 'A' if x in (13, 53) else 3, tex='lisse')
        a.p([(x - 4.5, 57), (x + 4.5, 57), (x + 4.5, 62), (x - 4.5, 62)], 13)
        trait(a, [(x, 58), (x, 62)], 11, 0.6)
    # la montagne de laine
    for x, y, r in ((12, 34, 11), (20, 23, 12), (32, 18, 13), (45, 23, 12), (53, 35, 10), (51, 46, 9), (13, 46, 9),
                    (32, 36, 18)):  # fmt: skip
        a.e(x, y, r, r * 0.92, 'B')
    # les pièces cousues sur ses flancs : chacune d'un autre tricot
    for pts, c, t in (([(3, 33), (12, 30), (15, 40), (6, 43)], 'C', 'tissu'),
                      ([(50, 25), (58, 31), (54, 39), (47, 33)], 15, 'lisse'),
                      ([(49, 41), (60, 40), (58, 50), (49, 50)], 'C', 'lisse'),
                      ([(12, 16), (21, 13), (23, 21), (15, 24)], 13, 'lisse')):  # fmt: skip
        a.p(pts, c, tex=t)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            for t_ in (0.25, 0.75):
                x, y = x0 + (x1 - x0) * t_, y0 + (y1 - y0) * t_
                point(a, x - 0.5, y - 0.5, 1)
    # les grandes cornes enroulées
    for s in (-1, 1):
        X = lambda u: 32 + s * u
        cor = courbe([(X(8), 11), (X(18), 8), (X(24), 16), (X(21), 25), (X(14), 24), (X(14), 18), (X(18), 17)], 10)
        a.l(cor, 4.2, 1.4, 'C', tex='lisse')
        for k in range(4, len(cor) - 8, 6):
            x, y = cor[k]
            trait(a, [(x - 1.6 * s, y - 1.6), (x + 1.4 * s, y + 2)], 14, 0.55)
    # la tête
    mouton_tete(a, 32, 22, 11, 1, face=1)
    for x, y, r in ((26, 12, 4.5), (32, 9, 5.5), (38, 12, 4.5), (32, 14, 3.5)):
        a.e(x, y, r, r * 0.85, 'B', face=1)
    for x, s in ((27, -1), (37, 1)):
        oeil(a, x, 21.5, 2.6)
        trait(a, [(x - s * 2, 17), (x + s * 3, 18.5)], 6, 0.9, face=1)
    a.e(32, 29, 6, 4.2, 6, face=1)
    a.e(32, 27.5, 2.2, 1.4, 13, face=1, noline=1)
    trait(a, [(29, 30.5), (30.5, 31.8), (32, 30.6), (33.5, 31.8), (35, 30.5)], 1, 0.55, face=1)
    for x in (23, 41):
        a.e(x, 26.5, 2, 1.2, 13, face=1, noline=1)
    # l'écharpe-hamac
    haut = courbe([(10, 34), (20, 42), (32, 45), (44, 42), (54, 34)], 8)
    bas = courbe([(56, 38), (47, 52), (32, 57), (17, 52), (8, 38)], 8)
    a.p(haut + bas, 'C', tex='tissu', face=1)
    trait(a, [(x, y + 4) for x, y in haut], 15, 0.8, face=1)
    trait(a, [(x, y + 7.5) for x, y in haut[2:-2]], 9, 0.6, face=1)
    for x in (10, 54):
        a.e(x, 36, 3, 3, 'C', face=1)
    # les trois protégés, dans le pli
    for x, y, c, o in ((20, 41, 9, 'o'), (32, 44, 15, 'p'), (44, 41, 13, 'o')):
        a.p([(x - 3.6, y - 1), (x - 3.5, y - 6), (x - 0.5, y - 3.5)], c, face=1)
        a.p([(x + 3.6, y - 1), (x + 3.5, y - 6), (x + 0.5, y - 3.5)], c, face=1)
        a.e(x, y, 4.6, 4, c, face=1)
        for s in (-1, 1):
            trait(a, [(x + s * 2.8, y - 0.6), (x + s * 1.8, y + 0.4), (x + s * 0.8, y - 0.6)], 1, 0.5, face=1)
        point(a, x - 0.5, y + 1.6, 1, face=1)
    bord = courbe([(12, 40), (22, 47), (32, 49.5), (42, 47), (52, 40)], 8)
    a.l(bord, 2.4, 2.4, 'C', tex='lisse', face=1)
    for k in range(2, len(bord) - 1, 3):
        x, y = bord[k]
        trait(a, [(x - 1, y - 1.2), (x, y + 0.6), (x + 1, y - 1.2)], 14, 0.45, face=1)
    for d in (-4, 0, 4):
        trait(a, [(32 + d * 0.5, 56), (32 + d, 61)], 13, 0.7, face=1)
    # de dos : la couverture en patchwork, un carré par ami, qui épouse la colline
    def rond(x, y):  # ramène un coin de carré dans le dôme de la couverture
        u, v = (x - 32) / 21, (y - 36) / 20
        d = max(1.0, math.hypot(u, v))
        return (32 + u / d * 21, 36 + v / d * 20)

    carres = (15, 13, 9, 12, 14, 7, 10)
    a.e(32, 36, 22.5, 21.5, 11, back=1)
    k = 0
    for j in range(5):
        for i in range(6):
            x, y = 9 + i * 8.6 + (j % 2) * 3, 16 + j * 8.4
            coins = [rond(x, y), rond(x + 8.6, y + 0.6), rond(x + 8, y + 8.4), rond(x - 0.6, y + 8)]
            a.p(coins, carres[(k * 3 + j) % 7], back=1)
            trait(a, coins + coins[:1], 12, 0.5, back=1)
            cx, cy = rond(x + 4, y + 4)
            if (i + j * 2) % 5 == 0:
                coeur(a, cx, cy, 2.8, 2, back=1)
            elif (i + j) % 2:
                trait(a, [(cx - 1.4, cy - 1.4), (cx + 1.4, cy + 1.4)], 2, 0.45, back=1)
                trait(a, [(cx + 1.4, cy - 1.4), (cx - 1.4, cy + 1.4)], 2, 0.45, back=1)
            k += 1
    for x in range(16, 50, 5):
        u = (x - 32) / 22.5
        y = 36 + 21.5 * math.sqrt(1 - u * u)
        trait(a, [(x, y - 1), (x + u * 2, y + 4)], 13, 0.9, back=1)
    a.e(32, 15, 10, 7, 'B', back=1)
    return a


def mailleureux_icone(a):
    for x in (7, 25):
        a.p([(x - 2.5, 24), (x + 2.5, 24), (x + 2.5, 31), (x - 2.5, 31)], 'A')
    for x, y, r in ((7, 17, 5.5), (11, 11, 6), (21, 11, 6), (25, 17, 5.5), (16, 18, 9)):
        a.e(x, y, r, r, 'B')
    for s in (-1, 1):
        a.l(courbe([(16 + s * 4, 5), (16 + s * 10, 4), (16 + s * 12, 10), (16 + s * 8, 12), (16 + s * 8, 8)]), 2, 0.8, 'C')
    a.e(16, 11, 6, 5.5, 'A')
    a.e(16, 5.5, 3.5, 2.5, 9)
    for x in (13.5, 18.5):
        a.e(x, 10, 1.6, 1.8, 2, noline=1)
        point(a, x - 0.5, 10, 1)
    a.e(16, 14.5, 2.8, 2, 6, noline=1)
    a.p([(3, 18), (10, 22), (22, 22), (29, 18), (25, 27), (16, 29), (7, 27)], 'C')
    for x, c in ((10, 9), (16, 15), (22, 13)):
        a.e(x, 22 + (x == 16), 2.6, 2.4, c)
        point(a, x - 1.5, 21.5 + (x == 16), 1)
        point(a, x + 0.6, 21.5 + (x == 16), 1)
    trait(a, [(6, 23), (11, 26), (21, 26), (26, 23)], 13, 1.0)


# ---------------------------------------------------------------- Boulonne, Engrenard
CUIVRE = '#2a140e #ffffff #642a18 #9c461c #dc7a2a #ffb656 #565a74 #888ea8 #c0c6d8 #f2f4fc #2c1c28 #4e3040 #7a4a46 #aa6e58 #58e4ec'


def engrenage(a, x, y, r, n, c, dent=0.2, rot=0, **o):
    pts = []
    for k in range(n * 4):
        g = math.radians(rot + (k - 0.5) * 90 / n)
        R = r if k % 4 in (1, 2) else r * (1 - dent)
        pts.append((x + R * math.cos(g), y + R * math.sin(g)))
    a.p(pts, c, **o)


def boulon(a, x, y, r, c='B', **o):
    a.p([(x + r * math.cos(math.radians(k * 60)), y + r * math.sin(math.radians(k * 60))) for k in range(6)], c, **o)
    trait(a, [(x - r * 0.45, y - r * 0.2), (x + r * 0.45, y + r * 0.2)], 1, 0.5, **o)


def piston(a, p0, p1, r=2.4):
    (x0, y0), (x1, y1) = p0, p1
    m = (x0 + (x1 - x0) * 0.55, y0 + (y1 - y0) * 0.55)
    a.l([p0, m], r, r, 'A', tex='lisse')
    a.l([m, p1], r * 0.6, r * 0.6, 'B', tex='lisse')
    a.e(x0, y0, r, r, 'B', tex='lisse')
    point(a, x0 - 0.5, y0 - 0.5, 1)


# Boulonne : une petite chienne en quincaillerie, arc-boutée, qui démonte un lacet ; un oeil-loupe pour comprendre.
def boulonne():
    a = D(CUIVRE, 'metal', icone=boulonne_icone)
    # la queue-tournevis, frétillante
    a.l([(14, 38), (8, 29)], 2.6, 2.6, 'A')
    a.l([(8, 29), (5, 22)], 1.1, 1.1, 'B')
    a.p([(3.5, 23), (3, 18), (5.5, 18.5), (6.5, 22)], 8)
    for g in ((3, 32), (12, 25)):
        trait(a, [g, (g[0] - 1, g[1] - 3)], 2, 0.45)
    # les pattes du fond
    piston(a, (24, 46), (30, 58), 2.4)
    # l'arrière, assis bas
    a.e(17, 47, 9.5, 9, 'A')
    boulon(a, 16, 47, 4.5)
    a.l([(17, 53), (26, 59)], 3.2, 2.8, 'A')
    a.e(27, 59.5, 4.6, 2.8, 'C', tex='lisse')
    # le corps : un gros boulon fileté
    a.l([(17, 45), (31, 39)], 8, 8, 'A')
    for k in range(3):
        x = 20 + k * 3.6
        trait(a, [(x - 3, 37.5 - k * 1.2), (x + 2.5, 51 - k * 1.6)], 3, 0.6)
        trait(a, [(x - 1.6, 37.5 - k * 1.2), (x + 3.9, 51 - k * 1.6)], 6, 0.5)
    # la patte avant, tendue pour freiner
    piston(a, (31, 45), (40, 58), 3.2)
    a.e(41.5, 59.5, 5, 3, 'C', tex='lisse')
    for x in (40, 43):
        trait(a, [(x, 59.5), (x + 0.5, 62.5)], 1, 0.45)
    # les oreilles : deux écrous, dont un dévissé
    boulon(a, 19, 13, 6.5, 'C')
    boulon(a, 46, 9, 5.6, 'C')
    trait(a, [(42, 16), (45, 13)], 8, 1.0)
    # la tête ronde comme un chaudron
    a.b([(18, 22), (24, 14), (38, 13), (47, 22), (47, 34), (37, 41), (24, 39), (17, 32)], 'A')
    for x, y in ((21, 22), (44, 33), (42, 18)):
        a.e(x, y, 1.1, 1.1, 9)
    trait(a, [(24, 16.5), (33, 14.5), (40, 17)], 6, 0.6)
    # le museau d'acier et la truffe
    a.b([(31, 29), (40, 27), (49, 31), (49, 38), (40, 42), (31, 37)], 'B', face=1, tex='lisse')
    a.e(47, 31, 3, 2.4, 1, face=1)
    point(a, 45.5, 30, 2, face=1)
    trait(a, [(36, 37), (42, 39.5), (47, 37.5)], 1, 0.7, face=1)
    # l'oeil-loupe et le petit oeil
    a.e(27.5, 26, 8, 8, 1, face=1)
    a.e(27.5, 26, 6.8, 6.8, 9, face=1, noline=1)
    oeil(a, 27.5, 25.5, 4.0, iris=15)
    anneau(a, 27.5, 26, 6.6, 6.6, 0.5, 10, de=190, a_=260, face=1)
    a.l([(22, 31), (19, 35)], 1.4, 1.4, 1, face=1)
    oeil(a, 41, 22.5, 2.2)
    trait(a, [(37.5, 19), (44.5, 17.5)], 1, 0.8, face=1)
    # la chaussure, et le lacet qu'elle en tire
    a.p([(49, 54), (54, 53), (55, 48), (61, 48), (62, 60), (49, 61), (47, 57)], 'C', tex='tissu')
    a.p([(47, 60), (62, 59), (62, 63), (48, 63)], 9)
    trait(a, [(55, 49), (61, 49)], 14, 1.0)
    for y in (51.5, 54.5):
        trait(a, [(54.5, y), (58.5, y + 1.6)], 10, 0.6)
        point(a, 54, y - 0.5, 1)
        point(a, 58.5, y + 1, 1)
    lacet = courbe([(44, 39), (48, 42), (49, 47), (54.5, 51.5)], 8)
    a.l(lacet, 1.6, 1.6, 1, face=1)
    a.l(lacet, 0.8, 0.8, 15, face=1, noline=1)
    a.l(courbe([(43, 40), (40, 46), (43, 50), (41, 53)]), 0.9, 0.9, 15, face=1)
    # de dos : la clé qui la remonte, et les rivets
    a.b([(21, 22), (30, 15), (43, 21), (43, 34), (32, 39), (21, 32)], 'A', back=1)
    trait(a, [(32, 16), (32, 38)], 3, 0.9, back=1)
    for y in (19, 25, 31):
        for x in (28.5, 35.5):
            point(a, x - 0.5, y, 10, back=1)
    a.l([(30, 43), (38, 33)], 1.6, 1.6, 'B', back=1)
    for x, y, g in ((35, 29, -25), (42, 34, 65)):
        anneau(a, x, y, 5, 3.4, 1.6, 9, rot=g, back=1)
    a.e(30, 43, 2.6, 2.6, 15, back=1)
    return a


# Engrenard : un renard horloger, assis de profil, la queue en roue dentée, qui brandit la pièce en trop.
def engrenard():
    a = D(CUIVRE, 'metal', icone=engrenard_icone)
    # la grande roue de la queue, et la petite qui l'entraîne
    engrenage(a, 47, 37, 17, 11, 'A', 0.22, 8)
    engrenage(a, 47, 37, 12, 11, 'B', 0.08, 8, noline=1)
    a.e(47, 37, 9, 9, 'A', tex='lisse')
    for g in range(0, 360, 60):
        u, v = math.cos(math.radians(g + 15)), math.sin(math.radians(g + 15))
        trait(a, [(47 + u * 3, 37 + v * 3), (47 + u * 8.5, 37 + v * 8.5)], 3, 1.3)
    a.e(47, 37, 3.4, 3.4, 'B', tex='lisse')
    point(a, 46.5, 36.5, 1)
    engrenage(a, 55, 57, 6.5, 7, 'B', 0.3)
    a.e(55, 57, 2, 2, 1)
    # la patte du fond
    a.l([(27, 40), (30, 59)], 2.6, 2.2, 3)
    a.e(31, 60, 3.4, 2.2, 11)
    # le corps assis : poitrine haute, hanche ronde
    a.b([(18, 28), (30, 30), (37, 40), (44, 50), (40, 59), (28, 58), (22, 46), (16, 36)], 'A')
    a.e(36, 50, 9.5, 9.5, 'A')
    engrenage(a, 36, 50, 6, 8, 'B', 0.24)
    a.e(36, 50, 2.2, 2.2, 11)
    a.l([(38, 58), (26, 60.5)], 3, 2.6, 'A')
    a.e(25, 60, 4, 2.4, 'C', tex='lisse')
    # la patte d'appui
    piston(a, (20, 42), (17, 58), 3.2)
    a.e(16, 59.5, 4.8, 3, 'C', tex='lisse')
    # le plastron d'acier et la ceinture à outils
    a.p([(15, 31), (28, 32), (27, 41), (21, 46), (17, 40)], 'B', face=1, tex='lisse')
    trait(a, [(21.5, 33), (21.5, 44)], 8, 0.6, face=1)
    a.l([(17, 44), (31, 45), (40, 41)], 2.2, 2.2, 'C', tex='tissu')
    for x, c in ((29, 9), (33.5, 15)):
        a.p([(x - 1.6, 43), (x + 1.6, 43), (x + 1, 51), (x - 1, 51)], c)
    # la patte levée, et la pièce en trop
    a.l([(18, 38), (10, 36), (7, 29)], 3, 2.2, 'A')
    a.e(7, 28, 3.6, 3, 'C', tex='lisse')
    boulon(a, 7, 20.5, 5, 'B')
    a.e(7, 20.5, 1.8, 1.8, 15)
    for x, y in ((2, 14), (12, 13)):
        astre(a, x, y, 2.4, 2 if x < 5 else 15)
    # les grandes oreilles, le crayon derrière
    a.p([(17, 17), (16, 2), (28, 12)], 'A')
    a.p([(29, 11), (42, 3), (39, 20)], 'A')
    plat(a, [(18.5, 13), (18, 6), (24, 11)], 11)
    plat(a, [(32, 11.5), (39, 7), (37, 16)], 11)
    a.l([(34, 20), (46, 14)], 1.4, 1.4, 15, face=1)
    a.p([(45, 12.5), (49, 12.5), (46.5, 16)], 9, face=1)
    # la tête : un long museau malin
    a.p([(17, 15), (27, 9), (37, 14), (40, 23), (43, 27), (35, 28), (27, 32), (18, 31), (6, 30), (14, 25)], 'A')
    a.p([(6, 30), (18, 25), (27, 26), (27, 32), (18, 32)], 'B', tex='lisse')
    a.e(6.5, 29.5, 2.6, 2.2, 1)
    point(a, 5.5, 28.5, 2)
    trait(a, [(10, 31.5), (18, 31), (24, 28.5)], 1, 0.6, face=1)
    point(a, 22, 30, 2, face=1)
    oeil(a, 21.5, 20, 2.8, sens=-1, iris=15)
    oeil(a, 31.5, 20, 3.1, sens=-1, iris=15)
    trait(a, [(17.5, 16), (24.5, 16.5)], 1, 0.8, face=1)
    trait(a, [(28, 15.5), (35, 13)], 1, 0.8, face=1)
    engrenage(a, 37, 25, 3.4, 6, 'B', 0.3, face=1)
    point(a, 36.5, 24.5, 1, face=1)
    # de dos : la nuque, l'échine rivetée et la clé
    a.b([(16, 17), (27, 10), (40, 16), (38, 28), (18, 29)], 'A', back=1)
    a.l(courbe([(27, 14), (27, 30), (31, 45), (35, 56)]), 2.2, 2.2, 'B', back=1, tex='lisse')
    for x, y in ((27, 18), (27, 25), (28, 33), (31, 43), (34, 52)):
        point(a, x - 0.5, y, 1, back=1)
    a.l([(14, 50), (22, 36)], 1.8, 1.8, 'B', back=1)
    anneau(a, 23, 33.5, 3.4, 3.4, 1.4, 9, de=-20, a_=270, rot=0, back=1)
    return a


def engrenard_icone(a):
    engrenage(a, 23, 18, 9, 8, 'A', 0.25)
    a.e(23, 18, 4.5, 4.5, 'B')
    a.e(23, 18, 1.6, 1.6, 1)
    a.b([(8, 15), (15, 15), (20, 24), (21, 30), (11, 30), (8, 22)], 'A')
    a.l([(9, 21), (8, 29)], 2.2, 2, 'A')
    a.e(8, 30, 2.8, 1.8, 'C')
    a.l([(9, 19), (4, 17), (3, 13)], 1.6, 1.4, 'A')
    boulon(a, 3.5, 9, 3, 'B')
    a.p([(8, 8), (8, 0), (14, 6)], 'A').p([(15, 6), (21, 1), (20, 10)], 'A')
    a.p([(8, 7), (14, 4), (19, 8), (20, 13), (13, 16), (2, 15), (7, 12)], 'A')
    a.p([(2, 15), (9, 12), (14, 13), (13, 16)], 'B')
    a.e(2.5, 14.5, 1.5, 1.3, 1)
    for x in (10.5, 16):
        a.e(x, 9, 1.8, 2, 2, noline=1)
        point(a, x - 1, 8.6, 1)


# ---------------------------------------------------------------- Piquépin, Hérissade
EPINE = '#221610 #ffffff #3c2620 #644030 #916038 #bc8a52 #86604c #c29a70 #ecd2a4 #fff2d2 #143a2a #24583a #3c8448 #86c25c #ff6a7e'


def aiguilles(a, x, y, ang, long, n=3, c='C', **o):
    """un bouquet d'aiguilles de pin"""
    for k in range(n):
        g = math.radians(ang + (k - (n - 1) / 2) * 19)
        bout = (x + math.cos(g) * long * (1 - 0.12 * (k % 2)), y + math.sin(g) * long * (1 - 0.12 * (k % 2)))
        a.l([(x, y), bout], 1.6, 0.35, c, **o)


# Piquépin : une pomme de pin timide debout sur la pointe des pieds, qui offre en s'excusant la feuille qu'il a percée.
def piquepin():
    a = D(EPINE, 'lisse')
    # les bouquets d'aiguilles : une houppe de pin
    for x, y, g, L in ((34, 26, -96, 13), (41, 29, -55, 12), (27, 28, -140, 10), (46, 36, -20, 12), (47, 45, 12, 11),
                       (44, 53, 40, 9)):  # fmt: skip
        aiguilles(a, x, y, g, L, 4)
    # la pomme de pin, écaille par écaille
    a.b([(34, 21), (45, 29), (50, 43), (45, 56), (34, 60), (24, 52), (23, 34)], 'A')
    for j, y in enumerate((27, 33, 39, 45, 51, 56)):
        for x in range(26 + (j % 2) * 3, 49, 7):
            if (x - 36) ** 2 / 190 + (y - 41) ** 2 / 340 < 0.95:
                a.p([(x - 3.6, y - 1), (x, y - 2.6), (x + 3.6, y - 1), (x, y + 3.6)], 4, noline=1)
                plat(a, [(x - 2.4, y - 1), (x, y - 2), (x + 2.4, y - 1), (x, y + 2)], 5)
                point(a, x - 0.5, y + 1.6, 6)
    # les petits pieds en dedans
    for x in (21, 34):
        a.e(x, 60, 4.6, 2.6, 'B', tex='lisse')
        trait(a, [(x - 1, 60), (x - 1, 62.5)], 3, 0.45)
    # la frimousse, la tête dans les épaules
    a.e(14, 28, 4, 4.5, 'A', face=1)
    a.e(37, 28, 4, 4.5, 'A', face=1)
    point(a, 13.5, 28, 15, face=1)
    point(a, 36.5, 28, 15, face=1)
    a.b([(13, 33), (18, 27), (32, 26), (39, 34), (38, 46), (30, 52), (20, 52), (12, 45)], 'B', face=1, tex='poil')
    plat(a, [(18, 28), (25, 31), (32, 27), (27, 25)], 4, face=1)
    oeil(a, 19, 36, 3.1, sens=1)
    oeil(a, 31, 36, 3.1, sens=1)
    trait(a, [(15, 30.5), (21, 29)], 3, 0.8, face=1)
    trait(a, [(29, 29), (35, 30.5)], 3, 0.8, face=1)
    a.e(24, 41.5, 2.4, 1.8, 1, face=1)
    point(a, 23, 40.5, 2, face=1)
    trait(a, [(21.5, 45.5), (23, 44.5), (25, 45.5), (26.5, 44.8)], 1, 0.55, face=1)
    for x in (15.5, 34.5):
        a.e(x, 42.5, 2.6, 1.6, 15, face=1, noline=1)
        trait(a, [(x - 1, 41.8), (x - 2, 43.4)], 9, 0.4, face=1)
    a.p([(40, 24), (43, 28), (41.5, 30.5), (39, 28.5)], 2, face=1)
    # l'excuse : une fleur, tenue à deux mains ; la preuve, une feuille, est restée piquée là-haut
    trait(a, [(25, 60), (24, 49)], 13, 0.9, face=1)
    feuille(a, 24.5, 57, 8, -25, c=14, face=1, nerf=False)
    for k in range(5):
        g = math.radians(k * 72 - 90)
        a.e(23.5 + 4.2 * math.cos(g), 49 + 4.2 * math.sin(g), 3.2, 3.2, 15, face=1)
    a.e(23.5, 49, 2.6, 2.6, 10, face=1, noline=1)
    point(a, 22.5, 48, 2, face=1)
    for x in (17.5, 30):
        a.e(x, 53.5, 3.6, 3.0, 'B', face=1, tex='lisse')
        trait(a, [(x, 52.5), (x, 55.5)], 7, 0.45, face=1)
    aiguilles(a, 44, 24, -48, 15, 1)
    feuille(a, 49, 17, 12, 25, 5, c=14)
    a.l([(50, 18), (55, 12)], 1.0, 0.35, 'C')
    # de dos : la pomme de pin entière
    a.b([(32, 20), (44, 30), (47, 43), (41, 54), (26, 55), (19, 41), (22, 29)], 'A', back=1)
    for j, y in enumerate((26, 32, 38, 44, 50)):
        for x in range(23 + (j % 2) * 4, 47, 8):
            a.p([(x - 4, y - 1.5), (x, y - 3), (x + 4, y - 1.5), (x, y + 4.5)], 4, back=1)
            plat(a, [(x - 2.6, y - 1.6), (x, y - 2.6), (x + 2.6, y - 1.6), (x, y + 2.4)], 5, back=1)
            point(a, x - 0.5, y + 2, 6, back=1)
    aiguilles(a, 32, 22, -90, 13, 5, back=1)
    return a


def pieu(a, x0, y0, x1, y1, w=3.2, c='A'):
    """un piquant gros comme un pieu de palissade, à la pointe claire"""
    d = math.hypot(x1 - x0, y1 - y0)
    u, v = -(y1 - y0) / d * w, (x1 - x0) / d * w
    mx, my = x0 + (x1 - x0) * 0.66, y0 + (y1 - y0) * 0.66
    a.p([(x0 + u, y0 + v), (mx + u * 0.6, my + v * 0.6), (x1, y1), (mx - u * 0.6, my - v * 0.6), (x0 - u, y0 - v)], c,
        tex='bois')  # fmt: skip
    plat(a, [(mx + u * 0.5, my + v * 0.5), (x1 - (x1 - x0) / d, y1 - (y1 - y0) / d), (mx - u * 0.5, my - v * 0.5)], 9)


# Hérissade : une barricade à pattes, pieux liés de cordes ; elle lève sa barrière aux gens polis.
def herissade():
    a = D(EPINE, 'poil', icone=herissade_icone)
    # la palissade, en éventail
    for x0, y0, x1, y1 in ((14, 46, 1, 40), (15, 38, 2, 24), (19, 32, 8, 9), (26, 28, 21, 2), (34, 28, 36, 1),
                           (42, 30, 51, 4), (47, 37, 62, 17), (50, 46, 63, 36), (50, 52, 63, 52)):  # fmt: skip
        pieu(a, x0, y0, x1, y1, 4.2)
    a.b([(8, 56), (8, 38), (18, 25), (33, 21), (48, 27), (57, 40), (57, 56), (32, 60)], 'A')
    for x0, y0, x1, y1 in ((20, 34, 14, 20), (29, 30, 28, 13), (39, 31, 44, 15), (47, 40, 57, 28), (15, 45, 7, 33),
                           (51, 50, 61, 45)):  # fmt: skip
        pieu(a, x0, y0, x1, y1, 3.0)
    # la corde qui les tient, et des aiguilles de pin prises dedans
    for pts, w in (([(8, 38), (18, 27), (33, 23), (47, 28), (57, 40)], 1.6),):
        corde = courbe(pts)
        a.l(corde, w, w, 'B', tex='lisse')
        for k in range(1, len(corde) - 1, 2):
            x, y = corde[k]
            trait(a, [(x - 1, y - 1.2), (x + 1, y + 1.2)], 7, 0.45)
    for x, y, g in ((8, 38, 200), (57, 40, -20), (33, 23, -90)):
        aiguilles(a, x, y, g, 7, 3)
        a.e(x, y, 2.4, 2.4, 'B', tex='lisse')
    # les pattes trapues
    for x in (12, 49):
        a.e(x, 57, 7, 5, 'B', tex='poil')
        for d in (-2.5, 1.5):
            trait(a, [(x + d, 59), (x + d, 62)], 3, 0.5)
    # la tête, au créneau
    for x in (17, 45):
        a.e(x, 33, 4.5, 4.5, 'A', face=1)
        a.e(x, 33.5, 2, 2, 8, face=1, noline=1)
    a.b([(16, 38), (22, 31), (40, 31), (46, 39), (44, 50), (31, 55), (18, 50)], 'B', face=1)
    plat(a, [(20, 32), (31, 37), (42, 32), (38, 30), (24, 30)], 3, face=1)
    oeil(a, 24, 39, 2.9)
    oeil(a, 38, 39, 2.9)
    trait(a, [(19.5, 34.5), (28, 36)], 1, 0.9, face=1)
    trait(a, [(34, 34), (42.5, 33)], 1, 0.9, face=1)  # un sourcil levé : et on dit quoi ?
    a.e(31, 44, 3.4, 2.4, 1, face=1)
    point(a, 29.5, 42.5, 2, face=1)
    trait(a, [(27, 48.5), (31, 50), (35, 48.5)], 1, 0.7, face=1)
    for x in (20, 42):
        a.e(x, 45, 2.4, 1.4, 15, face=1, noline=1)
    # la barrière : un long piquant rayé qu'une patte relève
    a.l([(6, 58), (60, 49)], 2.8, 2.2, 1, face=1)
    a.l([(6, 58), (60, 49)], 2.0, 1.4, 2, face=1)
    for x in range(12, 57, 11):
        y = 58 - (x - 6) / 6
        plat(a, [(x, y - 2.4), (x + 5, y - 3.2), (x + 3, y + 1.6), (x - 2, y + 2.4)], 15, face=1)
    a.e(8, 57, 4.2, 4.2, 'C', face=1, tex='lisse')
    point(a, 7, 56, 2, face=1)
    a.e(48, 51, 4.8, 3.6, 'B', face=1, tex='poil')
    for d in (-2, 1):
        trait(a, [(48 + d, 50), (48 + d, 54)], 7, 0.45, face=1)
    # de dos : les rangs de pieux, serrés, et le petit écriteau « on frappe »
    for j, y in enumerate((36, 46, 55)):
        for x in range(13 + (j % 2) * 5, 55, 10):
            u = (x - 32) * 0.28
            a.p([(x - 4, y + 3), (x - 1 + u * 0.4, y - 6), (x + u, y - 12), (x + 2 + u * 0.4, y - 5), (x + 4, y + 3)], 'A',
                back=1, tex='bois')  # fmt: skip
            a.p([(x - 1.2 + u * 0.7, y - 7), (x + u, y - 11), (x + 1.4 + u * 0.7, y - 7)], 9, back=1)
    a.l([(9, 42), (32, 45), (56, 42)], 1.8, 1.8, 'B', back=1, tex='lisse')
    a.p([(25, 44), (39, 44), (38, 53), (26, 53)], 'B', back=1, tex='bois')
    a.e(29.5, 47, 2.2, 1.9, 15, back=1)
    a.e(34.5, 47, 2.2, 1.9, 15, back=1)
    a.p([(27.5, 47.5), (36.5, 47.5), (32, 52)], 15, back=1)
    return a


def herissade_icone(a):
    for x0, y0, x1, y1 in ((8, 22, 0, 18), (10, 17, 3, 6), (14, 14, 12, 0), (19, 14, 23, 1), (22, 18, 31, 8),
                           (24, 24, 31, 22)):  # fmt: skip
        pieu(a, x0, y0, x1, y1, 2.6)
    a.b([(3, 29), (5, 17), (16, 11), (27, 18), (29, 29), (16, 31)], 'A')
    for x in (6, 25):
        a.e(x, 29, 4, 2.6, 'B')
    a.b([(8, 19), (16, 16), (24, 19), (22, 27), (16, 29), (10, 27)], 'B')
    for x in (12, 20):
        a.e(x, 20.5, 1.7, 1.9, 2, noline=1)
        point(a, x - 0.5, 20.5, 1)
    a.e(16, 24, 1.8, 1.4, 1)
    a.l([(2, 30), (30, 26)], 1.2, 1.0, 2)
    for x in (7, 15, 23):
        a.l([(x, 29.3 - (x - 2) / 7), (x + 3, 28.9 - (x - 2) / 7)], 1.2, 1.2, 15, noline=1)


# ---------------------------------------------------------------- Tisonnet, Brasérénade
CHARBON = '#1a0c12 #ffffff #34202c #503240 #744a52 #a26e6e #a82e1a #e65c1a #ff9c2c #ffdc62 #2e3064 #464e90 #6c78bc #a4b2e6 #ff86a0'


def flamme(a, x, y, h, w, penche=0, **o):
    """une flamme à trois coeurs"""
    for k, c in ((1.0, 7), (0.68, 9), (0.38, 10)):
        W, H = w * k, h * k
        a.p(courbe([(x + penche * k, y - H), (x + W * 0.45, y - H * 0.5), (x + W * 0.62, y - H * 0.16), (x, y + 1),
                    (x - W * 0.62, y - H * 0.16), (x - W * 0.45, y - H * 0.48), (x + penche * k, y - H)], 5), c, **o)  # fmt: skip


def note(a, x, y, c=9, **o):
    a.e(x, y, 2.4, 1.9, 1, rot=-20, **o)
    a.l([(x + 1.6, y), (x + 1.6, y - 7), (x + 4.6, y - 4.5)], 1.2, 1.0, 1, **o)
    a.e(x, y, 1.4, 1.0, c, rot=-20, noline=1, **o)
    trait(a, [(x + 1.6, y - 1), (x + 1.6, y - 6.6), (x + 4.4, y - 4.6)], c, 0.45, **o)


def braises(a, pts, **o):
    """des craquelures de braise dans le poil"""
    for ligne in pts:
        trait(a, ligne, 8, 0.8, **o)
        trait(a, ligne[:2], 10, 0.45, **o)


# Tisonnet : un chat en miche, pattes rentrées, ronronnant sur son coussin ; sa queue est un tisonnier rougi.
def tisonnet():
    a = D(CHARBON, 'poil')
    # le coussin
    a.b([(5, 52), (20, 49), (46, 49), (61, 52), (58, 61), (33, 63), (8, 61)], 'C', tex='tissu')
    trait(a, courbe([(8, 57), (33, 60), (58, 57)]), 14, 0.6)
    for x, s_ in ((4, -1), (61, 1)):
        a.e(x, 53, 2, 2, 8)
        for d in (-2, 0, 2):
            trait(a, [(x, 54), (x + d + s_, 60)], 9, 0.5)
    # la queue-tisonnier, droite et fière, au bout incandescent
    a.l(courbe([(46, 49), (55, 47), (56, 36), (56, 22)]), 2.8, 1.8, 'A', tex='metal')
    for y in (30, 33, 36):
        trait(a, [(54, y + 1), (58, y - 1)], 1, 0.55)
    a.l([(56, 24), (56, 9)], 2.2, 1.8, 8)
    a.l([(56, 16), (62, 14), (61, 8)], 1.6, 1.0, 8)
    a.p([(54, 11), (56, 2), (58.5, 11)], 9)
    trait(a, [(56, 22), (56, 8)], 10, 0.8)
    point(a, 55.5, 4, 2)
    # la miche
    a.b([(10, 50), (13, 37), (24, 30), (40, 29), (50, 36), (53, 48), (46, 55), (16, 55)], 'A')
    braises(a, [[(40, 33), (44, 37), (43, 41), (47, 44)], [(48, 40), (50, 46)], [(33, 31), (37, 35)]])
    # les pattes rentrées : deux bouts dépassent
    for x in (20, 35):
        a.e(x, 53.5, 6, 3.6, 'B', face=1, tex='poil')
        for d in (-2, 1.6):
            trait(a, [(x + d, 54), (x + d, 57)], 7, 0.45, face=1)
    # la tête, enfoncée dans les épaules
    a.p([(10, 30), (10, 14), (23, 24)], 'A')
    a.p([(33, 23), (45, 13), (45, 31)], 'A')
    plat(a, [(12, 26), (12.5, 18), (20, 24)], 8)
    plat(a, [(36, 23), (43, 18), (42.5, 27)], 8)
    a.b([(8, 36), (14, 25), (28, 22), (41, 25), (47, 36), (42, 46), (28, 50), (14, 46)], 'A')
    for x, s_ in ((10, -1), (45, 1)):
        a.p([(x, 37), (x + s_ * 6, 42), (x, 42), (x + s_ * 3, 47), (x - s_ * 4, 45)], 'A')
    a.e(28, 42.5, 10, 6, 'B', face=1, tex='lisse')
    for x, y in ((28, 27), (23, 28), (33, 28)):
        trait(a, [(x, y - 2), (x, y + 2)], 8, 0.8, face=1)
    # les yeux mi-clos du bonheur
    for x in (19.5, 36.5):
        oeil(a, x, 34, 3.2, iris=10)
        if not Art.paupieres:
            plat(a, [(x - 4.5, 28.5), (x + 4.5, 28.5), (x + 4.5, 33), (x - 4.5, 33)], 5, face=1)
            trait(a, [(x - 4.4, 33), (x, 32.2), (x + 4.4, 33)], 1, 0.75, face=1)
    a.p([(26, 39), (30, 39), (28, 41.5)], 15, face=1)
    trait(a, [(23, 43), (25.5, 45), (28, 42.5), (30.5, 45), (33, 43)], 1, 0.6, face=1)
    for y0, y1 in ((41, 39), (44, 44.5)):
        trait(a, [(18, y0 + 0.5), (8, y1)], 10, 0.4, face=1)
        trait(a, [(38, y0 + 0.5), (48, y1)], 10, 0.4, face=1)
    # la chaleur et le ronron
    for x, y in ((20, 17), (28, 14), (36, 17)):
        trait(a, courbe([(x, y), (x - 2, y - 3), (x + 1, y - 6), (x - 1, y - 9)]), 9, 0.7)
    for x, y in ((3, 30), (4, 36)):
        trait(a, courbe([(x, y), (x + 1.5, y - 1.5), (x + 3, y)]), 15, 0.6)
    # de dos : l'échine qui couve, la base de la queue
    a.b([(14, 40), (20, 26), (36, 24), (47, 36), (44, 52), (18, 52)], 'A', back=1)
    for pts in ([(31, 25), (28, 33), (33, 40), (29, 50)], [(28, 33), (21, 37)], [(33, 40), (41, 43)], [(32, 29), (38, 31)]):
        trait(a, pts, 7, 1.5, back=1)
        trait(a, pts, 10, 0.55, back=1)
    a.e(46, 49, 4, 4, 8, back=1)
    a.e(46, 49, 2, 2, 10, back=1, noline=1)
    return a


# Brasérénade : debout sur son séant, crinière de flammes, elle chante à tue-tête en grattant un luth-brasero.
def braserenade():
    a = D(CHARBON, 'poil', icone=braserenade_icone)
    # la longue chevelure de flammes, derrière
    a.p(courbe([(26, 10), (44, 8), (50, 20), (57, 27), (52, 30), (60, 41), (50, 38), (51, 49), (41, 42), (36, 30),
                (20, 26), (18, 16), (26, 10)], 6), 7)  # fmt: skip
    a.p(courbe([(28, 13), (42, 12), (46, 22), (52, 30), (47, 31), (53, 38), (44, 35), (41, 40), (34, 24), (24, 18),
                (28, 13)], 6), 8, noline=1)  # fmt: skip
    trait(a, courbe([(40, 14), (45, 26), (48, 29)]), 9, 1.2)
    # la queue, enroulée devant, qui bat la mesure
    a.l(courbe([(38, 55), (52, 58), (61, 52), (58, 44), (53, 47)]), 3.4, 1.8, 'A')
    flamme(a, 53, 48, 9, 7, -2)
    # les cuisses et le buste droit
    a.e(19, 52, 8, 8.5, 'A')
    a.e(40, 52, 8, 8.5, 'A')
    a.b([(22, 28), (36, 28), (40, 42), (41, 56), (30, 59), (19, 56), (20, 42)], 'A')
    a.b([(24, 29), (30, 32), (36, 29), (35, 42), (30, 48), (25, 42)], 'B', face=1, tex='lisse')
    for x in (16, 43):
        a.e(x, 60, 5.4, 2.8, 'B', tex='lisse')
        trait(a, [(x, 60), (x, 63)], 7, 0.45)
    # la tête renversée qui chante
    a.p([(17, 14), (14, 2), (27, 8)], 'A')
    a.p([(33, 7), (43, 1), (43, 15)], 'A')
    plat(a, [(18, 11), (17, 6), (23, 9)], 8)
    plat(a, [(36, 8), (41, 5), (41, 12)], 8)
    a.b([(15, 17), (20, 8), (31, 5), (42, 10), (45, 19), (38, 28), (27, 30), (17, 25)], 'A')
    a.e(28, 23, 9, 6.5, 'B', face=1, tex='lisse')
    a.e(28, 24.5, 3.6, 4.2, 1, face=1)
    a.e(28, 26.5, 2.2, 2, 15, face=1, noline=1)
    a.p([(25.8, 19), (30.2, 19), (28, 21)], 15, face=1)
    for x, s_ in ((21, 1), (36, -1)):  # les yeux fermés par l'émotion, à demi
        oeil(a, x, 15.5, 2.7, iris=10)
        trait(a, [(x - 3.6, 12.6 - s_ * 0.8), (x + 3.6, 12.6 + s_ * 0.8)], 1, 0.8, face=1)
        trait(a, [(x - s_ * 3, 14), (x - s_ * 5.6, 12)], 1, 0.6, face=1)  # un long cil
    flamme(a, 30, 9, 11, 8, 3, face=1)
    for y in (22, 25):
        trait(a, [(20, y), (12, y - 1.5)], 10, 0.4, face=1)
        trait(a, [(36, y), (43, y - 2)], 10, 0.4, face=1)
    # le luth-brasero
    a.l([(27, 46), (8, 29)], 2.4, 2.4, 1, face=1)
    a.l([(27, 46), (8, 29)], 1.6, 1.6, 'C', face=1, tex='bois')
    a.p([(4, 29), (6, 24), (11, 27), (9, 32)], 'C', face=1)
    for x, y in ((4, 25), (12, 25.5), (4, 31)):
        a.e(x, y, 1.4, 1.4, 10, face=1)
    a.e(34, 47, 11.5, 10, 'C', rot=25, face=1, tex='bois')
    a.e(34, 47, 5.2, 5, 1, face=1)
    a.e(34, 47, 4, 3.8, 7, face=1, noline=1)
    flamme(a, 34, 50, 6, 6, 1, face=1)
    anneau(a, 34, 47, 8.5, 7.5, 0.5, 14, rot=25, face=1)
    for d in (-1.2, 1.2):
        trait(a, [(10, 29 + d), (41, 52 + d)], 10, 0.4, face=1)
    # les pattes : l'une plaque l'accord, l'autre gratte
    a.e(14, 36, 4.2, 3.6, 'A', face=1)
    a.e(43, 45, 4.6, 3.8, 'A', face=1)
    for d in (-1.6, 1.4):
        trait(a, [(14 + d, 35), (14 + d, 38)], 3, 0.45, face=1)
        trait(a, [(43 + d, 44), (43 + d, 47)], 3, 0.45, face=1)
    # la fenêtre où la braise répond, et les notes
    a.p([(51, 2), (63, 2), (63, 17), (51, 17)], 'C', tex='bois', face=1)
    a.p([(53, 4), (61, 4), (61, 15), (53, 15)], 1, face=1)
    flamme(a, 57, 15, 8, 6, 1, face=1)
    point(a, 55.4, 11, 2, face=1)
    point(a, 57.6, 11, 2, face=1)
    a.p([(50, 17), (64, 17), (63, 19.5), (51, 19.5)], 14, face=1)
    note(a, 4, 15, 9)
    note(a, 52, 29, 15)
    note(a, 6, 49, 10)
    # de dos : la chevelure de feu jusqu'aux reins et la sangle du luth
    a.p(courbe([(21, 12), (30, 7), (40, 12), (45, 24), (41, 26), (47, 38), (39, 37), (37, 49), (31, 41), (25, 50),
                (23, 39), (15, 40), (20, 27), (16, 25), (21, 12)], 6), 7, back=1)  # fmt: skip
    a.p(courbe([(24, 14), (30, 10), (38, 15), (39, 26), (41, 34), (35, 32), (33, 41), (29, 34), (24, 40), (23, 29),
                (20, 28), (24, 14)], 6), 8, back=1, noline=1)  # fmt: skip
    for pts in ([(27, 14), (26, 26), (29, 33)], [(34, 14), (36, 25), (34, 35)]):
        trait(a, courbe(pts), 9, 1.4, back=1)
    trait(a, courbe([(30, 12), (31, 20), (30, 27)]), 10, 1.0, back=1)
    a.l([(19, 34), (42, 52)], 2, 2, 'C', back=1, tex='tissu')
    a.e(33, 45, 2.2, 2.2, 10, back=1)
    return a


def braserenade_icone(a):
    a.p([(12, 4), (23, 4), (27, 13), (31, 21), (25, 19), (25, 24), (17, 14), (8, 10)], 8)
    a.l([(21, 28), (30, 27), (29, 21)], 1.8, 1.2, 'A')
    a.e(10, 26, 4.5, 4.5, 'A').e(20, 26, 4.5, 4.5, 'A')
    a.b([(11, 13), (19, 13), (21, 28), (9, 28)], 'A')
    a.p([(8, 7), (7, 0), (13, 4)], 'A').p([(18, 3), (23, 0), (22, 8)], 'A')
    a.b([(7, 9), (11, 3), (19, 3), (23, 9), (19, 15), (11, 15)], 'A')
    a.e(15, 12, 4.5, 3.2, 9)
    a.e(15, 12.6, 1.8, 2, 1)
    for x in (11.5, 18.5):
        a.e(x, 7.5, 1.8, 1.8, 2, noline=1)
        point(a, x - 0.5, 7.4, 1)
    a.l([(14, 22), (4, 14)], 1.2, 1.2, 'C')
    a.e(18, 23, 6, 5, 'C')
    a.e(18, 23, 2.6, 2.4, 9)
    a.e(16, 30.5, 3, 1.5, 9).e(7, 30, 3, 1.5, 9)


# ---------------------------------------------------------------- Salamoureux, Ardentendre
AMOUR = '#2c0a20 #ffffff #6e1234 #a81e40 #de4256 #ff8078 #b85a34 #ee9848 #ffcc86 #fff0c8 #7a2a7a #b8489c #ee74b4 #ffb4d8 #ffd83c'


def coeur(a, x, y, r, c, **o):
    a.p(courbe([(x, y - r * 0.45), (x + r * 0.55, y - r), (x + r, y - r * 0.4), (x + r * 0.65, y + r * 0.25), (x, y + r),
                (x - r * 0.65, y + r * 0.25), (x - r, y - r * 0.4), (x - r * 0.55, y - r), (x, y - r * 0.45)], 5), c, **o)  # fmt: skip


def doigts(a, x, y, ang, r=3, c='A', **o):
    """une petite patte ronde à trois doigts"""
    a.e(x, y, r, r, c, **o)
    for d in (-48, 0, 48):
        g = math.radians(ang + d)
        a.e(x + math.cos(g) * r * 1.15, y + math.sin(g) * r * 1.15, r * 0.42, r * 0.42, c, **o)


# Salamoureux : vu d'en haut, un S qui se tortille de timidité ; une patte sur la joue, la queue en coeur de feu.
def salamoureux():
    a = D(AMOUR, 'lisse')
    echine = courbe([(21, 24), (33, 31), (37, 41), (29, 48), (25, 54), (33, 59), (45, 57), (53, 50), (52, 42)], 10)
    # les pattes écartées
    for pts, ang in ((((28, 29), (41, 22), (45, 24)), -10), (((35, 40), (48, 41), (50, 36)), -60),
                     (((28, 48), (14, 48), (11, 44)), 215), (((27, 33), (20, 40), (14, 37)), 195)):  # fmt: skip
        a.l(list(pts), 3.2, 2.4, 'A')
        doigts(a, pts[-1][0], pts[-1][1], ang, 2.8)
    a.l(echine, 8.5, 1.8, 'A')
    # taches d'or et ligne du dos
    for k, r in ((8, 2.4), (20, 2.8), (31, 2.3), (42, 1.8), (52, 1.4)):
        x, y = echine[k]
        a.e(x + (1.6 if k % 2 else -1.6), y, r, r * 0.8, 15)
    a.l(echine[18:46], 0.6, 0.5, 12, noline=1)
    # la flamme en coeur au bout de la queue
    coeur(a, 52, 36, 9, 8)
    coeur(a, 52, 36.5, 6, 9, noline=1)
    coeur(a, 52, 37, 3, 10, noline=1)
    flamme(a, 57, 29, 7, 5, 2)
    # la grosse tête ronde, penchée
    a.b([(4, 22), (8, 11), (20, 7), (32, 11), (38, 22), (32, 32), (19, 35), (8, 31)], 'A')
    for x, y, g in ((8, 12, 225), (31, 11, 310)):  # les branchies en plumets
        for d in (-30, 8, 46):
            u, v = math.cos(math.radians(g + d)), math.sin(math.radians(g + d))
            a.l([(x, y), (x + u * 8, y + v * 8)], 1.3, 0.8, 'C')
            a.e(x + u * 8, y + v * 8, 1.6, 1.6, 'C')
    a.b([(8, 26), (14, 24), (21, 27), (28, 23), (34, 26), (28, 32), (19, 34), (11, 31)], 'B', face=1, tex='lisse', noline=1)
    oeil(a, 12.5, 19.5, 3.4, sens=1)
    oeil(a, 28, 20, 3.4, sens=1)
    for x, y in ((9, 26), (31.5, 26)):  # il rougit, très fort
        a.e(x, y, 4, 2.4, 12, face=1, noline=1)
        for d in (-2, 0.4):
            trait(a, [(x + d + 1, y - 1.4), (x + d, y + 1.4)], 2, 0.4, face=1)
    trait(a, [(17, 28), (18.5, 29.5), (20.5, 28.4), (22.5, 29.5), (24, 28)], 1, 0.6, face=1)
    point(a, 17, 23.5, 3, face=1)
    point(a, 23, 23.5, 3, face=1)
    # une patte sur la joue : oh là là
    a.l([(34, 40), (39, 33), (35, 29)], 4.0, 3.6, 1, face=1)
    doigts(a, 34, 28, 250, 4.0, 1, face=1)
    a.l([(34, 40), (39, 33), (35, 29)], 2.8, 2.4, 'A', face=1)
    doigts(a, 34, 28, 250, 2.9, 'A', face=1)
    point(a, 33.5, 27.5, 6, face=1)
    coeur(a, 44, 9, 4, 13)
    coeur(a, 38, 4, 2.4, 14)
    # de dos : la tête par derrière et l'échine tachetée jusqu'au coeur
    a.b([(7, 20), (20, 10), (34, 18), (31, 30), (12, 31)], 'A', back=1)
    for x, y, r in ((15, 17, 3), (26, 19, 3.6), (19, 26, 2.4)):
        a.e(x, y, r, r * 0.8, 15, back=1)
    a.l(echine[:30], 1.2, 1.0, 12, back=1, noline=1)
    for k, r in ((6, 2.0), (15, 3.2), (25, 2.6)):
        x, y = echine[k]
        a.e(x, y, r, r * 0.8, 15, back=1)
    return a


# Ardentendre : son corps se referme en un grand coeur autour d'un oisillon, que sa flamme réchauffe sans le brûler.
def ardentendre():
    a = D(AMOUR, 'ecaille', icone=ardentendre_icone)
    gauche = courbe([(21, 19), (9, 24), (7, 36), (15, 47), (25, 54), (33, 59)], 10)
    droite = courbe([(33, 59), (45, 50), (56, 39), (58, 25), (50, 16), (40, 17), (37, 25), (41, 29)], 10)
    # les flammes de sa crête, tout autour
    for pts, sens in ((gauche[10:-8], 1), (droite[10:-24], -1)):
        for k in range(0, len(pts) - 1, 9):
            x, y = pts[k]
            u, v = x - 32, y - 34
            d = math.hypot(u, v)
            bx, by = x + u / d * 6, y + v / d * 6
            flamme(a, bx, by + 3, 11, 8, u / d * 4)
    a.l(droite, 7.5, 1.6, 'A')
    a.l(gauche, 9, 7, 'A')
    # le ventre crème, côté intérieur du coeur
    for pts in (gauche[6:], droite[:-22]):
        dedans = [(x + (32 - x) * 0.17, y + (34 - y) * 0.17) for x, y in pts]
        a.l(dedans, 2.6, 1.4, 'B', noline=1, tex='lisse')
        for x, y in dedans[2::6]:
            u, v = 32 - x, 34 - y
            d = math.hypot(u, v) or 1
            trait(a, [(x - u / d * 2, y - v / d * 2), (x + u / d * 2, y + v / d * 2)], 8, 0.45)
    for pts in (gauche, droite):
        for x, y in pts[8:-12:11]:
            u, v = x - 32, y - 34
            d = math.hypot(u, v)
            a.e(x + u / d * 3, y + v / d * 3, 2, 1.8, 15)
    # la flamme douce et son petit protégé
    flamme(a, 32, 50, 22, 17, 2)
    a.e(32, 45, 5.6, 5, 10)
    for x in (29.6, 34.4):
        trait(a, [(x - 1.4, 43.6), (x, 45), (x + 1.4, 43.6)], 1, 0.5, face=1)
    a.p([(30.8, 46), (33.2, 46), (32, 48)], 8, face=1)
    a.l([(32, 40.5), (33, 38), (35, 39)], 0.7, 0.5, 10)
    # deux mains qui l'entourent sans serrer
    for x, y, g in ((20, 47, -10), (44, 46, 190)):
        a.l([(x - (8 if x < 32 else -8), y - 4), (x, y + 2)], 3.4, 2.8, 'A', face=1)
        doigts(a, x + (2 if x < 32 else -2), y + 3, g, 3, 'A', face=1)
    # la tête, inclinée sur lui
    for pts in ((((14, 12), (4, 3), (1, 10)), ), (((24, 8), (27, 0), (33, 2)), )):
        a.l(list(pts[0]), 2.8, 0.8, 'C')
    a.b([(8, 17), (14, 8), (26, 7), (34, 13), (37, 23), (34, 30), (25, 33), (14, 29)], 'A')
    a.b([(21, 24), (29, 21), (37, 24), (34, 30), (26, 33), (20, 30)], 'B', face=1, tex='lisse')
    for x, y in ((16, 19), (30, 16.5)):
        oeil(a, x, y, 3.1, sens=1, iris=8)
        trait(a, [(x - 4.4, y - 2.6), (x, y - 5), (x + 4.4, y - 2.8)], 3, 0.9, face=1)
    a.e(14, 26, 3.4, 2.2, 13, face=1, noline=1)
    a.e(36, 22.5, 2, 1.4, 13, face=1, noline=1)
    trait(a, [(25, 28), (28.5, 30), (32.5, 27)], 1, 0.65, face=1)
    point(a, 29, 24.5, 3, face=1)
    point(a, 33, 23.5, 3, face=1)
    flamme(a, 20, 9, 9, 7, -3, face=1)
    # de dos : la nuque, la crinière de feu le long de l'échine
    a.b([(9, 18), (20, 8), (33, 13), (34, 28), (16, 30)], 'A', back=1)
    for x, y, h in ((21, 17, 10), (16, 27, 10), (10, 37, 9), (16, 48, 8), (47, 49, 8), (54, 34, 9), (50, 22, 8)):
        flamme(a, x, y, h, h * 0.7, 0, back=1)
    coeur(a, 27, 23, 4, 15, back=1)
    coeur(a, 57, 9, 3.4, 13)
    coeur(a, 6, 56, 2.6, 14)
    coeur(a, 54, 59, 2, 13)
    return a


def ardentendre_icone(a):
    g = courbe([(10, 9), (4, 13), (4, 19), (10, 25), (16, 30)])
    d = courbe([(16, 30), (24, 23), (29, 15), (26, 7), (20, 7), (19, 13)])
    a.l(d, 3.6, 1, 'A')
    a.l(g, 4.4, 3.4, 'A')
    flamme(a, 16, 26, 13, 10, 1)
    a.e(16, 23, 3, 2.8, 10)
    point(a, 14.6, 22, 1)
    point(a, 16.8, 22, 1)
    a.b([(4, 8), (8, 3), (15, 3), (19, 9), (17, 15), (10, 16), (5, 13)], 'A')
    a.e(14, 13, 4.5, 2.8, 9, noline=1)
    for x in (8, 14.5):
        a.e(x, 8.5, 1.8, 1.9, 2, noline=1)
        point(a, x - 0.3, 8.5, 1)


# ---------------------------------------------------------------- Oublion, Amnésphinx
SABLE = '#2c1c2e #ffffff #6e5260 #a4887c #dcc8a4 #faeed0 #404c92 #6478c4 #8fb8ff #d8e8ff #4a3240 #765460 #b09c84 #d6c4a4 #ff7a5c'


def noeud(a, x, y, **o):
    """le fil rouge noué autour du doigt, pour ne pas oublier"""
    for s_ in (-1, 1):
        anneau(a, x + s_ * 2.8, y - 1.4, 2.4, 1.6, 0.8, 15, rot=s_ * 28, **o)
        a.l([(x, y), (x + s_ * 2.4, y + 4.4)], 0.9, 0.7, 15, noline=1, **o)
    a.e(x, y, 1.4, 1.4, 15, **o)


# Oublion : un lionceau qui allait dire quelque chose ; la bulle est restée vide et sa crinière s'efface par morceaux.
def oublion():
    a = D(SABLE, 'poil')
    # la queue, dont le pompon s'est détaché
    a.l(courbe([(38, 56), (50, 58), (55, 50), (51, 45)]), 2.4, 1.8, 'A')
    a.e(54.5, 37.5, 4, 4.5, 'C')
    for x, y in ((51.5, 43), (53, 41.5)):
        point(a, x, y, 13)
    # le corps assis, tout rond
    a.b([(20, 39), (34, 39), (41, 50), (39, 60), (15, 60), (13, 50)], 'A')
    a.b([(21, 41), (33, 41), (34, 52), (27, 56), (20, 52)], 6, face=1)
    for y in (44, 48):
        trait(a, [(24, y), (27, y + 2), (30, y)], 5, 0.5, face=1)
    a.e(39, 55, 7, 6, 'A')
    for x in (19, 34, 43):
        a.e(x, 60, 4.6, 2.8, 'A', tex='lisse')
        trait(a, [(x - 1, 60.5), (x - 1, 63)], 3, 0.45)
    # la crinière en houppes, à moitié gommée à droite
    for x, y, r in ((13, 28, 7), (15, 19, 7.5), (22, 13, 7.5), (31, 13, 6.5), (13, 36, 6.5), (20, 42, 5), (38, 18, 4.5)):
        a.e(x, y, r, r * 0.95, 'C')
    for x, y, c, t in ((44, 17, 13, 3.4), (48, 12, 14, 2.6), (45, 27, 13, 2.4), (52, 20, 14, 1.8), (43, 36, 13, 2.0),
                       (54, 10, 14, 1.2)):  # fmt: skip
        a.p([(x - t, y - t * 0.6), (x + t * 0.6, y - t), (x + t, y + t * 0.6), (x - t * 0.6, y + t)], c)
    # l'oreille restante, et l'autre qui n'est plus qu'un pointillé
    a.e(14, 15, 5, 5, 'A')
    a.e(14.5, 15.5, 2.4, 2.4, 9, noline=1)
    for g in range(160, 400, 30):
        point(a, 39 + 5 * math.cos(math.radians(g)), 13 + 5 * math.sin(math.radians(g)), 1)
    # la frimousse : les yeux en l'air, la bouche ronde
    a.b([(14, 27), (19, 19), (33, 18), (41, 26), (39, 37), (28, 42), (17, 37)], 'A')
    a.e(27, 34, 8, 5.8, 5, face=1)
    a.e(27, 34, 6.8, 4.8, 6, face=1, noline=1)
    for x, y in ((21.5, 33), (23, 35.5), (32, 33), (30.5, 35.5)):
        point(a, x, y, 4, face=1)
    for x in (20.5, 34):
        oeil(a, x, 26.5, 3.3, iris=7, sens=1)
        if not Art.paupieres:
            a.e(x + 1.4, 24.8, 1.7, 1.8, 1, face=1, noline=1)
            point(a, x + 0.6, 24, 2, face=1)
    trait(a, [(16, 21.5), (23, 19.5)], 3, 0.8, face=1)
    trait(a, [(31, 18.5), (38, 21.5)], 3, 0.8, face=1)
    a.p([(25.5, 30), (29.5, 30), (27.5, 32.5)], 11, face=1)
    a.e(27.5, 36, 2.6, 2.8, 1, face=1)
    a.e(27.5, 37.4, 1.5, 1.2, 15, face=1, noline=1)
    trait(a, [(27, 14), (30, 9), (27, 7)], 12, 0.8, face=1)  # la mèche en point d'interrogation
    # la patte levée : « ah, et aussi... »
    a.l([(36, 46), (45, 41), (46, 36)], 3.2, 2.8, 'A', face=1)
    a.e(46, 35, 4, 4, 'A', face=1, tex='lisse')
    trait(a, [(45, 32), (45, 35)], 3, 0.5, face=1)
    trait(a, [(48, 32.5), (48, 35)], 3, 0.5, face=1)
    noeud(a, 46, 38.5, face=1)
    # la bulle restée vide
    a.e(53, 12, 10, 8, 1, face=1)
    a.p([(46, 16), (41.5, 24), (51, 19)], 1, face=1)
    a.e(53, 12, 8.8, 6.8, 2, noline=1, face=1)
    a.p([(47.5, 16), (43.5, 21.5), (51, 18)], 2, noline=1, face=1)
    a.e(48.5, 12.5, 1.5, 1.5, 7, noline=1, face=1)
    a.e(53, 12.5, 1.2, 1.2, 8, noline=1, face=1)
    a.e(57, 12.5, 0.7, 0.7, 9, noline=1, face=1)
    # de dos : la crinière trouée et le fil oublié
    for x, y, r in ((20, 22, 8), (28, 17, 8), (36, 24, 7), (22, 34, 7.5), (33, 33, 8), (27, 27, 9)):
        a.e(x, y, r, r * 0.95, 'C', back=1)
    for x, y, t in ((36, 20, 3), (32, 37, 2.2), (40, 30, 1.8)):
        a.p([(x - t, y), (x, y - t), (x + t, y), (x, y + t)], 9, back=1)
    a.l(courbe([(27, 41), (25, 47), (31, 51), (28, 56)]), 1.0, 0.8, 15, back=1, noline=1)
    noeud(a, 27, 41, back=1)
    return a


# Amnésphinx : couché en sphinx sur sa stèle, immense et perplexe ; un morceau de sa coiffe s'est envolé avec la réponse.
def amnesphinx():
    a = D(SABLE, 'pierre', icone=amnesphinx_icone)
    # la stèle aux inscriptions effacées
    a.p([(2, 55), (62, 55), (62, 63), (2, 63)], 'C')
    trait(a, [(2, 57.5), (62, 57.5)], 14, 0.6)
    for k, x in enumerate(range(6, 60, 6)):
        if k in (3, 4, 7):
            point(a, x, 60, 12)
        else:
            trait(a, [(x, 59.5), (x + 2.5, 59.5), (x + 1, 62)], 11, 0.5)
    # l'arrière couché et la queue qui fait le point d'interrogation
    a.b([(28, 34), (43, 31), (57, 38), (60, 54), (30, 54)], 'A', tex='poil')
    a.e(49, 45, 10, 10, 'A', tex='poil')
    anneau(a, 49, 45, 8.6, 8.6, 0.7, 4, de=130, a_=300)
    a.e(48, 53, 8, 3.6, 'A', tex='lisse')
    a.l(courbe([(55, 52), (61, 45), (60, 30), (54, 26), (50, 30), (54, 35)]), 2.6, 1.4, 'A', tex='poil')
    a.e(54, 35.5, 3, 3.4, 'C')
    # la coiffe rayée, large comme une porte
    coiffe = [(14, 8), (24, 3), (34, 8), (41, 20), (46, 40), (34, 41), (14, 41), (2, 40), (7, 20)]
    a.p(coiffe, 'B', tex='tissu')
    for y in (13, 20, 27, 34):
        u = 3 + (y - 8) * 0.36
        a.p([(15 - u, y), (33 + u, y), (34 + u, y + 3), (14 - u, y + 3)], 14, noline=1)
    # le morceau qui manque, et qui s'en va
    a.p([(34, 9), (41, 20), (43, 28), (37, 27), (38, 22), (33, 20), (36, 16), (32, 13)], 1)
    a.p([(34.5, 11), (39.5, 20), (41, 26), (38.5, 25.5), (39.5, 21), (35, 19), (37.5, 15.5), (34, 13)], 7, noline=1)
    astre(a, 38, 22, 1.6, 10)
    a.p([(48, 6), (57, 3), (61, 12), (56, 15), (55, 11), (51, 13), (52, 9)], 'B', tex='tissu')
    trait(a, [(50, 7), (58, 6)], 14, 1.0)
    for x, y in ((46, 14), (44, 18), (59, 19), (45, 3)):
        a.e(x, y, 1.1, 1.1, 9)
    # le poitrail et les longues pattes allongées
    a.b([(14, 36), (34, 36), (38, 48), (32, 54), (14, 54), (10, 46)], 'A', tex='poil')
    a.p([(12, 38), (24, 45), (36, 38), (34, 43), (24, 50), (14, 43)], 'C', face=1, tex='lisse')
    a.e(24, 47, 3, 3.4, 9, face=1)
    point(a, 23, 45.5, 2, face=1)
    for x in (10, 29):
        a.b([(x - 1, 46), (x + 8, 46), (x + 8, 57), (x + 5, 59), (x - 6, 59), (x - 7, 54)], 'A', tex='lisse')
        for d in (-3.5, -0.5):
            trait(a, [(x + d, 55.5), (x + d, 59)], 3, 0.5)
    noeud(a, 35, 52, face=1)
    # la face, royale et complètement perdue
    for x, s_ in ((11, -1), (37, 1)):
        a.p([(x, 17), (x + s_ * 8, 13), (x + s_ * 3, 25)], 'A', face=1, tex='lisse')
    a.b([(12, 17), (18, 12), (30, 12), (36, 18), (35, 29), (30, 36), (18, 36), (13, 29)], 'A', face=1, tex='lisse')
    a.p([(12, 14), (24, 9), (36, 14), (36, 17), (24, 13), (12, 17)], 'C', face=1, tex='lisse')
    a.p([(24, 8), (27, 12), (24, 17), (21, 12)], 15, face=1)
    point(a, 23, 11, 2, face=1)
    oeil(a, 18.5, 23, 3.2, iris=8, sens=-1)
    oeil(a, 30, 23, 3.2, iris=8, sens=1)
    for x in (18.5, 30):
        trait(a, [(x - 4.6, 23.2), (x - 6.4, 21.6)], 1, 0.6, face=1)
    trait(a, [(14, 18.5), (22, 17)], 3, 0.8, face=1)
    trait(a, [(26, 18.5), (33.5, 16)], 3, 0.8, face=1)
    a.p([(22, 27), (26, 27), (24, 29.5)], 11, face=1)
    trait(a, [(20, 32.5), (22.5, 31.6), (25, 32.8), (28, 31.8)], 1, 0.6, face=1)
    a.p([(21, 36), (27, 36), (26, 41), (22, 41)], 'B', face=1, tex='lisse')  # la barbiche rayée
    trait(a, [(22, 38.5), (26, 38.5)], 14, 0.5, face=1)
    # de dos : la coiffe nouée en natte, qui s'effrite
    a.l([(24, 36), (24, 52)], 3.6, 2.0, 'B', back=1, tex='tissu')
    for y in (38, 43, 48):
        trait(a, [(20.5, y), (27.5, y + 1.5)], 14, 1.0, back=1)
    a.p([(24, 51), (28, 58), (24, 56), (20, 58)], 'C', back=1)
    noeud(a, 24, 36, back=1)
    for x1 in (8, 16, 32, 40):
        trait(a, courbe([(24, 6), ((24 + x1) / 2, 18), (x1, 39)]), 7, 0.55, back=1)
    a.p([(24, 9), (28, 14), (24, 20), (20, 14)], 'C', back=1, tex='lisse')
    astre(a, 24, 14.5, 2.6, 15, back=1)
    return a


def amnesphinx_icone(a):
    a.p([(1, 27), (31, 27), (31, 31), (1, 31)], 'C')
    a.b([(14, 17), (23, 15), (29, 20), (30, 27), (14, 27)], 'A')
    a.l([(27, 26), (30, 20), (28, 13), (25, 15)], 1.3, 1.0, 'A')
    coiffe = [(6, 4), (11, 1), (17, 4), (20, 11), (23, 20), (1, 20), (3, 11)]
    a.p(coiffe, 'B')
    for y in (7, 11, 15):
        a.p([(4, y), (19, y), (20, y + 1.6), (3, y + 1.6)], 14, noline=1)
    a.p([(17, 5), (21, 13), (17, 13), (18, 9), (16, 8)], 1)
    a.p([(23, 3), (28, 2), (30, 7), (26, 8)], 'B')
    a.b([(6, 8), (9, 6), (15, 6), (18, 9), (16, 16), (12, 18), (8, 16)], 'A')
    for x in (9.5, 14.5):
        a.e(x, 11, 1.6, 1.8, 2, noline=1)
        point(a, x - 0.5, 11, 1)
    trait(a, [(10.5, 15), (13.5, 15)], 1, 0.6)
    a.l([(6, 22), (5, 27)], 2.6, 2.4, 'A').l([(17, 22), (18, 27)], 2.6, 2.4, 'A')
    a.e(12, 21, 1.8, 2, 15)


# ---------------------------------------------------------------- Ricochat
GALET = '#2a1216 #ffffff #7c2c1c #b4502a #ea8a38 #ffc068 #b08478 #e2c4ac #fff0da #fffcf2 #1c4a80 #2c7cb4 #5fc8e8 #c2f0fa #ff7a96'


# Ricochat : en plein bond au-dessus de l'eau, roulé en galet, un clin d'oeil ; les ronds derrière lui comptent ses sauts.
def ricochat():
    a = D(GALET, 'poil', icone=ricochat_icone)

    def rond(x, y, rx, ry):
        a.e(x, y, rx, ry, 11)
        a.e(x, y - 0.3, rx - 1.1, max(0.6, ry - 0.9), 13, noline=1)
        if rx > 4:
            a.e(x, y - 0.1, rx - 2.8, max(0.5, ry - 1.8), 12, noline=1)

    # les ricochets : de plus en plus petits au loin
    rond(19, 57, 16, 5)
    rond(43, 56, 8, 2.8)
    rond(55, 50, 5, 1.8)
    rond(60, 44, 3, 1.2)
    # la gerbe d'eau sous lui
    for x, y, g in ((9, 54, -115), (16, 52, -95), (27, 53, -70), (33, 55, -45)):
        u, v = math.cos(math.radians(g)), math.sin(math.radians(g))
        a.l([(x, y + 2), (x + u * 6, y + v * 6)], 1.8, 0.4, 'C', tex='lisse')
        a.e(x + u * 10, y + v * 10, 1.2, 1.4, 14)
    # la queue en fouet rayé
    q = courbe([(44, 28), (54, 27), (58, 18), (53, 9), (47, 11), (49, 16)], 9)
    a.l(q, 4.4, 2.2, 'A')
    for k in range(6, len(q) - 6, 8):
        a.l(q[k : k + 3], 4.3 - k / 24, 4.1 - k / 24, 3, noline=1)
    a.l(q[-6:], 2.6, 2.2, 'B')
    # la patte arrière du fond, et le corps en arc
    a.l([(43, 36), (50, 42), (47, 46)], 3.2, 2.4, 3)
    a.e(46.5, 46.5, 3.4, 2.8, 7)
    a.b([(18, 30), (26, 18), (40, 18), (50, 27), (49, 39), (40, 43), (34, 34), (24, 41)], 'A')
    for x, y in ((31, 19), (38, 20), (44, 24)):
        a.p([(x - 2, y - 1), (x + 3, y), (x, y + 8)], 4, noline=1)
    a.b([(24, 38), (30, 31), (40, 36), (44, 41), (36, 41)], 'B', tex='lisse')
    # la patte arrière repliée
    a.e(43, 37, 7, 6.5, 'A')
    a.l([(44, 40), (36, 45)], 3, 2.4, 'A')
    a.e(35, 45.5, 3.6, 2.8, 'B', tex='lisse')
    # les oreilles couchées par le vent
    a.p([(7, 24), (12, 5), (22, 18)], 'A')
    a.p([(23, 17), (41, 8), (33, 28)], 'A')
    plat(a, [(10, 21), (13, 11), (19, 18)], 15)
    plat(a, [(26, 18), (36, 12), (31, 23)], 15)
    # la tête
    a.b([(5, 29), (10, 19), (22, 15), (33, 22), (34, 34), (24, 43), (11, 41)], 'A')
    a.b([(8, 34), (14, 31), (19, 33), (24, 30), (30, 34), (25, 41), (14, 42)], 'B', face=1, tex='lisse')
    for x, y in ((17, 17), (21, 16.5), (25, 18)):
        trait(a, [(x, y), (x - 1, y + 5)], 3, 0.9, face=1)
    # un oeil grand ouvert, l'autre qui cligne
    oeil(a, 12.5, 28, 3.6, iris=13, sens=-1)
    if Art.paupieres:
        trait(a, [(21.5, 28), (25, 29.5), (29, 27.5)], 1, 0.8, face=1)
    else:
        trait(a, [(21.5, 29.5), (25.5, 26), (29.5, 28.5)], 1, 1.0, face=1)
    a.p([(15.5, 33), (20, 33), (17.8, 35.5)], 15, face=1)
    a.p([(14, 37), (23, 36.5), (20, 41), (16, 40.5)], 1, face=1, noline=1)
    a.e(19, 40, 2.4, 2, 15, face=1, noline=1)
    for y0, y1 in ((34, 32), (36.5, 37)):
        trait(a, [(10, y0), (1, y1)], 2, 0.45, face=1)
        trait(a, [(25, y0 - 1), (36, y1 - 2)], 2, 0.45, face=1)
    # les pattes de devant, jointes sous le menton
    for x, y in ((12, 46), (25, 47)):
        a.l([(x + 4, y - 6), (x, y)], 3.4, 2.8, 'A', face=1)
        a.e(x, y, 4, 3.2, 'B', face=1, tex='lisse')
        for d in (-1.6, 1.2):
            trait(a, [(x + d, y), (x + d, y + 3)], 7, 0.45, face=1)
    # de dos : l'échine tigrée
    a.b([(10, 26), (22, 16), (34, 24), (33, 36), (15, 39)], 'A', back=1)
    for y, w in ((21, 6), (27, 9), (33, 8)):
        a.p([(22 - w, y), (22, y + 3.5), (22 + w, y), (22, y + 1.4)], 3, back=1)
    for x, y in ((37, 24), (43, 29), (46, 35)):
        a.p([(x - 4, y - 2), (x + 2, y + 1), (x - 3, y + 4), (x - 1, y + 1)], 3, back=1)
    # les gouttes et le vent
    for x, y in ((4, 12), (60, 34), (3, 46)):
        a.p([(x, y - 3.4), (x + 2, y + 0.4), (x, y + 2), (x - 2, y + 0.4)], 'C')
    for x0, y0, x1 in ((54, 32, 62), (51, 38, 58)):
        trait(a, [(x0, y0), (x1, y0 - 2)], 2, 0.55)
    return a


def ricochat_icone(a):
    a.e(9, 28, 8, 2.8, 13).e(9, 28, 5, 1.4, 12, noline=1)
    a.e(23, 27, 4, 1.6, 13).e(29, 23, 2, 1, 13)
    a.l(courbe([(21, 14), (27, 13), (29, 8), (26, 4), (23, 6)]), 2.4, 1.6, 'A')
    a.b([(9, 14), (14, 9), (21, 10), (25, 15), (24, 20), (19, 21), (16, 17), (11, 20)], 'A')
    a.e(20, 22, 2.6, 2, 'B')
    a.p([(3, 11), (5, 2), (11, 8)], 'A').p([(11, 8), (20, 4), (17, 13)], 'A')
    a.b([(2, 14), (6, 8), (12, 7), (17, 12), (16, 19), (11, 22), (4, 20)], 'A')
    a.e(8.5, 18, 5.5, 3.6, 9, noline=1)
    a.e(6, 13, 2.2, 2.4, 2, noline=1)
    point(a, 5.2, 12.8, 1)
    trait(a, [(11, 14), (13, 12.4), (15, 13.6)], 1, 0.7)
    a.p([(7.5, 16), (10, 16), (8.8, 17.4)], 15, noline=1)
    a.e(6, 23, 2.4, 2, 'B').e(13, 23, 2.4, 2, 'B')


# ---------------------------------------------------------------- Mnémoria
MEMOIRE = '#2e1634 #ffffff #8c6478 #c49c98 #f2dcb6 #fffaee #561e58 #8a347a #c85a94 #f8a0bc #94581e #d0942c #ffd35a #fff3b0 #9ce4ff'


def plume(a, pts, w, c='B', nerf=8, **o):
    """une longue plume le long des points donnés"""
    q = courbe(pts, 10)
    n = len(q)
    g, d = [], []
    for i, (x, y) in enumerate(q):
        x0, y0 = q[max(0, i - 1)]
        x1, y1 = q[min(n - 1, i + 1)]
        L = math.hypot(x1 - x0, y1 - y0) or 1
        r = w * math.sin(math.pi * (0.12 + 0.86 * i / (n - 1)))
        g.append((x - (y1 - y0) / L * r, y + (x1 - x0) / L * r))
        d.append((x + (y1 - y0) / L * r, y - (x1 - x0) / L * r))
    a.p(g + d[::-1], c, **o)
    trait(a, q[2:-5], nerf, 0.45, **o)


def bulle(a, x, y, r, **o):
    """le souvenir qu'elle vous aide à retrouver : une petite maison à la fenêtre allumée, sous son ciel"""
    a.e(x, y, r + 1.1, r + 1.1, 1, **o)
    a.e(x, y, r, r, 15, noline=1, **o)
    a.p([(x - 6, y), (x, y - 5.5), (x + 6, y)], 8, noline=1, **o)
    a.p([(x - 4.2, y), (x + 4.2, y), (x + 4.2, y + 5.6), (x - 4.2, y + 5.6)], 2, noline=1, **o)
    a.p([(x - 1.5, y + 1.5), (x + 1.8, y + 1.5), (x + 1.8, y + 4.4), (x - 1.5, y + 4.4)], 13, noline=1, **o)
    trait(a, [(x - r * 0.72, y - r * 0.3), (x - r * 0.3, y - r * 0.72)], 2, 0.6, **o)


def scene(a, x, y, quoi, **o):
    """la petite scène peinte au bout d'une plume : un médaillon de nuit, et deux couleurs"""
    a.e(x, y, 4.6, 4.6, 12, **o)
    a.e(x, y, 3.8, 3.8, 7, noline=1, **o)

    def px(pts, c):
        a.p([(x + u, y + v) for u, v in pts], c, noline=1, **o)

    if quoi == 'lune':  # la lune sur l'eau
        a.e(x + 0.4, y - 1, 1.9, 1.9, 14, noline=1, **o)
        a.e(x + 1.4, y - 1.6, 1.6, 1.6, 7, noline=1, **o)
        trait(a, [(x - 2.6, y + 1.8), (x + 2.6, y + 1.8)], 15, 0.55, **o)
    elif quoi == 'fleur':
        trait(a, [(x, y), (x, y + 3)], 15, 0.55, **o)
        for u, v in ((0, -2.2), (1.7, -0.8), (-1.7, -0.8), (0, 0.6)):
            a.e(x + u, y + v, 1.2, 1.2, 10, noline=1, **o)
        a.e(x, y - 0.8, 0.9, 0.9, 13, noline=1, **o)
    elif quoi == 'bateau':
        px([(-0.4, -3), (2.6, 0.4), (-0.4, 0.4)], 2)
        px([(-3, 1), (3, 1), (1.8, 2.8), (-1.8, 2.8)], 13)
    elif quoi == 'coeur':
        coeur(a, x, y + 0.2, 2.9, 10, noline=1, **o)
    else:  # une étoile filante
        astre(a, x + 0.8, y - 0.6, 2.8, 14, 0.36, **o)
        trait(a, [(x - 2.6, y + 2.6), (x - 0.4, y + 0.6)], 15, 0.55, **o)


def goutte(a, rx, ry, bx, by, w, c, **o):
    """une plume en goutte : fine à la naissance, large et ronde au bout ; rend le centre du bout"""
    d = math.hypot(bx - rx, by - ry)
    u, v = (bx - rx) / d, (by - ry) / d
    t0 = d - w  # le centre du bout rond

    def P(t, l):
        return (rx + u * t - v * l, ry + v * t + u * l)

    tour = [P(t0 + w * math.cos(k), w * math.sin(k)) for k in np.linspace(-math.pi / 2, math.pi / 2, 11)]
    pts = [P(0, -1), P(t0 * 0.4, -w * 0.55), P(t0 * 0.75, -w * 0.9)] + tour
    pts += [P(t0 * 0.75, w * 0.9), P(t0 * 0.4, w * 0.55), P(0, 1)]
    a.p(pts, 1, **o)  # le liseré qui détache chaque plume de sa voisine
    cx, cy = P(t0, 0)
    a.p([(x + (cx - x) * 0.07, y + (cy - y) * 0.07) for x, y in pts], c, **o)
    trait(a, [P(t0 * 0.3, 0), P(t0 - w * 0.6, 0)], 9 if c == 'B' else 4, 0.5, **o)
    return cx, cy


def grande_aile(a, rx, ry, grandes, petites, **o):
    """une aile en queue de paon : les grandes plumes à ocelles, un rang de petites par-dessus, du duvet à la naissance"""
    for bx, by, quoi in grandes:
        cx, cy = goutte(a, rx, ry, bx, by, 6.2, 'A', **o)
        scene(a, cx, cy, quoi, **o)
    for bx, by in petites:
        cx, cy = goutte(a, rx, ry, bx, by, 4.4, 'B', **o)
        a.e(cx, cy, 1.5, 1.5, 13, noline=1, **o)
    for dx, dy, r in ((-4, -4, 3.2), (1, -6, 3.4), (5, -2, 3.2), (-1, -1, 3.8), (4, 3, 2.8), (-5, 1, 2.6)):
        a.e(rx + dx, ry + dy, r, r, 'A', tex='plume', **o)
        trait(a, courbe([(rx + dx - 2, ry + dy + 0.5), (rx + dx, ry + dy + 2), (rx + dx + 2, ry + dy + 0.5)]), 4, 0.45, **o)


# Mnémoria : une grande chatte ailée assise, calme ; chaque plume de son aile garde un souvenir, et elle en tend un.
def mnemoria():
    a = D(MEMOIRE, 'poil', icone=mnemoria_icone)
    grande_aile(a, 35, 43, ((33, 3, 'etoile'), (48, 6, 'lune'), (60, 17, 'fleur'), (62, 32, 'bateau'),
                            (57, 47, 'coeur')), ((34, 22), (43, 23), (48, 30), (49, 39), (45, 46)), face=1)  # fmt: skip
    # la queue ramenée autour d'elle
    a.l(courbe([(46, 54), (58, 55), (58, 61), (44, 61.5), (32, 60)]), 3.6, 2.4, 'A')
    a.l(courbe([(40, 61.5), (32, 60)]), 2.8, 2.0, 'B', noline=1)
    # le corps assis : poitrail droit, hanche ronde
    a.b([(18, 32), (31, 31), (38, 40), (47, 48), (46, 59), (24, 60), (18, 48)], 'A')
    a.e(39, 51, 10, 9, 'A')
    anneau(a, 39, 51, 8.6, 7.6, 0.6, 4, de=150, a_=320)
    a.e(39, 59.8, 5.6, 2.6, 'A', tex='lisse')
    # la patte posée
    a.l([(26, 44), (25, 59)], 4.0, 3.0, 'A')
    a.e(24, 60, 5.2, 2.8, 'A', tex='lisse')
    for x in (22, 25.5):
        trait(a, [(x, 60.5), (x, 63)], 3, 0.45)
    # le long cou droit et le jabot
    a.p([(16, 27), (30, 26), (32, 38), (19, 39)], 'A')
    a.b([(18, 31), (24, 34), (31, 31), (28, 41), (26, 39), (24, 47), (22, 39), (20, 41)], 6, face=1)
    trait(a, [(24, 37), (24, 43)], 5, 0.55, face=1)
    # la tête fine, le menton haut ; deux longues oreilles couchées de côté, rien au sommet
    for pts, dedans in (([(11, 19), (5, 9), (8, 8), (20, 13)], [(12, 17), (8, 11), (10, 10.5), (17, 13.5)]),
                        ([(26, 13), (38, 7), (40, 10), (34, 20)], [(29, 13.5), (36.5, 9.5), (37.5, 11), (33, 17)])):  # fmt: skip
        a.p(courbe(pts, 5), 'A')
        a.p(dedans, 9, noline=1)
    a.b([(10, 20), (14, 13), (23, 10), (32, 13), (36, 21), (31, 28), (23, 32), (15, 28)], 'A', tex='lisse')
    a.e(23, 26, 6.4, 3.8, 6, face=1, noline=1)
    a.e(23, 15, 1.8, 2.4, 13, face=1)
    point(a, 22, 13.6, 2, face=1)
    for x, y, s_ in ((16.5, 21.5, -1), (29.5, 21.5, 1)):
        oeil(a, x, y, 3.3, iris=12)
        if not Art.paupieres:  # la paupière douce
            a.p([(x - 4.4, y - 5.4), (x + 4.4, y - 5.4), (x + 4.4, y - 2.4), (x, y - 3.4), (x - 4.4, y - 2.4)], 5, face=1,
                noline=1)  # fmt: skip
            trait(a, courbe([(x - 4, y - 2), (x, y - 3.4), (x + 4, y - 2)]), 1, 0.55, face=1)
        trait(a, [(x + s_ * 3.4, y - 1.4), (x + s_ * 5.8, y - 2.8)], 3, 0.5, face=1)
    a.p([(21.4, 24.6), (24.6, 24.6), (23, 26.6)], 1, face=1, noline=1)
    trait(a, courbe([(19.8, 27.4), (21.4, 28.8), (23, 27), (24.6, 28.8), (26.2, 27.4)]), 1, 0.55, face=1)
    for x, s_ in ((15, -1), (31, 1)):
        trait(a, [(x, 26), (x + s_ * 6, 25)], 2, 0.45, face=1)
    # la patte tendue, et l'unique souvenir au bout
    a.l([(27, 43), (21, 50), (16, 47)], 3.8, 2.8, 'A', face=1)
    bulle(a, 9.5, 47, 8.2, face=1)
    a.e(16.5, 49.5, 3.8, 3.0, 'A', face=1, tex='lisse')
    for d in (-1.4, 1.2):
        trait(a, [(16.5 + d, 47), (16.5 + d - 0.8, 49.5)], 3, 0.45, face=1)
    # de dos : l'aile déployée et ses cinq souvenirs, puis la nuque et les deux oreilles de la chatte, à côté
    grande_aile(a, 30, 46, ((7, 45, 'etoile'), (7, 31, 'coeur'), (11, 18, 'bateau'), (21, 9, 'fleur'),
                            (35, 8, 'lune')), ((17, 40), (19, 31), (26, 25), (34, 24)), back=1)  # fmt: skip
    a.p([(34, 30), (49, 30), (48, 40), (45, 50), (33, 50), (36, 40)], 1, back=1)
    a.p([(35, 30), (48, 30), (47, 40), (44, 49), (34, 49), (37, 40)], 'A', back=1)
    for pts in ([(33, 22), (30, 9), (34, 9), (42, 17)], [(43, 17), (52, 9), (55, 11), (51, 24)]):
        a.p(courbe(pts, 5), 1, back=1)
        cx = sum(x for x, _ in pts) / 4
        cy = sum(y for _, y in pts) / 4
        a.p(courbe([(x + (cx - x) * 0.14, y + (cy - y) * 0.14) for x, y in pts], 5), 'A', back=1)
    a.e(42, 24, 11.5, 10.5, 1, back=1)
    a.e(42, 24, 10.5, 9.5, 'A', back=1)
    for x, y in ((42, 18), (38, 21), (46, 21)):  # les rayures pâles de la nuque
        trait(a, [(x, y), (x + (x - 42) * 0.2, y + 5)], 4, 0.8, back=1)
    for y in (36, 41):
        trait(a, courbe([(38, y), (41, y + 2), (44, y)]), 4, 0.6, back=1)
    return a


def mnemoria_icone(a):
    for k, (bx, by) in enumerate(((16, 3), (23, 3), (28, 7), (29, 14), (28, 21))):
        plume(a, [(17, 20), ((17 + bx) / 2 + 1, (by + 20) / 2 - 2), (bx, by)], 2.8, 'B' if k % 2 == 0 else 'A')
        a.e(bx - (bx - 17) * 0.18, by - (by - 20) * 0.18, 1.3, 1.3, 15 if k % 2 == 0 else 7, noline=1)
    a.b([(10, 16), (17, 16), (24, 25), (23, 30), (12, 30), (10, 24)], 'A')
    a.p([(3, 11), (3.5, 3), (10, 8)], 'A').p([(13, 8), (19, 3), (19, 12)], 'A')
    a.b([(3, 12), (7, 7), (15, 7), (19, 12), (16, 17), (11, 18), (6, 17)], 'A')
    for x in (7.5, 14.5):
        a.e(x, 12, 1.8, 1.9, 2, noline=1)
        point(a, x - 0.5, 12, 1)
    point(a, 10.5, 15, 8)
    a.e(6, 24, 5, 5, 1)
    a.e(6, 24, 4, 4, 15, noline=1)
    a.p([(3, 24), (6, 21), (9, 24)], 8, noline=1).p([(4, 24), (8, 24), (8, 27), (4, 27)], 2, noline=1)


ARTS = {'Brindouille': brindouille, 'Broussaille': broussaille, 'Sylvabri': sylvabri,
        'Fumignon': fumignon, 'Brumeloup': brumeloup, 'Loubrouillard': loubrouillard,
        'Pelotin': pelotin, 'Tricoton': tricoton, 'Mailleureux': mailleureux,
        'Boulonne': boulonne, 'Engrenard': engrenard, 'Piquépin': piquepin, 'Hérissade': herissade,
        'Tisonnet': tisonnet, 'Brasérénade': braserenade, 'Salamoureux': salamoureux, 'Ardentendre': ardentendre,
        'Oublion': oublion, 'Amnésphinx': amnesphinx, 'Ricochat': ricochat, 'Mnémoria': mnemoria}
