"""Petit moteur de dessin : formes vectorielles vers sprites GBA 4 bits (15 couleurs)."""

import numpy as np, zlib, struct


def hexc(h):
    h = h.lstrip('#')
    h = h if len(h) == 6 else ''.join(c * 2 for c in h)
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))


def ramp(h):
    c = hexc(h) if isinstance(h, str) else h
    return [mix(c, (38, 16, 70), 0.62), mix(c, (60, 24, 96), 0.32), c, mix(c, (255, 250, 214), 0.48)]


def rgb15(c):
    return (c[0] >> 3) | ((c[1] >> 3) << 5) | ((c[2] >> 3) << 10)


def png(path, img, scale=1):
    img = np.repeat(np.repeat(np.asarray(img, np.uint8), scale, 0), scale, 1)
    h, w = img.shape[:2]
    raw = b''.join(b'\0' + img[y].tobytes() for y in range(h))
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(
        b'\x89PNG\r\n\x1a\n'
        + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2 if img.shape[2] == 3 else 6, 0, 0, 0))
        + ch(b'IDAT', zlib.compress(raw, 9))
        + ch(b'IEND', b'')
    )


class Art:
    paupieres = False  # vrai le temps de dessiner tout le monde les yeux fermés (tools/gen.py)

    """Indices : 0 vide, 1 contour, 2 blanc, 3-6 / 7-10 / 11-14 rampes A B C, 15 accent."""

    def __init__(s, a, b, c, accent='#ffd84a', w=64, h=64, outline='#1d1430'):
        s.w, s.h = w, h
        s.shapes = []
        s.tex = None  # matière : poil, plume, ecaille, pierre, feuille, lisse
        s.pal = [(255, 0, 255), hexc(outline), (255, 255, 255)] + ramp(a) + ramp(b) + ramp(c) + [hexc(accent)]

    def add(s, kind, data, c, **o):
        s.shapes.append((kind, data, c, o))
        return s

    def e(s, x, y, rx, ry, c, rot=0, m=0, **o):
        s.add('e', (x, y, rx, ry, rot), c, **o)
        if m:
            s.add('e', (s.w - x, y, rx, ry, -rot), c, **o)
        return s

    def p(s, pts, c, m=0, **o):
        s.add('p', pts, c, **o)
        if m:
            s.add('p', [(s.w - x, y) for x, y in pts], c, **o)
        return s

    def b(s, pts, c, m=0, **o):
        n = len(pts)
        out = []
        for i in range(n):
            a, b, d, e = [np.array(pts[(i + k) % n], float) for k in (-1, 0, 1, 2)]
            for t in np.linspace(0, 1, 7)[:-1]:
                out.append(
                    tuple(
                        0.5
                        * (
                            (2 * b)
                            + (d - a) * t
                            + (2 * a - 5 * b + 4 * d - e) * t * t
                            + (3 * b - a - 3 * d + e) * t**3
                        )
                    )
                )
        return s.p(out, c, m, **o)

    def l(s, pts, w0, w1, c, m=0, **o):
        s.add('l', (pts, w0, w1), c, **o)
        if m:
            s.add('l', ([(s.w - x, y) for x, y in pts], w0, w1), c, **o)
        return s

    def eye(s, x, y, r=3, m=1, mad=0, glow=0, lid=0):
        for k, X in enumerate([x, s.w - x] if m else [x]):
            if Art.paupieres and not glow:
                arc = [(X - r - 0.6, y), (X, y + r * 0.7), (X + r + 0.6, y)]
                s.add('l', (arc, 0.9, 0.9), 1, face=1, flat=1, noline=1)
                continue
            s.add('e', (X, y, r + 1, r + 1.6, 0), 2 if not glow else 15, face=1, flat=1, noline=1)
            s.add('e', (X, y + 0.3, r * 0.72, r * 1.05, 0), 1, face=1, flat=1, noline=1)
            s.add(
                'e',
                (X - r * 0.3, y - r * 0.45, max(0.75, r * 0.32), max(0.75, r * 0.32), 0),
                2,
                face=1,
                flat=1,
                noline=1,
            )
            if mad:
                d = 1 if (X < s.w / 2) else -1
                s.add(
                    'l',
                    ([(X - d * (r + 2), y - r - 2.2), (X + d * (r + 1), y - r * 0.35 - 0.6)], 1.3, 1.3),
                    1,
                    face=1,
                    flat=1,
                    noline=1,
                )
            if lid:
                s.add('l', ([(X - r - 1, y), (X + r + 1, y)], 1, 1), 1, face=1, flat=1, noline=1)
        return s

    def grain(s, X, Y, tex=None):
        """Relief de surface : décale l'ombrage pour suggérer la matière (celle de la forme, sinon celle du dessin)."""
        tex = tex or s.tex
        hh = lambda a, b: ((a * 7349 + b * 9151 + (a * b) * 131) >> 2) % 7
        if tex == 'poil':
            return (hh(X, (Y + X // 2) // 4) - 3) * 0.075
        if tex == 'plume':
            u = (X + (Y // 4 % 2) * 3) % 6
            return np.where(Y % 4 == np.abs(u - 3), -0.30, 0.04)
        if tex == 'ecaille':
            u = (X + (Y // 4 % 2) * 3) % 6
            return np.where((Y % 4 == 3) & (u > 0) & (u < 5) | (Y % 4 == 2) & ((u == 0) | (u == 5)), -0.32, 0.05)
        if tex == 'pierre':
            return (hh(X // 3, Y // 3) - 3) * 0.11
        if tex == 'feuille':
            return np.where((X + Y) % 7 == 0, -0.26, 0.03)
        if tex == 'laine':  # de petites boucles
            u, v = (X + (Y // 5 % 2) * 3) % 6 - 2.5, Y % 5 - 2
            return np.where(np.abs(u * u + v * v - 4.5) < 1.8, -0.26, 0.05)
        if tex == 'bois':  # des veines verticales, avec un noeud de temps en temps
            return np.where((X + (Y // 7 * 5) % 3) % 5 == 0, -0.3, np.where((X * 3 + Y) % 23 == 0, -0.22, 0.04))
        if tex == 'metal':  # des reflets en biais
            u = (X + Y) % 16
            return np.where(u < 3, 0.34, np.where((u > 7) & (u < 10), -0.2, 0.0))
        if tex == 'tissu':  # une trame croisée
            return np.where((X + Y) % 4 == 0, -0.16, np.where((X - Y) % 4 == 0, 0.1, 0.0))
        if tex == 'papier':  # des fibres rares et des lignes très pâles
            return np.where(hh(X // 2, Y) == 0, -0.18, 0.05)
        if tex == 'eau':  # des vaguelettes couchées
            u = (X + np.where(Y // 3 % 2, 3, 0)) % 8
            return np.where((Y % 3 == 0) & (u < 4), 0.32, np.where((Y % 3 == 1) & (u < 3), -0.18, 0.0))
        if tex == 'cristal':  # de grandes facettes
            return ((X // 5 + (Y + X // 2) // 7) % 3 - 1) * 0.3
        if tex == 'ecorce':
            return np.where((X + hh(X // 4, Y // 6)) % 4 == 0, -0.34, (hh(X, Y // 5) - 3) * 0.05)
        return 0.0  # aplats nets, sans trame

    def render(s, back=False, zoom=1.0, ox=0, oy=0):
        w, h = s.w, s.h
        yy, xx = np.mgrid[0:h, 0:w].astype(float)
        xx = (xx + 0.5 - w / 2 - ox) / zoom + w / 2
        yy = (yy + 0.5 - h / 2 - oy) / zoom + h / 2
        if back:
            xx = w - xx
        img = np.zeros((h, w), int)
        own = np.full((h, w), -1)
        line = np.zeros((h, w), bool)
        lower = np.zeros((h, w), int)
        for i, (k, d, c, o) in enumerate(s.shapes):
            if back and o.get('face'):
                continue
            if not back and o.get('back'):
                continue
            if k == 'e':
                x, y, rx, ry, r = d
                r = np.radians(r)
                u = (xx - x) * np.cos(r) + (yy - y) * np.sin(r)
                v = -(xx - x) * np.sin(r) + (yy - y) * np.cos(r)
                m = (u / rx) ** 2 + (v / ry) ** 2 <= 1
            elif k == 'p':
                m = np.zeros((h, w), bool)
                n = len(d)
                for j in range(n):
                    (x1, y1), (x2, y2) = d[j], d[(j + 1) % n]
                    if y1 == y2:
                        continue
                    m ^= ((y1 > yy) != (y2 > yy)) & (xx < (x2 - x1) * (yy - y1) / (y2 - y1) + x1)
            else:
                pts, w0, w1 = d
                m = np.zeros((h, w), bool)
                n = len(pts) - 1
                for j in range(n):
                    (x1, y1), (x2, y2) = pts[j], pts[j + 1]
                    L = (x2 - x1) ** 2 + (y2 - y1) ** 2 + 1e-9
                    t = np.clip(((xx - x1) * (x2 - x1) + (yy - y1) * (y2 - y1)) / L, 0, 1)
                    R = w0 + (w1 - w0) * (j + t) / n
                    m |= (xx - x1 - t * (x2 - x1)) ** 2 + (yy - y1 - t * (y2 - y1)) ** 2 <= R * R
            if o.get('clip') is not None:
                m &= own >= 0
            if not m.any():
                continue
            if o.get('flat') or isinstance(c, int):
                col = np.full((h, w), c if isinstance(c, int) else 5 + 4 * 'ABC'.index(c))
            else:
                f = m.astype(float)
                r = max(2, int(np.sqrt(m.sum()) / 5))
                f = np.pad(f, r * 3)
                for _ in range(3):
                    for ax in (0, 1):
                        cs = np.cumsum(f, ax)
                        f = (np.roll(cs, -r, ax) - np.roll(cs, r + 1, ax)) / (2 * r + 1)
                f = f[r * 3 : -r * 3, r * 3 : -r * 3]
                gy, gx = np.gradient(f)
                v = (gx * 0.62 + gy * 0.95) * r * 2.1 + (f - 0.62) * 0.35
                if zoom >= 1 and w >= 64 and m.sum() > 90:
                    v = v + s.grain(xx.astype(int), yy.astype(int), o.get('tex')) * (0.5 if zoom > 1 else 1)
                t = np.where(v > 0.44, 3, np.where(v > -0.16, 2, np.where(v > -0.62, 1, 0)))
                col = 3 + 4 * 'ABC'.index(c) + np.maximum(t, 1)
            img = np.where(m, col, img)
            if not o.get('noline') and c in 'ABC' if isinstance(c, str) else False:
                e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))
                img = np.where(e, 3 + 4 * 'ABC'.index(c), img)
            own = np.where(m, i, own)
        full = own >= 0
        pf = np.pad(full, 1)
        edge = full & ~(pf[:-2, 1:-1] & pf[2:, 1:-1] & pf[1:-1, :-2] & pf[1:-1, 2:])
        edge[-1] &= ~full[-1] | ~pf[-3, 1:-1]
        # contour coloré du côté éclairé (haut et gauche), noir du côté de l'ombre
        lit = edge & (~pf[:-2, 1:-1] | ~pf[1:-1, :-2]) & pf[2:, 1:-1] & pf[1:-1, 2:] & (img >= 3) & (img <= 14)
        if w < 64 or zoom < 1:
            lit &= False
        img = np.where(lit, 3 + 4 * ((img - 3) // 4), img)
        return np.where(edge & ~lit, 1, img).astype(np.uint8)


def rgb(img, pal, bg=(150, 200, 150)):
    P = np.array([bg] + list(pal[1:]), np.uint8)
    return P[img]


import colorsys


def iris(c, k, i):  # même clarté, teinte tournée ; contour et blanc gardés
    if i < 3:
        return c
    r, g, b = (v / 255 for v in c)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    L = 0.3 * r + 0.59 * g + 0.11 * b
    r, g, b = colorsys.hls_to_rgb((h + 0.38 + 0.05 * (k % 5)) % 1, l, min(1, max(s, 0.42) * 1.12))
    m = L / max(0.01, 0.3 * r + 0.59 * g + 0.11 * b)
    m = min(max(m, 0.75), 1.25)
    return tuple(min(255, int(255 * v * m)) for v in (r, g, b))
