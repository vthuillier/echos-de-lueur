"""Les matières : poil, plumes, écorce, tuiles, briques... Deux planches de 128 x 1024, une bande par matière.

Une planche ne porte pas de couleur, seulement du relief : gris moyen, elle laisse la couleur du modèle telle quelle ;
plus claire ou plus sombre, elle l'éclaire ou l'assombrit. Une bande se répète à l'infini en largeur (u) ; en hauteur (v)
elle va et revient, comme dans un miroir, ce qui évite toute couture.

    .toolchain/venv/bin/python tools/matieres.py    écrit build/3d/matiere0.png (décor, gens) et matiere1.png (Échos)
"""

import numpy as np
from scipy import ndimage

L, HAUT = 128, 1024

# nom : (planche, hauteur de la bande, côté en unités du modèle que couvre une largeur de bande)
BANDES = {
    'tuiles': (0, 64, 1.5), 'ardoise': (0, 64, 1.5), 'chaume': (0, 64, 1.6), 'crepi': (0, 64, 2.6),
    'briques': (0, 64, 2.4), 'planches': (0, 64, 2.0), 'bois': (0, 64, 1.3), 'ecorce': (0, 64, 0.9),
    'feuilles': (0, 128, 1.5), 'blocs': (0, 64, 2.4), 'roche': (0, 64, 1.6), 'cheveux': (0, 64, 0.7),
    'tissu': (0, 32, 0.34), 'tricot': (0, 32, 0.4), 'metal': (0, 32, 1.0), 'papier': (0, 32, 1.0),
    'cuir': (0, 32, 0.6), 'neutre': (0, 32, 1.0),
    'poil': (1, 128, 0.8), 'plume': (1, 128, 0.8), 'ecaille': (1, 128, 0.8), 'laine': (1, 128, 0.8),
    'pierre': (1, 64, 0.9), 'feuille': (1, 64, 0.8), 'veines': (1, 64, 0.8), 'acier': (1, 64, 0.9),
    'etoffe': (1, 64, 0.5), 'liege': (1, 64, 0.8), 'eau': (1, 64, 0.8), 'cristal': (1, 32, 0.7), 'peau': (1, 32, 0.5),
}  # fmt: skip
PLACES = {}
_y = [0, 0]
for _nom, (_p, _h, _t) in BANDES.items():
    PLACES[_nom] = (_y[_p], _h, _t)
    _y[_p] += _h
assert max(_y) <= HAUT, _y


def rang(nom, v):
    """De la hauteur dans une matière (en bandes, sans limite) à la rangée de la planche."""
    y0, h, _ = PLACES[nom]
    m = 1 - np.abs(np.asarray(v, float) % 2 - 1)  # va et revient
    return y0 + 1.5 + m * (h - 3)


def etendue(nom):
    """Largeur et hauteur d'une bande, en unités du modèle."""
    _, h, t = PLACES[nom]
    return t, t * h / L


# ---------------------------------------------------------------- outils de peinture ; tout se répète en largeur

F = 3  # on peint trois fois trop grand


class Toile:
    def __init__(s, h, graine):
        s.h = h
        s.y, s.x = np.mgrid[0 : h * F, 0 : L * F] / F + 0.5 / F
        s.a = np.random.default_rng(graine)
        s.im = np.zeros((h * F, L * F))

    def bruit(s, ru, rv, graine=0):
        b = np.random.default_rng(graine + 77).normal(size=s.im.shape)
        b = ndimage.gaussian_filter(b, (rv * F, ru * F), mode=('reflect', 'wrap'))
        return (b - b.mean()) / (b.std() + 1e-9)

    def trait(s, pts, w0, w1, val, melange=1.0):
        """Un trait effilé ; les points sont en pixels de la planche."""
        pts = np.asarray(pts, float)
        x0, y0 = pts.min(0) - max(w0, w1) - 1
        x1, y1 = pts.max(0) + max(w0, w1) + 1
        i, j = np.arange(int(x0 * F), int(x1 * F) + 1), np.arange(max(0, int(y0 * F)), min(s.h * F, int(y1 * F) + 1))
        if not len(j):
            return
        X, Y = np.meshgrid((i + 0.5) / F, (j + 0.5) / F)
        m = np.zeros(X.shape)
        n = len(pts) - 1
        for k in range(n):
            a, b = pts[k], pts[k + 1]
            ab = b - a
            t = np.clip(((X - a[0]) * ab[0] + (Y - a[1]) * ab[1]) / (ab @ ab + 1e-9), 0, 1)
            w = w0 + (w1 - w0) * (k + t) / n
            m = np.maximum(m, np.clip((w - np.hypot(X - a[0] - t * ab[0], Y - a[1] - t * ab[1])) * 1.5 + 0.5, 0, 1))
        ou = np.ix_(j, i % (L * F))
        s.im[ou] += (val - s.im[ou] * melange) * m if melange else val * m

    def rend(s, force):
        im = s.im.reshape(s.h, F, L, F).mean((1, 3))
        im = im - im.mean()
        return np.clip(128 * (1 + force * im / (np.percentile(np.abs(im), 97) + 1e-9)), 40, 255)


def rangees(t, nx, ny, r=1.0, creux=0.0, pointe=1.0):
    """Des écailles en rangées qui se recouvrent, celles du dessus par-dessus celles du dessous.

    Rend pour chaque point : sa place dans l'écaille (de -1 à 1 en travers, 0 à 1 vers le bout), l'écart au bord et un
    numéro.
    """
    l, h = L / nx, t.h / ny
    x, y = t.x / l, t.y / h
    a, b, bord, no = (np.zeros(x.shape) for _ in range(4))
    fait = np.zeros(x.shape, bool)
    for k in (-1, 0, 1):  # la rangée qui commence le plus haut gagne là où elle descend
        j = np.floor(y) + k
        u = (x + 0.5 * (j % 2)) % 1 * 2 - 1
        i = np.floor(x + 0.5 * (j % 2)) % nx
        v = (y - j) / 2 + creux  # l'écaille est haute de deux rangées
        d = 1 - (np.abs(u) ** (2.2 * pointe) * 0.45) - v
        ok = ~fait & (d > 0) & (v >= 0)
        a[ok], b[ok], bord[ok], no[ok] = u[ok], v[ok], d[ok], (i * 7 + j * 13)[ok]
        fait |= ok
    return a, b, bord, no


def hasard(n):
    return (np.sin(n * 12.9898) * 43758.5453) % 1


def maille(t, nx, ny, joint, decale=0.5, irregulier=0.0):
    """Des briques ou des pavés : le relief, bords arrondis, et un numéro."""
    j = np.floor(t.y / t.h * ny)
    x = t.x / L * nx + decale * (j % 2)
    if irregulier:
        x = x + irregulier * np.sin(t.x / L * 2 * np.pi * 3 + j * 2.4)
    i = np.floor(x) % nx
    u, v = x % 1, t.y / t.h * ny % 1
    dx, dy = np.minimum(u, 1 - u) * L / nx, np.minimum(v, 1 - v) * t.h / ny
    d = np.minimum(dx, dy)
    n = i * 3.7 + j * 11.3
    im = np.where(d < joint, -1.6, 0.0) + (d >= joint) * ((hasard(n) - 0.5) * 0.9)
    haut = (v * t.h / ny < joint + 1.4) & (d >= joint)
    bas = ((1 - v) * t.h / ny < joint + 1.4) & (d >= joint)
    return im + haut * 0.8 - bas * 0.5, n


# ---------------------------------------------------------------- les matières


def tuiles(t):  # deux rangées de tuiles rondes par bande
    a, b, d, n = rangees(t, 6, 2, creux=0.0)
    t.im = 0.9 * np.sqrt(np.maximum(0, 1 - a * a)) - 0.5 + (hasard(n) - 0.5) * 0.7 - 1.7 * (d < 0.07) + 0.7 * ((d > 0.07) & (d < 0.16)) - 0.9 * np.clip(0.62 - b, 0, 1)
    t.im += t.bruit(1.2, 1.2) * 0.12


def ardoise(t):
    im, n = maille(t, 8, 4, 0.9)
    v = t.y / t.h * 4 % 1
    t.im = im * 0.8 + (v - 0.5) * 0.9 + t.bruit(5, 0.7) * 0.18


def chaume(t):
    t.im = t.bruit(0.7, 9) * 0.5
    v = t.y / t.h * 2 % 1
    for _ in range(420):
        x, y, k = t.a.uniform(0, L), t.a.uniform(-4, t.h), t.a.uniform(-1.4, 1.3)
        t.trait([(x, y), (x + t.a.normal(0, 1.5), y + t.a.uniform(6, 14))], 0.8, 0.25, k)
    t.im += (v - 0.45) * 1.3 - 1.5 * (v > 0.94)


def crepi(t):
    t.im = t.bruit(9, 9) * 0.35 + t.bruit(1.1, 1.1, 1) * 0.35
    for _ in range(26):  # des coups de truelle
        x, y = t.a.uniform(0, L), t.a.uniform(0, t.h)
        a, r = t.a.uniform(-0.5, 0.5), t.a.uniform(5, 13)
        q = [(x + u * r, y + a * u * r + 2.2 * u * u) for u in np.linspace(-1, 1, 7)]
        t.trait(q, 0.5, 0.5, -1.0, 0), t.trait([(i, j + 1.1) for i, j in q], 0.5, 0.5, 0.9, 0)


def briques(t):
    im, n = maille(t, 9, 8, 0.75)
    t.im = im + t.bruit(1.0, 0.8) * 0.18


def planches(t):  # couchées
    n = 4
    j = np.floor(t.y / t.h * n)
    v = t.y / t.h * n % 1
    fil = np.sin((v * 5 + hasard(j) * 9 + 0.7 * np.sin(t.x / L * 2 * np.pi * (1 + j % 2) + j)) * 2 * np.pi)
    t.im = 0.35 * fil + (hasard(j + 3) - 0.5) * 0.8 + 0.8 * (v < 0.12) - 1.9 * (v > 0.93) + t.bruit(6, 0.5) * 0.25
    for k in range(n):  # joints et clous
        x = 20 + 53 * k % L
        s = (np.abs((t.x - x + L / 2) % L - L / 2) < 0.7) & (j == k)
        t.im[s] = -1.8
        for d in (-4, 4):
            for y in (0.3, 0.7):
                t.trait([(x + d, (k + y) * t.h / n), (x + d + 0.1, (k + y) * t.h / n)], 1.0, 1.0, -1.7)


def bois(t):  # le fil court le long de u
    d = np.zeros(t.im.shape)
    for x, y, r in ((30, 20, 7), (92, 46, 9)):  # deux noeuds, que le fil contourne
        X, Y = (t.x - x + L / 2) % L - L / 2, t.y - y
        q = np.exp(-((X / (r * 2.2)) ** 2) - (Y / r) ** 2)
        d += q * np.sign(Y) * -3
        t.im -= 1.4 * (np.hypot(X / 1.7, Y) < r * 0.22)
    u = t.x / L * 2 * np.pi
    y = t.y + d + 1.5 * np.sin(u) + 0.8 * np.sin(2 * u + t.y * 0.1)
    t.im += 0.6 * np.sin(y * 1.15 + 1.3 * np.sin(y * 0.31)) + t.bruit(9, 0.45) * 0.4


def ecorce(t):  # des crevasses le long de u
    y = t.y + 3 * np.sin(t.x / L * 2 * np.pi * 2 + t.y * 0.2) + t.bruit(5, 2) * 1.6
    v = y / 9 % 1
    coupe = np.abs((t.x / L * 5 + hasard(np.floor(y / 9)) * 5) % 1 - 0.5) < 0.05
    t.im = np.where((v < 0.22) | coupe, -1.7, 0.5 - (v - 0.22) * 0.9) + t.bruit(3, 0.6) * 0.3


def _feuille(t, x, y, r, a, k):
    """Une feuille : limbe, bord clair en haut, nervure."""
    c, s = np.cos(a), np.sin(a)
    q = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    t.trait([(p[0] + 0.7, p[1] + 1.1) for p in (q(0, 0), q(r, 0), q(2 * r, 0))], r * 0.62, 0.2, -1.6)
    t.trait([q(0, 0), q(r * 0.7, 0)], r * 0.3, r * 0.62, k), t.trait([q(r * 0.7, 0), q(2 * r, 0)], r * 0.62, 0.1, k)
    t.trait([q(0, -r * 0.2), q(r * 1.2, -r * 0.22)], r * 0.16, 0.1, k + 0.55)
    t.trait([q(-r * 0.2, 0), q(1.8 * r, 0)], 0.3, 0.2, k - 0.7)


def feuilles(t):
    t.im[:] = -1.0
    for i in range(620):
        _feuille(t, t.a.uniform(0, L), t.a.uniform(0, t.h), t.a.uniform(4.2, 6.5), t.a.normal(1.5, 0.8), t.a.uniform(-0.7, 0.9) * min(1, i / 300 + 0.3))


def blocs(t):
    im, n = maille(t, 5, 4, 1.1, 0.5, 0.10)
    t.im = im + t.bruit(1.2, 1.2) * 0.22 + t.bruit(6, 5, 2) * 0.2


def _facettes(t, n, graine, sy=1.0):
    """Des éclats plats, comme une pierre cassée : chaque point prend l'éclairage de l'éclat le plus proche."""
    a = np.random.default_rng(graine)
    P = np.c_[a.uniform(0, L, n), a.uniform(0, t.h, n)]
    d = np.stack([np.hypot((t.x - x + L / 2) % L - L / 2, (t.y - y) * sy) for x, y in P])
    o = np.partition(d, 1, 0)
    i = d.argmin(0)
    pente = a.normal(0, 1, (n, 2))
    return a.normal(0, 0.7, n)[i], o[1] - o[0], ((t.x - P[i, 0] + L / 2) % L - L / 2) * pente[i, 0] + (t.y - P[i, 1]) * pente[i, 1]


def roche(t):
    k, bord, p = _facettes(t, 22, 4, 1.3)
    t.im = k * 0.7 + p * 0.05 - 1.5 * (bord < 0.9) + 0.6 * ((bord > 0.9) & (bord < 2)) + t.bruit(1.2, 1.2) * 0.25


def cheveux(t):
    t.im = t.bruit(26, 0.7) * 0.5 + t.bruit(30, 2.6, 3) * 0.6
    for _ in range(26):
        x, y = t.a.uniform(0, L), t.a.uniform(0, t.h)
        t.trait([(x, y), (x + 25, y + t.a.normal(0, 1.5)), (x + 50, y + t.a.normal(0, 2))], 0.55, 0.2, t.a.choice([-1.8, 1.5]))


def tissu(t):  # une trame croisée
    u, v = t.x / 4 % 1, t.y / 4 % 1
    c = (np.floor(t.x / 4) + np.floor(t.y / 4)) % 2
    t.im = np.where(c > 0, np.sin(np.pi * v), np.sin(np.pi * u) * 0.75) - 0.9 * ((u < 0.12) | (v < 0.12)) + t.bruit(6, 6) * 0.15


def tricot(t):  # des mailles en V
    u, v = t.x / 8 % 1, t.y / 5.33
    a = np.abs(u - 0.5) * 2
    w = (v + a * 0.75) % 1
    t.im = np.sin(np.pi * w) * 1.4 - 1.2 * (a < 0.13) - 0.9 * (a > 0.9)


def metal(t):
    x = t.x / L * 2 * np.pi
    t.im = t.bruit(16, 0.4) * 0.3 + 0.7 * np.sin(x + t.y * 0.08) + 0.4 * np.sin(3 * x + 1)
    for i in range(4):
        t.trait([(16 + 32 * i, 5), (16.1 + 32 * i, 5)], 2.2, 2.2, -1.5), t.trait([(15.6 + 32 * i, 4.5), (15.7 + 32 * i, 4.5)], 1.4, 1.4, 1.6)


def papier(t):
    t.im = t.bruit(8, 6) * 0.3 + t.bruit(2.5, 0.4, 1) * 0.35 - 1.1 * (t.y % 5.33 < 0.7)


def cuir(t):
    k, bord, _ = _facettes(t, 130, 9)
    t.im = -1.2 * (bord < 0.7) + 0.4 * k + t.bruit(9, 6) * 0.5


def neutre(t):
    pass


def poil(t):  # des mèches qui descendent
    t.im = t.bruit(2.2, 9) * 0.45
    for i in range(1100):
        x, y, l = t.a.uniform(0, L), t.a.uniform(-6, t.h), t.a.uniform(5, 11)
        d = 2.5 * np.sin(x / L * 2 * np.pi * 2 + y / 17) + t.a.normal(0, 0.8)
        t.trait([(x, y), (x + d * 0.4, y + l * 0.5), (x + d, y + l)], 1.0, 0.15, t.a.choice([-1.5, -0.7, 0.3, 0.9, 1.4]), 0.8)


def plume(t):
    a, b, d, n = rangees(t, 7, 7, pointe=0.85)
    barbes = np.sin((b * 11 - np.abs(a) * 3.2) * 2 * np.pi)
    t.im = 0.28 * barbes + (hasard(n) - 0.5) * 0.6 + 1.0 * (np.abs(a) < 0.07) - 1.8 * (d < 0.06) + 0.9 * ((d > 0.06) & (d < 0.15)) - 1.3 * np.clip(0.6 - b, 0, 1)


def ecaille(t):
    a, b, d, n = rangees(t, 9, 9)
    t.im = 0.8 * np.sqrt(np.maximum(0, 1 - a * a)) + (hasard(n) - 0.5) * 0.5 - 2.0 * (d < 0.09) - 1.4 * np.clip(0.66 - b, 0, 1)
    t.im += 1.5 * np.exp(-(((a + 0.35) / 0.22) ** 2) - ((b - 0.72) / 0.09) ** 2)


def laine(t):
    t.im[:] = -0.7
    for i in range(430):
        x, y, r = t.a.uniform(0, L), t.a.uniform(0, t.h), t.a.uniform(4.5, 7)
        k = t.a.uniform(-0.2, 0.5)
        t.trait([(x, y + 0.9), (x + 0.1, y + 0.9)], r, r, -1.3), t.trait([(x, y), (x + 0.1, y)], r, r, k)
        q = np.linspace(0, 4.2 * np.pi, 26) + t.a.uniform(0, 6)
        s = t.a.choice([-1, 1])
        t.trait([(x + r * 0.85 * (1 - i / 30) * np.cos(s * v), y + r * 0.85 * (1 - i / 30) * np.sin(s * v)) for i, v in enumerate(q)], 0.75, 0.45, k + 0.9)


def pierre(t):
    roche(t)


def feuille(t):  # une feuille et ses nervures
    u = np.abs((t.x / 32) % 1 - 0.5) * 2
    w = (t.y / 9 + u * 1.5) % 1
    t.im = -1.2 * (w < 0.14) + 0.7 * ((w > 0.14) & (w < 0.32)) + 1.4 * (u < 0.06) - 0.8 * ((u > 0.06) & (u < 0.13)) + t.bruit(1.5, 1.5) * 0.2


def veines(t):
    bois(t)


def acier(t):
    x = t.x / L * 2 * np.pi
    t.im = 0.9 * np.sin(2 * x + t.y * 0.1) + 0.5 * np.sin(5 * x + t.y * 0.1) + t.bruit(14, 0.4) * 0.3
    v = np.abs(t.y - 32)
    t.im -= 1.9 * (v < 0.8)
    t.im += 1.0 * ((v > 0.8) & (v < 1.9))
    for i in range(8):
        for y in (26, 38):
            x = 8 + 16 * i
            t.trait([(x, y), (x + 0.1, y)], 1.9, 1.9, -1.6), t.trait([(x - 0.4, y - 0.5), (x - 0.3, y - 0.5)], 1.2, 1.2, 1.7)


def etoffe(t):
    tissu(t)


def liege(t):
    ecorce(t)


def eau(t):  # des mailles de lumière
    _, bord, _ = _facettes(t, 20, 12, 1.4)
    t.im = 1.8 * np.exp(-bord / 1.6) + t.bruit(9, 4) * 0.3


def cristal(t):
    k, bord, p = _facettes(t, 9, 21, 1.8)
    t.im = k + p * 0.06 + 1.4 * (bord < 0.9)


def peau(t):  # presque lisse : un grain fin et de rares pores
    t.im = t.bruit(1.5, 1.5) * 0.5 + t.bruit(6, 6, 1) * 0.5
    for _ in range(45):
        x, y = t.a.uniform(0, L), t.a.uniform(0, t.h)
        t.trait([(x, y), (x + 0.1, y)], 0.8, 0.8, -1.3)


FORCE = dict(tuiles=0.34, ardoise=0.3, chaume=0.34, crepi=0.1, briques=0.24, planches=0.24, bois=0.2, ecorce=0.36, feuilles=0.36,
             blocs=0.26, roche=0.2, cheveux=0.2, tissu=0.1, tricot=0.2, metal=0.16, papier=0.1, cuir=0.12, neutre=0, poil=0.22, plume=0.27,
             ecaille=0.27, laine=0.24, pierre=0.22, feuille=0.24, veines=0.22, acier=0.22, etoffe=0.12, liege=0.32, eau=0.26,
             cristal=0.3, peau=0.05)  # fmt: skip


def planche(p):
    im = np.full((HAUT, L), 128.0)
    for i, (nom, (q, h, _)) in enumerate(BANDES.items()):
        if q == p and FORCE[nom]:
            t = Toile(h, i)
            globals()[nom](t)
            im[PLACES[nom][0] :][:h] = t.rend(FORCE[nom])
    return im


def ecrit(dossier='build/3d'):
    import pathlib

    from pix import png

    for p in (0, 1):
        im = np.repeat(planche(p)[..., None], 3, 2)
        # les creux tirent un peu vers le violet, comme les ombres du jeu
        creux = np.clip((128 - im) / 128, 0, 1)
        im = np.clip(im * (1 + creux * (0.02, -0.06, 0.18)), 0, 255)
        f = pathlib.Path(dossier, f'matiere{p}.png')
        vieux = f.read_bytes() if f.exists() else b''
        open(f.with_suffix('.pgm'), 'wb').write(b'P5 %d %d 255\n' % (L, HAUT) + im[..., 1].astype(np.uint8).tobytes())  # pour tools/apercu.c
        png(f'{f}.neuf', im)
        neuf = pathlib.Path(f'{f}.neuf')
        if neuf.read_bytes() == vieux:
            neuf.unlink()  # la date ne change pas : rien à refaire derrière
        else:
            neuf.replace(f)


if __name__ == '__main__':
    ecrit()
