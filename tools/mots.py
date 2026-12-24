"""Les Échos nés d'un mot : morceaux de dessin que le jeu assemble selon les lettres, et lexique des humeurs."""

import numpy as np
from pix import Art, rgb15
from bestiaire import SA, F, N, deco, oreilles, bouche, eyes, queue

X, Y, R = 32, 22, 14  # centre et rayon de la tête, communs à tous les morceaux


def _art():
    a = SA('#888888', '#cccccc', '#666666')
    a.tex = 'lisse'
    return a


def _tete(a, oreille):
    oreilles(a, oreille, X, Y, R)
    k = [(0, -1), (0.82, -0.62), (1.05, 0.1), (0.68, 0.8), (0, 1), (-0.68, 0.8), (-1.05, 0.1), (-0.82, -0.62)]
    a.b([(X + u * R, Y + v * R) for u, v in k], 'A')


def _corps(a, k):
    if k == 'debout':
        a.e(23, 59, 7, 3.4, 'C', m=1)
        a.b([(32, 28), (45, 35), (49, 48), (42, 59), (22, 59), (15, 48), (19, 35)], 'A').e(32, 48, 9.5, 10, 'B', **F)
        a.l([(17, 38), (8, 46)], 3.6, 4, 'A', m=1)
    if k == 'costaud':
        a.e(21, 59, 8, 3.6, 'C', m=1)
        a.b([(32, 27), (50, 34), (56, 48), (46, 60), (18, 60), (8, 48), (14, 34)], 'A').e(32, 48, 14, 10.5, 'B', **F)
        a.l([(12, 37), (4, 48)], 4.6, 5.4, 'C', m=1)
    if k == 'spectre':
        a.b([(20, 32), (44, 32), (52, 57), (44, 53), (38, 62), (32, 54), (26, 62), (20, 53), (12, 57)], 'A')
        a.b([(26, 36), (38, 36), (41, 50), (32, 48), (23, 50)], 'B', **F, **N)
        a.l([(18, 38), (7, 42)], 3, 2, 'A', m=1)
    if k == 'boule':
        a.l([(26, 56), (25, 61)], 2, 2.4, 'C', m=1)
        a.e(32, 47, 18, 13, 'A').e(32, 50, 12, 9, 'B', **F).e(13, 45, 4, 5.5, 'C', m=1)


def _dos(a, k):
    if k == 'ailes':
        a.b([(24, 38), (10, 16), (1, 20), (4, 38), (18, 48)], 'C', m=1)
    elif k == 'cape':
        a.b([(20, 32), (6, 58), (32, 62), (58, 58), (44, 32)], 'C')
    else:
        queue(a, k, 45, 51)


CORPS = ['debout', 'costaud', 'spectre', 'boule']
OREILLES = ['rond', 'pointe', 'long', 'tombe', 'nageoire']
VISAGES = [('n', 'sourire'), ('dodo', 'o'), ('rond', 'bec'), ('fente', 'crocs'), ('n', 'museau')]
ORNEMENTS = ['feuille', 'flamme', 'cristal', 'etoile', 'corne', 'fleur']
DOS = ['ailes', 'cape', 'touffe', 'feu', 'feuille']


def _visage(oeil, bou, **o):
    """Le visage seul : ce que les yeux et la bouche changent sur une tête nue."""
    nu, plein = _art(), _art()
    for a in (nu, plein):
        a.b([(X - 30, Y - 21), (X + 30, Y - 21), (X + 30, Y + 30), (X - 30, Y + 30)], 'A')
    eyes(plein, X, Y, R * 0.42, 3.4, oeil)
    bouche(plein, bou, X, Y + R * 0.52, R)
    p, n = plein.render(**o), nu.render(**o)
    return np.where(p != n, p, 0).astype(np.uint8)


def morceaux(**o):
    """Tous les morceaux, dans l'ordre : corps, têtes, visages, ornements, dos."""
    r = []
    for dessine, noms in ((_corps, CORPS), (_tete, OREILLES)):
        for k in noms:
            a = _art()
            dessine(a, k)
            r.append(a.render(**o))
    r += [_visage(*v, **o) for v in VISAGES]
    for k in ORNEMENTS:
        a = _art()
        deco(a, k, X, Y - R + 3, 0.66)
        r.append(a.render(**o))
    for k in DOS:
        a = _art()
        _dos(a, k)
        r.append(a.render(**o))
    return r


# Les couleurs des morceaux en volume, bien distinctes : la console les remplace par celles du mot.
REPERES = ('#c04848', '#48c048', '#4848c0', '#e0d020')


def volumes():
    """Les mêmes morceaux, pour la 3DS : un dessin complet, et les formes à en garder.

    Chacun est dessiné sur un corps et une tête, qui lui disent à quelle profondeur se poser.
    """
    r = []

    def morceau(*etapes, garde):
        a = SA(*REPERES)
        a.tex = 'lisse'
        for i, f in enumerate(etapes):
            debut = len(a.shapes)
            f(a)
            if i == garde:
                formes = range(debut, len(a.shapes))
        r.append((a, formes))

    corps, tete = lambda a: _corps(a, 'debout'), lambda a: _tete(a, 'rond')
    for k in CORPS:
        morceau(lambda a: _corps(a, k), garde=0)
    for k in OREILLES:
        morceau(corps, lambda a: _tete(a, k), garde=1)
    for oeil, bou in VISAGES:
        morceau(corps, tete, lambda a: (eyes(a, X, Y, R * 0.42, 3.4, oeil), bouche(a, bou, X, Y + R * 0.52, R)), garde=2)
    for k in ORNEMENTS:
        morceau(corps, tete, lambda a: deco(a, k, X, Y - R + 3, 0.66), garde=2)
    for k in DOS:
        morceau(lambda a: _dos(a, k), corps, tete, garde=0)
    return r


def reperes():
    return [rgb15(c) for c in Art(*REPERES).pal]


# Pour chaque humeur, huit trios de couleurs : corps, ventre, membres, accent.
TEINTES = [
    ['#4aa8a0 #e8f4dc #2f6f8a #ffd84a', '#5b8fd6 #eef2ff #3b4f9a #ffb84a', '#7cc4b0 #fff4d8 #4a7a6a #f08a4a',
     '#3f7f9a #d8f0f0 #27506a #ffe27a', '#8ab4d8 #ffffff #5a6fa8 #ff9a6a', '#58b890 #f4ffe0 #2f7a6a #ffd060',
     '#6a9ab0 #f0e8d8 #44607a #e8c04a', '#9ad0c8 #fdf6e0 #5a8a94 #f4a03a'],
    ['#f2b632 #fff2c0 #d0602a #5ad0e0', '#f08a3a #ffe4b8 #9a3a5a #ffe95a', '#e8d048 #fffbe0 #8a6a2a #f05a7a',
     '#ff7a5a #ffe8d0 #b8344a #5ae0b0', '#d8c02a #f8f4c8 #5a7a3a #ff8a3a', '#ffa850 #fff0d8 #7a4ab0 #6af0d0',
     '#e06a7a #ffe0d8 #8a3060 #ffe04a', '#c8d840 #fafce0 #4a8a5a #ff6a4a'],
    ['#a98ae0 #f4e8ff #6a4ab0 #ffe27a', '#e09ad0 #fff0fa #9a5aa8 #8ae0f0', '#8a9af0 #eef0ff #5a5ac0 #ffc0e0',
     '#c8a8f0 #fdf6ff #8a6ad0 #7af0d0', '#7a6ac8 #e0dcff #4a3a90 #ffd84a', '#f0b0c8 #fff6fa #b06a9a #fff07a',
     '#94b8f4 #f4faff #6a7ad0 #ffb0d8', '#b87ac0 #f8e4f8 #7a3f8a #a0f0ff'],
    ['#7a7f92 #e4e6ee #4a4e62 #b8d0ff', '#5a6078 #c8ccda #34384e #e8e0a0', '#9a94a0 #f4f0f4 #645a70 #a0e8e0',
     '#4a5470 #b8c4d8 #2c3450 #ffd890', '#aab2b8 #ffffff #6e7a84 #c0a0f0', '#6a5f78 #dcd4e4 #443a54 #f0f0ff',
     '#8a9a98 #eef4f0 #566866 #ffc8a0', '#3f4a5a #a8b4c0 #262e3c #f0e070'],
    ['#e85a5a #ffe4d8 #a8304a #ffd84a', '#f08a90 #fff2ee #c04a6a #ffec9a', '#d84a7a #ffe0ea #8a2a5a #ffc04a',
     '#f27a5a #fff0dc #b84a3a #ffe88a', '#c84a4a #f8d8c8 #7a2838 #f8b84a', '#f4a0a0 #fffaf4 #d06a70 #fff0a0',
     '#e0708a #ffeef0 #9a3f60 #a0f0c0', '#ea6a3a #ffe8c8 #a03f2a #ffe04a'],
    ['#4a6ad0 #e4ecff #2c3a90 #ffd84a', '#3a8ad8 #e8f8ff #25589a #ff9a5a', '#5a5ae0 #e8e4ff #34309a #7af0e0',
     '#2f6aa8 #d8ecf8 #1e4070 #ffe27a', '#6a90f0 #f4f8ff #3f5ab8 #ffb04a', '#3f9ac0 #e4fcff #24688a #f0709a',
     '#7078d8 #f0f0ff #44489a #c8f07a', '#2a5ac0 #d0e0ff #1a3478 #ffa07a'],
]  # fmt: skip


def palettes():
    out = []
    for humeur in TEINTES:
        for t in humeur:
            a, b, c, accent = t.split()
            out += [rgb15(v) for v in Art(a, b, c, accent).pal]
    return out


# Mots dont le sens décide de l'humeur, en français et en anglais, sans accents. Les autres la tirent de leurs lettres.
LEXIQUE = [
    'RAISON REASON LOGIQUE LOGIC IDEE IDEA LIVRE BOOK SAVOIR THINK PENSEE MATHS CALCUL PREUVE PROOF VERITE TRUTH '
    'ECOLE SCHOOL SAGE WISE QUESTION CLAUDE CERVEAU BRAIN SCIENCE',
    'CHAOS BAZAR MESS ORAGE STORM FEU FIRE FOLIE CRAZY BOUM BOOM FETE PARTY TONNERRE THUNDER RIRE LAUGH BLAGUE JOKE '
    'VOLCAN VOLCANO TEMPETE DANSE DANCE',
    'REVE DREAM NUIT NIGHT LUNE MOON ETOILE STAR SOMMEIL SLEEP NUAGE CLOUD MAGIE MAGIC MER SEA OCEAN CIEL SKY FEE '
    'FAIRY ESPOIR HOPE SONGE',
    'SILENCE CHUT HUSH VIDE EMPTY NEIGE SNOW OMBRE SHADOW SECRET CALME CALM HIVER WINTER SEUL ALONE PIERRE STONE '
    'BRUME MIST FROID COLD PAIX PEACE',
    'AMOUR LOVE AMI FRIEND AMIE COEUR HEART MAMAN MUM MOM PAPA DAD FAMILLE FAMILY CALIN HUG MERCI THANKS BISOU KISS '
    'DOUX KIND MAISON HOME CHAT CAT CHIEN DOG',
    'MOT WORD VERBE VERB PAROLE VOIX VOICE CHANT SONG LETTRE LETTER POEME POEM ENCRE INK CONTE TALE BONJOUR HELLO '
    'SALUT ADIEU GOODBYE CRI SHOUT MUSIQUE MUSIC',
]
NOMS = ['Écho de raison', 'Écho de chaos', 'Écho de rêve', 'Écho de silence', 'Écho de coeur', 'Écho de verbe']
