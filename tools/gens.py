"""Les personnages de la carte : neuf images de 16x24 chacun (face, dos, profil ; arrêt et deux pas).

Un personnage se compose : une tête et un corps de base, puis une coiffure, un habit et des accessoires, dessinés
par-dessus avec les mêmes seize couleurs. Pour en ajouter un, une ligne dans LOOKS suffit.
"""

import numpy as np

from pix import hexc, mix

# une lettre par couleur de la palette
SYM = {c: i for i, c in enumerate('.kwsShHcCtTbaAid')}
# . vide   k contour   w blanc   s S peau   h H i cheveux (normal, ombre, reflet)   c C d habit   t T bas   b chaussures
# a A accent

TETE = {
    'face': """
....kkkkkkkk....
..kkiiihhhhhkk..
.kiiiihhhhhhhHk.
.kiihhhhhhhhhHk.
khihhhhhhhhhhhHk
khhhhhhhhhhhhHHk
khhhshhhhshhhHHk
khhsssshssssshHk
kHhssksssskssHHk
.kssskssssksssk.
.kkSssssssssSkk.
...kkSSSSSSkk...""",
    'dos': """
....kkkkkkkk....
..kkiiihhhhhkk..
.kiiiihhhhhhhHk.
.kiihhhhhhhhhHk.
khihhhhhhhhhhhHk
khhhhhhhhhhhhHHk
khhhhhhhhhhhhHHk
khhhhhhhhhhhhHHk
kHhhhhhhhhhhHHHk
.kHhhhhhhhhHHHk.
.kkHHHHHHHHHHkk.
...kkSSSSSSkk...""",
    'cote': """
....kkkkkkk.....
..kkiihhhhhkk...
.kiiihhhhhhhHk..
.kiihhhhhhhhHHk.
kihhhhhhhhhhhHk.
khhhhhhhhhhhhHHk
kshhshhhhhhhhHHk
kssssshhhhhhhHHk
ksksssShhhhhHHHk
ksksssSshhhHHHk.
.kssssSShhHHkk..
..kkSSSSkkkk....""",
}
CORPS = {
    'face': """
..kkcdaaaacCkk..
.kcdddcaaccccCk.
kccddcccccccCCCk
kcCdccccccccCCCk
ksCccccccccccCsk
.kkttttaattttkk.
""",
    'dos': """
..kkcddcccccCk..
.kcdddccccccCCk.
kccddcccccccCCCk
kcCdccccccccCCCk
ksCccccccccccCsk
.kkttttttttttkk.
""",
    'cote': """
...kaddcccCk....
...kcddccccCk...
...kcddCcccCk...
...kccdCccCCk...
...kccssCcCCk...
...ktttttttTk...
""",
}
JAMBES = {
    ('face', 0): "..ktttttttttTk..\n..kttttkkttttk..\n..kbbbbkkbbbbk..\n...kkkk..kkkk...",
    ('face', 1): "..ktttttttttTk..\n..kttttkkbbbbk..\n..kbbbbk.kkkk...\n...kkkk.........",
    ('cote', 0): "....ktttttTk....\n....ktttttTk....\n...kbbbbbbk.....\n....kkkkkk......",
    ('cote', 1): "...ktttkTTTk....\n..ktttk.kTTTk...\n.kbbbk...kbbbk..\n..kkk.....kkk...",
    ('cote', 2): "...kTTTkttttk...\n..kTTTk.ktttk...\n.kbbbk...kbbbk..\n..kkk.....kkk...",
}


def _lit(t):
    r = [l for l in t.strip('\n').split('\n')]
    assert all(len(l) == 16 for l in r), [(l, len(l)) for l in r if len(l) != 16]
    return [[*l] for l in r]


class Toile:
    """Une image de 16x24 où l'on pose des pixels. Les coordonnées hors de l'image sont ignorées."""

    def __init__(s, vue, pas):
        s.vue, s.pas = vue, pas
        cle = 'cote' if vue == 'cote' else 'face'
        bas = _lit(JAMBES[cle, min(pas, 1) if cle == 'face' else pas])
        if cle == 'face' and pas == 2:
            bas = [l[::-1] for l in bas]
        s.p = [['.'] * 16, ['.'] * 16] + _lit(TETE[vue]) + _lit(CORPS[vue]) + bas
        assert len(s.p) == 24, len(s.p)
        if pas and vue != 'cote':  # les bras balancent
            x = 0 if pas == 1 else 15
            s.p[17][x + (1 if x == 0 else -1)], s.p[18][x], s.p[18][x + (1 if x == 0 else -1)] = 's', '.', 'k'
        if pas and vue == 'cote':
            y, x = 17, 5 if pas == 1 else 9
            s.p[18][5] = s.p[18][6] = 'c'
            s.p[y][x] = s.p[y][x + 1] = 's'

    def t(s, y, x, texte):
        """Pose un texte de couleurs à partir de (x, y) ; l'espace laisse voir dessous."""
        for i, c in enumerate(texte):
            if c != ' ' and 0 <= y < 24 and 0 <= x + i < 16:
                s.p[y][x + i] = c
        return s

    def change(s, table, y0=0, y1=24):
        for y in range(y0, y1):
            s.p[y] = [table.get(c, c) for c in s.p[y]]
        return s


# ---------------------------------------------------------------- coiffures


def court(g):
    pass


def long(g):
    if g.vue == 'face':
        for y in range(11, 18):
            g.t(y, 0, 'khH' if y < 17 else ' kk').t(y, 13, 'hHk' if y < 17 else 'kk ')
    elif g.vue == 'dos':
        for y in range(11, 18):
            g.t(y, 1, 'khhihhhhhhhHHk' if y < 17 else ' kHHHHHHHHHHk ')
    else:
        for y in range(11, 18):
            g.t(y, 9, 'hhhHHk' if y < 17 else 'kkkkk ')


def chignon(g):
    x = 5 if g.vue != 'cote' else 8
    g.t(0, x, ' kkkk ').t(1, x, 'khihHk').t(2, x, 'kHhhHk')


def pointes(g):
    if g.vue == 'cote':
        g.t(0, 2, 'k   k   k').t(1, 2, 'hk kh  khk').t(2, 2, 'khkhhkkhhk').t(4, 13, 'hhk').t(7, 14, 'hk')
    else:
        g.t(0, 2, 'k   kk   k').t(1, 1, 'khk khhk khk').t(2, 1, 'khhkhhhhkhhk')
        g.t(5, 0, 'h').t(5, 15, 'H')


def chauve(g):
    if g.vue == 'face':
        g.change({'h': 's', 'H': 'S', 'i': 's'}, 2, 14).t(4, 4, 'ww').t(5, 3, 'w')
        for y in (8, 9, 10):
            g.t(y, 1, 'h').t(y, 14, 'H')
    elif g.vue == 'dos':
        g.change({'h': 's', 'H': 'S', 'i': 's'}, 2, 8).t(4, 4, 'ww')
    else:
        g.change({'h': 's', 'H': 'S', 'i': 's'}, 2, 8).t(4, 4, 'ww')


def frise(g):
    if g.vue == 'cote':
        g.t(1, 4, 'k kk kk').t(2, 3, 'khhkhhkhhk').t(3, 1, 'kh').t(5, 14, 'hk').t(8, 14, 'Hk').t(11, 9, 'hHhHk')
        for y, x in ((4, 5), (4, 9), (6, 7), (6, 11), (8, 9), (9, 12), (10, 10)):
            g.t(y, x, 'H')
    else:
        g.t(1, 4, 'kk kk kk').t(2, 2, 'khhkhhkhhkhk').t(3, 1, 'kh').t(3, 13, 'Hk')
        for y in (5, 8, 10):
            g.t(y, 0, 'h').t(y, 15, 'H')
        g.t(11, 0, 'khh').t(11, 13, 'hHk').t(12, 0, ' kk').t(12, 13, 'kk')
        for y, x in ((4, 5), (4, 9), (6, 3), (6, 7), (6, 11)):
            g.t(y, x, 'H')
        if g.vue == 'dos':
            for y, x in ((8, 5), (8, 9), (10, 3), (10, 7), (10, 11)):
                g.t(y, x, 'H')


def queue(g):  # queue de cheval
    if g.vue == 'dos':
        g.t(6, 6, 'kaak')
        for y in range(7, 16):
            g.t(y, 5, 'khihHk' if y < 14 else ' khHk ' if y < 15 else '  kk  ')
    elif g.vue == 'cote':
        g.t(4, 14, 'ak').t(5, 13, 'khh').t(6, 14, 'hh').t(7, 14, 'hh').t(8, 14, 'hH').t(9, 13, 'khH').t(10, 13, 'khk').t(11, 13, 'kk')
    else:
        g.t(3, 14, 'hk').t(4, 15, 'k').t(5, 15, 'h').t(6, 15, 'H')


def tresses(g):
    if g.vue == 'cote':
        for y in range(11, 18):
            g.t(y, 8, 'khhk' if y % 2 else 'kHHk')
        g.t(18, 8, 'kaak').t(19, 9, 'kk')
    else:
        for y in range(11, 18):
            g.t(y, 0, 'khk' if y % 2 else 'kHk').t(y, 13, 'khk' if y % 2 else 'kHk')
        g.t(18, 0, 'kak').t(18, 13, 'kak').t(19, 1, 'k').t(19, 14, 'k')


# ---------------------------------------------------------------- chapeaux


def casquette(g):
    g.change({'h': 'a', 'H': 'A', 'i': 'a'}, 0, 7)
    if g.vue == 'face':
        g.t(4, 3, 'ww').t(7, 1, 'kAAAAAAAAAAAAk').t(8, 2, 'kkkkkkkkkkkk')
    elif g.vue == 'cote':
        g.t(4, 3, 'ww').t(7, 0, 'AAAAAAAAAAAAAk').t(8, 0, 'kkkkkkkk')
    else:
        g.t(7, 1, 'AAAAAAAAAAAAAA')


def chapeau(g):  # paille ou feutre, à large bord
    g.change({'h': 'a', 'H': 'A', 'i': 'a'}, 0, 6)
    g.t(5, 1, 'kCCCCCCCCCCCCk').t(6, 0, 'kaaaaaaaaaaaaaAk').t(7, 0, 'kkAAAAAAAAAAAAkk')
    g.t(3, 4, 'ww')


def haut_de_forme(g):
    g.change({'h': 'c', 'H': 'C', 'i': 'd'}, 0, 6)
    g.t(0, 3, 'kkkkkkkkkk').t(1, 3, 'kddcccccCk').t(2, 3, 'kddcccccCk').t(3, 3, 'kdcccccCCk').t(4, 3, 'kaaaaaaaAk')
    g.t(4, 0, '...').t(4, 13, '...').t(3, 0, '...').t(3, 13, '...').t(2, 1, '..').t(2, 13, '..')
    g.t(5, 0, 'kkdcccccccccCCkk').t(6, 0, '.kkkkkkkkkkkkkk.')


def casque(g):  # mineur, avec sa lampe
    g.change({'h': 'a', 'H': 'A', 'i': 'a'}, 0, 7)
    g.t(7, 0, 'kAAAAAAAAAAAAAAk').t(4, 3, 'ww')
    if g.vue != 'dos':
        x = 6 if g.vue == 'face' else 1
        g.t(3, x, 'kwwk').t(4, x, 'kwwk').t(5, x, ' kk ')


def capuche(g):
    g.change({'h': 'c', 'H': 'C', 'i': 'd'}, 0, 14)
    if g.vue == 'face':
        g.t(8, 3, 'CssssssssC').t(7, 4, 'CCCCCCCC')
    if g.vue == 'cote':
        g.t(8, 1, 'sss').t(7, 1, 'CCC')


def turban(g):
    g.change({'h': 'a', 'H': 'A', 'i': 'a'}, 0, 7)
    if g.vue == 'cote':
        g.t(1, 4, 'kkkkkk').t(2, 3, 'kaaaaaAk').t(4, 1, 'aAAaaaaAAaa').t(6, 1, 'AAaaaAAaaaaA')
    else:
        g.t(1, 4, 'kkkkkkkk').t(2, 3, 'kwaaaaaaAk').t(4, 1, 'aaAAaaaaAAaaaA').t(6, 0, 'aAAaaaAAaaaAAa')
        if g.vue == 'face':
            g.t(3, 7, 'dd').t(4, 7, 'dC')


def bandana(g):
    g.t(6, 0, 'aaaaaaaaaaaaaaAA' if g.vue != 'cote' else 'aaaaaaaaaaaaaaAk')
    g.t(5, 1, 'aaaaaaaaaaaaaA' if g.vue != 'cote' else 'aaaaaaaaaaaaA')
    if g.vue == 'cote':
        g.t(7, 14, 'aA').t(8, 15, 'a')


def fleur(g):
    if g.vue != 'dos':
        g.t(4, 11 if g.vue == 'face' else 6, ' a ').t(5, 11 if g.vue == 'face' else 6, 'awa').t(6, 11 if g.vue == 'face' else 6, ' a ')


def plume_oreille(g):
    if g.vue == 'face':
        g.t(1, 13, 'ak').t(2, 12, 'aak').t(3, 12, 'aAk').t(4, 12, 'aAk').t(5, 12, 'Ak')
    elif g.vue == 'cote':
        g.t(2, 8, 'aa').t(3, 7, 'aAa').t(4, 6, 'aA').t(5, 6, 'A')


# ---------------------------------------------------------------- visages


def barbe(g, c='hH'):
    h, o = c
    if g.vue == 'face':
        g.t(11, 2, h * 3 + ' ' * 6 + h * 2 + o).t(12, 3, h * 4 + 'kk' + h * 3 + o).t(13, 3, 'k' + h * 6 + o + 'kk')
        g.t(14, 4, 'k' + h * 4 + o + 'kk')
        g.t(15, 6, o * 4)
    elif g.vue == 'cote':
        g.t(11, 4, h * 3).t(12, 1, h * 5 + o).t(13, 1, 'k' + h * 4 + o + 'k').t(14, 2, 'k' + h * 2 + o)


def moustache(g):
    if g.vue == 'face':
        g.t(11, 6, 'hhhh').t(12, 5, 'hh  hh')
    elif g.vue == 'cote':
        g.t(11, 1, 'hhh').t(12, 1, 'h')


def lunettes(g):
    if g.vue == 'face':
        g.t(9, 4, 'kkk  kkk').t(10, 4, 'wkwkkwkw').t(11, 4, 'kkk  kkk')
    elif g.vue == 'cote':
        g.t(9, 1, 'kkk').t(10, 1, 'wkwkkk').t(11, 1, 'kkk')


def larme(g):
    if g.vue == 'face':
        g.t(12, 5, 'a').t(12, 10, 'a')
    elif g.vue == 'cote':
        g.t(12, 2, 'a')


def masque(g):
    if g.vue == 'face':
        g.t(9, 8, 'wwwww').t(10, 8, 'wwaww').t(11, 8, 'wwaww').t(12, 8, 'wwww')
    elif g.vue == 'cote':
        g.t(9, 1, 'www').t(10, 1, 'waw').t(11, 1, 'waw').t(12, 2, 'ww')


# ---------------------------------------------------------------- habits


def robe(g):
    a = 'k' if g.pas else 'k'
    if g.vue == 'cote':
        g.t(19, 3, 'kccccccCk').t(20, 2, 'kcdcccccCk').t(21, 2, 'kcdccccCCk').t(22, 2, 'kCCCCCCCCk')
        g.t(23, 4 - (g.pas == 1), 'kbbbk ' if g.pas != 2 else ' kbbbk')
    else:
        g.t(19, 1, 'kccccccccccccCk'[:14]).t(20, 1, 'kcdccccccccCCk').t(21, 1, a + 'cdccccccccCCk').t(22, 1, 'kCCCCCCCCCCCCk')
        g.t(23, 3, {0: 'kbbkkkbbk', 1: 'kbbk     ', 2: '     kbbk'}[g.pas])


def manteau(g):
    if g.vue == 'cote':
        g.t(19, 3, 'kccccCcCk').t(20, 3, 'kdcccCcCk').t(21, 3, 'kCCCCCCCk')
    else:
        g.t(19, 1, 'kccccccccccccCk'[:14]).t(20, 1, 'kdcccckcccccCk').t(21, 1, 'kCCCCCkCCCCCCk')
        if g.vue == 'face':
            for y in (16, 18):
                g.t(y, 8, 'a')
        else:
            g.t(20, 7, 'c').t(21, 7, 'C')


def tablier(g):
    if g.vue == 'face':
        g.t(15, 5, 'aaaaaa').t(16, 4, 'aaaaaaaA').t(17, 4, 'aaaaaaaA').t(18, 4, 'aaaaaaaA').t(19, 3, 'kaaaaaaaaAk')
        g.t(20, 3, 'kaaaaaaaAk')
    elif g.vue == 'cote':
        g.t(15, 3, 'ka').t(16, 3, 'kaa').t(17, 3, 'kaa').t(18, 3, 'kaa').t(19, 3, 'kaaa').t(20, 3, 'kaaa')
    else:
        g.t(17, 5, 'aa  aa').t(18, 6, 'aAAa').t(19, 7, 'aA')


def echarpe(g):
    if g.vue == 'cote':
        g.t(13, 3, 'kaaaaaAk').t(14, 3, 'kaAAAaak').t(15, 11, 'aak').t(16, 12, 'aAk').t(17, 13, 'kk')
    else:
        g.t(13, 3, 'kaaaaaaaaAk').t(14, 3, 'kaAAAAAAAAk')
        if g.vue == 'face':
            g.t(15, 9, 'aA').t(16, 9, 'aA').t(17, 9, 'AA')


def cape(g):
    if g.vue == 'dos':
        for y in range(14, 22):
            g.t(y, 1 if y > 15 else 2, 'kaaaaaaaaaaaAk' if y > 15 else 'kaaaaaaaaaAk')
        g.t(22, 1, 'kAAAAAAAAAAAAk')
    elif g.vue == 'face':
        g.t(14, 2, 'kaaaaaaaaaAk').t(15, 1, 'kaa')
        for y in range(15, 22):
            g.t(y, 0, 'kaa').t(y, 13, 'aAk')
    else:
        for y in range(14, 22):
            g.t(y, 8, 'aaaAk' if y < 17 else 'aaaaAk')
        g.t(22, 8, 'kkkkkk')


def rayures(g):
    for y in (15, 17):
        g.p[y] = ['a' if c in 'cd' else 'A' if c == 'C' else c for c in g.p[y]]


def bretelles(g):
    if g.vue == 'cote':
        for y in range(14, 19):
            g.t(y, 8, 'a')
    else:
        for y in range(14, 19):
            g.t(y, 5, 'a').t(y, 10, 'a')


def _contour_doux(im, pal):
    """Le contour du haut et de la gauche prend la couleur sombre de ce qu'il entoure : la lumière vient de là."""
    doux = {5: 6, 14: 6, 7: 8, 15: 8, 12: 13}
    out = im.copy()
    for y in range(23):
        for x in range(15):
            if im[y, x] != 1:
                continue
            haut = y == 0 or im[y - 1, x] == 0
            gauche = x == 0 or im[y, x - 1] == 0
            if not (haut or gauche) or (x and y and im[y - 1, x] and im[y, x - 1]):
                continue
            v = im[y + 1, x] if haut else im[y, x + 1]
            if v in doux and sum(pal[doux[v]]) < 330:
                out[y, x] = doux[v]
    return out


TENUES = []  # une par personnage, dans l'ordre de LOOKS


def marcheur(peau, cheveux, habit, bas='#3b4468', accent='#ffd84a', *styles):
    """Rend (neuf images, palette). styles : les fonctions ci-dessus, dans l'ordre où on s'habille."""
    TENUES.append((peau, cheveux, habit, bas, accent, {f.__name__ for f in styles}))  # pour tools/gens3d.py
    ombre = lambda h, t=0.36: mix(hexc(h), (38, 16, 70), t)
    clair = lambda h, t: mix(hexc(h), (255, 250, 214), t)
    pal = [(0, 0, 0), hexc('#1d1430'), (255, 255, 255), hexc(peau), ombre(peau, 0.26), hexc(cheveux), ombre(cheveux),
           hexc(habit), ombre(habit), hexc(bas), ombre(bas), hexc('#5a3440'), hexc(accent), ombre(accent, 0.3),
           clair(cheveux, 0.4), clair(habit, 0.45)]  # fmt: skip
    images = []
    for vue in ('face', 'dos', 'cote'):
        for pas in range(3):
            g = Toile(vue, pas)
            for f in styles:
                f(g)
            im = np.array([[SYM[c] for c in r] for r in g.p], np.uint8)
            images.append(_contour_doux(im, pal))
    return images, pal


# L'ordre compte peu, mais LK_ITEM et les suivants (tools/gen.py) viennent toujours après.
LOOKS = {
    'hero': marcheur('#f2c7a0', '#7a4630', '#e8604c', '#34507a', '#ffd84a', court, echarpe),
    'colombe': marcheur('#f0c49c', '#a4a4ba', '#4f8f8a', '#e9e4d8', '#f4efe2', chignon, manteau, lunettes),
    'noe': marcheur('#c98a5e', '#3b2a4a', '#e8a33a', '#43506e', '#4f94e0', pointes, bandana),
    'isidore': marcheur('#f5d3b5', '#3a4b78', '#4fa7c9', '#2f3d63', '#fff3a0', casquette, manteau, moustache),
    'verane': marcheur('#8a5a3c', '#2e2238', '#f3efe4', '#8a86a0', '#5fc2b0', long, robe, echarpe),
    'baptiste': marcheur('#e6b48c', '#e8e4ee', '#d0604f', '#5a4660', '#fff0dc', chauve, manteau, barbe),
    'vesper': marcheur('#f7e4dc', '#7a56b0', '#413c64', '#33304f', '#ff7ad0', long, robe, cape),
    'reflet': marcheur('#e6c4ac', '#33304f', '#77749c', '#4b4870', '#ff7ad0', capuche, manteau, masque),
    'fille': marcheur('#f2c7a0', '#d06a42', '#5dbb62', '#6a4a9c', '#ffffff', tresses, robe),
    'gars': marcheur('#8a5a3c', '#2e2238', '#4f94e0', '#3b4468', '#ffffff', frise, rayures),
    'vieux': marcheur('#f0c49c', '#d8d4e0', '#9a7450', '#4a3f52', '#c8553d', chignon, robe, echarpe),
    'plume': marcheur('#f7e4dc', '#e8e0f0', '#8f7fe0', '#4b4870', '#ffd35a', long, robe, plume_oreille),
    'ambre': marcheur('#e0b088', '#c0503f', '#f4f0e4', '#6a6890', '#e0a03f', chignon, robe, lunettes, echarpe),
    'octave': marcheur('#8a5a3c', '#d8d4e0', '#2f4d7d', '#2f3d63', '#ffd84a', casquette, manteau, barbe),
    'sibylle': marcheur('#a8683f', '#e8503f', '#5a4a50', '#3a2a30', '#ffb347', pointes, tablier),
    'lacune': marcheur('#e6c4ac', '#ffffff', '#e8e8f4', '#b0b0cc', '#8fb8ff', capuche, robe, larme),
    'marin': marcheur('#c98a5e', '#3b2a4a', '#ffffff', '#2f4d7d', '#4f94e0', casquette, rayures),
    # --- ajoutés avec les nouvelles villes
    'papa': marcheur('#f2c7a0', '#7a4630', '#5a7a9a', '#4a3f52', '#e8604c', court, moustache, echarpe),
    'mathurin': marcheur('#f0c49c', '#8a5a34', '#c8a070', '#5a4660', '#ffffff', chapeau, tablier, barbe),
    'craie': marcheur('#e6b48c', '#4a3428', '#3f8f6a', '#3b4468', '#fff0dc', chignon, robe, lunettes),
    'celeste': marcheur('#6e4630', '#2a1c30', '#9a5ac8', '#4b2f70', '#ffc84a', frise, robe, fleur),
    'nestor': marcheur('#e6b48c', '#ececf2', '#e88a3a', '#43506e', '#8a8ea8', casquette, moustache, bretelles),
    'garance': marcheur('#c98a5e', '#9a3028', '#7a6a5a', '#3a3440', '#ffc83a', queue, casque, bretelles),
    'faustin': marcheur('#f5d3b5', '#4a3428', '#7a2f5a', '#2f2540', '#ffd84a', court, haut_de_forme, manteau, moustache),
    'honorine': marcheur('#e0b088', '#cfcfe0', '#4a6aa0', '#3a3f60', '#f4efe2', tresses, manteau, cape),
    'shera': marcheur('#8a5a3c', '#2e2238', '#d0604f', '#7a3040', '#ffc84a', long, robe, turban),
    'corentin': marcheur('#c98a5e', '#dcdce8', '#3f6f7a', '#33405a', '#ffd84a', chapeau, manteau, barbe),
    'elias': marcheur('#f0c49c', '#6a5044', '#3a5a94', '#2f3d63', '#ffe9a0', casquette, manteau, barbe),
    'lucien': marcheur('#f7e4dc', '#7a56b0', '#a8c8e8', '#6a7aa8', '#ffffff', court, echarpe),
    'mineur': marcheur('#e6b48c', '#4a3428', '#8a6a4a', '#43404e', '#f0b030', court, casque, barbe),
    'nomade': marcheur('#a8683f', '#2e2238', '#e8d8b0', '#a07850', '#4a9ac0', court, turban, manteau),
    'choriste': marcheur('#f2c7a0', '#d8b060', '#4a8a5a', '#3a5a48', '#f4efe2', queue, robe, cape),
    'pecheur': marcheur('#e6b48c', '#5a4438', '#e8c840', '#33405a', '#e8c840', chapeau, manteau),
    'dame': marcheur('#6e4630', '#2a1c30', '#e88aa0', '#8a4060', '#ffffff', queue, robe, fleur),
    'enfant': marcheur('#f0c49c', '#e0a050', '#58b0c8', '#7a5a3a', '#e8604c', pointes, rayures),
    'ombre': marcheur('#e4e4f4', '#c4c8e4', '#d4d8ee', '#a8aed0', '#ffffff', long, robe),
    'ombre2': marcheur('#e4e4f4', '#b4bcdc', '#c8d0ec', '#a8aed0', '#ffffff', court, manteau),
    'lila': marcheur('#c98a5e', '#4a2f5a', '#b78ae8', '#5a4a8a', '#ffe08a', tresses, robe, fleur),
}
