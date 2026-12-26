"""Transforme dessins et contenu en tables C (build/data.h)."""

import sys, os, numpy as np
from collections import deque
from pix import png, rgb, rgb15, Art, iris
import tiles as T, creatures as K, content as C, contenu2, villes, fin, route, sanctuaires, bestiaire, mots, langue, tableaux, lumieres, decors
import instruments, musique, partition, objets, peche, causeries

OUT = []
w = OUT.append


def cstr(s):
    b = s.replace('œ', '\x01').replace('…', '\x02').encode('latin-1')
    return '"' + ''.join(chr(c) if 32 <= c < 127 and c not in (34, 92, 63) else '\\%03o' % c for c in b) + '"'


def arr(t, n, v):
    v = [int(x) for x in v]
    w(f'static const {t} {n}[{len(v)}]={{' + ','.join(map(str, v)) + '};')


def t8(img):
    h, W = img.shape
    o = []
    for y in range(0, h, 8):
        for x in range(0, W, 8):
            for r in range(8):
                v = 0
                for c in range(8):
                    v |= int(img[y + r, x + c]) << (4 * c)
                o.append(v)
    return o


w('// Fichier généré par tools/gen.py, ne pas modifier.')
arr('u16', 'font_rows', [x for g in T.font() for x in g])
# --- créatures, portraits
SP = [f() for f in K.SPECIES + bestiaire.ARTS]
arr('u32', 'mon_front', [x for a in SP for x in t8(a.render())])
arr('u32', 'mon_back', [x for a in SP for x in t8(a.render(True, 1.25, 0, 8))])
arr('u32', 'mon_icon', [x for a in SP for x in t8(a.render(zoom=0.5)[16:48, 16:48])])
arr('u16', 'mon_pal', [rgb15(c) for a in SP for c in a.pal])
arr('u16', 'iris_pal', [rgb15(iris(c, k, i)) for k, a in enumerate(SP) for i, c in enumerate(a.pal)])
# morceaux des Échos nés d'un mot, assemblés par src/combat/mots.c
arr('u32', 'mot_front', [x for a in mots.morceaux() for x in t8(a)])
arr('u32', 'mot_back', [x for a in mots.morceaux(back=True, zoom=1.25, ox=0, oy=8) for x in t8(a)])
arr('u32', 'mot_icon', [x for a in mots.morceaux(zoom=0.5) for x in t8(a[16:48, 16:48])])
arr('u16', 'mot_pal', mots.palettes())
arr('u16', 'mot_reperes', mots.reperes())  # couleurs des morceaux en volume, sur 3DS
w('static const char*const LEXIQUE[6]={' + ','.join('" %s "' % m for m in mots.LEXIQUE) + '};')
PP = [f() for f in K.PEOPLE]
arr('u32', 'face_gfx', [x for a in PP for x in t8(a.render())])


def clin_d_oeil(nom, fabriques, ouverts):
    """Les tuiles qui changent quand les yeux se ferment : numéro de tuile, puis ses huit mots."""
    Art.paupieres = True
    debut, tuiles = [0], []
    for f, a in zip(fabriques, ouverts):
        o, c = t8(a.render()), t8(f().render())
        for i in range(0, len(o), 8):
            if o[i : i + 8] != c[i : i + 8]:
                tuiles += [i // 8] + c[i : i + 8]
        debut.append(len(tuiles) // 9)
    Art.paupieres = False
    arr('u16', nom + '_debut', debut)
    arr('u32', nom + '_tuiles', tuiles)


clin_d_oeil('clin_face', K.PEOPLE, PP)
clin_d_oeil('clin_echo', K.SPECIES + bestiaire.ARTS, SP)
arr('u16', 'face_pal', [rgb15(c) for a in PP for c in a.pal])
# --- personnages : 9 images de 16x32 (mêmes tuiles pour tous les objets)
looks = list(T.LOOKS) + ['item', 'livre', 'statue', 'claude', 'fuite', 'lampion', 'souche', 'feuille']
looks += ['stele', 'table', 'toupie', 'berceau', 'masque', 'foyer', 'conque', 'arche']  # les Premiers Mots
LI = {k: i for i, k in enumerate(looks)}
g = []
pl = []
for k in looks:
    if k in T.LOOKS:
        fr, p = T.LOOKS[k]
    else:
        a = T.small(k)
        im = a.render()
        im = np.pad(im, ((24 - im.shape[0], 0), (0, 0)))
        fr, p = [im] * 9, a.pal
    for f in fr:
        g += t8(np.pad(f, ((8, 0), (0, 0))))
    pl += [rgb15(c) for c in p]
arr('u32', 'look_gfx', g)
arr('u16', 'look_pal', pl)
w('enum{' + ','.join('LK_' + k.upper() for k in looks) + '};')
ic = T.type_icons()
arr('u32', 'type_gfx', [x for i, _ in ic for x in t8(i)])
arr('u16', 'type_pal', [rgb15(c) for _, p in ic for c in p])
# --- règles
E = ['0', 'DEFUP', 'ATKUP', 'ATKDN', 'DEFDN', 'TROUBLE', 'SOUFFLE', 'HEAL', 'USURE', 'DEFDN2', 'DRAIN']
w('enum{EF_NONE,' + ','.join('EF_' + e for e in E[1:]) + '};')
w('static const char*const HUMEURS[7]={' + ','.join(map(cstr, C.TYPES)) + '};')
w(
    'static const Capacite CAPACITES[]={'
    + ','.join('{%s,%d,%d,%d,%d,%d}' % (cstr(m[0]), m[1], m[2], m[3], m[4], E.index(str(m[5]))) for m in C.MOVES)
    + '};'
)
assert max(s[2] for s in C.SPECIES) < 200
for i, s in enumerate(C.SPECIES):
    w(f'static const u8 learn{i}[]={{' + ','.join(f'{a},{b}' for a, b in C.L(s[8])) + ',0,0};')
# après les vraies espèces, une par humeur pour les Échos nés d'un mot : hors de l'Échodex, jamais rencontrées
LM = [C.R, C.K, C.V, C.S, C.C, C.B]
for i, l in enumerate(LM):
    w(f'static const u8 learnm{i}[]={{' + ','.join(f'{a},{b}' for a, b in C.L(l)) + ',0,0};')
w(
    'static const Espece ESPECES[]={'
    + ','.join(
        '{%s,%s,%d,{%d,%d,%d,%d},%d,%d,learn%d}' % (cstr(s[0]), cstr(s[9]), s[1], *s[2:6], s[6], s[7], i)
        for i, s in enumerate(C.SPECIES)
    )
    + ''.join(
        ',{%s,%s,%d,{80,82,78,80},0,90,learnm%d}' % (cstr(n), cstr("Il est né d'un mot. Le tien."), i, i)
        for i, n in enumerate(mots.NOMS)
    )
    + '};'
)
w(f'#define CAP_SOUVENIR {C.CAPACITE_SOUVENIR}')
w(
    f'#define NB_ESPECES {len(SP)}\nenum{{'
    + ','.join('SP_' + ''.join(ch for ch in s[0].upper() if ch.isascii()) for s in C.SPECIES)
    + '};'
)
w(
    'static const Objet OBJETS[]={'
    + ','.join('{%s,%d,%s,%d,%d}' % (cstr(a), b, cstr(c), *r) for (a, b, c), r in zip(C.ITEMS, objets.RANGEMENT))
    + f'}};\n#define NB_OBJETS {len(C.ITEMS)}\nenum{{IT_DIAP,IT_DIAPOR,IT_BAUME,IT_GBAUME,IT_SOUVENIR,IT_BOUFFEE,IT_DIAPET,IT_SBAUME,IT_ENCENS,IT_INFUS,'
    + 'IT_ECLAT,IT_PAGE,IT_LIVRE,IT_THE=IT_LIVRE+8,IT_TISANE,IT_SIROP,IT_CIRE,IT_FIL,IT_GRELOT,'
    + ','.join('IT_' + x[0] for x in objets.SUITE)
    + '};'
    + 'static const u8 CAPACITE_LIVRE[8]={' + ','.join(str(C.MI[n]) for n in C.LIVRES) + '};'
    + 'static const u8 CAPACITE_GRAND_LIVRE[6]={' + ','.join(str(C.MI[n]) for n in objets.GRANDS_LIVRES) + '};'
)
assert len(C.ITEMS) <= 94
w('enum{R_TOUT,R_DIAPASONS,R_SOINS,R_COMBAT,R_DONNER,R_PROGRES,R_DIVERS,NB_RAYONS};')
w('static const char*const NOMS_RAYONS[]={' + ','.join(map(cstr, objets.RAYONS)) + '};')
# l'ordre d'affichage : par rayon, puis du moins cher au plus cher
arr('u8', 'ORDRE_OBJETS', sorted(range(len(C.ITEMS)), key=lambda i: (objets.RANGEMENT[i][0], C.ITEMS[i][1], i)))
arr('u32', 'objet_grand', [x for a in objets.DESSINS for x in t8(objets.grand(a))])
arr('u32', 'objet_petit', [x for a in objets.DESSINS for x in t8(objets.petit(a))])
arr('u16', 'objet_pal', [rgb15(c) for a in objets.DESSINS for c in a.pal])
IT = {x[0]: i for i, x in enumerate(C.ITEMS)}
TK = list(C.TRAINERS)
w('enum{' + ','.join('TR_' + k.upper() for k in TK) + '};')
w(
    'static const Dresseur DRESSEURS[]={'
    + ','.join(
        '{%s,%s,%s,%d,%d,%d,{%s}}'
        % (
            cstr(t[0]),
            cstr(t[4]),
            cstr(t[5]),
            t[1],
            t[3],
            len(t[2]),
            ','.join('{%d,%d}' % (255 if a == '*' else C.SI[a], b) for a, b in t[2]),
        )
        for t in C.TRAINERS.values()
    )
    + '};'
)
# --- cartes
STAMP = {
    'H': ('H', 5, 4, 2, 'house'),
    'h': ('H', 5, 4, 3, 'house'),
    'C': ('C', 5, 4, 4, 'house'),
    'M': ('M', 5, 4, 5, 'house'),
    'A': ('A', 5, 4, 3, 'house'),
    'L': ('L', 4, 7, 6, 'light'),
    'Z': ('Z', 6, 8, 7, 'tower'),
    'V': ('V', 4, 5, 6, 'moulin'),
    'Y': ('Y', 5, 4, 5, 'tente'),
    'N': ('N', 5, 4, 2, 'house'),
    'B': ('B', 5, 4, 3, 'house'),
    'G': ('G', 5, 4, 1, 'mine'),
}
# milieu de la porte sur le dessin, en pixels ; 40 pour les maisons
PORTE = {'light': 32, 'moulin': 32, 'tower': 48}
GR = '.,:_~'
WARP = '<>^v'
MEUBLES = 'btdcpmks#aneqfghiuj'  # voir furn() dans tools/tiles.py


class Jeu:
    """Un jeu de 1024 tuiles au plus. Chaque carte a le sien, chargé en arrivant. La métatuile 0 est le vide autour."""

    def __init__(s):
        s.tix = {bytes(64): 0}
        s.tarr = [[[0] * 8]]
        s.metas = {}
        s.mlist = []


JEUX = {k: Jeu() for k in C.MAPS}  # un par carte


def tile(jeu, a):
    """Numéro de la tuile, avec les bits 10 et 11 si une tuile retournée fait l'affaire.

    a : ses quatre images. Une tuile immobile a quatre images pareilles.
    """
    if (a == a[0]).all():
        a = a[:1]
    for bits, b in ((0, a), (1024, a[:, :, ::-1]), (2048, a[:, ::-1]), (3072, a[:, ::-1, ::-1])):
        k = b.tobytes()
        if k in jeu.tix:
            return jeu.tix[k] | bits
    k = a.tobytes()
    jeu.tix[k] = len(jeu.tarr)
    jeu.tarr.append([t8(x) for x in a])
    return jeu.tix[k]


moods = T.moods()
mk = list(moods)
arr('u16', 'mood_pal', [rgb15(c) for m in mk for p in moods[m] for c in p])
w('enum{' + ','.join('MOOD_' + m.upper() for m in mk) + '};')
# Ordre figé : les sauvegardes en dépendent. Toujours ajouter à la fin.
flags = [
    'NONE',
    'STARTER',
    'L1',
    'L2',
    'L3',
    'L4',
    'NOE1',
    'NOE2',
    'NOE3',
    'TOUR',
    'PORTE',
    'VERI',
    'FIN',
    'MIR_OFF',
    'LIV1',
    'LIV2',
    'LIV3',
    'MALADE',
    'GIFT',
    'DIAP',
    'PARLE',
    'CAMP',
    'MERCI',
    'PAPA',
    'O_SENTIER_5',
    'O_SENTIER_4',
    'O_BOIS_6',
    'O_BOIS_7',
    'O_BOIS_5',
    'O_GROTTE_5',
    'O_GROTTE_4',
    'O_GROTTE_6',
    'O_CRETE_6',
    'O_CRETE_3',
    'O_TOUR2_3',
]
flags += C.FLAGS2
maps = []
events = []
MK = list(C.MAPS)
warps_out = {}


def stamp(kind, v=0):
    return {
        'house': lambda k: T.house(k, v),
        'light': lambda k: T.light(),
        'tower': lambda k: T.tower(),
        'moulin': lambda k: T.moulin(),
        'tente': lambda k: T.tente(),
        'mine': lambda k: T.mine(),
    }[kind]


prev = []
for mi, (key, m) in enumerate(C.MAPS.items()):
    rows = m['rows']
    W = max(map(len, rows))
    H = len(rows)
    rows = [r + r[-1] * (W - len(r)) for r in rows]
    outdoor = m['mood'] in T.OUT
    jeu = JEUX[key]
    T.lieu = m['mood']
    T.motif = (mi * 2 + (m['style'] == 'losanges')) % 3
    vide = tile(jeu, np.full((1, 8, 8), 0 if outdoor else 14, np.uint8))
    jeu.metas[(vide,) * 4 + (0,) * 8] = 0
    jeu.mlist.append((vide,) * 4 + (0,) * 8)
    spot = None
    solid = np.zeros((H, W), int)
    kind = [list(r) for r in rows]
    npcs = []
    stamps = []
    marks = {}
    signs = []
    doors = []
    trees = set()
    for y in range(H):
        for x in range(W):
            c = rows[y][x]
            if c in STAMP and outdoor:
                stamps.append((x, y, c))
    foot = {}
    ecart = {}  # le même décalage en cases, pour le volume
    decale = {}  # de quoi amener la porte dessinée juste au-dessus de la case où l'on entre
    for x, y, c in stamps:
        _, sw, sh, _, k = STAMP[c]
        for j in range(sh):
            for i in range(sw):
                assert rows[y + j][x + i] in 'x:' + c, (key, x + i, y + j, rows[y + j][x + i])
                foot[(x + i, y + j)] = 1
                kind[y + j][x + i] = '.'
                solid[y + j, x + i] = 1
        milieu = {'light': 1, 'moulin': 1}.get(k, 2)
        dx = next((i for i in range(sw) if rows[y + sh - 1][x + i] == ':'), milieu)
        ecart[(x, y)] = dx - milieu
        d = (x + dx, y + sh - 1)
        decale[(x, y)] = dx * 16 + 8 - PORTE.get(k, 40)
        solid[d[1], d[0]] = 0
        doors.append(d)
    for y in range(H):
        for x in range(W):
            if (x, y) in foot:
                continue
            c = rows[y][x]
            g = c
            if c.isdigit():
                npcs.append((c, x, y))
            if c == '@':
                spot = (x, y)
            if c in WARP:
                marks.setdefault(c, []).append((x, y))
            if c in 'TtS=#!"' and outdoor or c.isdigit() or c == '@' or (c in WARP + 'D' and outdoor):
                nb = [rows[y][x - 1] if x else '', rows[y][x + 1] if x < W - 1 else '']
                g = '.'
                if c in WARP + 'D':  # 'D' dehors : la sortie d'un sanctuaire
                    g = ':'
                elif c.isdigit() or c in '!@':
                    for q in nb:
                        if q in ':_r' and q:
                            g = q
                            break
                    else:
                        g = m['ground']
            elif not outdoor and c not in 'wr':
                g = m['ground']
            if c in 'T~wS=!' or c in MEUBLES and (not outdoor or c in 't#'):
                solid[y, x] = 1
            if c == 'S':
                signs.append((x, y))
            if c == 'T':
                trees.add((x, y))
            if c == 'D':
                marks.setdefault('D', []).append((x, y))
            kind[y][x] = g
            if c == 'd':
                solid[min(y + 1, H - 1), x] = 1
    m['volume'] = dict(rows=rows, kind=[list(r) for r in kind], stamps=[(x, y, c, T.h2(x, y, mi) % 12, ecart[(x, y)]) for x, y, c in stamps], foot=set(foot), trees=set(trees), rang=mi, W=W, H=H)
    P = 16
    ln = np.zeros((3, H * P, W * P), np.uint8)
    vif = {}  # ce qui bouge : image de 1 à 3, le même dessin que ln
    lp = np.zeros((3, H * P, W * P), np.uint8)

    def put(layer, im, x, y, p):
        h_, w_ = im.shape
        for j in range(h_):
            for i in range(w_):
                X, Y = x + i, y + j
                if im[j, i] and 0 <= X < W * P and 0 <= Y < H * P:
                    ln[layer, Y, X] = im[j, i]
                    lp[layer, Y, X] = p

    for y in range(H):
        for x in range(W):
            k = kind[y][x]

            def same(dx, dy, x=x, y=y, k=k):
                X, Y = x + dx, y + dy
                if not (0 <= X < W and 0 <= Y < H):
                    return True
                if (X, Y) in foot:
                    return k != '~' and rows[Y][X] == ':'
                q = kind[Y][X]
                return q == k or (k in ':_' and q in ':_')

            def mur(dx, dy, x=x, y=y):
                X, Y = x + dx, y + dy
                return not (0 <= X < W and 0 <= Y < H) or rows[Y][X] == 'w'

            def meme(dx, dy, x=x, y=y, k=k):
                X, Y = x + dx, y + dy
                return 0 <= X < W and 0 <= Y < H and (rows[Y][X] == k or k == 'r' and rows[Y][X].isdigit())

            for j in range(P):
                for i in range(P):
                    if outdoor:
                        v = T.ground_px(k, i, j, x, y, lambda a, b: same(a, b))
                    else:
                        v = T.inner_px(k, i, j, x, y, mur, meme, m['style'])
                    ln[0, y * P + j, x * P + i] = v
    # objets, du nord au sud
    objs = []
    lueurs = []  # ce qui brille la nuit : x, y, sorte (0 petit halo, 1 grand halo, 2 cheminée, 3 cristal)
    for x, y, c in stamps:
        for dx, dy, grand in {
            'house': ((19, 20, 0), (61, 20, 0)),
            'light': ((32, 103, 1), (32, 59, 0)),
            'moulin': ((32, 40, 0),),
            'tente': ((40, 12, 1),),
            'mine': ((40, 22, 1),),
            'tower': ((48, 94, 1), (48, 14, 0)),
        }[STAMP[c][4]]:
            lueurs.append((x * 16 + dx + decale[(x, y)], (y + STAMP[c][2]) * 16 - dy, grand))
        n, sw, sh, p, k = STAMP[c]
        v = T.h2(x, y, mi) % 12  # trois formes, quatre matériaux
        im = stamp(k, v)(n)
        if k == 'house' and (v % 3 == 1 or n == 'A') and n != 'C':
            lueurs.append((x * 16 + 63, (y + sh) * 16 - 72, 2))  # une cheminée qui fume
        objs.append(((y + sh) * 16, x * 16 + decale[(x, y)], (y + sh) * 16 - im.shape[0], im, p, sh))
    done = set()
    for y in range(H):
        for x in range(W):
            c = rows[y][x]
            if c == '!':
                lueurs.append((x * 16 + 8, y * 16 - 6, 1))
            if (x, y) in foot:
                continue
            if c == 'T' and (x, y) not in done:
                q = [(x + i, y + j) for i in (0, 1) for j in (0, 1)]
                if all(z in trees and z not in done for z in q):
                    done |= set(q)
                    objs.append(((y + 2) * 16, x * 16, (y + 2) * 16 - 48, T.arbre(m['mood'], T.h2(x, y, mi)), 1, 2))
                else:
                    done.add((x, y))
                    objs.append(((y + 1) * 16, x * 16, (y + 1) * 16 - 24, T.arbuste(m['mood']), 1, 1))
            if outdoor:
                im = {'t': T.bush, '#': T.rock, 'S': T.sign, '!': T.lamp}.get(c)
                if im:
                    im = im()
                    objs.append(((y + 1) * 16, x * 16, (y + 1) * 16 - im.shape[0], im, 6 if c == '!' else 1, 1))
                h = T.h2(x, y, 31 + mi)
                if c == '.' and kind[y][x] == '.' and h % 7 == 0:
                    im = T.broutille(m['mood'], h // 7)
                    if im is not None:
                        objs.append((y * 16 + 1, x * 16, y * 16, im, 1, 1))
                if c == '=':
                    objs.append(
                        (
                            (y + 1) * 16,
                            x * 16,
                            y * 16,
                            T.fence(x > 0 and rows[y][x - 1] == '=', x < W - 1 and rows[y][x + 1] == '='),
                            1,
                            1,
                        )
                    )
            else:
                if c in MEUBLES or c in WARP or c == 'D':
                    if c in '^v':
                        continue
                    im, pl = T.furn(c, T.h2(x, y, mi), lambda dx, dy: 0 <= y + dy < H and 0 <= x + dx < W and rows[y + dy][x + dx] == c)
                    hh = 2 if c == 'd' else 1
                    objs.append(((y + hh) * 16, x * 16, (y + hh) * 16 - im.shape[0], im, pl, hh))
                    if c == 'k':  # un cristal luit
                        lueurs.append((x * 16 + 8, y * 16 + 4, 3))
                if c == 'w' and 0 < y < H - 1 and rows[y - 1][x] == 'w' and rows[y + 1][x] in '_.or123456789':
                    if rows[y][x - 1 : x + 2] == 'www' and (x + T.h2(y, mi)) % 3 == 0:
                        deco = T.decor_mural(m['style'], T.h2(x, y, mi + 3))
                        if deco:
                            objs.append(((y + 1) * 16 - 3, x * 16, y * 16 - 6, deco[0], deco[1], 1))
                if c == '!':
                    im = T.small('lampe').render()
                    objs.append(((y + 1) * 16, x * 16, (y + 1) * 16 - 24, im, 1, 1))
    if outdoor:
        eau = lambda x, y: 0 <= x < W and 0 <= y < H and kind[y][x] == '~' and (x, y) not in foot
        for y in range(H):
            for x in range(W):
                h = T.h2(x, y, 7 + mi)
                if not eau(x, y):
                    continue
                if all(eau(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                    if h % 13 == 0:  # nénuphars, glaces flottantes
                        im = T.flottant(m['mood'], h // 13 % 2)
                        if im is not None:
                            objs.append(((y + 1) * 16, x * 16, y * 16, im, 1, 1))
                elif not eau(x, y - 1) and eau(x, y + 1) and h % 3 == 0 and m['mood'] != 'lava' and '_' not in rows[y - 1][x] + rows[y][x]:
                    objs.append(((y + 1) * 16, x * 16, y * 16, T.joncs(h % 2), 1, 1))
    # ombres portées sur le sol, vers le bas à droite (lumière en haut à gauche)
    if outdoor:
        DK = {4: 3, 3: 2, 2: 1, 7: 6, 6: 5}
        sh = np.zeros((H * P, W * P), bool)
        yy, xx = np.mgrid[0 : H * P, 0 : W * P]
        for b, x, y, im, p, fh in objs:
            w_ = im.shape[1]
            if im.shape[0] >= 64:
                sh |= (xx >= x + w_ - 4) & (xx < x + w_ + 9) & (yy >= b - fh * 8 + (xx - x - w_) // 2) & (yy < b + 1)
                sh |= (xx >= x + 4) & (xx < x + w_ + 6) & (yy >= b - 2) & (yy < b + 3)
            else:
                sh |= ((xx - x - w_ * 0.62) / (w_ * 0.56)) ** 2 + (
                    (yy - b + 2.5) / (3.2 if w_ < 20 else 5.5)
                ) ** 2 <= 1
        for j, i in zip(*np.where(sh)):
            if kind[j // P][i // P] != '~':
                ln[0, j, i] = DK.get(int(ln[0, j, i]), ln[0, j, i])
    if outdoor:
        for t in (1, 2, 3):
            vif[t] = np.zeros_like(ln)
            for y in range(H):
                for x in range(W):
                    if kind[y][x] in '~,':
                        k = kind[y][x]

                        def same(dx, dy, x=x, y=y, k=k):
                            X, Y = x + dx, y + dy
                            if not (0 <= X < W and 0 <= Y < H):
                                return True
                            return kind[Y][X] == k and (X, Y) not in foot

                        for j in range(P):
                            for i in range(P):
                                v = T.ground_px(k, i, j, x, y, same, t)
                                if ln[0, y * P + j, x * P + i] != T.ground_px(k, i, j, x, y, same):
                                    v = 0  # à l'ombre : ne bouge pas
                                vif[t][0, y * P + j, x * P + i] = v
    else:  # sous les meubles, une ombre à droite
        for b, x, y, im, p, fh in objs:
            for j in range(max(0, b - 9), min(H * P, b)):
                for i in range(x + 15, min(W * P, x + 19)):
                    if i - x - 15 < 4 - (b - j) // 3 and kind[j // P][i // P] != 'w' and b % 16 == 0:
                        ln[0, j, i] = T.PLUS_SOMBRE.get(int(ln[0, j, i]), ln[0, j, i]) if m['mood'] != 'blanc' else 6
    objs.sort(key=lambda o: o[0])
    for b, x, y, im, p, fh in objs:
        top = b - fh * 16 - y  # partie qui dépasse au-dessus de l'emprise : devant le joueur
        if top > 0:
            put(2, im[:top], x, y, p)
            put(1, im[top:], x, y + top, p)
        else:
            put(1, im, x, y, p)
    if outdoor:
        for y in range(H):
            for x in range(W):
                if rows[y][x] == '"':
                    fixe = ln
                    for t in (0, 1, 2, 3):
                        if t:
                            z = np.s_[1:, y * 16 : y * 16 + 16, x * 16 : x * 16 + 16]
                            vif[t][z] = avant
                            ln = vif[t]
                        else:
                            avant = ln[1:, y * 16 : y * 16 + 16, x * 16 : x * 16 + 16].copy()
                        libre = lambda dx, dy: 0 <= y + dy < H and 0 <= x + dx < W and rows[y + dy][x + dx] != '"'
                        put(1, T.tallg(t, T.h2(x, y, mi) % 8, libre), x * 16, y * 16, 1)
                        ln = fixe
    pals = moods[m['mood']]
    # un seul numéro de palette par tuile
    mp = []
    for y in range(H):
        for x in range(W):
            ent = []
            for l in range(3):
                for j in (0, 1):
                    for i in (0, 1):
                        Y, X = y * 16 + j * 8, x * 16 + i * 8
                        a = ln[l, Y : Y + 8, X : X + 8]
                        a = np.stack([a] + [vif[t][l, Y : Y + 8, X : X + 8] if t in vif else a for t in (1, 2, 3)])
                        for t in (1, 2, 3):
                            if not a[t].any() or (a[t] == 0).all():
                                a[t] = a[0]
                            elif l == 0:
                                a[t] = np.where(a[t] == 0, a[0], a[t])
                        b = np.stack([lp[l, Y : Y + 8, X : X + 8]] * 4)
                        if not a.any():
                            ent.append(0)
                            continue
                        ps, ct = np.unique(b[a > 0], return_counts=True)
                        p = ps[ct.argmax()]
                        for q in ps:
                            if q != p:
                                for f, r, s in zip(*np.where((b == q) & (a > 0))):
                                    col = pals[q][a[f, r, s]]
                                    a[f, r, s] = 1 + min(
                                        range(15),
                                        key=lambda z: sum((u - v) ** 2 for u, v in zip(pals[p][z + 1], col)),
                                    )
                        ent.append(tile(jeu, a) | (int(p) << 12))
            e = tuple(ent)
            if e not in jeu.metas:
                jeu.metas[e] = len(jeu.mlist)
                jeu.mlist.append(e)
            mp.append(jeu.metas[e])
    m.update(
        spot=spot,
        lueurs=lueurs,
        W=W,
        H=H,
        solid=solid,
        npcs=npcs,
        marks=marks,
        signpos=signs,
        doorpos=doors,
        mp=mp,
        kind=rows,
        ln=ln,
        lp=lp,
    )
    im = np.zeros((H * 16, W * 16, 3), np.uint8)
    for l in range(3):
        for p in range(8):
            z = (ln[l] > 0) & (lp[l] == p)
            im[z] = np.array(pals[p], np.uint8)[ln[l][z]]
    m['img'] = im
for nom, j in JEUX.items():
    # Les tuiles qui bougent d'abord : le jeu les remplace toutes d'un seul coup.
    ordre = sorted(range(1, len(j.tarr)), key=lambda i: len(j.tarr[i]) == 1)
    rang = {0: 0} | {i: n + 1 for n, i in enumerate(ordre)}
    metatuiles = [tuple(e & ~1023 | rang[e & 1023] for e in m) for m in j.mlist]
    j.tarr = [j.tarr[0]] + [j.tarr[i] for i in ordre]
    vives = [t for t in j.tarr if len(t) > 1]
    assert len(j.tarr) <= 1024 and len(metatuiles) <= 4096, nom
    j.vives = len(vives)
    arr('u32', 'monde_' + nom, [x for t in j.tarr for x in t[0]])
    arr('u32', 'vives_' + nom, [x for k in range(4) for t in vives for x in t[k]] or [0])
    w(f'static const u16 metatuiles_{nom}[][12]={{' + ','.join('{' + ','.join(map(str, e)) + '}' for e in metatuiles) + '};')
w(
    'typedef struct{const u32*tuiles,*vives;const u16(*metatuiles)[12];u16 mots,mots_vifs;}Jeu;static const Jeu JEUX[]={'
    + ','.join(f'{{monde_{n},vives_{n},metatuiles_{n},{len(j.tarr) * 8},{j.vives * 8}}}' for n, j in JEUX.items())
    + '};  // un par carte, dans le même ordre'
)
print('tuiles par carte, au plus :', max((len(j.tarr), n) for n, j in JEUX.items()), 'en tout :', sum(len(j.tarr) for j in JEUX.values()))
arr('u32', 'touffe_gfx', [x for t in (0, 1) for x in t8(T.touffe(t))])
peche.tables(w, arr, t8, rgb15)
# --- événements
w('enum{' + ','.join('MAP_' + k.upper() for k in MK) + f'}};\n#define NB_CARTES {len(MK)}')
SG = list(partition.MORCEAUX)
w('enum{' + ','.join('SONG_' + s.upper() for s in SG) + ',NB_MORCEAUX};')
evs = []
CAUSE = {c[:2]: i for i, c in enumerate(causeries.CAUSERIES)}
assert len(CAUSE) <= 96, 'la sauvegarde retient 96 conversations'
voix = []  # paroles qui changent avec l'histoire : (drapeau, texte), la dernière atteinte gagne


def numero(n):
    """Numéro d'un drapeau : 128 à 191 sont pris par les dresseurs battus."""
    i = flags.index(n)
    return i if i < 128 else i + 64


def fl(n):
    if not n:
        return 0
    if n not in flags:
        flags.append(n)
    return numero(n)


for k, m in C.MAPS.items():
    at = [('A_SOLID', 1)]
    A = m['solid'].copy()
    peche.marque(m['mood'], m['kind'], A, T.OUT)  # les cases où lancer la ligne
    for y in range(m['H']):
        for x in range(m['W']):
            if m['kind'][y][x] == '"':
                A[y, x] |= 2
    npc_c = []
    W_ = []
    seen = {}
    for c, x, y in m['npcs']:
        look, d, act, o = m['npc'][c]
        tid = -1
        txt = '0'
        fn = '0'
        hide = fl(o.get('hide'))
        it = -1
        if act[0] == 'talk':
            txt = cstr(act[1])
        vx = -1
        if act[0] == 'voix':
            vx = len(voix)
            voix += [(fl(f), t) for f, t in act[1]] + [(255, None)]
        if act[0] == 'trainer':
            tid = TK.index(act[1])
        if act[0] == 'event':
            fn = 'ev_' + act[1]
            evs.append(act[1])
        if act[0] == 'item':
            it = IT[act[1]] * 16 + act[2]
            hide = fl(f'O_{k}_{c}'.upper())
        lk = LI[look] if look in LI else 100 + (int(look[1:]) if look[1:].isdigit() else C.SI[look[1:]])
        npc_c.append(
            '{%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%s,%s}'
            % (x, y, lk, d, o.get('sight', 0), tid, hide, fl(o.get('show')), it, vx, CAUSE.get((k, c), -1), txt, fn)
        )
        seen[c] = (x, y)
    assert set(seen) == set(m['npc']), (k, seen.keys(), m['npc'].keys())
    assert len(m['doorpos']) == len(m['doors']), (k, m['doorpos'], m['doors'])
    for (x, y), (t, *cond) in zip(m['doorpos'], m['doors']):  # cond : le drapeau qui ouvre la porte, ce qu'on dit avant
        tm = C.MAPS[t]
        ex, ey = tm['marks']['D'][0]
        W_.append((x, y, MK.index(t), ex, ey - 1, 1, 1, fl(cond[0]) if cond else 0, cstr(cond[1]) if cond else '0'))
        A[y, x] |= 4
    for x, y in m['marks'].get('D', []):
        W_.append((x, y, 255, 0, 0, 0, 2, 0, '0'))
        A[y, x] |= 4
    for c, l in m['links'].items():
        t = C.MAPS[l[0]]
        pos = sorted(t['marks'][l[1]])
        dx, dy = {'<': (1, 0), '>': (-1, 0), '^': (0, 1), 'v': (0, -1)}[l[1]]
        inn = t['mood'] not in T.OUT and t['style'] != 'cave'
        for i, (x, y) in enumerate(sorted(m['marks'][c])):
            q = pos[min(i, len(pos) - 1)]
            if inn:
                dx, dy = next(
                    v for v in ((0, 1), (0, -1), (1, 0), (-1, 0)) if not t['solid'][q[1] + v[1], q[0] + v[0]]
                )
            tx, ty = q[0] + dx, q[1] + dy
            assert not t['solid'][ty, tx], (k, l, tx, ty)
            W_.append(
                (
                    x,
                    y,
                    MK.index(l[0]),
                    tx,
                    ty,
                    {(1, 0): 3, (-1, 0): 2, (0, 1): 0, (0, -1): 1}[(dx, dy)],
                    0,
                    fl(l[2]) if len(l) > 2 else 0,
                    cstr(l[3]) if len(l) > 3 else '0',
                )
            )
            A[y, x] |= 4
    m['warps'] = W_
    # accessibilité
    start = (W_[0][0], W_[0][1]) if W_ else m['spot']

    def atteint(block, m=m, start=start):
        q = deque([start])
        vis = {start}
        while q:
            x, y = q.popleft()
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                z = (x + a, y + b)
                if (
                    0 <= z[0] < m['W']
                    and 0 <= z[1] < m['H']
                    and z not in vis
                    and not m['solid'][z[1], z[0]]
                    and z not in block
                ):
                    vis.add(z)
                    q.append(z)
        return vis

    block = {(x, y) for c, x, y in m['npcs'] if m['npc'][c][3].get('hide') is None and m['npc'][c][2][0] != 'item'}
    vis = atteint(block)
    for c, x, y in m['npcs']:  # barre='1' : tant que ce personnage est là, on ne peut pas approcher le personnage 1
        for z in m['npc'][c][3].get('barre', ''):
            X, Y = seen[z]
            v = atteint(block | {(x, y)})
            assert not any((X + a * s, Y + b * s) in v for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) for s in (1, 2)), (
                'passage mal fermé',
                k,
                c,
            )
    for x, y, *_ in W_:
        assert (x, y) in vis, ('inaccessible', k, x, y)
    for c, x, y in m['npcs']:
        assert any((x + a * s, y + b * s) in vis for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) for s in (1, 2)), (
            'perso inaccessible',
            k,
            c,
        )
    U = k
    arr('u16', 'map_' + U, [a | (int(b) << 12) for a, b in zip(m['mp'], A.reshape(-1))])
    w(f'static const Personnage npc_{U}[]={{' + (','.join(npc_c) or '{0}') + '};')
    w(
        f'static const Passage warp_{U}[]={{'
        + (','.join('{%d,%d,%d,%d,%d,%d,%d,%d,%s}' % x for x in W_) or '{0}')
        + '};'
    )
    assert len(m['signpos']) == len(m['signs']), (k, m['signpos'])
    w(
        f'static const Panneau sign_{U}[]={{'
        + (','.join('{%d,%d,%s}' % (x, y, cstr(s)) for (x, y), s in zip(m['signpos'], m['signs'])) or '{0}')
        + '};'
    )
    w(
        f'static const Sauvage wild_{U}[]={{'
        + ''.join('{%d,%d,%d,%d},' % (C.SI[a], b, c, d) for a, b, c, d in m['wild'])
        + '{0}};'
    )
w(
    'static const Carte CARTES[]={'
    + ','.join(
        '{%s,%d,%d,%d,%d,%d,%d,%d,%d,map_%s,npc_%s,warp_%s,sign_%s,wild_%s}'
        % (
            cstr(m['name']),
            m['W'],
            m['H'],
            mk.index(m['mood']),
            SG.index(musique.MUSIQUE_DE.get(k, m['song'])),
            len(m['npcs']),
            len(m['warps']),
            len(m['signpos']),
            int(bool(m['wild']) and '"' not in ''.join(m['rows'])),
            k,
            k,
            k,
            k,
            k,
        )
        for k, m in C.MAPS.items()
    )
    + '};'
)
w(
    'static const Voix VOIX[]={' + ','.join('{%d,%s}' % (f, cstr(t) if t else '0') for f, t in voix) + '};'
)
w(
    'static const Causerie CAUSERIES[]={'
    + ','.join(
        '{%s,{%s},%d}'
        % (
            cstr(q),
            ','.join(
                '{%s,{%s},%s,%d}'
                % (
                    cstr(t),
                    ','.join(cstr(x.removeprefix('* ')) for x in suite),
                    cstr(souvenir),
                    sum(x.startswith('* ') << i for i, x in enumerate(suite)),
                )
                for t, suite, souvenir in reponses
            ),
            fl(f),
        )
        for _, _, f, q, reponses in causeries.CAUSERIES
    )
    + '};\n#define NB_CAUSERIES %d' % len(CAUSE)
)
w(
    'typedef struct{s16 x,y;u8 sorte;}Lueur;'
    + ''.join(
        f'static const Lueur lueurs_{k}[]={{' + ','.join('{%d,%d,%d}' % l for l in m['lueurs']) + '};'
        for k, m in C.MAPS.items()
        if m['lueurs']
    )
    + 'static const struct{const Lueur*l;u8 n;}LUEURS_DE[]={'
    + ','.join('{%s,%d}' % (f'lueurs_{k}' if m['lueurs'] else '0', len(m['lueurs'])) for k, m in C.MAPS.items())
    + '};'
)
arr('u32', 'halo_gfx', [x for im in lumieres.halos() for x in t8(im)])
arr('u16', 'halo_pal', [rgb15(c) for c in lumieres.couleurs()])
w('enum{' + ','.join(f'FL_{f}={numero(f)}' for f in flags) + '};')
assert len(flags) <= 192 and len(C.TRAINERS) <= 64 and len(C.SPECIES) < 255 and len(C.MAPS) <= 128
print('drapeaux', len(flags))
# points d'arrivée : quai (@) et porte des Haltes
sp_ = []
for k, m in C.MAPS.items():
    z = m['spot'] or next(((x, y + 1) for (x, y), (t, *_) in zip(m['doorpos'], m['doors']) if t == 'halte'), (0, 0))
    sp_ += z
arr('u8', 'ARRIVEES', sp_)
w(
    'typedef struct{const char*nom,*resume;u8 carte,drapeau;}Chapitre;static const Chapitre CHAPITRES[]={'
    + ','.join('{%s,%s,%d,%d}' % (cstr(a), cstr(d), MK.index(b), numero(c)) for a, b, c, d in C.CHAPTERS)
    + f'}};\n#define NB_CHAPITRES {len(C.CHAPTERS)}'
)
# tout Écho doit pouvoir être obtenu
ob = {C.SI[a[0]] for m in C.MAPS.values() for a in m['wild']} | {0, 3, 6} | {C.SI[x] for x in C.SPECIAL + C.PECHE + C.LEGENDES}
for i in range(len(C.SPECIES)):
    if i in ob and C.SPECIES[i][6]:
        ob.add(i + 1)
miss = [C.SPECIES[i][0] for i in range(len(C.SPECIES)) if i not in ob]
print('Échos', len(C.SPECIES), 'introuvables :', miss)
assert not miss
for k, m in C.MAPS.items():
    assert not m['wild'] or m['mood'] not in ('int', 'phare', 'halte', 'marche', 'logis2', 'logis3'), ('sauvages en intérieur', k)
print('cartes sauvages', {k: len(m['wild']) for k, m in C.MAPS.items() if m['wild']})


# --- son : les instruments et les partitions
for ligne in instruments.tables() + partition.tables(SG, musique.VOLUMES):
    w(ligne)
# --- fond de combat : ciel, collines, deux plateformes
DC = {}
MOTIFS = decors.motifs()


def pose_decor(m, plans, P, H, horizon):
    """Écrit un décor de trois plans : tuiles, carte et couleurs. La palette change à la ligne d'horizon."""
    tuiles, liste, carte = {bytes(64): 0}, [[0] * 8], []
    for k, p in enumerate(plans):
        for y in range(0, H, 8):
            for x in range(0, 256, 8):
                t = p.i[y : y + 8, x : x + 8]
                for bits, z in ((0, t), (1024, t[:, ::-1]), (2048, t[::-1]), (3072, t[::-1, ::-1])):
                    if z.tobytes() in tuiles:
                        n = tuiles[z.tobytes()] | bits
                        break
                else:
                    n = tuiles[t.tobytes()] = len(liste)
                    liste.append(t8(t))
                pl = (0, 1 if y < horizon else 2, 3)[k]
                carte.append(n | pl << 12 if n else 0)
    DC[m] = len(liste)
    assert len(liste) <= decors.TUILE_MOTIFS, (m, len(liste))
    arr('u32', 'decor_tuiles_' + m, [x for t in liste for x in t])
    arr('u16', 'decor_carte_' + m, carte)
    arr('u16', 'decor_pal_' + m, [rgb15(c) for q in P for c in q])


MEME_DECOR = {m: m if m in decors.DECORS else 'int' for m in mk}
for m in (m for m in mk if m in decors.DECORS):  # un décor de combat par ambiance
    pose_decor(m, *decors.DECORS[m](), decors.H, decors.SOL)
pose_decor('menu', *decors.fond_de_menu(), 256, 256)
print('décors de combat', DC)
w(
    'typedef struct{const u32*tuiles;const u16*carte,*couleurs;u16 mots;u8 derive_ciel,derive_lumiere;}Decor;'
    'static const Decor DECORS[]={'
    + ','.join(
        '{decor_tuiles_%s,decor_carte_%s,decor_pal_%s,sizeof decor_tuiles_%s/4,%d,%d}'
        % (m, m, m, m, *decors.DERIVE.get(m, (0, 0)))
        for m in MEME_DECOR.values()
    )
    + '};'
)
# formes de lumière des capacités : un quart de l'image, retourné trois fois par le jeu
liste, carte, debuts = [], [], [0]
for p in MOTIFS:
    tuiles = {bytes(64): 0}
    for y in range(0, 128, 8):
        for x in range(0, 128, 8):
            t = p[y : y + 8, x : x + 8]
            if t.tobytes() not in tuiles:
                tuiles[t.tobytes()] = decors.TUILE_MOTIFS + len(liste) - debuts[-1]
                liste.append(t8(t))
            carte.append(tuiles[t.tobytes()])
    debuts.append(len(liste))
print('tuiles des motifs', debuts)
assert all(b - a <= 1024 - decors.TUILE_MOTIFS for a, b in zip(debuts, debuts[1:]))
arr('u16', 'motif_debuts', debuts)
arr('u32', 'motif_tuiles', [x for t in liste for x in t])
arr('u16', 'motif_carte', carte)
w(f'#define TUILE_MOTIFS {decors.TUILE_MOTIFS}')
# --- tableaux des cinématiques
TB = [f() for f in tableaux.TABLEAUX]
for t in TB:
    tuiles = {bytes(64): 0}
    liste = [[0] * 8]
    carte = []
    for k, p in enumerate(t['plans']):
        for y in range(0, p.h, 8):
            for x in range(0, 256, 8):
                a = p.i[y : y + 8, x : x + 8]
                for bits, b in ((0, a), (1024, a[:, ::-1]), (2048, a[::-1]), (3072, a[::-1, ::-1])):
                    if b.tobytes() in tuiles:  # la même, ou son reflet : la console sait retourner une tuile
                        n = tuiles[b.tobytes()] | (bits if b.any() else 0)
                        break
                else:
                    n = tuiles[a.tobytes()] = len(liste)
                    liste.append(t8(a))
                carte.append(n | k << 12 if n else 0)
    assert len(liste) <= 1024, (t['nom'], len(liste), 'tuiles')
    arr('u32', 'tab_tuiles_' + t['nom'], [x for a in liste for x in a])
    arr('u16', 'tab_carte_' + t['nom'], carte)
arr('u16', 'tab_pal', [rgb15(c) for t in TB for p in t['pals'] for c in (p or [(0, 0, 0)] * 16)])
w('enum{' + ','.join('TAB_' + t['nom'] for t in TB) + '};')
w(
    'typedef struct{const u32*tuiles;const u16*carte;u16 mots,rangees;}Tableau;static const Tableau TABLEAUX[]={'
    + ','.join('{tab_tuiles_%s,tab_carte_%s,sizeof tab_tuiles_%s/4,%d}' % (t['nom'], t['nom'], t['nom'], t['plans'][0].h // 8) for t in TB)
    + '};'
)
# --- textes anglais, triés par empreinte pour une recherche rapide (src/moteur/langue.c)
open('build/data.h', 'w').write('\n'.join(OUT) + '\n')
TRAD, soucis = langue.controle()
for x in soucis[:12]:
    print('langue :', x)
assert not soucis or '--sans-controle' in sys.argv, f'{len(soucis)} soucis de traduction : python3 tools/langue.py'
trad = sorted((langue.empreinte(a), b) for a, b in TRAD.items()) or [(0, '')]
w(
    'static const struct{u32 empreinte;const char*texte;}TRADUCTIONS[]={'
    + ','.join('{%du,%s}' % (h, cstr(t)) for h, t in trad)
    + '};'
)
w(f'#define NB_TRADUCTIONS {len(trad)}')
w('/* événements */')
open('build/data.h', 'w').write('\n'.join(OUT) + '\n')
open('build/evenements.h', 'w').write('\n'.join(f'static void ev_{e}(void);' for e in dict.fromkeys(evs)) + '\n')
print('évènements', ' '.join(dict.fromkeys(evs)))


def sheet(names, f):
    ims = [C.MAPS[n]['img'] for n in names]
    HH = max(i.shape[0] for i in ims)
    png(f, np.concatenate([np.pad(i, ((0, HH - i.shape[0]), (0, 8), (0, 0))) for i in ims], 1))


if '--planches' in sys.argv:
    sheet(['encrier', 'dunes', 'palim'], 'build/n1.png')
    sheet(['marais', 'braises', 'forge'], 'build/n2.png')
    sheet(['englouti1', 'englouti2', 'bibli1', 'bibli2', 'bibli3', 'blanc', 'arene', 'jardin'], 'build/n3.png')
    sheet(['brumeval', 'port', 'franche'], 'build/m1.png')
    sheet(['sentier', 'bois', 'grotte'], 'build/m2.png')
    sheet(['soindre', 'crete', 'tour3'], 'build/m3.png')
    sheet(['maison', 'atelier', 'halte', 'marche', 'phare1', 'phare2', 'tour1'], 'build/m4.png')
    sheet([f'chaum{i}' for i in range(1, 7)], 'build/m5.png')
    sheet(['moulin', 'digue', 'filon', 'choeur', 'oasis', 'barques'], 'build/m6.png')
# image d'ouverture du guide : Port-Question
os.makedirs('dist/guide', exist_ok=True)
png('dist/guide/port.png', C.MAPS['port']['img'][:240])


def plan_reduit(im, chemin, large=204, haut=156):
    """Une image réduite, par moyenne, à la taille du plan de l'écran tactile, en 16 bits par pixel."""
    im = np.asarray(im)[..., :3].astype(float)
    h, w = im.shape[:2]
    k = min(large / w, haut / h, 0.75)
    W, H = int(w * k), int(h * k)
    cumul = np.pad(im.cumsum(0).cumsum(1), ((1, 0), (1, 0), (0, 0)))
    y, x = np.linspace(0, h, H + 1).astype(int), np.linspace(0, w, W + 1).astype(int)
    c = cumul[y][:, x]
    q = (c[1:, 1:] - c[:-1, 1:] - c[1:, :-1] + c[:-1, :-1]) / (np.diff(y)[:, None, None] * np.diff(x)[None, :, None])
    q = q.astype(int)
    v = (q[..., 0] >> 3) << 11 | (q[..., 1] >> 2) << 5 | q[..., 2] >> 3
    open(chemin, 'wb').write(np.array([W, H], '<u2').tobytes() + v.astype('<u2').tobytes())


if '--3ds' in sys.argv:  # ce que tools/modeles3d.py doit savoir des cartes
    import pickle

    os.makedirs('build/3d', exist_ok=True)
    cartes = [(no, k, {'volume': m['volume'], 'mood': m['mood'], 'style': m.get('style')}) for no, (k, m) in enumerate(C.MAPS.items())]
    for no, m in enumerate(C.MAPS.values()):  # le plan de l'écran tactile : le dessin en tuiles, réduit
        plan_reduit(m['img'], f'build/3d/plan{no}.bin')
    pickle.dump(cartes, open('build/3d/cartes.pickle', 'wb'))
