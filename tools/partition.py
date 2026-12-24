"""De quoi écrire la musique : des accords, une mélodie, et des façons de les accompagner.

Un morceau est une suite de parties. Une partie a une suite d'accords ("C . | Am F | G7 .") ; on pose dessus un chant
écrit note par note, puis des accompagnements qui se déduisent des accords. Tout devient une liste de notes, que
src/moteur/son.c joue.

    m = Morceau('moulin', tempo=8, mesure=12)      # tempo : images par double-croche ; mesure : en doubles-croches
    flute = m.piste('flute', 90)
    a = m.partie('G | D/F# | Em | C')
    a.chant(flute, 'o5 d4 g4 b4 | a8 f+4 | g4 b4 >e4 | c12')
    a.arpege(harpe, '0-2-1-')

Le chant : une lettre par note (c d e f g a b, + et - pour dièse et bémol), sa durée en doubles-croches, r pour un
silence, < et > pour changer d'octave, oN pour la fixer, ! devant une note accentuée. Les barres | sont vérifiées.
"""

import random

import instruments

INS = list(instruments.I)
BAT = list(instruments.K)
LETTRES = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
ACCORDS = {
    '': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'maj7': (0, 4, 7, 11), 'm7': (0, 3, 7, 10),
    'm9': (0, 3, 7, 10, 14), 'add9': (0, 4, 7, 14), 'sus4': (0, 5, 7), 'sus2': (0, 2, 7), '7sus4': (0, 5, 7, 10),
    'dim': (0, 3, 6), 'm7b5': (0, 3, 6, 10), '6': (0, 4, 7, 9), 'm6': (0, 3, 7, 9), '5': (0, 7), 'aug': (0, 4, 8),
    '9': (0, 4, 7, 10, 14), 'dim7': (0, 3, 6, 9),
}  # fmt: skip
TIC = 6  # tics par double-croche
MORCEAUX = {}


def hauteur(s):
    n = LETTRES[s[0].lower()]
    return (n + s.count('#') - s[1:].count('b')) % 12


class Accord:
    def __init__(self, texte):
        corps, _, basse = texte.partition('/')
        i = 2 if corps[1:2] in ('#', 'b') and corps[1:2] else 1
        self.racine = hauteur(corps[:i])
        self.notes = [(self.racine + n) % 12 for n in ACCORDS[corps[i:]]]
        self.basse = hauteur(basse) if basse else self.racine
        self.texte = texte

    def echelle(self, bas, nombre):
        """Les notes de l'accord en montant depuis bas."""
        r, n = [], bas
        while len(r) < nombre:
            if n % 12 in self.notes[:4]:
                r.append(n)
            n += 1
        return r


class Partie:
    def __init__(self, m, accords):
        self.m, self.debut = m, m.fin
        self.suite = []  # (début, durée, accord), en doubles-croches depuis le début de la partie
        t, dernier = 0, m.dernier
        for mesure in accords.split('|'):
            mots = mesure.split()
            for mot in mots:
                d = m.mesure // len(mots)
                if mot != '.':
                    dernier = Accord(mot)
                    self.suite.append([t, d, dernier])
                elif self.suite:
                    self.suite[-1][1] += d
                else:
                    self.suite.append([t, d, dernier])
                t += d
        self.longueur, m.dernier = t, dernier
        m.fin += t
        self.airs = {}

    def accord(self, t):
        for d, l, a in self.suite:
            if d <= t < d + l:
                return a, d, l
        return self.suite[-1][2], self.suite[-1][0], self.suite[-1][1]

    def note(self, p, t, n, d, force=100):
        if 0 < d and 0 <= n < 108:
            self.m.notes.append((round((self.debut + t) * TIC), p, int(n), max(1, round(d * TIC)), max(1, min(127, int(force)))))  # fmt: skip

    def chant(self, p, texte, octave=0, force=100, retard=0, muet=False):
        """Joue une mélodie écrite. Elle est retenue, pour que double() et echo() puissent la suivre."""
        air, t, o, i, debut = [], 0, 4, 0, 0
        accent = False
        texte += '|'
        while i < len(texte):
            c = texte[i]
            i += 1
            if c in ' \n':
                continue
            if c == '|':
                assert t - debut == self.m.mesure or t == debut, (self.m.nom, texte[max(0, i - 40) : i], t - debut)
                debut = t
                continue
            if c in '<>':
                o += 1 if c == '>' else -1
                continue
            if c == '!':
                accent = True
                continue
            alt = 0
            while texte[i] in '+-':
                alt += 1 if texte[i] == '+' else -1
                i += 1
            nombre = ''
            while texte[i].isdigit():
                nombre += texte[i]
                i += 1
            if c == 'o':
                o = int(nombre)
                continue
            d = int(nombre)
            if c == 'r':
                t += d
                continue
            air.append((t, LETTRES[c] + alt + 12 * o, d, accent))
            accent = False
            t += d
        assert t <= self.longueur, (self.m.nom, 'chant trop long', t, self.longueur)
        self.air = air
        if not muet:
            for t, n, d, accent in air:
                temps = 8 if t % 8 == 0 else 3 if t % 4 == 0 else -4
                self.note(p, t + retard, n + 12 * octave, d * 0.96, force + temps + (14 if accent else 0) + self.m.alea.randint(-3, 3))  # fmt: skip
        return self

    def double(self, p, ecart=3, octave=0, force=82, a_partir=0):
        """Une seconde voix sous le chant : la note de l'accord la plus proche, à au moins ecart demi-tons dessous."""
        for t, n, d, _ in self.air:
            if t < a_partir:
                continue
            a = self.accord(t)[0]
            k = n - ecart
            while k % 12 not in a.notes:
                k -= 1
            self.note(p, t, k + 12 * octave, d * 0.96, force)
        return self

    def echo(self, p, retard=3, force=45, octave=0):
        """Le chant, répété un peu plus tard et moins fort."""
        for t, n, d, _ in self.air:
            if t + retard < self.longueur:
                self.note(p, t + retard, n + 12 * octave, min(d, 4) * 0.9, force)
        return self

    def arpege(self, p, motif, bas=48, dure=0, force=88):
        """Les notes de l'accord une par une. Le motif a un signe par double-croche : 0 la plus grave, 1 la suivante...

        - tient la note, . se tait. dure : longueur imposée, pour laisser vibrer une harpe.
        """
        motif = motif.replace(' ', '')
        for t in range(self.longueur):
            c = motif[t % len(motif)]
            if c in '-.':
                continue
            a, da, la = self.accord(t)
            d = 1
            while t + d < self.longueur and motif[(t + d) % len(motif)] == '-':
                d += 1
            if dure:
                d = min(dure, da + la - t)
            n = a.echelle(bas, 10)[int(c)]
            self.note(p, t, n, d, force + (8 if t % self.m.mesure == 0 else 0 if t % 4 == 0 else -9) + self.m.alea.randint(-4, 4))  # fmt: skip
        return self

    def nappe(self, p, bas=50, voix=3, force=84, coupe=0):
        """L'accord tenu. Chaque voix bouge le moins possible d'un accord à l'autre."""
        avant = self.m.nappes.get(p)
        for t, d, a in self.suite:
            choix = []
            for depart in range(bas - 5, bas + 8):
                e = a.echelle(depart, voix)
                centre = sum(e) / voix - bas - 4 * (voix - 1) / 2
                cout = abs(centre) * 0.6 + (sum(abs(x - y) for x, y in zip(e, avant)) if avant else 0)
                choix.append((cout, e))
            avant = min(choix)[1]
            while d > 0:  # une note ne dépasse pas deux mesures
                l = min(d, 32)
                for n in avant:
                    self.note(p, t, n, l - coupe, force)
                t += l
                d -= l
        self.m.nappes[p] = avant
        return self

    def plaque(self, p, motif, bas=50, voix=3, force=84, dure=0):
        """L'accord frappé en rythme : x normal, X fort, o doux, - tient, . se tait."""
        motif = motif.replace(' ', '')
        for t in range(self.longueur):
            c = motif[t % len(motif)]
            if c in '-.':
                continue
            a, da, la = self.accord(t)
            d = 1
            while t + d < self.longueur and motif[(t + d) % len(motif)] == '-':
                d += 1
            for n in a.echelle(bas, voix):
                self.note(p, t, n, dure or d * 0.9, force + {'X': 18, 'x': 0, 'o': -24}[c])
        return self

    def basse(self, p, motif='R-------', bas=24, force=98):
        """R la basse de l'accord, 8 son octave, 5 et 3 la quinte et la tierce, 7 la septième, a l'approche du suivant."""
        motif = motif.replace(' ', '')
        for t in range(self.longueur):
            c = motif[t % len(motif)]
            if c in '-.':
                continue
            a, da, la = self.accord(t)
            d = 1
            while t + d < self.longueur and motif[(t + d) % len(motif)] == '-':
                d += 1
            r = bas + (a.basse - bas) % 12
            tierce = 3 if (a.racine + 3) % 12 in a.notes else 5 if (a.racine + 5) % 12 in a.notes else 4
            quinte = 6 if (a.racine + 6) % 12 in a.notes else 7
            if a.basse != a.racine:
                tierce, quinte = 12, 12
            if c == 'a':
                suivant = self.accord(min(t + d, self.longueur - 1))[0]
                n = bas + (suivant.basse - bas) % 12 - 1
            else:
                n = r + {'R': 0, '8': 12, '5': quinte, '3': tierce, '7': 10, '4': 5, '2': 2}[c]
            self.note(p, t, n, d * 0.95, force + (6 if t % self.m.mesure == 0 else 0))
        return self

    def batterie(self, p, texte, force=100):
        """Une ligne par instrument, séparées par des points-virgules : 'grosse x...x... ; claire ....x...'."""
        for ligne in texte.split(';'):
            nom, motif = ligne.strip().split(' ', 1)
            motif = motif.replace(' ', '')
            k = BAT.index(nom)
            for t in range(self.longueur):
                c = motif[t % len(motif)]
                if c != '.':
                    self.note(p, t, k, 1, force + {'X': 20, 'x': 0, 'o': -34, 'i': -56}[c] + self.m.alea.randint(-4, 4))
        return self

    def coup(self, p, nom, t=0, force=100):
        """Une seule frappe, à un endroit de la partie."""
        self.note(p, t, BAT.index(nom), 1, force)
        return self


class Morceau:
    def __init__(self, nom, tempo=8, mesure=16, salle=80, se_reprend=1):
        self.nom, self.tempo, self.mesure, self.salle, self.se_reprend = nom, tempo, mesure, salle, se_reprend
        self.pistes, self.notes, self.nappes, self.parties = [], [], {}, []
        self.fin, self.boucle, self.dernier = 0, 0, None
        self.alea = random.Random(nom)
        MORCEAUX[nom] = self

    def piste(self, instrument, volume=90, place=64, quand=0):
        """place : 0 à gauche, 127 à droite. quand : 1 le jour seulement, 2 la nuit seulement."""
        i = 255 if instrument == 'batterie' else INS.index(instrument)
        self.pistes.append((i, volume, place, quand))
        return len(self.pistes) - 1

    def partie(self, accords):
        p = Partie(self, accords)
        self.parties.append(p)
        return p

    def ici(self):
        """Le morceau, arrivé à la fin, reprendra d'ici."""
        self.boucle = self.fin
        return self

    def octets(self):
        """Les évènements : piste, note, durée, force, attente avant le suivant. 254 : rien, 255 : retour à la boucle."""
        o, retour, avant = [], None, 0
        fin = self.fin * TIC

        def attend(d):
            while d > 0:
                if o and o[-1] == 0:
                    o[-1] = min(d, 255)
                    d -= o[-1]
                else:
                    o.extend((254, 0, 0, 0, 0))

        for t, p, n, d, f in sorted(self.notes, key=lambda e: (e[0], e[1], e[2])):
            if t >= fin:
                continue
            if retour is None and t >= self.boucle * TIC:
                attend(self.boucle * TIC - avant)
                avant = self.boucle * TIC
                retour = len(o)
                if t > avant:
                    o.extend((254, 0, 0, 0, 0))
            if t > avant:
                attend(t - avant)
                avant = t
            o += [p, n, min(d, 255), f, 0]
        attend(fin - avant)
        return o + [255], retour or 0

    def verifie(self):
        """Les notes tenues du chant qui frottent contre l'accord : à relire, pas forcément fausses."""
        r = []
        for k, p in enumerate(self.parties):
            for t, n, d, _ in getattr(p, 'air', []):
                a = p.accord(t)[0]
                if d >= 4 and t % 4 == 0 and n % 12 not in a.notes:
                    ecarts = {(n - x) % 12 for x in a.notes}
                    if 1 in ecarts or 11 in ecarts or 6 in ecarts:
                        r.append(f'partie {k} mesure {t // self.mesure + 1} : note {n % 12} sur {a.texte}')
        return r


def tables(noms, volumes={}):
    """Les lignes de C pour les morceaux, dans l'ordre donné."""
    L, total = [], 0
    for nom in noms:
        m = MORCEAUX[nom]
        o, retour = m.octets()
        total += len(o)
        L.append(f'static const u8 mus_{nom}[]={{{",".join(map(str, o))}}};')
        L.append(f'static const Piste pis_{nom}[]={{{",".join("{%d,%d,%d,%d}" % p for p in m.pistes)}}};')
    L.append(
        'static const Morceau MORCEAUX[]={'
        + ','.join(
            '{mus_%s,pis_%s,%d,%d,%d,%d,%d,%d}' % (n, n, MORCEAUX[n].octets()[1], -(-TIC * 65536 // MORCEAUX[n].tempo),
                                              round(MORCEAUX[n].tempo * 256 / TIC), MORCEAUX[n].salle, MORCEAUX[n].se_reprend,
                                              volumes.get(n, 128))
            for n in noms
        )
        + '};'
    )  # fmt: skip
    print(f'musiques {len(noms)}, {total // 1024} Ko, {sum(m.fin * m.tempo for m in MORCEAUX.values()) // 3600} minutes')
    return L
