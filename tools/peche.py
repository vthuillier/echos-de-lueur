"""La pêche : la canne tenue par le héros, le bouchon, les ronds dans l'eau, ce qu'on remonte, et les cases d'eau.

La scène elle-même est dans src/annexe/peche.c. À lancer seul pour voir les images (build/peche.png).
"""

import numpy as np
from pix import png

# couleurs de la palette des sprites de la pêche ; les trois dernières ne sont pas assombries par la nuit
COULEURS = [
    (255, 0, 255),
    (29, 20, 48),  # 1 contour
    (255, 255, 255),  # 2 blanc
    (232, 178, 92),  # 3 bois clair
    (146, 88, 50),  # 4 bois sombre
    (236, 80, 66),  # 5 rouge
    (150, 42, 60),  # 6 rouge sombre
    (170, 222, 255),  # 7 eau claire
    (236, 250, 255),  # 8 écume
    (88, 150, 214),  # 9 eau moyenne
    (30, 56, 108),  # 10 l'ombre sous l'eau
    (150, 154, 170),  # 11 gris
    (90, 150, 90),  # 12 vert d'algue
    (255, 250, 232),  # 13 bulle
    (232, 60, 60),  # 14 point d'exclamation
    (29, 20, 48),  # 15 contour de la bulle
]


def toile(w, h):
    return np.zeros((h, w), np.uint8)


def point(t, x, y, c):
    if 0 <= y < t.shape[0] and 0 <= x < t.shape[1]:
        t[y, x] = c


def borde(t, c=1):
    """Un contour d'un pixel autour de tout ce qui est dessiné."""
    plein = t > 0
    voisin = np.zeros_like(plein)
    voisin[1:] |= plein[:-1]
    voisin[:-1] |= plein[1:]
    voisin[:, 1:] |= plein[:, :-1]
    voisin[:, :-1] |= plein[:, 1:]
    t[voisin & ~plein] = c
    return t


def dessin(lignes, couleurs):
    """Un dessin écrit à la main : un caractère par pixel, « . » pour le vide."""
    t = toile(16, 16)
    for y, r in enumerate(lignes):
        for x, c in enumerate(r):
            if c != '.':
                t[y, x] = couleurs[c]
    return t


# ---- la canne. Les points sont donnés depuis le coin haut gauche de la case du héros (son dessin commence 18 pixels
# plus haut) : la main, la courbure, la pointe. Une ligne par direction, bas, haut, gauche (la droite en est le miroir),
# et trois gestes : armée pour le lancer, tenue, pliée par ce qui tire.
CANNE = [
    [((13, 7), (20, -3), (19, -17)), ((12, 8), (17, 9), (19, 20)), ((12, 8), (21, 8), (18, 22))],
    [((13, 7), (20, 10), (21, 21)), ((12, 7), (18, 1), (19, -13)), ((12, 7), (21, -5), (16, -13))],
    [((8, 7), (14, -8), (24, -13)), ((7, 8), (0, 2), (-8, -4)), ((7, 8), (-4, -5), (-10, 4))],
]


def canne(main, coude, bout):
    """Dessine la canne dans une image de 32x32. Rend l'image, sa place et celle de la pointe."""
    pts = [main, coude, bout]
    x0 = (min(p[0] for p in pts) + max(p[0] for p in pts)) // 2 - 16
    y0 = (min(p[1] for p in pts) + max(p[1] for p in pts)) // 2 - 16
    t = toile(32, 32)
    for i in range(65):
        u = i / 64
        x, y = ((1 - u) ** 2 * main[k] + 2 * u * (1 - u) * coude[k] + u * u * bout[k] for k in (0, 1))
        X, Y = int(round(x - x0)), int(round(y - y0))
        point(t, X, Y, 4 if u < 0.25 else 3)
        if u < 0.25:  # la poignée, plus épaisse
            point(t, X + 1, Y, 6)
    borde(t)
    mx, my = main[0] - x0, main[1] - y0
    for dx, dy, c in ((-1, 1, 11), (0, 1, 2), (-1, 2, 11), (0, 2, 11)):  # le moulinet
        point(t, mx + dx, my + dy, c)
    assert t[0].max() <= 1 and t[-1].max() <= 1, (main, bout)
    return t, (x0, y0), bout


def cannes():
    """Les douze images (quatre directions, trois gestes) : dessins des neuf vraies, places et pointes de toutes."""
    images, places = [], []
    for d in range(3):
        for g in CANNE[d]:
            t, (x, y), (bx, by) = canne(*g)
            images.append(t)
            places.append((x, y, bx, by))
    places += [(16 - x - 32, y, 15 - bx, by) for x, y, bx, by in places[6:9]]  # à droite : le miroir
    return images, places


# ---- le reste, en 16x16
C = {'n': 1, 'w': 2, 'b': 3, 'B': 4, 'r': 5, 'R': 6, 'e': 7, 'E': 8, 'm': 9, 'o': 10, 'g': 11, 'v': 12}

BOUCHONS = [
    [  # il flotte
        '................',
        '................',
        '.......n........',
        '.......n........',
        '......nnn.......',
        '.....nrwrn......',
        '....nrrrrrn.....',
        '....nRrrrRn.....',
        '..EEnwwwwwnEE...',
        '.E...eeeee...E..',
        '..eeeeeeeeeee...',
    ],
    [  # il s'enfonce à moitié
        '................',
        '................',
        '................',
        '................',
        '.......n........',
        '.......n........',
        '......nnn.......',
        '.....nrwrn......',
        '..EEnrrrrrnEE...',
        '.E..eeeeeee..E..',
        '..eeeeeeeeeee...',
    ],
    [  # il a plongé
        '................',
        '................',
        '................',
        '................',
        '................',
        '................',
        '................',
        '....EE...EE.....',
        '..Ee..EEE..eE...',
        '.E..ee.n.ee..E..',
        '..Ee..eee..eE...',
        '....EEeeeEE.....',
    ],
    [  # il vole
        '................',
        '................',
        '................',
        '.......n........',
        '.......n........',
        '......nnn.......',
        '.....nrwrn......',
        '.....nrrrn......',
        '.....nwwwn......',
        '......nnn.......',
    ],
]

RONDS = [
    [''] * 7 + ['.....EEEEE......', '...Ee.....eE....', '.....EEEEE......'],
    [''] * 6 + ['....eEEEEEe.....', '..Ee.......eE...', '.E...........E..', '..Ee.......eE...', '....eEEEEEe.....'],
    [''] * 5 + ['....ee.ee.ee....', '.ee..........ee.', '................', 'e..............e', '................', '.ee..........ee.',
               '....ee.ee.ee....'],
]

GERBES = [
    [
        '................',
        '................',
        '................',
        '................',
        '.....E...E......',
        '.....E.E.E......',
        '......EEE.......',
        '....E.EwE.E.....',
        '.....EwwwE......',
        '...eEEwwwEEe....',
        '....eeeeeee.....',
    ],
    [
        '................',
        '................',
        '..E.........E...',
        '.......E........',
        '...E...E...E....',
        '....E..e..E.....',
        '.E..e.....e..E..',
        '..E...........E.',
        '..ee.E...E.ee...',
        '...eEEEEEEEe....',
        '....eeeeeee.....',
    ],
    [
        '................',
        '................',
        '................',
        '................',
        '................',
        '................',
        '.E............E.',
        '......e....e....',
        '...E........E...',
        '..e..E.e.E..e...',
        '.eEEe.....eEEe..',
        '....eeeeeee.....',
    ],
]

OMBRES = [  # nage vers la gauche ; le jeu la retourne pour l'autre sens
    [''] * 5
    + [
        '....ooooo.......',
        '..ooooooooo..oo.',
        '.oooooooooooooo.',
        '..ooooooooo..oo.',
        '....ooooo.......',
    ],
    [''] * 5
    + [
        '....ooooo.......',
        '..ooooooooo.....',
        '.ooooooooooooooo',
        '..ooooooooo..ooo',
        '....ooooo.....oo',
    ],
]

ALERTE = [
    '...nnnnnnnnn....',
    '..nwwwwwwwwwn...',
    '..nwwwwrrwwwn...',
    '..nwwwwrrwwwn...',
    '..nwwwwrrwwwn...',
    '..nwwwwrrwwwn...',
    '..nwwwwwwwwwn...',
    '..nwwwwrrwwwn...',
    '..nwwwwrrwwwn...',
    '..nwwwwwwwwwn...',
    '...nnnnwnnnn....',
    '.......n........',
]

PRISES = [
    [  # une botte
        '................',
        '....nnnnn.......',
        '....nBBBn.......',
        '....nbbbn.......',
        '....nBBBn.......',
        '....nBBBn.......',
        '....nBBBnnnn....',
        '....nBBBBBBBn...',
        '....nBBBBBBBBn..',
        '....nnnnnnnnnn..',
        '....n.n.n.n.n...',
    ],
    [  # une algue
        '................',
        '......nn...nn...',
        '.nn..nvvn.nvvn..',
        'nvvn..nvvnvvn...',
        '.nvvn.nvvvvn....',
        '..nvvnnvvvn.....',
        '...nvvvvvn..nn..',
        '....nvvvvnnvvn..',
        '....nvvvvvvvn...',
        '.....nvvvnn.....',
        '......nnn.......',
    ],
    [  # une bouteille et son mot
        '................',
        '............nn..',
        '...........nBBn.',
        '..........nwnn..',
        '.......nnnwwn...',
        '.....nneeeewn...',
        '....neewwween...',
        '...neewwgween...',
        '...newwgwween...',
        '...neewwween....',
        '....neeeeen.....',
        '.....nnnnn......',
    ],
]

BULLE = {'n': 15, 'w': 13, 'r': 14}


def petits():
    """Les images de 16x16, dans l'ordre qu'attend peche.c : bouchons, ronds, gerbes, ombres, alerte, prises."""
    images = [dessin(a, C) for a in BOUCHONS + RONDS + GERBES]
    for a in OMBRES:
        t = dessin(a, C)
        yy, xx = np.mgrid[0:16, 0:16]
        t[(t == 10) & ((xx + yy) % 2 == 0)] = 9  # tramée : on la devine sous la surface
        images.append(t)
    return images + [dessin(ALERTE, BULLE)] + [dessin(a, C) for a in PRISES]


def marque(mood, rows, A, dehors):
    """Ajoute le bit 8 aux cases où lancer la ligne : l'eau du dehors (pas la lave), et la rambarde qui la borde."""
    if mood not in dehors or mood == 'lava':
        return
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c == '~' or c == '=' and y and rows[y - 1][x] == '~':  # à Digue-Haute, on pêche par-dessus
                A[y, x] |= 8


def tables(w, arr, t8, rgb15):
    """Les tableaux C de la pêche."""
    images, places = cannes()
    arr('u32', 'canne_gfx', [x for a in images for x in t8(a)])
    w('static const s8 CANNES[12][4]={' + ','.join('{%d,%d,%d,%d}' % p for p in places) + '};')
    arr('u32', 'peche_gfx', [x for a in petits() for x in t8(a)])
    arr('u16', 'peche_pal', [rgb15(c) for c in COULEURS])


if __name__ == '__main__':
    pal = np.array([(96, 160, 220)] + COULEURS[1:], np.uint8)
    images = [np.pad(a, ((0, 1), (0, 1))) for a in cannes()[0]]
    autres = [np.pad(a, ((0, 17), (0, 17))) for a in petits()]
    while len(autres) % 9:
        autres.append(autres[0] * 0)
    images += autres
    png('build/peche.png', np.concatenate([np.concatenate([pal[a] for a in images[i : i + 9]], 1) for i in range(0, len(images), 9)]), 6)
