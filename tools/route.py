"""Ce qu'on trouve ou qu'on croise en plus, le long de la route : les brouillons de Noé, les pages blanches, Lila.

Les scènes sont dans src/histoire/trouvailles.c et src/annexe/question.c.
"""

import content as C
from content import ev

# Les cinq premiers finissent les 128 drapeaux d'origine ; ceux qui doivent se suivre viennent après.
C.FLAGS2 += ['LILA', 'LILA2', 'LN_RENDU', 'LN_DIT', 'PB_LU']
C.FLAGS2 += ['LN1', 'LN2', 'LN3', 'LN4', 'PB1', 'PB2', 'PB3', 'PB4', 'PB5']


def pose(carte, x, y, npc):
    """Ajoute quelqu'un ou quelque chose sur une case libre d'une carte déjà dessinée."""
    m = C.MAPS[carte]
    c = next(c for c in '1234567890' if c not in m['npc'])
    r = m['rows'][y]
    assert r[x] in '.,', (carte, x, y, r[x])
    m['rows'][y] = r[:x] + c + r[x + 1 :]
    m['npc'] = {**m['npc'], c: npc}


for k, (carte, x, y) in enumerate((('bois', 3, 9), ('digue', 22, 9), ('filon', 9, 14), ('crete', 17, 15))):
    pose(carte, x, y, ev('feuille', 0, 'brouillon', hide=f'LN{k + 1}'))
for k, (carte, x, y) in enumerate((('brumeval', 12, 18), ('port', 19, 2), ('franche', 17, 13), ('soindre', 18, 13), ('choeur', 20, 18))):
    pose(carte, x, y, ev('feuille', 0, 'page_blanche', hide=f'PB{k + 1}'))
pose('brumeval', 20, 14, ev('lila', 0, 'lila'))
# le pêcheur du quai : il donne la canne (src/annexe/peche.c)
pose('port', 19, 6, ev('pecheur', 3, 'pecheur', show='L1'))
