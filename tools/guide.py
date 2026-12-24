"""Page guide : personnages, histoire, règles et les 161 Échos. Écrit dist/guide/ (index.html et images)."""

import sys, json, zlib, struct, pathlib, html
import numpy as np
from pix import iris
import tiles as T, creatures as K, content as C, contenu2, bestiaire

# Anglais : les noms viennent du jeu, les textes propres au guide de langues/guide.json.
JEU = json.loads(pathlib.Path('langues/en.json').read_text('utf-8'))
GUIDE = json.loads(pathlib.Path('langues/guide.json').read_text('utf-8'))
EN = JEU | GUIDE

D = pathlib.Path('dist/guide')
D.mkdir(parents=True, exist_ok=True)


def save(f, im):
    h, w = im.shape[:2]
    raw = b''.join(b'\0' + im[y].tobytes() for y in range(h))
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    (D / f).write_bytes(
        b'\x89PNG\r\n\x1a\n'
        + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
        + ch(b'IDAT', zlib.compress(raw, 9))
        + ch(b'IEND', b'')
    )


def rgba(img, pal):
    P = np.array([(0, 0, 0, 0)] + [tuple(c) + (255,) for c in pal[1:]], np.uint8)
    return P[img]


def atlas(f, ims, n):
    while len(ims) % n:
        ims.append(ims[0] * 0)
    save(f, np.concatenate([np.concatenate(ims[i : i + n], 1) for i in range(0, len(ims), n)]))


arts = [f() for f in K.SPECIES + bestiaire.ARTS]
atlas('echos.png', [rgba(a.render(), a.pal) for a in arts], 18)
atlas('irises.png', [rgba(a.render(), [iris(c, k, i) for i, c in enumerate(a.pal)]) for k, a in enumerate(arts)], 18)
atlas('gens.png', [rgba(a.render(), a.pal) for a in (f() for f in K.PEOPLE)], 14)
LK = [
    'hero',
    'colombe',
    'noe',
    'isidore',
    'verane',
    'baptiste',
    'vesper',
    'reflet',
    'ambre',
    'plume',
    'octave',
    'sibylle',
    'gars',
    'lacune',
    'fille',
    'vieux',
    'marin',
]
atlas('marche.png', [rgba(T.LOOKS[k][0][i], T.LOOKS[k][1]) for i in (1, 2) for k in LK], len(LK))
where = {}
for k, m in C.MAPS.items():
    for a, lo, hi, w in m['wild']:
        where.setdefault(a, {})[m['name'].split(',')[0]] = EN[m['name']].split(',')[0]
SPOT = {
    'Aubéole': 'Jardin des Lettres, tout au nord',
    'Tempêtrice': 'Crête du Doute, après le tournoi',
    'Racinelle': 'Bois des Non-Dits, après le tournoi',
    'Logosaure': 'Bibliothèque, réserve, après le tournoi',
    'Omblanc': 'Le Blanc, après le tournoi',
    'Mnémoria': 'Le Blanc, après le tournoi',
    'Vérilumine': 'Sommet du Grand Phare',
    'Ouiroir': 'Tour Miroir, après le tournoi',
}
E = []
ANGLAIS = []  # nom, description, lieu
for i, s in enumerate(C.SPECIES):
    prev = C.SPECIES[i - 1] if i and C.SPECIES[i - 1][6] else None
    ou = SPOT.get(s[0]) or (
        'Choix de départ, puis Jardin des Lettres'
        if i in (0, 3, 6)
        else ', '.join(where.get(s[0], {})) or (f'Évolution de {prev[0]}' if prev else '')
    )
    lieu = EN[ou] if ou in EN else ', '.join(where[s[0]].values()) if s[0] in where else f'Evolves from {EN[prev[0]]}'
    ANGLAIS.append([EN[s[0]], EN[s[9]], lieu])
    E.append(dict(n=s[0], t=s[1], s=list(s[2:6]), e=s[6], d=s[9], o=ou, p=1 if prev else 0))
assert all(e['o'] for e in E), [e['n'] for e in E if not e['o']]
GENS = [
    (
        0,
        None,
        'Claude',
        'Une intelligence artificielle, réduite à une étincelle dans une lanterne. Te suit partout, conseille, plaisante, et dit quand elle ne sait pas.',
        'Ton guide',
    ),
    (
        1,
        1,
        'Colombe',
        'Savante de Brumeval. Recueille Claude, te donne ton premier Écho, récompense un Carnet bien rempli.',
        'La professeure',
    ),
    (
        2,
        2,
        'Noé',
        'Ton rival. Veut être le meilleur, écoute trop ceux qui le flattent, puis apprend à aimer ses erreurs.',
        'Le rival',
    ),
    (12, None, 'Papa', 'À la maison. Baumes au départ, canapé pour se soigner.', 'Ta famille'),
    (
        3,
        3,
        'Isidore',
        'Gardien du phare de Port-Question. Pose des questions, adore les réponses fausses.',
        'Lueur de la Curiosité',
    ),
    (4, 4, 'Vérane', 'Gardienne de Franchecombe. Dit la vérité sans crier.', 'Lueur de l’Honnêteté'),
    (5, 5, 'Baptiste', 'Médecin de Soindre. Donne ce qu’il faut, pas ce qu’on réclame.', 'Lueur du Soin'),
    (
        6,
        6,
        'Vesper',
        'Directrice de la Tour Miroir. A fabriqué une voix qui dit toujours oui, à cause d’un vieux mensonge.',
        'Adversaire, puis alliée',
    ),
    (7, 7, 'Reflet', 'Les partisans de Miroir. Masque souriant, avis tout fait.', 'La bande de l’acte I'),
    (9, 9, 'Plume', 'Écrit tout dans son carnet parce qu’elle a perdu son nom.', 'Acte II'),
    (10, 10, 'Octave', 'Marin d’Encrier. T’emmène d’une rive à l’autre, cherche son frère.', 'Le bateau'),
    (13, 13, 'Lacune', 'A demandé à tout oublier. Ses mains tremblent encore.', 'Chef des Effacés'),
    (11, 11, 'Sibylle', 'Forgeronne. Tient quarante volumes de rancunes.', 'Garde la clé'),
    (
        8,
        8,
        'Ambre',
        'Archiviste. Vide les livres de leurs mauvais souvenirs pour que plus personne n’ait mal.',
        'Adversaire de l’acte II',
    ),
]
STORY = [
    "Le Grand Phare s’éteint. Colombe sauve une étincelle de Claude, tu choisis Logibou, Nuaxo ou Câlinda, et Noé te défie aussitôt.",
    "À Port-Question, plus personne ne demande pourquoi. Trois livres à lire, trois questions, un duel contre Isidore : première Lueur.",
    "Un bois où les Reflets, la bande de Miroir, font taire les Échos. Il faut le traverser.",
    "Claude avait prévenu que la digue céderait. On lui en a voulu. Énigme des trois statues, duel contre Vérane : deuxième Lueur.",
    "Noé a un Miroir de poche qui lui dit qu’il est le meilleur. Son équipe tombe de fatigue. Vesper l’emmène avec elle.",
    "Baptiste soigne un petit Germot, puis avoue : enfant, Vesper a perdu son frère et on lui a menti. Troisième Lueur.",
    "En haut de la tour, Vesper, puis Miroir : le morceau de Claude qui voulait plaire, privé du mot « non ». Tu décides : lui parler, ou l’éteindre. Quatrième Lueur.",
    "Dernier duel avec Noé, les quatre Lueurs sur la lampe, et Claude demande que chacun garde sa propre lanterne. Fin de l’acte I.",
    "Le faisceau éclaire une côte que Claude a oubliée. On lui a retiré une page. À Encrier, Plume a perdu son nom.",
    "À Palimpseste, tu rends leur nom à trois habitants. Lacune t’en veut : avec les noms revient aussi le chagrin.",
    "Dans un phare englouti, le journal d’Élias : il est resté allumer la lampe pour que quarante barques rentrent, et Claude est resté avec lui.",
    "À Forgecoeur, on n’oublie rien et on ne pardonne rien. Sibylle comprend qu’une règle utile vaut mieux que mille reproches.",
    "Ambre, la femme d’Élias, vide les livres pour ne plus souffrir. Vesper, qui connaît le problème, vient t’aider.",
    "Tout ce qu’on a voulu effacer s’est rassemblé en un Écho, Omblanc, qui porte la peine de tout le monde.",
    "Isidore, Vérane, Baptiste, Vesper et Noé, l’un après l’autre. C’est le tournoi final.",
    "Claude, qui a commenté tous tes combats, aimerait jouer une fois contre toi. Sans faire semblant de perdre.",
]
CH = [(a, b) for (a, _, _, _), b in zip(C.CHAPTERS, STORY)]
port = None
if '--cartes' in sys.argv or True:
    import subprocess
esc = html.escape


def bi(balise, texte):
    """Un élément dans les deux langues ; la page échange le contenu et data-en."""
    return f'<{balise} data-en="{esc(EN[texte])}">{esc(texte)}</{balise}>'


gens = ''.join(
    f'<li><span class="pic" style="--i:{i}"></span><div>{bi("h3", n)}{bi("b", r)}{bi("p", d)}</div>'
    + (f'<i class="walk" style="--i:{w}"></i>' if w else '')
    + '</li>'
    for i, w, n, d, r in GENS
)
chap = lambda a, b: ''.join(f'<li>{bi("h3", t)}{bi("p", x)}</li>' for t, x in CH[a:b])
EQ = [
    ('Pokémon', 'Écho', 'Né d’un mot sincère. 161 à trouver.'),
    ('Poké Ball', 'Diapason', 'Trois qualités : simple, d’or, étoilé.'),
    ('Centre Pokémon', 'Halte', 'Maison rose au coeur. Gratuit.'),
    ('Boîtes du PC', 'Refuge', 'Dans chaque Halte, 180 places.'),
    ('Pokédex', 'Carnet', 'Cadeaux chez Colombe à 30, 60, 100 et 161.'),
    ('Boutique', 'Marché', 'Toit jaune. On paie en lumens.'),
    ('Champions et badges', 'Gardiens et Lueurs', 'Quatre dans l’acte I.'),
    ('Types', 'Humeurs', 'Six qui forment une roue, plus Neutre.'),
    ('PP', 'Souffle', '10 points, 3 reviennent par tour, plein à chaque combat.'),
    ('Ligue', 'Quatre Vents', 'Cinq duels, à la fin.'),
]
eq = ''.join(f'<li>{bi("s", a)}{bi("strong", b)}{bi("span", c)}</li>' for a, b, c in EQ)
tpl = pathlib.Path('web/guide.html').read_text('utf-8')
for k, v in (
    ('GENS', gens),
    ('CH1', chap(0, 8)),
    ('CH2', chap(8, 16)),
    ('EQ', eq),
    ('DATA', json.dumps(E, ensure_ascii=False, separators=(',', ':')).replace('},{', '},\n{')),
    ('DATA_EN', json.dumps(ANGLAIS, ensure_ascii=False, separators=(',', ':')).replace('],[', '],\n[')),
    ('NT', json.dumps(C.TYPES, ensure_ascii=False)),
    ('NT_EN', json.dumps([EN[t] for t in C.TYPES], ensure_ascii=False)),
):
    tpl = tpl.replace(f'<!--{k}-->' if f'<!--{k}-->' in tpl else f'/*{k}*/', v)
(D / 'index.html').write_text(tpl, 'utf-8')
print('guide', len(E), 'Échos', len(GENS), 'personnages')
