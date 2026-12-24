"""Transforme dessins et contenu en tables C (build/data.h)."""

import sys, os, numpy as np
from collections import deque
from pix import png, rgb, rgb15, Art, iris
import tiles as T, creatures as K, content as C, contenu2, villes, fin, bestiaire, mots, langue, tableaux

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
looks = list(T.LOOKS) + ['item', 'livre', 'statue', 'claude', 'fuite', 'lampion', 'souche']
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
# après les vraies espèces, une par humeur pour les Échos nés d'un mot : hors du Carnet, jamais rencontrées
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
    + ','.join('{%s,%d,%s}' % (cstr(a), b, cstr(c)) for a, b, c in C.ITEMS)
    + f'}};\n#define NB_OBJETS {len(C.ITEMS)}\nenum{{IT_DIAP,IT_DIAPOR,IT_BAUME,IT_GBAUME,IT_SOUVENIR,IT_BOUFFEE,IT_DIAPET,IT_SBAUME,IT_ENCENS,IT_INFUS}};'
)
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
GR = '.,:_~'
WARP = '<>^v'
FURN = 'btdcpmks#'
tset = [bytes(32)]
tix = {tset[0]: 0}
tarr = [[0] * 8]
metas = {}
mlist = []


def tile(a):
    """Numéro de la tuile, avec les bits 10 et 11 si une tuile retournée fait l'affaire."""
    for bits, b in ((0, a), (1024, a[:, ::-1]), (2048, a[::-1]), (3072, a[::-1, ::-1])):
        k = b.tobytes()
        if k in tix:
            return tix[k] | bits
    k = a.tobytes()
    tix[k] = len(tarr)
    tarr.append(t8(a))
    return tix[k]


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


def stamp(kind):
    return {
        'house': T.house,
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
    for x, y, c in stamps:
        _, sw, sh, _, k = STAMP[c]
        for j in range(sh):
            for i in range(sw):
                assert rows[y + j][x + i] in 'x:' + c, (key, x + i, y + j, rows[y + j][x + i])
                foot[(x + i, y + j)] = 1
                kind[y + j][x + i] = '.'
                solid[y + j, x + i] = 1
        dx = {'light': 1, 'moulin': 1}.get(k, 2)
        dx = next((i for i in range(sw) if rows[y + sh - 1][x + i] == ':'), dx)
        d = (x + dx, y + sh - 1)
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
            if c in 'TtS=#!"' and outdoor or c.isdigit() or c == '@' or (c in WARP and outdoor):
                nb = [rows[y][x - 1] if x else '', rows[y][x + 1] if x < W - 1 else '']
                g = '.'
                if c in WARP:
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
            if c in 'T~wS=#!tbdcpmks':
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
    P = 16
    ln = np.zeros((3, H * P, W * P), np.uint8)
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

            for j in range(P):
                for i in range(P):
                    if outdoor:
                        v = T.ground_px(k, i, j, x, y, lambda a, b: same(a, b))
                    else:
                        v = T.inner_px(k, i, j, x, y, y < H - 1 and rows[y + 1][x] != 'w', m['style'])
                    ln[0, y * P + j, x * P + i] = v
    # objets, du nord au sud
    objs = []
    for x, y, c in stamps:
        n, sw, sh, p, k = STAMP[c]
        im = stamp(k)(n)
        objs.append(((y + sh) * 16, x * 16, (y + sh) * 16 - im.shape[0], im, p, sh))
    done = set()
    for y in range(H):
        for x in range(W):
            c = rows[y][x]
            if (x, y) in foot:
                continue
            if c == 'T' and (x, y) not in done:
                q = [(x + i, y + j) for i in (0, 1) for j in (0, 1)]
                if all(z in trees and z not in done for z in q):
                    done |= set(q)
                    objs.append(((y + 2) * 16, x * 16, (y + 2) * 16 - 48, T.tree(), 1, 2))
                else:
                    done.add((x, y))
                    objs.append(((y + 1) * 16, x * 16, (y + 1) * 16 - 24, T.tree(0), 1, 1))
            if outdoor:
                im = {'t': T.bush, '#': T.rock, 'S': T.sign, '!': T.lamp}.get(c)
                if im:
                    im = im()
                    objs.append(((y + 1) * 16, x * 16, (y + 1) * 16 - im.shape[0], im, 1, 1))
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
                if c in 'btdcpmks#' or c in WARP or c == 'D':
                    if c in '^v':
                        continue
                    im = T.furn(c)
                    hh = 2 if c == 'd' else 1
                    objs.append(((y + hh) * 16, x * 16, (y + hh) * 16 - im.shape[0], im, 1, hh))
                if c == '!':
                    im = T.small('lampe').render()
                    objs.append(((y + 1) * 16, x * 16, (y + 1) * 16 - 24, im, 1, 1))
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
                    g = T.tallg()
                    a = g.copy()
                    a[9:] = 0
                    b = g.copy()
                    b[:9] = 0
                    put(1, a, x * 16, y * 16, 1)
                    put(2, b, x * 16, y * 16, 1)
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
                        a = ln[l, Y : Y + 8, X : X + 8].copy()
                        b = lp[l, Y : Y + 8, X : X + 8]
                        if not a.any():
                            ent.append(0)
                            continue
                        ps, ct = np.unique(b[a > 0], return_counts=True)
                        p = ps[ct.argmax()]
                        for q in ps:
                            if q != p:
                                for r, s in zip(*np.where((b == q) & (a > 0))):
                                    col = pals[q][a[r, s]]
                                    a[r, s] = 1 + min(
                                        range(15),
                                        key=lambda z: sum((u - v) ** 2 for u, v in zip(pals[p][z + 1], col)),
                                    )
                        ent.append(tile(a) | (int(p) << 12))
            e = tuple(ent)
            if e not in metas:
                metas[e] = len(mlist)
                mlist.append(e)
            mp.append(metas[e])
    m.update(
        spot=spot,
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
print('tuiles', len(tarr), 'métatuiles', len(mlist))
assert len(tarr) <= 1024
arr('u32', 'world_tiles', [x for t in tarr for x in t])
w('static const u16 METATUILES[][12]={' + ','.join('{' + ','.join(map(str, e)) + '}' for e in mlist) + '};')
# --- événements
w('enum{' + ','.join('MAP_' + k.upper() for k in MK) + f'}};\n#define NB_CARTES {len(MK)}')
SG = list(C.SONGS)
w('enum{' + ','.join('SONG_' + s.upper() for s in SG) + '};')
evs = []
voix = []  # paroles qui changent avec l'histoire : (drapeau, texte), la dernière atteinte gagne


def fl(n):
    if not n:
        return 0
    if n not in flags:
        flags.append(n)
    return flags.index(n)


for k, m in C.MAPS.items():
    at = [('A_SOLID', 1)]
    A = m['solid'].copy()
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
            '{%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%s,%s}'
            % (x, y, lk, d, o.get('sight', 0), tid, hide, fl(o.get('show')), it, vx, txt, fn)
        )
        seen[c] = (x, y)
    assert set(seen) == set(m['npc']), (k, seen.keys(), m['npc'].keys())
    assert len(m['doorpos']) == len(m['doors']), (k, m['doorpos'], m['doors'])
    for (x, y), (t,) in zip(m['doorpos'], m['doors']):
        tm = C.MAPS[t]
        ex, ey = tm['marks']['D'][0]
        W_.append((x, y, MK.index(t), ex, ey - 1, 1, 1, 0, '0'))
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
    q = deque([start])
    vis = {start}
    block = {(x, y) for c, x, y in m['npcs'] if m['npc'][c][3].get('hide') is None and m['npc'][c][2][0] != 'item'}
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
assert len(mlist) <= 4096
w(
    'static const Carte CARTES[]={'
    + ','.join(
        '{%s,%d,%d,%d,%d,%d,%d,%d,%d,map_%s,npc_%s,warp_%s,sign_%s,wild_%s}'
        % (
            cstr(m['name']),
            m['W'],
            m['H'],
            mk.index(m['mood']),
            SG.index(m['song']),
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
w('enum{' + ','.join('FL_' + f for f in flags) + f'}};')
assert len(flags) <= 128 and len(C.TRAINERS) <= 64 and len(C.SPECIES) < 255 and len(C.MAPS) <= 128
print('drapeaux', len(flags))
# points d'arrivée : quai (@) et porte des Haltes
sp_ = []
for k, m in C.MAPS.items():
    z = m['spot'] or next(((x, y + 1) for (x, y), (t,) in zip(m['doorpos'], m['doors']) if t == 'halte'), (0, 0))
    sp_ += z
arr('u8', 'ARRIVEES', sp_)
w(
    'typedef struct{const char*nom,*resume;u8 carte,drapeau;}Chapitre;static const Chapitre CHAPITRES[]={'
    + ','.join('{%s,%s,%d,%d}' % (cstr(a), cstr(d), MK.index(b), flags.index(c)) for a, b, c, d in C.CHAPTERS)
    + f'}};\n#define NB_CHAPITRES {len(C.CHAPTERS)}'
)
# tout Écho doit pouvoir être obtenu
ob = {C.SI[a[0]] for m in C.MAPS.values() for a in m['wild']} | {0, 3, 6} | {C.SI[x] for x in C.SPECIAL}
for i in range(len(C.SPECIES)):
    if i in ob and C.SPECIES[i][6]:
        ob.add(i + 1)
miss = [C.SPECIES[i][0] for i in range(len(C.SPECIES)) if i not in ob]
print('Échos', len(C.SPECIES), 'introuvables :', miss)
assert not miss
for k, m in C.MAPS.items():
    assert not m['wild'] or m['mood'] not in ('int', 'phare'), ('sauvages en intérieur', k)
print('cartes sauvages', {k: len(m['wild']) for k, m in C.MAPS.items() if m['wild']})


# --- musique
def mml(s):
    o = 4
    out = []
    i = 0
    N = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
    while i < len(s):
        c = s[i]
        i += 1
        if c == ' ':
            continue
        if c in '<>':
            o += 1 if c == '>' else -1
            continue

        def num():
            nonlocal i
            n = ''
            while i < len(s) and s[i].isdigit():
                n += s[i]
                i += 1
            return int(n)

        if c == 'o':
            o = int(s[i])
            i += 1
            continue
        if c == 'r':
            out += [0, num()]
            continue
        if c in 'khs':
            out += [{'k': 1, 'h': 2, 's': 3}[c], num()]
            continue
        n = N[c] + 12 * o
        if s[i] == '+':
            n += 1
            i += 1
        out += [n, num()]
    return out + [255, 0]


for k, (t, *ch) in C.SONGS.items():
    for j, c in enumerate(ch):
        arr('u8', f'song_{k}{j}', mml(c))
    L = [sum(mml(c)[1::2]) for c in ch]
    print('musique', k, L)
w(
    'static const Musique MUSIQUES[]={'
    + ','.join('{%d,{%s}}' % (v[0], ','.join(f'song_{k}{j}' for j in range(4))) for k, v in C.SONGS.items())
    + '};'
)
arr('u16', 'note_hz', [int(round(16.3516 * 2 ** (n / 12))) for n in range(108)])
# --- fond de combat : ciel, collines, deux plateformes
bg = np.zeros((160, 240), np.uint8)
for y in range(160):
    for x in range(240):
        c = 1 + min(3, y // 16) if y < 56 else (7 if (y // 5) % 2 else 8)
        hill = 46 - 10 * np.sin(x / 38.0) - 5 * np.sin(x / 13.0 + 1)
        if hill < y < 62:
            c = 5
        if y < 44:  # nuages
            for cx, cy, r in (
                (40, 14, 9),
                (52, 17, 11),
                (66, 15, 8),
                (150, 9, 7),
                (162, 11, 9),
                (214, 24, 8),
                (226, 26, 9),
            ):
                if ((x - cx) / r) ** 2 + ((y - cy) / (r * 0.45)) ** 2 <= 1 and c < 4:
                    c += 1
        for tx in range(5, 240, 11):  # lisière au loin
            th = 8 + (tx * 7) % 9
            ty = 60
            if ty - th <= y < ty and abs(x - tx - (tx % 3)) <= (y - ty + th) * 0.42 + 0.4:
                c = 6 if (x - tx) > 0 else 5
        if y >= 60:
            c = 6 if y < 62 else [7, 8][(y // (3 + y // 24)) % 2]
        for cx, cy, rx, ry in ((184, 69, 48, 9), (60, 112, 66, 14)):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d <= 1:
                c = 11 if d < 0.62 and (d < 0.5 or (x + y) % 2) else 10
            if d <= 0.96 and (x * 5 + y * 11) % 37 == 0:
                c = 9
            elif ((x - cx) / rx) ** 2 + ((y - cy - 4) / ry) ** 2 <= 1:
                c = 9
        if y > 66 and c in (7, 8):  # touffes
            if (x * 7 + (y // 7) * 31) % 43 == 0 and y % 7 < 3 or (x * 7 + 7 + (y // 7) * 31) % 43 == 0 and y % 7 < 2:
                c = 9
        bg[y, x] = c
bt = [[0] * 8]
bi = {bytes(64): 0}
bm = []
for y in range(0, 160, 8):
    for x in range(0, 240, 8):
        a = bg[y : y + 8, x : x + 8]
        k = a.tobytes()
        if k not in bi:
            bi[k] = len(bt)
            bt.append(t8(a))
        bm.append(bi[k])
print('tuiles combat', len(bt))
assert len(bt) <= 1024
arr('u32', 'bbg_tiles', [x for t in bt for x in t])
arr('u16', 'bbg_map', bm)
h = lambda s: [rgb15((0, 0, 0))] + [rgb15(T.hexc(c)) for c in s.split()]
BB = dict(
    day='#8fd0f5 #a9dcf7 #c6e9fa #e2f5fc #8fce9a #5fae62 #8fd873 #9ee082 #5a9a58 #b4e58e #cdf0a4',
    forest='#3f6f8a #4f8494 #67999c #86b0a4 #2f6660 #2a5850 #4a8a66 #549670 #2c5a4c #6caa7a #88c08c',
    snow='#9fb8dc #b4cae6 #ccdcf0 #e4eefa #a8bcd8 #90a6c8 #dde8f5 #e8f0fa #94a8c8 #f2f7fd #ffffff',
    dusk='#6a4a8c #96609a #d0809a #f4ab8c #6a5088 #5a5a6a #8a9a68 #96a672 #5a6250 #b0ba80 #c8d096',
    dawn='#f4b8a0 #f8c8a8 #fcdcb8 #fff0d0 #b088a8 #6a6a90 #a0c878 #b0d488 #6a8a60 #c4e09c #dcf0b8',
    sand='#7fc4e8 #a4d4ec #cce4ec #f0f0dc #d8a868 #c08850 #ecd090 #f2da9e #c09858 #f8e4b0 #fff2cc',
    marsh='#4a6a70 #5e7e7c #7c9888 #a0b498 #3a5a50 #2e4a48 #587a58 #628462 #3a5444 #7a9a6c #98b480',
    lava='#3a1c30 #5a2434 #8a3434 #c85a34 #3a2030 #2c1a28 #6a4a4c #745254 #40282e #8c6460 #b08070',
    englouti='#12304c #1a4260 #265a78 #387890 #1a3c58 #12304c #2f6a80 #38748a #1c4a60 #4c8c9c #78b4bc',
    bibli='#4a3a4c #5a4858 #6c5866 #84707a #4a3440 #382834 #8a6a5c #927264 #5a4038 #a88874 #ccac90',
    blanc='#dcdcec #e4e4f2 #ececf8 #f6f6fe #d0d0e4 #c4c4dc #e8e8f4 #eeeef8 #b8b8d4 #f8f8ff #ffffff',
    int='#c9b08c #d3bb98 #dcc7a6 #e6d3b4 #b98a62 #8a5a3c #cf9a62 #d8a66e #9a6a42 #e4bd88 #f0d0a0',
    cave='#221c38 #2c2644 #37304f #443c5e #3a3355 #2c2644 #5a5478 #625c82 #3a3355 #7a7498 #928cb0',
    tower='#1c1533 #2c2050 #44307a #6a48a0 #3b3266 #2e2750 #4d4478 #554c84 #2e2750 #7a6fc0 #a59ce0',
    phare='#5b86b8 #7ba2cc #a0c0de #cfe0ee #e0c890 #b08a5a #e8dcc0 #efe5cc #b49a6a #f5edd8 #fffaf0',
)
arr('u16', 'bbg_pal', [x for m in mk for x in (h(BB[m]) + [0] * 4)])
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
                if a.tobytes() not in tuiles:
                    tuiles[a.tobytes()] = len(liste)
                    liste.append(t8(a))
                n = tuiles[a.tobytes()]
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
    sheet(['maison', 'atelier', 'halte', 'phare1', 'tour1'], 'build/m4.png')
# image d'ouverture du guide : Port-Question
os.makedirs('dist/guide', exist_ok=True)
png('dist/guide/port.png', C.MAPS['port']['img'][:240])
