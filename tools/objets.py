"""Les objets du sac : la suite de la liste, le rayon et l'arrivée de chacun au Marché, et leurs dessins.

python3 tools/objets.py image.png    une planche de tous les dessins, en grand et en petit
"""

import sys
import numpy as np
import content as C, contenu2
from pix import Art, png

# Les rayons du Sac et du Marché. Le 0, « Tout », les montre tous.
RAYONS = ['Tout', 'Diapasons', 'Soins', 'Combat', 'À donner', 'Progrès', 'Divers']

# nom dans le C, nom, prix, description, rayon, Lueur qui le fait venir au Marché (5 : après la fin)
SUITE = [
    # à donner : un par Écho. Les six premiers suivent l'ordre des humeurs
    ('EMBLEME', 'Équerre claire', 1200, "Capacités de Raison : +20 %.", 4, 2),
    ('TOUPIE', 'Toupie folle', 1200, "Capacités de Chaos : +20 %.", 4, 2),
    ('ATTRAPE', 'Attrape-rêves', 1200, "Capacités de Rêve : +20 %.", 4, 2),
    ('CLOCHE', 'Cloche muette', 1200, "Capacités de Silence : +20 %.", 4, 2),
    ('MEDAILLON', 'Médaillon tendre', 1200, "Capacités de Coeur : +20 %.", 4, 2),
    ('ENCRIER', 'Encrier bavard', 1200, "Capacités de Verbe : +20 %.", 4, 2),
    ('GANT', 'Gant de lutte', 1500, "Tous ses coups : +10 %.", 4, 3),
    ('ECHARPE', 'Écharpe épaisse', 1500, "Un huitième de dégâts en moins.", 4, 3),
    ('SEMELLES', 'Semelles vives', 1000, "Sa Vitesse monte d'un quart.", 4, 1),
    ('MOUSSE', 'Mousse douce', 1400, "Rend un peu de PV à chaque tour.", 4, 3),
    ('HARMONICA', 'Harmonica', 1600, "Un point de Souffle en plus par tour.", 4, 4),
    ('RUBAN', 'Ruban têtu', 1800, "Tous ses PV ? Il survit à un coup fatal.", 4, 4),
    ('BONNET', 'Bonnet chaud', 700, "Il n'est jamais troublé.", 4, 1),
    ('CAPE', 'Cape cirée', 700, "Il n'est jamais usé.", 4, 1),
    ('LOUPE', 'Loupe', 900, "Ses capacités ratent moins.", 4, 2),
    ('TREFLE', 'Trèfle à quatre', 1300, "Deux fois plus de coups critiques.", 4, 3),
    ('CAHIER', "Cahier d'élève", 1500, "S'il combat, moitié plus d'expérience.", 4, 3),
    ('TIRELIRE', 'Tirelire', 1500, "Duel gagné : moitié plus de lumens.", 4, 3),
    # soins
    ('BISCUIT', 'Biscuit de route', 40, "Rend 15 PV à un Écho.", 2, 0),
    ('MIEL', 'Gâteau de miel', 380, "Rend la moitié des PV.", 2, 2),
    ('SOUPE', 'Soupe chaude', 800, "Rend tous les PV d'un Écho.", 2, 4),
    ('VIF', 'Souvenir vif', 1200, "Ranime un Écho, avec tous ses PV.", 2, 3),
    ('PANIER', 'Panier partagé', 450, "Rend 40 PV à toute l'équipe.", 2, 1),
    # combat
    ('GOURDE', 'Gourde', 70, "Rend 5 points de Souffle en combat.", 3, 0),
    ('POIVRE', 'Poivre gris', 160, "L'Attaque adverse baisse beaucoup.", 3, 1),
    ('SAVON', 'Savon noir', 160, "La Défense adverse baisse beaucoup.", 3, 1),
    ('FUMEE', 'Boule de fumée', 100, "Fuite assurée, face à un Écho sauvage.", 3, 0),
    ('BRUIT', 'Boîte à bruit', 220, "Trouble l'adversaire.", 3, 2),
    # diapasons, qui se suivent aussi
    ('DIANUIT', 'Diapason de nuit', 260, "Bien meilleur la nuit et sous terre.", 1, 1),
    ('DIAVIF', 'Diapason vif', 260, "Excellent, mais seulement au 1er tour.", 1, 2),
    ('DIAVOILE', 'Diapason voilé', 260, "Bien meilleur sur un Écho troublé ou usé.", 1, 2),
    ('DIATENDRE', 'Diapason tendre', 450, "Comme le doré, et soigne qui accepte.", 1, 3),
    # en chemin
    ('BOUGIE', 'Bougie parfumée', 80, "Éloigne les Échos sauvages 80 pas.", 6, 0),
    ('APPAT', 'Appât sucré', 90, "Fait venir un Écho sauvage tout de suite.", 6, 0),
    # les grands livres, dans l'ordre des humeurs
    ('GLIVRE', 'Grand livre de Raison', 2400, "Apprend Eurêka à un Écho.", 5, 4),
    ('GLIVRE_CHAOS', 'Grand livre du Chaos', 2400, "Apprend Big Bang à un Écho.", 5, 4),
    ('GLIVRE_REVES', 'Grand livre des Rêves', 2400, "Apprend Nuit étoilée à un Écho.", 5, 4),
    ('GLIVRE_SILENCE', 'Grand livre du Silence', 2400, "Apprend Néant à un Écho.", 5, 4),
    ('GLIVRE_COEUR', 'Grand livre du Coeur', 2400, "Apprend Coeur battant à un Écho.", 5, 4),
    ('GLIVRE_VERBE', 'Grand livre du Verbe', 2400, "Apprend Plaidoyer à un Écho.", 5, 4),
    # le temps qu'il fait
    ('GIROUETTE', 'Girouette', 200, "Appelle le temps de ton Écho.", 3, 2),
]
GRANDS_LIVRES = ['Eurêka', 'Big Bang', 'Nuit étoilée', 'Néant', 'Coeur battant', 'Plaidoyer']

# rayon et arrivée des 26 premiers objets, dans l'ordre de C.ITEMS
RANGEMENT = (
    [(1, 0), (1, 0), (2, 0), (2, 0), (2, 0), (3, 0), (1, 5), (2, 5), (6, 5), (2, 5), (5, 2), (5, 3)]
    + [(5, 1), (5, 1), (5, 1), (5, 2), (5, 2), (5, 2), (5, 3), (5, 4)]
    + [(5, 4), (3, 0), (3, 0), (3, 0), (6, 0), (4, 1)]
)
assert len(C.ITEMS) == len(RANGEMENT)
C.ITEMS += [x[1:4] for x in SUITE]
RANGEMENT += [x[4:] for x in SUITE]

# --- les dessins, sur 32x32

HUMEURS = ['#2fb5a5', '#f2c12e', '#9a6be0', '#8a8a96', '#e8574f', '#4a78d8']  # Raison, Chaos, Rêve, Silence, Coeur, Verbe


def art(a, b='#f4ead2', c='#8a5a34', accent='#ffd84a'):
    return Art(a, b, c, accent, w=32, h=32)


def plat(s, forme, *args):
    """Un détail peint, sans contour ni ombre."""
    return getattr(s, forme)(*args, flat=1, noline=1)


def etoile(s, x, y, r, c=15):
    pts = [
        (x + q * np.cos(k * np.pi / 5 - np.pi / 2), y + q * np.sin(k * np.pi / 5 - np.pi / 2))
        for k in range(10)
        for q in [r if k % 2 == 0 else r * 0.45]
    ]
    return s.p(pts, c, flat=1, noline=1)


def coeur(s, x, y, r, c, **o):
    s.e(x - r * 0.48, y - r * 0.3, r * 0.6, r * 0.6, c, **o)
    s.e(x + r * 0.48, y - r * 0.3, r * 0.6, r * 0.6, c, **o)
    return s.p([(x - r * 1.02, y - r * 0.05), (x + r * 1.02, y - r * 0.05), (x, y + r * 1.1)], c, **o)


def diapason(metal, manche='#8a5a34', signe=None):
    s = art(metal, '#f4ead2', manche)
    s.l([(16, 19), (16, 29)], 2.4, 2.4, 'C')
    s.l([(9, 4), (9, 13), (11, 18), (16, 20), (21, 18), (23, 13), (23, 4)], 2.4, 2.4, 'A')
    if signe == 'etoile':
        etoile(s, 16, 10, 5.5)
    if signe == 'lune':
        plat(s, 'e', 16, 9.5, 4.2, 4.2, 15)
        plat(s, 'e', 18, 8, 3.4, 3.4, 1)
    if signe == 'eclair':
        plat(s, 'p', [(17.5, 3), (12.5, 10), (15.5, 10), (14, 16), (19.5, 8.5), (16.5, 8.5)], 15)
    if signe == 'voile':
        for y in (6, 10, 14):
            plat(s, 'l', [(13, y), (15, y - 1.2), (17, y + 1.2), (19, y)], 0.9, 0.9, 15)
    if signe == 'coeur':
        coeur(s, 16, 9.5, 4.2, 15, flat=1, noline=1)
    return s


def pot(corps, couvercle, r=9, croix=True, etoiles=0):
    s = art(corps, '#fff6e4', couvercle)
    h = 12 + r * 0.55
    s.b([(16 - r, 13), (16 + r, 13), (16 + r + 1.5, 13 + h * 0.5), (16 + r - 1, 28), (16 - r + 1, 28), (16 - r - 1.5, 13 + h * 0.5)], 'A')
    s.p([(16 - r, 7), (16 + r, 7), (16 + r, 12), (16 - r, 12)], 'C')
    s.e(16, 20.5, r * 0.62, 5.2, 'B')
    if etoiles:
        etoile(s, 16, 20.5, 4.6, 5)
    elif croix:
        plat(s, 'l', [(16, 18), (16, 23)], 1.1, 1.1, 5)
        plat(s, 'l', [(13.5, 20.5), (18.5, 20.5)], 1.1, 1.1, 5)
    return s


def fiole(liquide, bouchon='#8a5a34', signe=None):
    s = art(liquide, '#dcecf2', bouchon)
    s.p([(13, 7), (19, 7), (19, 14), (13, 14)], 'B')
    s.e(16, 20.5, 9, 8.6, 'B')
    s.p([(13.3, 2.5), (18.7, 2.5), (18.7, 7), (13.3, 7)], 'C')
    s.b([(8.5, 19), (16, 17.5), (23.5, 19), (22, 25), (16, 27.6), (10, 25)], 'A', noline=1)
    plat(s, 'l', [(11, 16), (10.2, 19)], 0.9, 0.9, 2)
    if signe == 'haut':
        plat(s, 'p', [(16, 18), (20, 22), (17.4, 22), (17.4, 25.5), (14.6, 25.5), (14.6, 22), (12, 22)], 2)
    if signe == 'bouclier':
        plat(s, 'p', [(12, 18.5), (20, 18.5), (19.5, 23), (16, 26), (12.5, 23)], 2)
    if signe == 'feuille':
        plat(s, 'e', 16, 22, 4, 2, 2, -35)
    return s


def livre(couverture, grand=False, signe=None):
    # un signe doré ne se verrait pas sur une couverture jaune
    s = art(couverture, '#fbf3dc', '#c99a3a', '#8a3a2c' if couverture == HUMEURS[1] else '#ffd84a')
    s.p([(7, 6), (25, 4), (27, 25), (9, 28)], 'B')
    s.p([(5, 4), (23, 3), (24.5, 23.5), (7, 26)], 'A')
    plat(s, 'l', [(8, 5), (10, 25)], 1, 1, 3)
    if grand:
        for x, y in ((21, 5.6), (22.4, 21.6), (10.8, 23)):
            s.e(x, y, 2.3, 2.3, 'C')
        etoile(s, 16, 13.8, 6.5)
    elif signe == 'coeur':
        coeur(s, 15.8, 13.5, 4.6, 15, flat=1, noline=1)
    elif signe == 'eclair':
        plat(s, 'p', [(18, 7), (12, 14.5), (15.4, 14.5), (13.8, 21), (20, 12.5), (16.6, 12.5)], 15)
    else:
        plat(s, 'l', [(12.5, 10), (20, 9.3)], 1.1, 1.1, 15)
        plat(s, 'l', [(13, 14), (18.6, 13.5)], 1.1, 1.1, 15)
    return s


def souvenir(verre, vif=False):
    """Une étincelle gardée sous une petite cloche de verre."""
    s = art(verre, '#fff6e4', '#7a4a2c')
    s.b([(8, 24), (7, 14), (11, 6), (16, 4), (21, 6), (25, 14), (24, 24)], 'A')
    s.p([(5, 23), (27, 23), (25.5, 28.5), (6.5, 28.5)], 'C')
    if vif:
        etoile(s, 16, 14.5, 8, 15)
        plat(s, 'e', 16, 14.8, 2.2, 2.2, 2)
    else:
        plat(s, 'e', 16, 15.5, 4.2, 4.6, 15)
        plat(s, 'e', 16, 16, 2, 2.4, 2)
    plat(s, 'l', [(10.4, 12), (12.6, 8)], 0.9, 0.9, 2)
    return s


def bouffee():
    s = art('#9fdcf0', '#ffffff', '#5a8ac0')
    s.e(11, 18, 7.5, 6.5, 'A').e(21, 18.5, 8, 6.5, 'A').e(16, 12.5, 7.5, 7, 'A').e(16, 20, 9, 5.5, 'A', noline=1)
    plat(s, 'l', [(8, 27), (17, 27), (19.5, 25.5)], 1, 1, 6)
    plat(s, 'l', [(12.5, 14), (16, 11.5), (19, 14), (16.6, 16.6)], 1.1, 1.1, 2)
    return s


def encens():
    s = art('#7a62b8', '#d8d0e8', '#c99a3a')
    s.l([(16, 14), (13.5, 10), (18, 6), (15.5, 2.5)], 1.6, 1, 'B')
    s.b([(6, 17), (26, 17), (24, 25), (16, 28), (8, 25)], 'A')
    s.p([(5, 14.5), (27, 14.5), (26, 18.5), (6, 18.5)], 'C')
    plat(s, 'e', 16, 22.5, 2.2, 2.2, 15)
    return s


def infusion():
    s = art('#e07a5a', '#fff6e4', '#7fb35a')
    s.l([(23, 15), (28.5, 16), (27, 22), (22, 23)], 1.8, 1.8, 'A')
    s.b([(5, 13), (24, 13), (23, 23), (18, 27.5), (11, 27.5), (6, 23)], 'A')
    s.e(14.5, 13.5, 9.5, 3, 'C')
    plat(s, 'l', [(11, 9), (12.6, 6.5), (11, 4)], 1, 0.7, 2)
    plat(s, 'l', [(17, 9), (18.6, 6), (17, 3)], 1, 0.7, 2)
    coeur(s, 14.5, 20.5, 3.2, 2, flat=1, noline=1)
    return s


def eclat():
    s = art('#6fd0f0', '#c8f4ff', '#8a6be0')
    s.p([(9, 13), (13, 17), (11, 28), (5, 24)], 'C').p([(23, 14), (27, 24), (21, 28), (19, 17)], 'C')
    s.p([(16, 2), (23, 11), (20, 28), (12, 28), (9, 11)], 'A')
    s.p([(16, 4), (19, 11.5), (16, 26), (13, 11.5)], 'B', noline=1)
    return s


def page():
    s = art('#fbf0d0', '#e0c890', '#4a78d8')
    s.p([(7, 3), (20, 3), (26, 9), (25, 29), (6, 29)], 'A')
    s.p([(20, 3), (26, 9), (20, 9)], 'B')
    for y, x in ((13, 21), (17, 22), (21, 20), (25, 16)):
        plat(s, 'l', [(10, y), (x, y)], 0.8, 0.8, 12)
    plat(s, 'l', [(10, 8.5), (15, 8.5)], 1.2, 1.2, 12)
    return s


def the():
    s = art('#7fb86a', '#e8f0f8', '#8a5a34')
    s.p([(6, 12), (26, 12), (25, 29), (7, 29)], 'A').p([(8, 5), (24, 5), (26, 12), (6, 12)], 'C')
    s.p([(9, 26), (15, 16), (18, 21), (20, 18.5), (23.5, 26)], 'B')
    plat(s, 'p', [(15, 16), (17, 19.4), (13, 19.4)], 2)
    return s


def fil():
    s = art('#e8574f', '#f4ead2', '#a8743e')
    s.p([(8, 3), (24, 3), (24, 8), (8, 8)], 'C').p([(8, 24), (24, 24), (24, 29), (8, 29)], 'C')
    s.b([(9, 8), (23, 8), (24, 16), (23, 24), (9, 24), (8, 16)], 'A')
    for y in (11.5, 15, 18.5, 22):
        plat(s, 'l', [(9.5, y + 1), (22.5, y - 1)], 0.6, 0.6, 3)
    s.l([(23, 21), (28, 23), (27, 28), (30, 30)], 1, 1, 'A')
    return s


def grelot():
    s = art('#f2c12e', '#fff0b0', '#e8574f')
    s.l([(12, 5), (16, 8), (20, 5)], 2.4, 2.4, 'C')
    s.e(16, 18, 10, 9.6, 'A')
    plat(s, 'l', [(7, 17.5), (25, 17.5)], 0.8, 0.8, 3)
    plat(s, 'l', [(16, 21), (16, 26)], 1.2, 1.2, 1)
    plat(s, 'e', 16, 21, 2.2, 2.2, 1)
    plat(s, 'e', 11.5, 13, 1.8, 1.3, 2, -35)
    return s


def equerre():
    s = art(HUMEURS[0])
    s.p([(5, 4), (28, 27), (5, 27)], 'A')
    s.p([(10.5, 16), (16.5, 22), (10.5, 22)], 'B')
    for y in (10, 14, 18, 22):
        plat(s, 'l', [(5.5, y), (7.5, y)], 0.6, 0.6, 1)
    return s


def toupie():
    s = art(HUMEURS[1], '#e8574f', '#8a5a34')
    s.l([(16, 3), (16, 9)], 2, 2, 'C')
    s.p([(12, 20), (20, 20), (16, 30)], 'C')
    s.b([(4, 13), (16, 8), (28, 13), (22, 21), (16, 24), (10, 21)], 'A')
    s.p([(5, 13), (27, 13), (25.5, 16.5), (6.5, 16.5)], 'B')
    return s


def attrape():
    s = art(HUMEURS[2], '#e8dcff', '#4ab8c8')
    s.e(16, 12, 10.5, 10.5, 'A').e(16, 12, 7, 7, 'B')
    for a in range(0, 180, 60):
        c, d = 6.6 * np.cos(np.radians(a)), 6.6 * np.sin(np.radians(a))
        plat(s, 'l', [(16 - c, 12 - d), (16 + c, 12 + d)], 0.6, 0.6, 5)
    plat(s, 'e', 16, 12, 1.8, 1.8, 15)
    s.e(9, 26, 1.9, 4, 'C').e(16, 27, 1.9, 4, 'C').e(23, 26, 1.9, 4, 'C')
    return s


def cloche():
    s = art(HUMEURS[3], '#f4ead2', '#5a5a70')
    s.e(16, 5, 2.6, 2.6, 'C').e(16, 26.5, 3, 3, 'C')
    s.b([(16, 5), (22, 10), (23.5, 19), (27.5, 25), (4.5, 25), (8.5, 19), (10, 10)], 'A')
    s.p([(5, 15), (27, 15), (27, 19.5), (5, 19.5)], 'B')  # un ruban la fait taire
    s.p([(20, 16), (25, 24), (20, 23)], 'B')
    return s


def medaillon():
    s = art(HUMEURS[4], '#f2c12e', '#c99a3a')
    s.l([(6, 3), (10, 9), (16, 12), (22, 9), (26, 3)], 1.3, 1.3, 'C')
    s.e(16, 20, 9.5, 9.5, 'B')
    return coeur(s, 16, 19.8, 5.8, 'A')


def encrier():
    s = art(HUMEURS[5], '#fbf3dc', '#3a3a58')
    s.b([(27, 2), (28, 8), (21, 15), (16.5, 19), (18, 13), (22, 5)], 'B')
    s.p([(9, 13), (19, 13), (19, 17), (9, 17)], 'C')
    s.b([(5, 18), (23, 18), (25, 24), (23, 29), (5, 29), (3, 24)], 'A')
    plat(s, 'e', 14, 23.5, 4.5, 2.7, 2)
    return s


def gant():
    s = art('#e8574f', '#fff6e4', '#a83a3a')
    s.b([(8, 7), (16, 3.5), (24, 6), (26, 14), (23, 21), (10, 21), (7, 15)], 'A')
    s.e(8.5, 15.5, 4.2, 5, 'A', 20)
    s.p([(10, 21), (24, 21), (24.5, 28.5), (9.5, 28.5)], 'B')
    plat(s, 'l', [(10, 25), (24, 25)], 0.9, 0.9, 5)
    return s


def echarpe():
    s = art('#4a78d8', '#ffffff', '#f2c12e')
    s.p([(17, 14), (25, 14), (26, 29), (18, 29)], 'A')
    s.b([(4, 9), (16, 5), (28, 9), (27, 16), (16, 19), (5, 16)], 'A')
    s.p([(17.5, 20), (25.5, 20), (25.8, 23.5), (17.8, 23.5)], 'C')
    plat(s, 'l', [(8, 8.6), (8.6, 16.4)], 1.4, 1.4, 13)
    plat(s, 'l', [(15, 6.6), (15, 18)], 1.4, 1.4, 13)
    return s


def semelles():
    s = art('#58b868', '#fff6e4', '#8a5a34')
    s.b([(2, 14), (10, 8), (12, 13), (10, 17)], 'B')
    s.b([(10, 6), (17, 6), (19, 14), (28, 17), (29, 23), (9, 23)], 'A')
    s.p([(8, 23), (30, 23), (29, 27.5), (8, 27.5)], 'C')
    for x in (17.5, 20.5):
        plat(s, 'l', [(x, 14.5), (x + 2.2, 12.5)], 0.9, 0.9, 2)
    return s


def mousse():
    s = art('#6fc05a', '#a8e07a', '#8a7a6a')
    s.b([(4, 23), (10, 18), (22, 18), (28, 23), (24, 29), (8, 29)], 'C')
    s.e(10, 17, 6.5, 6, 'A').e(22, 17, 6.5, 6, 'A').e(16, 12.5, 7.5, 7, 'A')
    for x, y in ((13, 10), (19, 13), (9, 17), (23, 17)):
        plat(s, 'e', x, y, 1.3, 1.3, 10)
    plat(s, 'e', 16.5, 17.5, 1.6, 1.6, 15)
    return s


def harmonica():
    s = art('#c8d0dc', '#3a3a58', '#e8574f')
    s.p([(3, 10), (27, 6), (30, 19), (6, 24)], 'A')
    s.p([(4.4, 15.5), (28.4, 11), (29.4, 15), (5.3, 19.8)], 'C')
    for k in range(5):
        plat(s, 'l', [(8.5 + k * 4.4, 17.2 - k * 0.84), (9.5 + k * 4.4, 17 - k * 0.84)], 1.1, 1.1, 1)
    return s


def ruban():
    s = art('#e8574f', '#ffb0a0', '#a83a3a')
    s.p([(13, 17), (17, 17), (11, 30), (8, 25.5), (4, 27)], 'C').p([(15, 17), (19, 17), (28, 27), (24, 25.5), (21, 30)], 'C')
    s.b([(16, 14), (5, 5), (2, 13), (5, 21)], 'A').b([(16, 14), (27, 5), (30, 13), (27, 21)], 'A')
    s.e(16, 14, 3.8, 4.3, 'B')
    return s


def bonnet():
    s = art('#9a6be0', '#fff6e4', '#f2c12e')
    s.b([(5, 22), (7, 11), (16, 6), (25, 11), (27, 22)], 'A')
    s.e(16, 5.5, 4, 4, 'B')
    s.p([(3, 20), (29, 20), (29, 27), (3, 27)], 'B')
    for x in (8, 12, 16, 20, 24):
        plat(s, 'l', [(x, 22), (x, 25.5)], 0.6, 0.6, 7)
    return s


def cape():
    s = art('#f2c12e', '#fff0b0', '#a8743e')
    s.b([(16, 7), (24, 10), (29, 28), (16, 30), (3, 28), (8, 10)], 'A')
    s.e(16, 9, 7, 6, 'A').e(16, 10.5, 4, 3.8, 1, flat=1)
    plat(s, 'l', [(16, 16), (16, 28)], 0.8, 0.8, 3)
    for y in (18, 23):
        plat(s, 'e', 18.6, y, 1.3, 1.3, 12)
    return s


def loupe():
    s = art('#c99a3a', '#c8ecf8', '#8a5a34')
    s.l([(20, 20), (28, 28)], 2.4, 3, 'C')
    s.e(13, 13, 10.5, 10.5, 'A').e(13, 13, 7.3, 7.3, 'B')
    plat(s, 'l', [(9, 12.5), (12, 9)], 1.2, 1.2, 2)
    return s


def trefle():
    s = art('#58b868', '#a8e07a', '#3a8a4a')
    s.l([(16, 16), (18, 23), (22, 29)], 1.3, 1.8, 'C')
    for x, y in ((10.5, 8.5), (21.5, 8.5), (10.5, 18.5), (21.5, 18.5)):
        s.e(x, y, 6, 5.6, 'A')
    for x, y in ((11, 9), (21, 9), (11, 18), (21, 18)):
        plat(s, 'l', [(16, 13.5), (x, y)], 0.7, 0.7, 10)
    return s


def cahier():
    s = art('#4a78d8', '#fff6e4', '#e8574f')
    s.p([(6, 3), (25, 3), (25, 29), (6, 29)], 'A')
    s.p([(11, 8), (22, 8), (22, 15), (11, 15)], 'B')
    plat(s, 'l', [(13, 11.5), (20, 11.5)], 0.8, 0.8, 3)
    for y in (6, 11, 16, 21, 26):
        plat(s, 'l', [(4.5, y), (8, y)], 1, 1, 2)
    s.l([(19, 27), (28, 16)], 1.7, 1.7, 'C')
    return s


def tirelire():
    s = art('#f49ab0', '#ffd0d8', '#e0708c')
    s.p([(8, 22), (12.5, 22), (12, 29), (8.5, 29)], 'C').p([(19, 22), (23.5, 22), (23, 29), (19.5, 29)], 'C')
    s.p([(20, 10), (26, 6), (26, 14)], 'C')
    s.e(15, 17.5, 11.5, 8.5, 'A').e(26, 18.5, 3.6, 3.6, 'B')
    plat(s, 'e', 21.5, 15, 1.2, 1.5, 1)
    plat(s, 'l', [(11, 10.6), (17, 10.2)], 1, 1, 1)
    s.e(14, 5.5, 3.6, 3.6, 15)
    return s


def biscuit():
    s = art('#e0a85a', '#f4d090', '#7a4a2c')
    s.e(16, 16, 12, 11.5, 'A')
    for x, y in ((11, 11), (19, 10), (22, 17), (15, 17), (10, 20), (18, 23)):
        plat(s, 'e', x, y, 1.7, 1.5, 12)
    return s


def miel():
    s = art('#f2b02e', '#fbe8b0', '#c9803a')
    s.p([(4, 15), (22, 9), (29, 15), (29, 25), (4, 25)], 'B')
    s.b([(4, 15), (13, 11), (22, 8.5), (29, 15), (28, 20), (24, 17.5), (20, 21.5), (15, 17.5), (10, 21), (5, 18)], 'A')
    s.e(20, 7.5, 3, 3, 'C')
    plat(s, 'l', [(8, 15), (15, 12)], 0.9, 0.9, 2)
    return s


def soupe():
    s = art('#4a78d8', '#f2a04a', '#58b868')
    s.b([(3, 15), (29, 15), (26, 24), (20, 28), (12, 28), (6, 24)], 'A')
    s.e(16, 15.5, 13, 4, 'B')
    plat(s, 'e', 12, 15, 1.7, 1.2, 13)
    plat(s, 'e', 19, 16, 1.7, 1.2, 13)
    for x in (11, 16, 21):
        plat(s, 'l', [(x, 9.5), (x + 1.6, 7), (x, 4), (x + 1, 2)], 0.9, 0.7, 2)
    return s


def panier():
    s = art('#c98a4a', '#fff6e4', '#e8574f')
    s.l([(6, 15), (9, 5), (16, 2.5), (23, 5), (26, 15)], 1.6, 1.6, 'A')
    s.e(11, 13, 4.5, 4.5, 'C').e(20, 13, 5, 4.5, 'B')
    s.p([(3, 15), (29, 15), (26, 29), (6, 29)], 'A')
    for y in (19.5, 24):
        plat(s, 'l', [(5, y), (27, y)], 0.7, 0.7, 3)
    for x in (10, 16, 22):
        plat(s, 'l', [(x, 16), (x, 28)], 0.6, 0.6, 3)
    return s


def gourde():
    s = art('#4ab8c8', '#e8f4f8', '#8a5a34')
    s.p([(12.5, 3), (19.5, 3), (19.5, 9), (12.5, 9)], 'C')
    s.b([(12, 9), (20, 9), (25, 17), (23, 27), (16, 29.5), (9, 27), (7, 17)], 'A')
    s.b([(16, 14), (20, 20), (18.5, 24), (13.5, 24), (12, 20)], 'B', noline=1)
    s.l([(20, 6), (27, 9), (26, 18)], 1, 1, 'C')
    return s


def poivre():
    s = art('#c8d0dc', '#5a5a70', '#8a5a34')
    s.p([(9, 13), (23, 13), (25, 29), (7, 29)], 'C')
    s.b([(8, 13), (10, 5), (16, 3), (22, 5), (24, 13)], 'A')
    for x, y in ((13, 7.5), (16, 6), (19, 7.5), (14.5, 10), (17.5, 10)):
        plat(s, 'e', x, y, 0.9, 0.9, 1)
    s.p([(10, 17.5), (22, 17.5), (23, 24.5), (9, 24.5)], 'A')
    plat(s, 'e', 16, 21, 2.2, 2.2, 9)
    return s


def savon():
    s = art('#4a4a5e', '#c8ecf8', '#8a8a96')
    s.b([(3, 19), (9, 13), (25, 13), (29, 18), (26, 26), (6, 27)], 'A')
    plat(s, 'l', [(11, 19.5), (21, 18.5)], 1.1, 1.1, 6)
    s.e(9, 10, 4.2, 4.2, 'B').e(18, 7, 5, 5, 'B').e(26, 11, 3, 3, 'B')
    plat(s, 'e', 16.5, 5.5, 1.3, 1.3, 2)
    return s


def fumee():
    s = art('#4a4a5e', '#d8d8e4', '#a8743e')
    s.e(23, 6, 4.5, 4, 'B').e(27, 11, 3.4, 3.2, 'B')
    s.l([(18, 11), (21, 7)], 1.2, 1.2, 'C')
    s.e(14, 19, 10.5, 10.3, 'A')
    plat(s, 'e', 10, 14, 2.2, 1.6, 2, -35)
    return s


def bruit():
    s = art('#f2c12e', '#e8574f', '#4a78d8')
    s.p([(4, 14), (24, 14), (24, 29), (4, 29)], 'C')
    s.p([(3, 13), (7, 4), (27, 4), (25, 13)], 'B')
    for y0, y1, x in ((16, 10, 27), (21, 21, 30), (26, 31, 27)):
        plat(s, 'l', [(26, (y0 + 21) / 2), (x + 1.5, y1)], 1, 1, 15)
    s.e(14, 21.5, 5, 5, 'A').e(14, 21.5, 2, 2, 1, flat=1)
    return s


def bougie():
    s = art('#d8b0f0', '#fff6e4', '#c99a3a')
    s.p([(10, 14), (22, 14), (22, 26), (10, 26)], 'A')
    s.b([(16, 1.5), (20, 8), (16, 12.5), (12, 8)], 15)
    plat(s, 'e', 16, 9.5, 1.5, 2, 2)
    plat(s, 'l', [(16, 11.5), (16, 14)], 0.7, 0.7, 1)
    s.b([(4, 25), (28, 25), (24, 30), (8, 30)], 'C')
    plat(s, 'l', [(13, 15), (13, 20)], 1, 1, 2)
    return s


def appat():
    s = art('#f49ab0', '#fff6e4', '#e8574f')
    s.p([(9, 13), (3, 8), (2, 17)], 'C').p([(23, 19), (30, 15), (29, 25)], 'C')
    s.e(16, 16, 9.2, 9, 'A')
    for a in (0, 120, 240):
        t = np.radians(a)
        plat(s, 'l', [(16, 16), (16 + 4 * np.cos(t), 16 + 4 * np.sin(t)), (16 + 7 * np.cos(t + 0.7), 16 + 7 * np.sin(t + 0.7))], 1.3, 1.1, 2)
    return s


def girouette():
    s = art('#4a78d8', '#f2c12e', '#8a5a34', '#e8574f')
    s.l([(16, 11), (16, 29)], 1.6, 1.6, 'C')
    s.p([(9, 27), (23, 27), (25, 30), (7, 30)], 'C')
    s.l([(8, 21), (24, 21)], 1, 1, 'C').e(7.5, 21, 2, 2, 'B').e(24.5, 21, 2, 2, 'B')
    s.l([(6, 11), (25, 11)], 1.5, 1.5, 'A')
    s.p([(22, 5.5), (31, 11), (22, 16.5)], 'B')
    s.p([(1, 5), (8, 5), (11, 11), (8, 17), (1, 17), (4, 11)], 'A')
    s.e(16, 5, 3, 3, 'B')
    return s


DESSINS = [
    diapason('#aab4c4'), diapason('#f2c12e'), pot('#7fc8a0', '#e8574f', 7), pot('#5ab0d8', '#f2c12e', 9),
    souvenir('#a8c8e8'), bouffee(), diapason('#7ad0f0', '#4a3a78', 'etoile'), pot('#b080e8', '#f2c12e', 10, etoiles=1),
    encens(), infusion(), eclat(), page(),
    *[livre(c) for c in HUMEURS], livre('#f49ab0', signe='coeur'), livre('#4a4a5e', signe='eclair'),
    the(), fiole('#9ad86a', signe='feuille'), fiole('#e8574f', signe='haut'), fiole('#e0a83a', signe='bouclier'), fil(), grelot(),
    equerre(), toupie(), attrape(), cloche(), medaillon(), encrier(), gant(), echarpe(), semelles(), mousse(),
    harmonica(), ruban(), bonnet(), cape(), loupe(), trefle(), cahier(), tirelire(),
    biscuit(), miel(), soupe(), souvenir('#f4b8c8', True), panier(),
    gourde(), poivre(), savon(), fumee(), bruit(),
    diapason('#5a68b8', '#2a2a48', 'lune'), diapason('#f08a4a', '#8a3a2c', 'eclair'),
    diapason('#b8a0d8', '#5a4a78', 'voile'), diapason('#f49ab0', '#a8485c', 'coeur'),
    bougie(), appat(), *[livre(c, True) for c in HUMEURS],
    girouette(),
]  # fmt: skip
assert len(DESSINS) == len(C.ITEMS) == len(RANGEMENT)


def grand(a):
    return a.render()


def petit(a):
    return a.render(zoom=0.5)[8:24, 8:24]


if __name__ == '__main__':
    n, l = len(DESSINS), 11
    toile = np.full(((n + l - 1) // l * 54, l * 36, 3), (246, 238, 222), np.uint8)
    for i, a in enumerate(DESSINS):
        P = np.array(a.pal, np.uint8)
        for im, x, y in ((grand(a), 2, 2), (petit(a), 10, 36)):
            z = toile[i // l * 54 + y :, i % l * 36 + x :][: im.shape[0], : im.shape[1]]
            z[im > 0] = P[im[im > 0]]
    png(sys.argv[1], toile, 4)
