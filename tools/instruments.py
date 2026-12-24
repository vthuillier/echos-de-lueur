"""Les instruments du jeu, fabriqués ici, sans aucun enregistrement.

Chaque instrument est une suite de courts échantillons de 8 bits, un par région du clavier. Un échantillon a une
attaque, puis une boucle parfaite : toutes ses fréquences sont des multiples de la longueur de la boucle, donc rien ne
claque quand elle recommence. L'extinction (piano, harpe...) n'est pas dans l'échantillon : c'est src/moteur/son.c qui
baisse le volume, ce qui garde le son net jusqu'au bout.

Une note est un numéro : 0 pour le do le plus grave (16,35 Hz), 12 par octave. Le la du diapason est le 57.
"""

import zlib

import numpy as np

HZ = 16777216 / 924  # cadence du mélangeur de la console : 304 échantillons par image
DO = 440 * 2 ** (-57 / 12)


def hertz(note):
    return DO * 2 ** (note / 12)


def alea(nom):
    return np.random.RandomState(zlib.crc32(nom.encode()) & 0xFFFFFFF)


def huit_bits(x, crete=122):
    x = x - np.mean(x)
    r = np.random.RandomState(1).rand(len(x)) - 0.5  # un grain infime évite le sifflement des arrondis
    return np.clip(np.round(x / max(1e-9, np.max(np.abs(x))) * crete + r * 0.7), -127, 127).astype(np.int8)


def filtre(x, bas=0, haut=1e9, raide=3):
    """Passe-bande par transformée de Fourier : bas et haut en hertz."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / HZ) + 1e-6
    return np.fft.irfft(X / (1 + (bas / f) ** (2 * raide)) / (1 + (f / haut) ** (2 * raide)), len(x))


def boucle_pour(note, duree):
    """Nombre entier de périodes, longueur de la boucle, et la vraie hauteur obtenue."""
    f = hertz(note)
    n = max(1, round(duree * f))
    L = round(n * HZ / f)
    return n, L, 12 * np.log2(n * HZ / L / DO)


def tenu(nom, note, partiels, attaque=0.08, duree=0.25, souffle=0.0, eclat=0.0, desaccord=()):
    """Son tenu : flûte, clarinette, cuivres... partiels(k, f) donne la force du k-ième harmonique.

    eclat : retard des harmoniques aigus à l'attaque. desaccord : décalages, en périodes par boucle, d'anches doublées.
    """
    n, L, vraie = boucle_pour(note, duree)
    A = int(attaque * HZ)
    t = np.arange(A + L)
    r = alea(nom + str(note))
    x = np.zeros(A + L)
    f0 = n * HZ / L
    for k in range(1, 40):
        f = k * f0
        a = partiels(k, f)
        if f > HZ * 0.47 or a < 1e-4:
            continue
        for d in desaccord or (0,):
            montee = np.minimum(1, t / max(1, A)) ** (1 + eclat * k) if eclat else 1
            x += a * montee * np.sin(2 * np.pi * (n * k + d * (1 + k // 3)) * t / L + r.rand() * 6.28)
    x /= np.max(np.abs(x)) + 1e-9
    if souffle:
        b = filtre(r.randn(L), f0 * 1.5, f0 * 7)
        b = np.tile(b / np.max(np.abs(b)), 2 + A // L)[-(A + L):]
        x = x + souffle * b * (1 + 3 * np.exp(-t / (0.03 * HZ)))
    x *= np.minimum(1, (t + 1) / (0.004 * HZ))
    return x, L, vraie


def nappe(nom, note, partiels, largeur, duree=0.9):
    """Son d'ensemble : cordes, choeur. Chaque harmonique devient une petite foule de fréquences voisines."""
    L = int(duree * HZ)
    f = np.fft.rfftfreq(L, 1 / HZ)
    S = np.zeros(len(f))
    f0 = hertz(note)
    for k in range(1, 60):
        c = k * f0
        if c > HZ * 0.47:
            break
        s = c * (2 ** (largeur / 1200) - 1) + 0.6
        S += partiels(k, c) * np.exp(-(((f - c) / s) ** 2) / 2) / np.sqrt(s)
    r = alea(nom + str(note))
    x = np.fft.irfft(S * np.exp(2j * np.pi * r.rand(len(f))), L)
    return x, L, note


def frappe(nom, note, partiels, attaque=0.3, duree=0.12, choc=0.0, choc_hz=2500, choc_s=0.012):
    """Corde pincée, lame ou marteau. partiels : liste de (rapport, force, extinction par seconde)."""
    n, L, vraie = boucle_pour(note, duree)
    A = int(attaque * HZ)
    t = np.arange(A + L)
    r = alea(nom + str(note))
    x, e = np.zeros(A + L), np.zeros(A + L)
    f0 = n * HZ / L
    reste = np.minimum(t, A) / HZ  # dans la boucle, plus rien ne bouge
    for rapport, a, d in partiels:
        m = round(n * rapport)
        if m < 1 or m * HZ / L > HZ * 0.47:
            continue
        g = a * np.exp(-d * reste)
        x += g * np.sin(2 * np.pi * m * t / L + (r.rand() * 0.8 if rapport > 1 else 0))
        e += g * g
    x /= np.sqrt(e) + 1e-9
    if choc:
        b = filtre(r.randn(A + L), choc_hz / 2, choc_hz * 2)
        x += choc * 3 * b / np.max(np.abs(b)) * np.exp(-t / (choc_s * HZ))
    x *= np.minimum(1, (t + 1) / (0.0012 * HZ))
    return x, L, vraie


def bosses(*b):
    """Résonances d'un corps ou d'une bouche : (hertz, largeur, force)."""
    return lambda f: sum(a * np.exp(-(((f - c) / w) ** 2)) for c, w, a in b)


CORPS_HAUTBOIS = bosses((1050, 420, 1), (2900, 700, 0.45), (400, 500, 0.35))
CORPS_COR = bosses((420, 420, 1), (1100, 700, 0.3))
CORPS_CORDES = bosses((500, 500, 1), (1500, 1100, 0.6), (3200, 1600, 0.35))
VOIX_A = bosses((720, 190, 1), (1200, 210, 0.6), (2650, 330, 0.25), (300, 300, 0.4))
VOIX_O = bosses((430, 130, 1), (800, 160, 0.45), (2600, 300, 0.1), (250, 200, 0.5))


def corde(b, vif, clair=1.0, max_k=22):
    """Partiels d'une corde pincée au point b (fraction de sa longueur)."""
    return [(k, abs(np.sin(np.pi * k * b)) / k**clair, vif * (0.5 + 0.35 * k)) for k in range(1, max_k)]


# nom : (fabrique, notes de base, attaque, chute, tenue, relâche, vibrato (force, vitesse, retard), écho)
#   attaque : images pour monter. chute : ce qu'il reste après chaque image, sur 256. tenue : niveau final, sur 255.
#   relâche : comme chute, une fois la note finie. écho : part envoyée dans la réverbération, sur 255.
I = {}


def instrument(nom, fabrique, bases, a=1, d=256, s=255, r=200, vib=(0, 0, 0), echo=70):
    zones = []
    for b in bases:
        x, L, vraie = fabrique(nom, b)
        zones.append((x, L, vraie))
    I[nom] = dict(zones=zones, bases=bases, a=a, d=d, s=s, r=r, vib=vib, echo=echo)


D3, D4, D5, D6 = 36, 48, 60, 72  # do de chaque octave

instrument('flute', lambda n, b: tenu(n, b, lambda k, f: [1, 0.42, 0.16, 0.06, 0.03, 0.015][k - 1] if k < 7 else 0, 0.06, 0.2, 0.05), (55, 67, 79), a=3, d=253, s=215, r=205, vib=(9, 11, 16), echo=95)  # fmt: skip
instrument('clarinette', lambda n, b: tenu(n, b, lambda k, f: (1 if k % 2 else 0.09) / k**1.15 / (1 + (f / 3200) ** 4), 0.05, 0.18, 0.015, 0.05), (43, 55, 67), a=3, d=254, s=220, r=190, vib=(4, 10, 22), echo=80)  # fmt: skip
instrument('hautbois', lambda n, b: tenu(n, b, lambda k, f: CORPS_HAUTBOIS(f) / k**0.3, 0.06, 0.18, 0.01, 0.06), (52, 64, 76), a=3, d=254, s=215, r=190, vib=(7, 12, 16), echo=90)  # fmt: skip
instrument('accordeon', lambda n, b: tenu(n, b, lambda k, f: (1 if k % 2 else 0.75) / k**0.8 / (1 + (f / 4200) ** 4), 0.05, 0.55, 0.004, 0.0, (-1, 1)), (43, 55, 67), a=3, d=254, s=225, r=170, vib=(0, 0, 0), echo=60)  # fmt: skip
instrument('cor', lambda n, b: tenu(n, b, lambda k, f: CORPS_COR(f) / k**0.5, 0.09, 0.2, 0.01, 0.16), (38, 50, 62), a=5, d=254, s=225, r=205, vib=(4, 9, 26), echo=110)  # fmt: skip
instrument('cuivres', lambda n, b: tenu(n, b, lambda k, f: 1 / k**0.55 / (1 + (f / 3600) ** 3), 0.07, 0.3, 0.008, 0.2, (0, 1)), (38, 50, 62), a=2, d=251, s=190, r=190, vib=(4, 10, 20), echo=80)  # fmt: skip
instrument('cordes', lambda n, b: nappe(n, b, lambda k, f: CORPS_CORDES(f) / k**0.35, 17), (36, 48, 60, 72), a=12, d=256, s=255, r=232, vib=(3, 10, 20), echo=120)  # fmt: skip
instrument('tremolo', lambda n, b: nappe(n, b, lambda k, f: CORPS_CORDES(f) / k**0.25, 34, 0.42), (36, 48, 60), a=2, d=250, s=170, r=200, vib=(0, 0, 0), echo=90)  # fmt: skip
instrument('choeur', lambda n, b: nappe(n, b, lambda k, f: VOIX_A(f), 15, 1.0), (43, 55, 67), a=14, d=256, s=255, r=236, vib=(5, 10, 14), echo=150)  # fmt: skip
instrument('murmure', lambda n, b: nappe(n, b, lambda k, f: VOIX_O(f), 12, 1.0), (43, 55, 67), a=18, d=256, s=255, r=240, vib=(4, 9, 14), echo=160)  # fmt: skip
instrument('verre', lambda n, b: tenu(n, b, lambda k, f: {1: 1, 2: 0.22, 3: 0.06, 4: 0.1}.get(k, 0), 0.02, 0.7, 0.012, 0.0, (-1, 0, 1)), (48, 60, 72), a=16, d=255, s=225, r=243, vib=(3, 7, 10), echo=170)  # fmt: skip
instrument('piano', lambda n, b: frappe(n, b, corde(0.12, 1.5 + b / 26, 1.25), 0.45, 0.16, 0.16, 900), (31, 43, 55, 67, 79), a=1, d=251, s=0, r=205, echo=85)  # fmt: skip
instrument('harpe', lambda n, b: frappe(n, b, corde(0.4, 1.8 + b / 22, 1.6), 0.35, 0.12, 0.08, 1500), (36, 48, 60, 72), a=1, d=250, s=0, r=240, echo=120)  # fmt: skip
instrument('guitare', lambda n, b: frappe(n, b, corde(0.18, 2.6 + b / 20, 1.1), 0.32, 0.12, 0.18, 2100), (33, 45, 57, 69), a=1, d=248, s=0, r=205, echo=70)  # fmt: skip
instrument('oud', lambda n, b: frappe(n, b, corde(0.09, 4 + b / 16, 0.75), 0.28, 0.12, 0.3, 2700), (33, 45, 57, 69), a=1, d=245, s=0, r=195, vib=(6, 13, 8), echo=80)  # fmt: skip
instrument('clavecin', lambda n, b: frappe(n, b, corde(0.07, 1.4 + b / 40, 0.5), 0.22, 0.12, 0.25, 3600), (38, 50, 62, 74), a=1, d=247, s=0, r=150, echo=85)  # fmt: skip
instrument('celesta', lambda n, b: frappe(n, b, [(1, 1, 0.6), (4, 0.42, 7), (10, 0.12, 22), (2, 0.05, 2)], 0.3, 0.1, 0.07, 3600), (60, 72, 84), a=1, d=250, s=0, r=238, echo=130)  # fmt: skip
instrument('boite', lambda n, b: frappe(n, b, [(1, 1, 1), (3, 0.16, 5), (6.3, 0.3, 11), (12.2, 0.14, 26)], 0.3, 0.14, 0.12, 4200), (60, 72, 84), a=1, d=249, s=0, r=242, echo=130)  # fmt: skip
instrument('cloche', lambda n, b: frappe(n, b, [(0.5, 0.5, 0.2), (1, 1, 0.8), (1.2, 0.55, 1.6), (1.5, 0.35, 2.5), (2, 0.6, 1.8), (2.52, 0.3, 4), (3.01, 0.3, 6), (4.1, 0.25, 9)], 0.5, 0.3, 0.08, 3000), (48, 60, 72), a=1, d=253, s=0, r=250, echo=170)  # fmt: skip
instrument('marimba', lambda n, b: frappe(n, b, [(1, 1, 1.5), (3.95, 0.5, 14), (9.4, 0.2, 40)], 0.16, 0.08, 0.2, 1300, 0.006), (43, 55, 67, 79), a=1, d=240, s=0, r=228, echo=70)  # fmt: skip
instrument('basse', lambda n, b: frappe(n, b, corde(0.22, 2.2 + b / 14, 1.5, 14), 0.3, 0.2, 0.1, 700), (24, 36), a=1, d=251, s=70, r=170, echo=20)  # fmt: skip
instrument('contrebasse', lambda n, b: frappe(n, b, corde(0.3, 4 + b / 10, 1.9, 10), 0.25, 0.2, 0.16, 420, 0.02), (24, 36), a=1, d=245, s=0, r=190, echo=30)  # fmt: skip
instrument('basson', lambda n, b: tenu(n, b, lambda k, f: bosses((440, 160, 1), (1180, 260, 0.35), (150, 120, 0.6))(f), 0.06, 0.25, 0.008, 0.05), (26, 38, 50), a=3, d=254, s=215, r=185, vib=(3, 10, 24), echo=60)  # fmt: skip
instrument('synthe', lambda n, b: tenu(n, b, lambda k, f: 1 / k / (1 + (f / 1500) ** 4), 0.02, 0.4, 0, 0, (-1, 1)), (24, 36, 48), a=1, d=250, s=150, r=170, echo=15)  # fmt: skip
instrument('carre', lambda n, b: tenu(n, b, lambda k, f: abs(np.sin(np.pi * k * 0.25)) / k, 0.01, 0.05), (48, 60, 72), a=1, d=249, s=120, r=180, vib=(6, 13, 12), echo=70)  # fmt: skip
instrument('dent', lambda n, b: tenu(n, b, lambda k, f: 1 / k**0.9 / (1 + (f / 5200) ** 4), 0.01, 0.4, 0, 0, (-2, 0, 2)), (43, 55, 67), a=1, d=252, s=185, r=190, vib=(7, 13, 14), echo=85)  # fmt: skip
instrument('voyelle', lambda n, b: tenu(n, b, lambda k, f: VOIX_A(f) + 0.35 * VOIX_O(f), 0.02, 0.09), (43, 55, 67), a=1, d=236, s=60, r=150, echo=15)  # fmt: skip
instrument('ronron', lambda n, b: tenu(n, b, lambda k, f: VOIX_O(f) + 0.3 / k, 0.03, 0.12, 0.05), (31, 43, 55), a=1, d=240, s=110, r=170, echo=30)  # fmt: skip


# ---- la batterie : chaque frappe est un échantillon entier, sans boucle
def balaye(f0, f1, chute, duree):
    t = np.arange(int(duree * HZ)) / HZ
    return np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * chute)) / HZ), t


def bruit(nom, duree):
    return alea(nom).randn(int(duree * HZ)), np.arange(int(duree * HZ)) / HZ


K = {}


def _batterie():
    x, t = balaye(150, 46, 32, 0.3)
    K['grosse'] = x * np.exp(-t * 11) + 0.25 * filtre(bruit('g', 0.3)[0], 1200, 4000) * np.exp(-t * 190)
    b, t = bruit('c', 0.2)
    x, _ = balaye(230, 175, 30, 0.2)
    K['claire'] = 0.55 * filtre(b, 900, 7000) * np.exp(-t * 21) + 0.7 * x * np.exp(-t * 26)
    K['balai'] = filtre(b, 2200, 8000) * np.exp(-t * 17) * np.minimum(1, t * 90)
    b, t = bruit('h', 0.06)
    K['charley'] = filtre(b, 6000, 9000, 4) * np.exp(-t * 85)
    b, t = bruit('ho', 0.28)
    K['ouvert'] = filtre(b, 5600, 9000, 4) * np.exp(-t * 13)
    b, t = bruit('cy', 1.0)
    K['cymbale'] = filtre(b, 3000, 9000, 2) * (np.exp(-t * 4.2) + 0.7 * np.exp(-t * 40))
    b, t = bruit('ma', 0.08)
    K['maracas'] = filtre(b, 4200, 9000, 3) * np.sin(np.minimum(1, t / 0.08) * np.pi) ** 2
    b, t = bruit('ta', 0.22)
    K['tambourin'] = filtre(b, 5200, 9000, 3) * (np.exp(-t * 26) + 0.4 * np.exp(-((t - 0.05) ** 2) * 9000))
    x, t = balaye(190, 92, 16, 0.32)
    K['tom'] = x * np.exp(-t * 11) + 0.12 * filtre(bruit('t', 0.32)[0], 500, 3000) * np.exp(-t * 70)
    x, t = balaye(118, 66, 12, 0.6)
    K['timbale'] = x * np.exp(-t * 5) + 0.1 * filtre(bruit('ti', 0.6)[0], 200, 1500) * np.exp(-t * 40)
    x, t = balaye(95, 52, 14, 0.5)
    K['taiko'] = np.tanh(1.8 * x * np.exp(-t * 7)) + 0.3 * filtre(bruit('tk', 0.5)[0], 300, 2500) * np.exp(-t * 60)
    x, t = balaye(140, 96, 25, 0.24)
    K['doum'] = x * np.exp(-t * 14)
    b, t = bruit('tek', 0.09)
    K['tek'] = filtre(b, 1500, 5200) * np.exp(-t * 75) + 0.5 * np.sin(2 * np.pi * 820 * t) * np.exp(-t * 80)
    t = np.arange(int(0.1 * HZ)) / HZ
    K['bois'] = (np.sin(2 * np.pi * 980 * t) + 0.5 * np.sin(2 * np.pi * 1530 * t)) * np.exp(-t * 62)
    K['tic'] = np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 130)
    t = np.arange(int(0.7 * HZ)) / HZ
    K['triangle'] = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((3100, 1), (4870, 0.7), (6630, 0.5), (7900, 0.3))) * np.exp(-t * 6)  # fmt: skip
    t = np.arange(int(0.5 * HZ)) / HZ
    K['enclume'] = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((1240, 1, 9), (1990, 0.8, 12), (2870, 0.8, 15), (4310, 0.6, 24), (6120, 0.4, 35))) + 0.5 * filtre(bruit('en', 0.5)[0], 3000, 9000) * np.exp(-t * 120)  # fmt: skip
    b, t = bruit('cl', 0.16)
    K['mains'] = filtre(b, 900, 3200) * (np.exp(-t * 45) + sum(np.exp(-(((t - d) * 420) ** 2)) for d in (0.0, 0.011, 0.024)))  # fmt: skip
    # --- matières pour les bruitages
    b, t = bruit('coup', 0.22)
    x, _ = balaye(210, 60, 28, 0.22)
    K['coup'] = np.tanh(1.6 * (x * np.exp(-t * 17) + 0.6 * filtre(b, 400, 3500) * np.exp(-t * 34)))
    b, t = bruit('fracas', 0.7)
    x, _ = balaye(130, 34, 9, 0.7)
    K['fracas'] = np.tanh(2 * (x * np.exp(-t * 6) + 0.8 * filtre(b, 120, 2600) * np.exp(-t * 7.5)))
    b, t = bruit('herbe', 0.09)
    K['herbe'] = filtre(b, 1800, 6500) * np.sin(np.minimum(1, t / 0.09) * np.pi) ** 1.5
    b, t = bruit('pas', 0.05)
    K['pas'] = filtre(b, 180, 1100) * np.exp(-t * 85)
    b, t = bruit('neige', 0.12)
    K['neige'] = filtre(b, 700, 3800) * np.sin(np.minimum(1, t / 0.12) * np.pi) * (0.4 + 0.6 * (alea('nn').rand(len(b)) > 0.6))  # fmt: skip
    b, t = bruit('sable', 0.1)
    K['sable'] = filtre(b, 2500, 7000) * np.sin(np.minimum(1, t / 0.1) * np.pi) ** 2
    b, t = bruit('plouf', 0.5)
    x, _ = balaye(900, 260, -3, 0.5)
    K['plouf'] = filtre(b, 500, 3800) * np.exp(-t * 12) + 0.5 * np.sin(2 * np.pi * (420 + 900 * t) * t) * np.exp(-((t - 0.13) ** 2) * 600)  # fmt: skip
    b, t = bruit('page', 0.26)
    K['page'] = filtre(b, 1500, 7500) * (np.sin(np.minimum(1, t / 0.26) * np.pi) ** 2) * (0.6 + 0.4 * np.sin(2 * np.pi * 34 * t))  # fmt: skip
    b, t = bruit('porte', 0.3)
    x, _ = balaye(150, 80, 14, 0.3)
    K['porte'] = x * np.exp(-t * 16) + 0.35 * filtre(b, 200, 1600) * (np.exp(-t * 45) + 0.8 * np.exp(-((t - 0.12) ** 2) * 5000))  # fmt: skip
    b, t = bruit('feu', 0.6)
    K['feu'] = filtre(b, 90, 1500) * np.minimum(1, t * 14) * np.exp(-t * 4.5)
    b, t = bruit('tonnerre', 1.6)
    K['tonnerre'] = np.tanh(3 * filtre(b, 28, 260, 2)) * (np.exp(-t * 2.4) + 0.8 * np.exp(-(((t - 0.5) * 6) ** 2))) + 0.4 * filtre(b, 800, 5000) * np.exp(-t * 26)  # fmt: skip
    b, t = bruit('piece', 0.35)
    K['piece'] = sum(np.sin(2 * np.pi * f * np.maximum(0, t - d)) * np.exp(-np.maximum(0, t - d) * 16) * (t > d) for f, d in ((2640, 0), (3960, 0), (3520, 0.07), (5280, 0.07)))  # fmt: skip


_batterie()


# ---- les ambiances : des boucles de quelques secondes, à demi-cadence
def _tourne(duree):
    n = int(duree * HZ / 2)
    return n, np.arange(n) / (HZ / 2), lambda b, h, nom: _bande(n, b, h, nom)


def _bande(n, bas, haut, nom):
    """Bruit filtré parfaitement périodique."""
    f = np.fft.rfftfreq(n, 2 / HZ)
    S = 1 / (1 + (bas / (f + 1e-6)) ** 6) / (1 + (f / haut) ** 6)
    x = np.fft.irfft(S * np.exp(2j * np.pi * alea(nom).rand(len(f))), n)
    return x / np.max(np.abs(x))


A = {}


def _ambiances():
    n, t, b = _tourne(4.2)
    T = n / (HZ / 2)
    u = 2 * np.pi * t / T
    houle = (0.5 + 0.5 * np.sin(u - 1)) ** 2
    A['mer'] = b(150, 900, 'm1') * (0.35 + houle) + b(900, 3600, 'm2') * houle**2 * 0.8
    A['vent'] = b(180, 420, 'v1') * (0.6 + 0.4 * np.sin(u)) + b(420, 900, 'v2') * (0.5 + 0.5 * np.sin(2 * u + 1)) ** 2 * 0.8  # fmt: skip
    n, t, b = _tourne(2.2)
    x = b(900, 4400, 'p1') * 0.55
    r = alea('gouttes')
    for _ in range(90):
        p, f = r.randint(0, n), 1200 + r.rand() * 2400
        k = np.arange(150)
        x[(p + k) % n] += 0.5 * r.rand() * np.sin(2 * np.pi * f * k / (HZ / 2)) * np.exp(-k / 26)
    A['pluie'] = x
    n, t, b = _tourne(3.0)
    x = b(3000, 4400, 'n0') * 0.05
    for f, d, m in ((4150, 0.0, 28), (3700, 0.31, 24), (4350, 0.62, 31)):  # trois grillons
        for q in np.arange(d, 3.0, 0.75):
            k = np.arange(int(0.34 * HZ / 2))
            s = np.sin(2 * np.pi * f * k / (HZ / 2)) * (0.5 + 0.5 * np.sin(2 * np.pi * m * k / (HZ / 2))) ** 2
            x[(int(q * HZ / 2) + k) % n] += 0.34 * s * np.sin(np.pi * k / len(k))
    A['nuit'] = x
    n, t, b = _tourne(5.0)
    x = b(400, 1500, 'o0') * 0.05
    r = alea('oiseaux')
    for q in (0.2, 0.55, 1.7, 2.6, 2.85, 3.1, 4.2):  # des oiseaux : de petits sifflets qui glissent
        f, g = 2100 + r.rand() * 1500, (r.rand() - 0.4) * 9000
        for j in range(r.randint(2, 5)):
            k = np.arange(int((0.06 + r.rand() * 0.05) * HZ / 2))
            s = k / (HZ / 2)
            x[(int((q + j * 0.13) * HZ / 2) + k) % n] += 0.3 * np.sin(2 * np.pi * (f * s + g * s * s)) * np.sin(np.pi * k / len(k)) ** 2  # fmt: skip
    A['oiseaux'] = x
    n, t, b = _tourne(4.0)
    x = b(60, 220, 'g0') * 0.25
    for q, f in ((0.3, 1500), (1.45, 1150), (2.3, 1820), (3.4, 1320)):  # des gouttes, et leur écho
        for e in range(4):
            k = np.arange(int(0.12 * HZ / 2))
            s = k / (HZ / 2)
            x[(int((q + e * 0.17) * HZ / 2) + k) % n] += 0.55 * 0.45**e * np.sin(2 * np.pi * (f + 700 * s) * s) * np.exp(-s * 45)  # fmt: skip
    A['grotte'] = x
    n, t, b = _tourne(2.6)
    x = b(40, 210, 'f0') * 0.8
    r = alea('braises')
    for _ in range(46):  # crépitements
        p = r.randint(0, n)
        k = np.arange(60)
        x[(p + k) % n] += (0.2 + 0.7 * r.rand() ** 3) * r.randn(60) * np.exp(-k / 9)
    A['feu'] = x
    n, t, b = _tourne(3.4)
    u = 2 * np.pi * t * round(3.4 * 55) / 3.4
    A['tour'] = 0.5 * np.sin(u) + 0.3 * np.sin(2 * u + 1) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 3.4)) + 0.25 * b(300, 700, 'tr') * (0.5 + 0.5 * np.sin(2 * np.pi * t * 2 / 3.4))  # fmt: skip


_ambiances()


def affine(x, boucle, k):
    """Le même son avec k fois plus d'échantillons.

    La console lit l'échantillon le plus proche, sans lisser : plus il y en a, moins elle se trompe. Le navigateur, lui,
    lisse entre deux échantillons et se contente de l'original.
    """
    if k == 1:
        return x
    marge = 32
    tour = x[-boucle:]
    y = np.concatenate([np.full(marge, x[0]) if boucle < len(x) else np.resize(tour[::-1], marge)[::-1], x, np.resize(tour, marge)])
    z = np.zeros(len(y) * k)
    z[::k] = y
    t = np.arange(-marge * k + 1, marge * k) / k
    return np.convolve(z, np.sinc(t) * np.kaiser(len(t), 7), 'same')[marge * k : (marge + len(x)) * k]


def tables():
    """Les lignes de C : échantillons, zones, instruments, batterie, ambiances."""
    L, octets = [], 0

    def son(nom, x, suite=0):
        nonlocal octets
        octets += len(x) + 1
        x = list(x) + [suite]  # un de plus : le lissage du navigateur lit la valeur suivante
        L.append(f'static const s8 {nom}[]={{{",".join(map(str, x))}}};')

    ins, zones = [], {}
    for console in (1, 0):
        L.append('#ifdef PETITE_CONSOLE' if console else '#else')
        Z = zones[console] = []
        for nom, i in I.items():
            for j, (x, boucle, vraie) in enumerate(i['zones']):
                k = min(4, 65535 // len(x)) if console else 1
                y = huit_bits(affine(x, boucle, k))
                son(f'ech_{nom}{j}', y, y[len(y) - boucle * k])
                haut = (i['bases'][j] + i['bases'][j + 1]) // 2 if j + 1 < len(i['bases']) else 127
                hauteur = round((vraie - 12 * np.log2(k)) * 64)
                Z.append('{ech_%s%d,%d,%d,%d,%d}' % (nom, j, len(y), boucle * k, hauteur, haut))
    L.append('#endif')
    debut = 0
    for i in I.values():
        ins.append('{%d,%d,%d,%d,%d,%d,%d,%d,%d}' % (debut, max(1, 255 // i['a']), min(255, i['d']), i['s'], i['r'], *i['vib'], i['echo']))  # fmt: skip
        debut += len(i['zones'])
    kit = []
    for nom, x in K.items():
        x = huit_bits(x * np.minimum(1, (len(x) - np.arange(len(x))) / 60))
        son('bat_' + nom, x)
        kit.append('{bat_%s,%d}' % (nom, len(x)))
    amb = []
    for nom, x in A.items():
        x = huit_bits(x)
        son('amb_' + nom, x, x[0])
        amb.append('{amb_%s,%d}' % (nom, len(x)))
    L.append(f'#ifdef PETITE_CONSOLE\nstatic const Zone ZONES[]={{{",".join(zones[1])}}};')
    L.append(f'#else\nstatic const Zone ZONES[]={{{",".join(zones[0])}}};\n#endif')
    L.append(f'static const Instrument INSTRUMENTS[]={{{",".join(ins)}}};')
    L.append(f'static const Frappe BATTERIE[]={{{",".join(kit)}}};')
    L.append(f'static const Frappe AMBIANCES[]={{{",".join(amb)}}};')
    L.append('enum{' + ','.join('INS_' + n.upper() for n in I) + '};')
    L.append('enum{' + ','.join('BAT_' + n.upper() for n in K) + '};')
    L.append('enum{' + ','.join('AMB_' + n.upper() for n in A) + ',NB_AMBIANCES};')
    puissances = ','.join(str(min(65535, round(32768 * 2 ** (k / 768)))) for k in range(768))
    L.append(f'static const u16 PUISSANCES[768]={{{puissances}}}; // 2^(k/768), pour passer d\'une hauteur à une vitesse')
    print(f'instruments {len(I)}, frappes {len(K)}, ambiances {len(A)} : {octets // 1024} Ko')
    return L


if __name__ == '__main__':
    tables()
