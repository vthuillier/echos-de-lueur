"""Ce qu'on trouve ou qu'on croise en plus, le long de la route : les brouillons de Noé, les pages blanches, Lila.

Les scènes sont dans src/histoire/trouvailles.c et src/annexe/question.c.
"""

import content as C
from content import M, ev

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

# ---------------------------------------------------------------- la Tour sans fin (src/annexe/tour.c)
# Un escalier qui descend du hall de la Tour Miroir, fermé tant que l'acte I n'est pas fini. Carte ajoutée en
# dernier : les sauvegardes retiennent les numéros.
M(
    'sansfin',
    'Vestibule sans fin',
    'tower',
    'cave',
    '''
wwwwwwwwwwwwwww
wwwwwwwwwwwwwww
wwwwww_^_wwwwww
wwwwwww1wwwwwww
w__s__w_w__s__w
w_____________w
w_!___rrr___!_w
w__2__rrr_____w
w_____rrr_____w
w_s___rrr___s_w
w______>______w
wwwwwwwwwwwwwww''',
    npc={'1': ev('dame', 0, 'tour_gardienne'), '2': ev('statue', 0, 'tour_stele')},
    links={'>': ('tour1', '<')},
    style='tower',
    ground='_',
)
_t = C.MAPS['tour1']
assert _t['rows'][7][1] == '_'
_t['rows'][7] = _t['rows'][7][:1] + '<' + _t['rows'][7][2:]
_t['links'] = {
    **_t['links'],
    '<': (
        'sansfin',
        '>',
        'FIN',
        "REFLET|Cet escalier-là ? Il ne descend nulle part... pour l'instant. Reviens quand le Grand Phare brillera.",
    ),
}
