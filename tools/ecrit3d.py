"""Écrit des modèles dans le format que la console lit sans rien convertir.

Un sommet tient en 20 octets : position (3 entiers de 16 bits, en 256es de case, puis zéro), normale (3 octets signés)
et os, couleur (3 octets) et lueur, puis sa place dans la planche des matières (2 entiers de 16 bits).
"""

import struct

import numpy as np

ECHELLE = 256  # une case de la carte


def coins_du_regard(pente=49, haut=0.31, large=0.52):
    """Les quatre directions extrêmes vers l'oeil, pour une caméra qui glisse sans jamais tourner."""
    a = np.radians(pente)
    avant, droite, dessus = np.array([0, -np.sin(a), -np.cos(a)]), np.array([1.0, 0, 0]), np.array([0, np.cos(a), -np.sin(a)])
    return np.array([-(avant + i * large * droite + j * haut * dessus) for i in (-1, 1) for j in (-1, 1)])


def alentour(yeux=16, hauteurs=(8, 32, 56)):
    """Les directions d'où l'on voit ce qui tourne sur soi-même ; hauteurs de l'oeil, en degrés."""
    return np.array([(np.sin(a) * np.cos(b), np.sin(b), np.cos(a) * np.cos(b)) for b in np.radians(hauteurs) for a in (np.arange(yeux) + 0.5 * (b > 0.5)) * 2 * np.pi / yeux])


def points(a, b, c, pas):
    """Des points serrés sur chaque triangle, et le numéro de celui-ci."""
    cote = np.maximum.reduce([np.linalg.norm(b - a, axis=1), np.linalg.norm(c - a, axis=1), np.linalg.norm(c - b, axis=1)])
    n = np.clip(np.ceil(cote / pas).astype(int), 2, 60)
    P, I = [], []
    for k in np.unique(n):
        t = np.nonzero(n == k)[0]
        u, w = (x.ravel() for x in np.meshgrid((np.arange(k) + 0.33) / k, (np.arange(k) + 0.33) / k))
        u, w = u[u + w < 1], w[u + w < 1]
        P.append((a[t][:, None] + (b - a)[t][:, None] * u[None, :, None] + (c - a)[t][:, None] * w[None, :, None]).reshape(-1, 3))
        I.append(np.repeat(t, len(u)))
    return np.concatenate(P), np.concatenate(I)


def elague(v, vues, pas=0.011, trait=0.02):
    """Retire d'un modèle les faces que l'on ne voit d'aucune des directions données : elles sont de dos, ou enfouies.

    On fait ce que fait la console : les faces de devant, puis l'envers un peu gonflé qui dessine le contour. Chaque os
    est regardé seul, puisqu'il bouge.
    """
    if not v.nb:
        return v
    p, n, c, o, m, f, epais, seuls = v.tableaux()
    peint, contour = np.zeros(len(f), bool), np.zeros(len(f), bool)
    for os in np.unique(o):
        g = np.nonzero(o[f[:, 0]] == os)[0]
        q = f[g]
        P, I = points(*(p[q[:, k]] for k in range(3)), pas)
        E, J = points(*(p[q[:, k]] + n[q[:, k]] * trait for k in range(3)), pas)
        fn = np.cross(p[q[:, 1]] - p[q[:, 0]], p[q[:, 2]] - p[q[:, 0]])
        fn /= np.linalg.norm(fn, axis=1)[:, None] + 1e-15
        montre, epaisse = g >= seuls, g < epais
        bas = min(P.min(), E.min())
        large = int((max(P.max(), E.max()) - bas) * 1.8 / pas) + 9
        for d in vues:
            d = d / np.linalg.norm(d)
            u = np.cross((0, 1.0, 0), d)
            u /= np.linalg.norm(u)
            w = np.cross(d, u)
            k = fn @ d
            devant, dos = (k > -0.03) & montre, (k < 0.03) & epaisse
            case = lambda X: np.floor((X @ u - bas * 0) / pas).astype(int) % large * large + np.floor(X @ w / pas).astype(int) % large
            s = devant[I]
            X, i = P[s], I[s]
            z, ou = X @ d, case(X)
            Z = np.full(large * large, -1e9)
            np.maximum.at(Z, ou, z)
            peint[g[i[z > Z[ou] - pas * 1.6 - 0.004]]] = True
            s = dos[J]
            X, i = E[s], J[s]
            contour[g[i[X @ d > Z[case(X)] - pas * 1.6]]] = True
    w = type(v)()
    garde = peint | contour
    k, i = np.unique(f[garde], return_inverse=True)
    if not len(k):
        return w
    F = np.zeros_like(f)
    F[garde] = i.reshape(-1, 3)
    w.p, w.n, w.c, w.o, w.t, w.nb = [p[k]], [n[k]], [c[k]], [o[k]], [m[k]], len(k)
    for fin, s in ((2, contour & ~peint), (0, contour & peint), (1, peint & ~contour)):
        if s.any():
            w.f.append(F[s]), w.fin.append(fin)
    return w


def trie(v, regard):
    """Range les triangles d'un décor : ceux qui ne servent qu'au contour, les deux à la fois, puis ceux qu'on peint.

    Une face toujours de dos ne se peint pas ; une face toujours devant ne fait pas de contour. Rend aussi le rang du
    premier triangle à peindre.
    """
    p, n, c, o, m, f, epais, seuls = v.tableaux()
    k = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]]) @ regard.T
    k /= np.abs(k).max(1)[:, None] + 1e-12
    dos, face = (k < -0.02).all(1), (k > 0.02).all(1)
    trait, montre = np.arange(len(f)) < epais, np.arange(len(f)) >= seuls
    a, b, d = f[trait & ~face & (dos | ~montre)], f[trait & ~dos & ~face & montre], f[~dos & montre & (face | ~trait)]
    f = np.concatenate([a, b, d])
    if not len(f):
        return p[:0], n[:0], c[:0], o[:0], m[:0], f, 0, 0
    garde, f = np.unique(f, return_inverse=True)
    return p[garde], n[garde], c[garde], o[garde], m[garde], f.reshape(-1, 3), len(a) + len(b), len(a)


def octets(v, tableaux=None):
    """Sommets, triangles, nombre de sommets, nombre de triangles qui ont un contour, et de ceux qui n'ont que lui."""
    p, n, c, o, m, f, epais, seuls = tableaux or v.tableaux()
    assert len(p) < 65536, len(p)
    s = np.zeros(len(p), dtype=[('p', '<i2', 4), ('n', 'i1', 4), ('c', 'u1', 4), ('m', '<i2', 2)])
    s['p'][:, :3] = np.clip(np.round(p * ECHELLE), -32767, 32767)
    s['n'][:, :3] = np.round(n * 127)
    s['n'][:, 3] = o
    s['c'] = np.clip(c, 0, 255)
    assert np.abs(m[:, 0]).max(initial=0) < 16, m[:, 0].max()
    s['m'][:, 0] = np.round(m[:, 0] * 2048)
    s['m'][:, 1] = np.round((1 - m[:, 1] / 1024) * 16384)
    i = f.astype('<u2').tobytes()
    return s.tobytes(), i + b'\0' * (-len(i) % 4), len(p), epais, seuls


def ecrit(chemin, volumes):
    tete, corps = [], b''
    debut = 4 + 24 * len(volumes)
    for v in volumes:
        s, f, n, epais, seuls = octets(v)
        tete.append(struct.pack('<6I', debut + len(corps), n, debut + len(corps) + len(s), sum(map(len, v.f)) * 3, epais * 3, seuls * 3))
        corps += s + f
    open(chemin, 'wb').write(struct.pack('<I', len(volumes)) + b''.join(tete) + corps)
    return debut + len(corps)
