"""Les six Premiers Mots : ce qui les annonce sur les cartes d'avant, et un sanctuaire pour chacun.

Les énigmes et les rencontres sont dans src/histoire/legendes.c. Les sanctuaires se suivent, dans l'ordre des
humeurs (MAP_SANCT0 à MAP_SANCT5) : le code et les médailles comptent dessus.
"""

import content as C
from content import M, ev


def pose(carte, x, y, npc):
    """Pose une pierre ou une chose sur une case libre d'une carte déjà dessinée, dehors comme dedans."""
    m = C.MAPS[carte]
    c = next(c for c in '1234567890' if c not in m['npc'])
    r = m['rows'][y]
    assert r[x] in '.,_', (carte, x, y, r[x])
    m['rows'][y] = r[:x] + c + r[x + 1 :]
    m['npc'] = {**m['npc'], c: npc}


# la stèle des six phrases, puis, pour chaque Mot, l'endroit où son énigme attend
pose('brumeval', 16, 8, ev('stele', 0, 'stele_mots'))
pose('bibli1', 17, 9, ev('table', 0, 'enigme_raison'))
pose('dunes', 19, 6, ev('toupie', 0, 'enigme_chaos'))
pose('marais', 24, 15, ev('berceau', 0, 'enigme_reve'))
pose('grotte', 4, 2, ev('masque', 0, 'enigme_silence'))
pose('soindre', 20, 5, ev('foyer', 0, 'enigme_coeur'))
pose('port', 21, 2, ev('conque', 0, 'enigme_verbe'))


def sanctuaire(n, nom, mot, mood, rows, style='', ground='.', song='memoire'):
    """Le premier personnage est le Mot lui-même ; 'D' marque la sortie, qui ramène d'où l'on vient."""
    M(f'sanct{n}', nom, mood, song, rows, npc={'1': ev('*' + mot, 0, 'premier_mot')}, style=style, ground=ground)


# un grand point d'interrogation tissé dans le sol : le Mot se tient à la place du point
sanctuaire(0, 'Observatoire du Pourquoi', 'Axiarque', 'tower', '''
wwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwww
wk______________kw
w_____rrrrrr_____w
w____rr____rr____w
w_j__rr____rr__j_w
w__________rr____w
w_________rr_____w
w________rr______w
w_j______rr____j_w
w________________w
w________1_______w
wk______________kw
w_______DD_______w
wwwwwwwwwwwwwwwwww''', style='tower', ground='_')

# une spirale de sable et d'eau, qu'on remonte jusqu'au centre
sanctuaire(1, 'Spirale du Et si', 'Tourmalice', 'sand', '''
TTTTTTTTTTTTTTTTTTTTTT
TT..::::::::::::::..TT
TT.::~~~~~~~~~~~~::.TT
TT.:~~::::::::::~~:.TT
TT.:~~:~~~~~~~~:~~:.TT
TT.:~~:~::::::~:~~:.TT
TT.:~~:~:.1..:~:~~:.TT
TT.:~~:~::::.:~:~~:.TT
TT.:~~:~~~~~::~:~~:.TT
TT.:~~::::::::~~~~:.TT
TT.::~~~~~::~~~~~::.TT
TT..:::::::::::::::.TT
TTTTTTTTTTDDTTTTTTTTTT''')

# un croissant d'eau autour d'un pré de fleurs, et des lampes qui ne s'éteignent pas
sanctuaire(2, "Bassin d'Imagine", 'Onirelle', 'marsh', '''
TTTTTTTTTTTTTTTTTTTT
TT......~~~~~~....TT
TT....~~~~~~~~~~..TT
TT...~~~~::::~~~~.TT
TT..~~~::,,,,::~~.TT
TT..~~::,!,,!,::~.TT
TT..~~:,,,1,,,,:..TT
TT..~~::,,,,,,::..TT
TT..~~~::,,,,::...TT
TT..!~~~::::::..!.TT
TT....~~~~::......TT
TT,,.....~::...,,,TT
TTTTTTTTTTDDTTTTTTTT''')

# une salle presque vide : quatre éclats, et rien à faire
sanctuaire(3, 'Salle du Silence', 'Mutombre', 'cave', '''
wwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwww
wwww__________wwww
ww______________ww
w________________w
w__k__________k__w
w_______1________w
w________________w
w__k__________k__w
w________________w
ww______________ww
wwww___DD_____wwww
wwwwwwwwwwwwwwwwww''', style='cave', ground='_')

# un coeur tracé dans la neige, entre les lampes
sanctuaire(4, 'Clairière du Reste', 'Cordialion', 'snow', '''
TTTTTTTTTTTTTTTTTTTT
TTTTT..........TTTTT
TTT...:::..:::...TTT
TT..::,,,::,,,::..TT
TT.!:,,,,,,,,,,:!.TT
TT..:,,,,1,,,,,:..TT
TT..::,,,,,,,,::..TT
TT...::,,,,,,::...TT
TT.!..::,,,,::..!.TT
TT.....::,,::.....TT
TT......::::......TT
TTT......::......TTT
TTTTTTTTTDDTTTTTTTTT''')

# une jetée qui s'enroule sur la mer, comme une onde autour d'une note
sanctuaire(5, "Jetée de l'Écoute", 'Logorque', 'dawn', '''
~~~~~~~~~~~~~~~~~~~~
~~~~____________~~~~
~~~__~~~~~~~~~~__~~~
~~__~~________~~__~~
~~_~~__~~~~~~__~~_~~
~~_~~_~~~~~~~~_~~_~~
~~_~~_~~~1~~~~_~~_~~
~~_~~_~~~_~~~__~~_~~
~~_~~__~~_~~~_~~__~~
~~__~~_____~__~~_~~~
~~~__~~~~~___~~__~~~
~~~~_____________~~~
~~~~~~~~~__~~~~~~~~~
~~~~~~~~~DD~~~~~~~~~''', ground='_')
