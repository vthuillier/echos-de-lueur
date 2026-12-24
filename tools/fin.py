"""La fin : la grève où tout le monde attend, ses habitants, et les deux musiques de la dernière nuit.

La scène elle-même est dans src/histoire/finale.c.
"""

import content as C
from content import M, voix, ev

# Les objets ramassés dans les villes gardent leur numéro : les sauvegardes en dépendent.
C.FLAGS2 += ['O_MOULIN_7', 'O_FILON_5', 'O_GALERIE_5', 'O_GALERIE_6', 'O_OASIS_6', 'FETE']

M(
    'greve',
    'Grève des Lanternes',
    'dawn',
    'lanternes',
    '''
TTTTTTTTTTT^^TTTTTTTTTTT
TTT........::........TTT
TT.!.,.....::.....,.!.TT
TT....2....::....3....TT
TT.........::.........TT
TT.4...!...::...!...5.TT
TT......::::::::......TT
TT.,.6..::____::..7.,.TT
TT......::____::......TT
TT.!....::____::....!.TT
TT..8...::_@__::...9..TT
TT......::____::......TT
_______________________T
~~~_~~~~~~____~~~~~_~~~~
~~~_~~~~~~____~~~~~_~~~~
~~~0~~~~~!____!~~~~_~~~~
~~~~~~~~~~_1__~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~''',
    npc={
        '1': ev('colombe', 1, 'fete'),
        '2': voix('noe', 0, ('', "NOÉ|Je savais, pour la surprise ! Je n'ai rien dit pendant onze jours. Onze ! C'est le plus dur que j'aie jamais fait. Plus dur que toi en duel.")),
        '3': voix('isidore', 0, ('', "ISIDORE|J'avais préparé un discours. Trente pages. Puis je me suis demandé ce que tu avais envie d'entendre. Alors voilà : bravo, @. Et merci.")),
        '4': voix('verane', 3, ('', "VÉRANE|Je vais être honnête : quand je t'ai vu arriver à Franchecombe, je t'ai donné trois jours. Je me suis trompée. J'adore quand ça m'arrive.")),
        '5': voix('baptiste', 2, ('', "BAPTISTE|J'ai apporté des couvertures, de la soupe et des gants. Vesper dit que j'en fais trop. Elle a raison. Elle a déjà mis les gants.")),
        '6': voix('vesper', 3, ('', "VESPER|Autrefois, j'aurais voulu que tout le monde soit d'accord sur la couleur des lanternes. Regarde ça. Il y en a même une verte à pois. C'est affreux. C'est très beau.")),
        '7': voix('celeste', 2, ('', "CÉLESTE|Le choeur est sur le ponton. On n'a pas répété la fin : on s'est dit qu'on l'écouterait, et qu'on la trouverait ensemble.")),
        '8': voix('papa', 3, ('', "PAPA|Tu te souviens du matin de ton départ ? Je t'ai dit de prendre un pull. Tu l'as pris ? Non ? Je m'en doutais. J'en ai apporté un.")),
        '9': voix('plume', 2, ('', "PLUME|Avant, je ne savais plus mon nom. Ce soir, quarante personnes l'ont crié à travers la plage pour me passer le pain. J'ai fait semblant de ne pas entendre, pour qu'ils recommencent.")),
        '0': voix('ambre', 0, ('', "AMBRE|Quarante barques, toutes rentrées. Je les ai comptées en arrivant. Je les compterai toujours, je crois. Mais maintenant, je dis bonsoir à chacune.")),
    },
    links={'^': ('brumeval', '^', 'FIN3', "CLAUDE|Pas maintenant, @. Ils sont tous là, et Colombe t'attend au bout du ponton.")},
)  # fmt: skip

C.CHAPTERS.append(('La Nuit des Lanternes', 'greve', 'FETE', "Tout le monde est là. Il ne manquait que toi."))


def arpege(accords, motif):
    """Un accompagnement écrit en accords : chaque lettre du motif désigne une note de l'accord."""
    return 'o4 ' + ' '.join(''.join(notes.split()['abcd'.index(n)] for n in motif) for notes in accords)


# Quatre notes par accord, de durée 2, dans l'octave 4 ; > et < se referment dans la note.
DO, SOL, LAM, FA = 'c2 e2 g2 >c2<', '<b2> d2 g2 b2', '<a2> c2 e2 a2', 'c2 f2 a2 >c2<'
MIM, REM = '<b2> e2 g2 b2', 'd2 f2 a2 >d2<'
NUIT = [LAM, FA, DO, SOL, LAM, FA, SOL, DO, DO, FA, DO, SOL, LAM, FA, SOL, LAM]
MARCHE = [DO, SOL, LAM, FA, DO, FA, SOL, DO, LAM, MIM, FA, DO, REM, LAM, FA, SOL]
MARCHE += [DO, DO, REM, SOL, DO, FA, SOL, DO, FA, DO, FA, SOL, DO, FA, SOL, DO]
BASSE = {DO: 'c', SOL: '<g', LAM: '<a', FA: '<f', MIM: '<e', REM: 'd'}


def basse(accords, rythme):
    return 'o3 ' + ' '.join(''.join(BASSE[a] + str(n) + '>' * BASSE[a].count('<') for n in rythme) for a in accords)


C.SONGS.update(
    {
        'lanternes': (
            9,
            'o5 e8 a8 a6 g2 f8 g8 e8 d12 r4 e8 a8 >c8 <a8 b6 a2 g8 g12 r4 '
            '>c8 <g8 a8 f8 g6 f2 e8 d8 g8 e8 a8 >c8 <a8 b8 >d8 <a16',
            arpege(NUIT, 'abcdcbcb'),
            basse(NUIT, [16]),
            'r16',
        ),
        'fin': (
            7,
            'o5 e4 g4 >c6 <b2 b4 a2g2 d8 c4 e4 a6 g2 a4 g2f2 c8 '
            'e4 g4 >c4 d2e2 c4 <a4 f4 a2>c2 <b4 g4 d4 g2b2 >c12 <g4 '
            'a4 a2b2 >c4 <b2a2 g4 e4 b8 a4 f2g2 a4 >c2<a2 g12 e4 '
            'f4 f2g2 a4 d4 e4 a4 >c4 <b2a2 a4 >c4 f4 e2d2 d8 <b4 g4 '
            'g4 e2g2 a6 g2 e4 c2d2 e8 f4 d2f2 a4 g2f2 e2d2 c4 d8 '
            'g4 e2g2 >c6 <b2 a4 f2a2 g8 a2g2 f2e2 d2e2 f2d2 c12 r4 '
            'a4 >c4 f6 e2 e4 d2c2 <g8 a4 >c4 e4 d2c2 d12 <g4 '
            '>c4 <b2a2 g4 e4 f2a2 >c2f2 e4 d4 d4 c2<b2 >d8 c16',
            arpege(MARCHE, 'acbcdcbc'),
            basse(MARCHE, [6, 2, 4, 4]),
            'k4 h2h2 s4 h2h2',
        ),
    }
)
