"""L'atelier : de quoi dessiner un Écho à la main, avec sa silhouette, ses matières et sa palette à lui.

Les fichiers tools/echos_*.py s'en servent. Chacun a un dictionnaire ARTS (nom de l'Écho : fabrique d'un dessin de
64x64) ; galerie() les réunit, et tools/bestiaire.py met ces dessins à la place des anciens.

Pour regarder son travail : .toolchain/venv/bin/python tools/atelier.py echos_x sortie.png [noms...]
"""

import glob, importlib, math, os

import numpy as np

from pix import Art, hexc


class Dessin(Art):
    """Un Écho dessiné à part. couleurs : 15 couleurs « #rrggbb », séparées par des espaces.

    1 contour, 2 blanc (éclat des yeux), 3-6, 7-10 et 11-14 : trois rampes A, B et C, chacune du plus sombre au plus
    clair, 15 l'accent. Une forme peut prendre une rampe entière ('A', ombrée toute seule) ou une couleur précise (5).
    icone : fonction qui dessine l'icône dans un Art de 32x32 ; sans elle, le grand dessin est réduit de moitié.
    """

    def __init__(s, couleurs, icone=None, tex=None):
        super().__init__('#000', '#000', '#000')
        s.pal = [(255, 0, 255)] + [hexc(c) for c in couleurs.split()]
        assert len(s.pal) == 16, f'{len(s.pal) - 1} couleurs au lieu de 15'
        s.icone, s.tex = icone, tex

    def render(s, back=False, zoom=1.0, ox=0, oy=0):
        if zoom >= 1 or not s.icone:
            return super().render(back, zoom, ox, oy)
        petit = Art('#000', '#000', '#000', w=32, h=32)
        petit.pal = s.pal
        s.icone(petit)
        im = np.zeros((64, 64), np.uint8)
        im[16:48, 16:48] = petit.render()
        return im


def courbe(pts, n=6, ferme=0):
    """Une courbe douce par les points donnés."""
    q = [pts[-1]] + list(pts) + [pts[0], pts[1]] if ferme else [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(q) - 2):
        a, b, d, e = (np.array(q[i + k], float) for k in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, n)[:-1]:
            out.append(
                tuple(
                    0.5
                    * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t**3)
                )
            )
    return out if ferme else out + [tuple(pts[-1])]


def astre(a, x, y, r, c=15, k=0.32, **o):
    """Une étoile à quatre branches."""
    a.p([(x, y - r), (x + r * k, y - r * k), (x + r, y), (x + r * k, y + r * k), (x, y + r), (x - r * k, y + r * k),
         (x - r, y), (x - r * k, y - r * k)], c, noline=1, **o)  # fmt: skip


def point(a, x, y, c, **o):
    """Un seul pixel."""
    a.p([(x, y), (x + 1.02, y), (x + 1.02, y + 1.02), (x, y + 1.02)], c, noline=1, **o)


def anneau(a, x, y, rx, ry, e, c, de=0, a_=360, rot=0, **o):
    """Un arc d'ellipse, d'épaisseur e, du degré de au degré a_."""
    r = math.radians(rot)
    pts = []
    for d in np.linspace(math.radians(de), math.radians(a_), 40):
        u, v = rx * math.cos(d), ry * math.sin(d)
        pts.append((x + u * math.cos(r) - v * math.sin(r), y + u * math.sin(r) + v * math.cos(r)))
    a.l(pts, e, e, c, noline=1, **o)


def pareil(a, f):
    """Dessine deux fois, en miroir : f reçoit la fonction qui retourne une liste de points."""
    f(lambda p: p)
    f(lambda p: [(a.w - x, y) for x, y in p])


def oeil(a, x, y, r=3, fond=2, iris=1, sens=0, fache=0, doux=0, **o):
    """Un seul oeil, qui sait cligner. sens : de quel côté il regarde (-1, 0, 1). fache et doux : la paupière (le
    signe donne le côté du nez). iris : une couleur, pour un regard coloré autour de la pupille."""
    F = dict(face=1, flat=1, noline=1, **o)
    if Art.paupieres:
        a.l([(x - r - 0.6, y), (x, y + r * 0.7), (x + r + 0.6, y)], 0.8, 0.8, 1, **F)
        return
    a.e(x, y, r + 0.9, r + 1.4, fond, **F)
    X = x + sens * r * 0.35
    if iris != 1:
        a.e(X, y + 0.3, r * 0.85, r * 1.15, iris, **F)
        a.e(X, y + 0.4, r * 0.45, r * 0.75, 1, **F)
    else:
        a.e(X, y + 0.3, r * 0.72, r * 1.05, 1, **F)
    a.e(X - r * 0.3, y - r * 0.45, max(0.75, r * 0.32), max(0.75, r * 0.32), 2, **F)
    if fache:
        a.l([(x + fache * (r + 1.5), y - r * 0.4 - 0.6), (x - fache * (r + 1.5), y - r - 2)], 1.2, 1.2, 1, **F)
    if doux:
        a.l([(x + doux * (r + 1), y - r - 1.4), (x - doux * (r + 1.2), y - r * 0.4)], 1.0, 1.0, 1, **F)


def yeux(a, x, y, ecart, r=3, fache=0, doux=0, **o):
    """Deux yeux de part et d'autre de x."""
    oeil(a, x - ecart, y, r, fache=fache, doux=doux, **o)
    oeil(a, x + ecart, y, r, fache=-fache, doux=-doux, **o)


def galerie():
    """Tous les dessins des fichiers echos_*.py : {nom : fabrique}."""
    tous = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'echos_*.py'))):
        for nom, art in importlib.import_module(os.path.basename(f)[:-3]).ARTS.items():
            assert nom not in tous, f'{nom} est dessiné deux fois'
            tous[nom] = art
    return tous


def planche(module, sortie, noms):
    """Une ligne par famille ; pour chacun : l'ancien dessin en petit, la face, le dos, l'icône, la silhouette, les
    yeux fermés et la version irisée."""
    import bestiaire, content, contenu2, creatures  # noqa: F401  (contenu2 complète content.SPECIES)
    from pix import iris, png, rgb

    arts = importlib.import_module(module).ARTS
    lignes, ligne = [], []
    for k, s in enumerate(content.SPECIES):
        nom = s[0]
        if nom in arts and (not noms or nom in noms):
            art = arts[nom]()
            Art.paupieres = True
            clos = arts[nom]().render()
            Art.paupieres = False
            face, dos, icone = art.render(), art.render(True, 1.25, 0, 8), art.render(zoom=0.5)[16:48, 16:48]
            vieux = bestiaire.ANCIENS[nom]()
            noir = np.where(face[..., None] > 0, 20, 150) * np.ones((1, 1, 3), int)
            G = lambda im, p=art.pal: rgb(im, p).astype(int)
            coin = np.full((64, 32, 3), 150)
            coin[:32] = G(icone)
            coin[32:] = noir[::2, ::2]
            haut = np.concatenate([G(face), G(dos), coin], 1)
            bas = np.concatenate([G(clos), rgb(face, [iris(c, k, i) for i, c in enumerate(art.pal)]).astype(int),
                                  G(vieux.render(), vieux.pal)[::2, ::2].repeat(2, 0)[:64]], 1)  # fmt: skip
            ligne.append(np.concatenate([haut, bas]))
        if not s[6] and ligne:  # fin de famille
            lignes.append(ligne)
            ligne = []
    large = max(map(len, lignes))
    vide = np.full((128, 160, 3), 110)
    im = np.concatenate([np.concatenate(x + [vide] * (large - len(x)), 1) for x in lignes])
    png(sortie, im, 3)
    print(sortie, im.shape[1] * 3, 'x', im.shape[0] * 3)


if __name__ == '__main__':
    import sys

    planche(sys.argv[1], sys.argv[2], sys.argv[3:])
