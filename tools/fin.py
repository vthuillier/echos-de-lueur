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
