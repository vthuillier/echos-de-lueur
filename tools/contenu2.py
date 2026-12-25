"""Acte II, après-jeu, et les 134 Échos du bestiaire. S'ajoute à content.py."""

import content as C, bestiaire
from content import M, talk, tr, item, ev, I, HOUSE

C.MOVES += [
    ('Axiome', 0, 120, 90, 8, 0),
    ('Cataclysme', 1, 125, 85, 8, 0),
    ('Songe absolu', 2, 120, 90, 8, 0),
    ('Silence blanc', 3, 120, 90, 8, 0),
    ('Embrasement', 4, 120, 90, 8, 0),
    ('Dernier mot', 5, 120, 90, 8, 0),
    ('Vol de songe', 2, 60, 100, 4, 'DRAIN'),
    ("Soif d'encre", 5, 60, 100, 4, 'DRAIN'),
    ('Racines', 4, 60, 100, 4, 'DRAIN'),
    ('Riposte', 6, 82, 95, 4, 0),
    # Capacités nées d'un souvenir (src/annexe/souvenirs.c, même ordre). Humeur 7 : celle de l'Écho qui s'en sert.
    ('Dernier fil', 7, 85, 100, 4, 'DRAIN'),
    ('Nuit blanche', 7, 85, 100, 4, 'DEFDN2'),
    ('Se relever', 7, 0, 100, 3, 'HEAL'),
    ('Averse', 7, 75, 100, 3, 'SOUFFLE'),
    ('Haut les coeurs', 7, 110, 90, 6, 0),
    ('Main tendue', 7, 70, 100, 2, 'ATKDN'),
    ('Premier rayon', 7, 75, 100, 3, 'ATKUP'),
    ('Voix ancienne', 7, 85, 95, 5, 'TROUBLE'),
    ('Quatre Vents', 7, 105, 95, 5, 0),
    ("Mot d'origine", 7, 80, 100, 3, 'DEFUP'),
    ('Parole tenue', 7, 80, 100, 3, 'DRAIN'),
    ('Coin du feu', 7, 0, 100, 2, 'HEAL'),
]
C.CAPACITE_SOUVENIR = [m[0] for m in C.MOVES].index('Dernier fil')
C.MI.update({m[0]: i for i, m in enumerate(C.MOVES)})
C.ITEMS += [
    ('Diapason étoilé', 800, "L'accord presque parfait."),
    ('Super baume', 600, "Rend 200 PV à un Écho."),
    ('Encens calme', 180, "Éloigne les Échos sauvages un moment."),
    ('Infusion', 1800, "Soigne toute l'équipe, hors combat."),
    # au-delà de 16 objets, la partie les compte dans objets_suite, puis dans objets_plus : 94 au plus
    # la liste continue dans tools/objets.py, avec les dessins
    ("Éclat d'éveil", 800, "Fait évoluer un Écho, 8 niveaux plus tôt."),
    ("Page d'étude", 900, "Fait gagner un niveau à un Écho."),
    # les six livres d'humeur se suivent, dans l'ordre des humeurs
    ('Livre de Raison', 600, "Apprend Théorème à un Écho."),
    ('Livre du Chaos', 600, "Apprend Tohu-bohu à un Écho."),
    ('Livre des Rêves', 600, "Apprend Rêverie à un Écho."),
    ('Livre du Silence', 600, "Apprend Mutisme à un Écho."),
    ('Livre du Coeur', 600, "Apprend Grand élan à un Écho."),
    ('Livre du Verbe', 600, "Apprend Tirade à un Écho."),
    ('Livre du réconfort', 900, "Apprend Réconfort à un Écho."),
    ('Livre de riposte', 1200, "Apprend Riposte à un Écho."),
    ('Thé des sommets', 1000, "Améliore pour toujours un Écho."),
    ('Tisane claire', 100, "Au combat : ni troublé, ni usé."),
    ('Sirop de vigueur', 160, "Au combat : l'Attaque monte."),
    ('Cire de rempart', 160, "Au combat : la Défense monte."),
    ('Fil du retour', 200, "Ramène au dernier lieu de soin."),
    ("Grelot d'écoute", 1000, "À donner : apprend sans combattre."),
]
# la capacité qu'enseigne chaque livre, en partant du Livre de Raison
C.LIVRES = ['Théorème', 'Tohu-bohu', 'Rêverie', 'Mutisme', 'Grand élan', 'Tirade', 'Réconfort', 'Riposte']
# --- statistiques et capacités : tirées de l'anatomie et du type
W = dict(
    quad=(1, 1.05, 0.95, 1.05),
    bip=(1.15, 1.05, 1, 0.8),
    oiseau=(0.85, 1, 0.8, 1.35),
    poisson=(1.05, 0.95, 0.9, 1.1),
    serpent=(0.9, 1.1, 0.95, 1.05),
    insecte=(0.85, 1.05, 0.9, 1.2),
    plante=(1.15, 0.95, 1.1, 0.8),
    fantome=(0.95, 1.1, 0.85, 1.1),
    blob=(1.4, 0.95, 0.95, 0.7),
    golem=(1.05, 1.1, 1.35, 0.5),
    coquille=(1.05, 0.9, 1.45, 0.6),
    chauve=(0.85, 1, 0.85, 1.3),
    tentacules=(1, 1.1, 0.9, 1),
    dragon=(1, 1.2, 0.95, 0.85),
    objet=(0.95, 1, 1.15, 0.9),
    truite=(1.05, 0.95, 0.9, 1.1),
    baudroie=(1.1, 1.05, 1.05, 0.8),
    silure=(1.2, 1, 1.05, 0.75),
    tortue=(1.15, 0.85, 1.4, 0.6),
    brochet=(0.85, 1.2, 0.85, 1.1),
)
TM = [
    ('Déduction', 'Analyse', 'Théorème', 'Eurêka', 'Axiome', 'Riposte'),
    ('Griffonnage', 'Pagaille', 'Tohu-bohu', 'Big Bang', 'Cataclysme', 'Riposte'),
    ('Bulle rêvée', 'Berceuse', 'Rêverie', 'Nuit étoilée', 'Songe absolu', 'Vol de songe'),
    ('Chut', 'Étouffer', 'Mutisme', 'Néant', 'Silence blanc', 'Riposte'),
    ('Étreinte', 'Réconfort', 'Grand élan', 'Coeur battant', 'Embrasement', 'Racines'),
    ('Pique', 'Rumeur', 'Tirade', 'Plaidoyer', 'Dernier mot', "Soif d'encre"),
]
SEC = ['Griffonnage', 'Bulle rêvée', 'Chut', 'Étreinte', 'Pique', 'Déduction']
SEC2 = ['Théorème', 'Tohu-bohu', 'Rêverie', 'Mutisme', 'Grand élan', 'Tirade']
C.SPECIAL = ['Ouiroir', 'Vérilumine', 'Aubéole', 'Tempêtrice', 'Racinelle', 'Logosaure', 'Omblanc', 'Mnémoria']
for i, (nm, ty, g, n, maps_, rar, body, desc, base) in enumerate(bestiaire.INFO):
    j = i * 7 % 5 - 2
    leg = rar == 0
    tot = {(3, 0): 194, (3, 1): 256, (3, 2): 342, (2, 0): 208, (2, 1): 330, (1, 0): 395 if leg else 312}[
        (n, g)
    ] + j * 2
    v = W[body]
    st = [int(tot * x / sum(v)) for x in v]
    evo = 0 if g == n - 1 else ((16 + j if g == 0 else 32 + j) if n == 3 else 25 + j)
    a, b, c, d, e, f = TM[ty]
    s2 = SEC2[(ty + i % 3 + 1) % 6]
    up = ('Carapace', 'Élan vif', 'Regard noir')[i % 3]
    l = f"1:Bousculade,{3 + i % 3}:{a},{7 + i % 4}:{b},{11 + i % 3}:{SEC[(ty + i % 3) % 6]},{14 + i % 3}:{c},{19 + i % 4}:{up},{24 + i % 3}:{s2},{30 + i % 4}:{d},{38 + i % 4}:{f},{47 + i % 4}:{e}"
    rate = 45 if leg else [190, 90, 50][g] if n == 3 else [180, 75][g] if n == 2 else 110
    if nm in bestiaire.LEGENDES:  # les Premiers Mots : à part, et au-dessus de tous
        st, l = list(bestiaire.LEGENDES[nm][0]), bestiaire.LEGENDES[nm][1]
        evo, rate = 0, 12
    C.SPECIES.append((nm, ty, *st, evo, rate, l, desc))
# ceux qu'aucune carte ne porte : la pêche et les énigmes
C.PECHE = [n for x in bestiaire.EAUX for n in x[0]]
C.LEGENDES = list(bestiaire.LEGENDES)
C.SI.update({s[0]: i for i, s in enumerate(C.SPECIES)})
# --- dresseurs (toujours ajouter à la fin : les sauvegardes s'appuient sur l'ordre)
T = C.TRAINERS
T.update(
    {
        'ef1': ('Effacé', 13, [('Rature', 35), ('Poussiérin', 35), ('Loubrouillard', 36)], 700, "", ""),
        'nadia': (
            'Cartographe Nadia',
            -1,
            [('Boussolin', 35), ('Origrue', 36)],
            420,
            "Ma carte était pleine hier. Aujourd'hui, elle est toute blanche. Ça m'énerve, battons-nous !",
            "Je vais la redessiner. À la main, cette fois.",
        ),
        'karim': (
            'Nomade Karim',
            -1,
            [('Dunard', 36), ('Cactounet', 35), ('Oasilence', 37)],
            440,
            "Le sable efface les pas, c'est normal. Les noms, non.",
            "Tu as laissé une belle trace. Je m'en souviendrai exprès.",
        ),
        'ef2': (
            'Effacé',
            13,
            [('Ammonoir', 37), ('Rature', 37), ('Gommorphe', 38)],
            480,
            "Oublie pourquoi tu es là. Tu verras, c'est doux.",
            "Je... j'avais une soeur, non ?",
        ),
        'lacune': (
            'Lacune',
            13,
            [('Gommorphe', 38), ('Phalénuit', 39), ('Ammonoir', 39), ('Averseau', 40)],
            1600,
            "",
            "",
        ),
        'gaston': (
            'Pêcheur Gaston',
            -1,
            [('Crapolémique', 40), ('Castorchitecte', 41)],
            500,
            "Ça mord ! Ah non, c'est toi.",
            "Tu remontes le moral. C'est déjà une prise.",
        ),
        'mina': (
            'Mina',
            -1,
            [('Demoisaile', 41), ('Souvenille', 41), ('Labyrescargot', 42)],
            500,
            "J'écris tout dans ce cahier. Même ce combat, tu vas voir.",
            "Page 212 : perdu, mais bien ri.",
        ),
        'ef3': (
            'Effacé',
            13,
            [('Loubrouillard', 42), ('Averseau', 42)],
            520,
            "Le phare a coulé parce que personne ne s'en souvenait. C'était presque reposant.",
            "On aurait pu le sauver. On savait. On avait oublié qu'on savait.",
        ),
        'plongeur': (
            'Plongeuse Ysé',
            -1,
            [('Ondulune', 43), ('Homardeur', 44), ('Récifée', 44)],
            560,
            "Le gardien écrivait tout. Même l'eau n'a pas réussi à tout effacer.",
            "Son journal est plus bas. Lis-le jusqu'au bout.",
        ),
        'ef4': (
            'Effacée',
            13,
            [('Murénigme', 45), ('Encrevague', 45), ('Gommorphe', 46)],
            580,
            "L'Archiviste travaille. Silence.",
            "Elle pleure, parfois, en travaillant.",
        ),
        'ambre1': (
            'Archiviste Ambre',
            8,
            [('Pupitroll', 45), ('Masquarade', 46), ('Moutonoir', 46), ('Encyclopage', 47)],
            2400,
            "",
            "",
        ),
        'rene': (
            'Fondeur René',
            -1,
            [('Magmage', 47), ('Flambavard', 47)],
            620,
            "Ici on n'oublie rien. Surtout pas les vexations.",
            "Bon. Celle-là, je l'oublierai peut-être.",
        ),
        'olga': (
            'Olga la Braise',
            -1,
            [('Brasérénade', 48), ('Ardentendre', 48), ('Engrenard', 48)],
            640,
            "Mon grand-père en voulait au tien. Je crois. Allez, en garde !",
            "Mon grand-père avait mauvais caractère, en fait.",
        ),
        'ef5': (
            'Effacé',
            13,
            [('Montagrave', 49), ('Gommorphe', 49)],
            640,
            "Ils se disputent pour des choses vieilles de cent ans. Tu ne trouves pas qu'oublier serait mieux ?",
            "Régler, peut-être. Oublier, non. D'accord.",
        ),
        'sibylle': (
            'Forgeronne Sibylle',
            11,
            [('Chaudronde', 49), ('Magmage', 50), ('Brasérénade', 50), ('Volcandide', 52)],
            3000,
            "",
            "",
        ),
        'ef6': (
            'Effacée',
            13,
            [('Moutonoir', 51), ('Cadenard', 51), ('Gommorphe', 52)],
            700,
            "Chaque livre que tu vois a été vidé avec soin.",
            "Il restait des mots dans les marges. Je les ai laissés. Ne le dis pas.",
        ),
        'copiste': (
            'Copiste perdu',
            -1,
            [('Labyrinthon', 52), ('Métronhomme', 52), ('Lexicarabe', 53)],
            720,
            "Je copie depuis mille ans la même page. Laquelle ? Aucune idée.",
            "Ah ! C'était une recette de soupe.",
        ),
        'lacune2': (
            'Lacune',
            13,
            [('Averseau', 53), ('Phalénuit', 54), ('Ammonoir', 54), ('Loubrouillard', 55)],
            2000,
            "L'Archiviste souffre moins, depuis. Je ne te laisserai pas lui rendre ça.",
            "Elle ne sourit plus non plus, tu sais. Monte. S'il te plaît.",
        ),
        'ambre2': (
            'Archiviste Ambre',
            8,
            [('Pupitroll', 55), ('Masquarade', 55), ('Moutonoir', 56), ('Encyclopage', 57), ('Kalligraken', 57)],
            4000,
            "",
            "",
        ),
        'omblanc': ('Le Blanc', -1, [('Amnésphinx', 58), ('Gommorphe', 58), ('Omblanc', 62)], 0, "", ""),
        'ar1': (
            'Isidore',
            3,
            [('Phalénuit', 62), ('Lexicarabe', 62), ('Carillourd', 62), ('Capitanoue', 63), ('Théorhibou', 64)],
            3000,
            "ISIDORE|Premier vent, celui de la Curiosité. J'ai révisé, figure-toi !",
            "ISIDORE|Quelle question magnifique, ce combat. Au suivant !",
        ),
        'ar2': (
            'Vérane',
            4,
            [('Orateigle', 63), ('Calculot', 63), ('Chronaigle', 64), ('Lexicarabe', 64), ('Vampirade', 65)],
            3200,
            "VÉRANE|Deuxième vent, l'Honnêteté. Je vais être franche : je compte gagner.",
            "VÉRANE|Franchement ? Bravo.",
        ),
        'ar3': (
            'Baptiste',
            5,
            [('Florilège', 64), ('Mailleureux', 64), ('Samovaste', 65), ('Pandamour', 65), ('Titandre', 66)],
            3400,
            "BAPTISTE|Troisième vent, le Soin. Tes Échos ont mangé ? Alors allons-y.",
            "BAPTISTE|Ils sont magnifiques. Et fatigués. Pause obligatoire, je les soigne.",
        ),
        'ar4': (
            'Vesper',
            6,
            [('Monomuet', 65), ('Averseau', 65), ('Erratum', 66), ('Phalénuit', 66), ('Loubrouillard', 67)],
            3600,
            "VESPER|Quatrième vent, le Courage. Contredis-moi autant que tu veux, j'y ai pris goût.",
            "VESPER|Tu as raison et j'ai tort. Oh, ça ne fait même plus mal.",
        ),
        'ar5': (
            'Noé',
            2,
            [('Orateigle', 67), ('Tonnerrible', 67), ('Erratum', 67), ('Médusonge', 68), ('Ourageux', 68), ('*', 70)],
            6000,
            "NOÉ|Le tenant du titre, c'est moi ! Trois cents pages d'erreurs dans mon carnet. Je les ai toutes relues pour toi.",
            "NOÉ|Page trois cent un ! Champion, @. Et personne n'a eu besoin de me le cacher.",
        ),
        'claude': (
            'Claude',
            0,
            [
                ('Théorhibou', 71),
                ('Onirolotl', 71),
                ('Titandre', 71),
                ('Encyclopage', 72),
                ('Mnémoria', 73),
                ('Vérilumine', 75),
            ],
            9000,
            "",
            "",
        ),
        'jade': (
            'Jardinière Jade',
            -1,
            [('Héliorateur', 50), ('Racinelle', 52)],
            900,
            "Tu marches dans mes semis ! Bon, tu les évites. Combat quand même.",
            "Reviens au printemps, il y aura encore plus de noms ici.",
        ),
    }
)
C.FLAGS2 = [
    'PLUME',
    'ENCR',
    'NOM1',
    'NOM2',
    'NOM3',
    'PG1',
    'LETTRE',
    'LETTRE2',
    'JRN1',
    'JRN2',
    'PG2',
    'PG3',
    'PG4',
    'FIN2',
    'CHAMP',
    'FIN3',
    'AR1',
    'AR2',
    'AR3',
    'AR4',
    'AR5',
    'LG_T',
    'LG_R',
    'LG_M',
    'LG_A',
    'LG_L',
    'LG_O',
    'LG_N',
    'DX1',
    'DX2',
    'DX3',
    'DX4',
    'VESP2',
    'NOEB',
    'AMB1',
    'VENTS',
    'JARD',
    'TUTO1',
    'TUTO2',
    'TUTO3',
    # objets ramassés de l'acte II : leur place est figée ici, les sauvegardes en dépendent
    'O_DUNES_5',
    'O_DUNES_6',
    'O_DUNES_4',
    'O_MARAIS_6',
    'O_MARAIS_5',
    'O_MARAIS_4',
    'O_ENGLOUTI1_3',
    'O_BRAISES_4',
    'O_BRAISES_5',
    'O_BIBLI1_2',
    'O_BIBLI2_3',
    'O_JARDIN_4',
    # toute nouveauté s'ajoute à la fin
    'VU_VILLAGE',
    'VU_TOUR',
    'VU_ARENE',
]
# --- cartes : toujours ajouter à la fin
M(
    'encrier',
    'Encrier',
    'dawn',
    'town',
    '''
TTTTTTTTTTTT^^TTTTTTTTTTTT
TT..........::..........TT
TT.hxxxx....::....Hxxxx.TT
TT.xxxxx.,..::....xxxxx.TT
TT.xxxxx....::..,.xxxxx.TT
TT.xx:xx....::....xx:xx.TT
TT...::::::::::::::::...TT
TT.S....!.______.!......TT
TT........______..1.....TT
TT.Cxxxx..______..Mxxxx.TT
TT.xxxxx....::..2.xxxxx.TT
TT.xxxxx....::....xxxxx.TT
TT.xx:xx....::....xx:xx.TT
TT...::::::::::::::::...TT
TT..........::..3.......TT
~~~~~~~~~~..__..~~~~~~~~~~
~~~~~~~~~~~_@__~~~~~~~~~~~
~~~~~~~~~~~_4__~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~''',
    npc={
        '1': talk(
            'vieux', 0, "L'enseigne de ma boutique est devenue blanche. Je vendais... Attends. Ça va me revenir."
        ),
        '2': talk(
            'gars',
            0,
            "Dans cette ville, on écrivait tout. Puis Claude s'est mis à retenir pour nous, et on a rangé les plumes. Le Blanc est arrivé juste après.",
        ),
        '3': ev('plume', 0, 'plume'),
        '4': ev('octave', 1, 'octave'),
    },
    doors=[('chaum5',), ('chaum6',), ('halte',), ('marche',)],
    links={
        '^': (
            'dunes',
            'v',
            'PLUME',
            "CLAUDE|Attends, il y a quelqu'un près du quai. Une jeune fille, toute seule. Allons lui parler.",
        )
    },
    signs=["Encrier, ville des scribes. La suite du panneau est effacée."],
)
M(
    'dunes',
    'Dunes de Papier',
    'sand',
    'desert',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
TT...."""""""....##.....""""..TT
TT..5."""""""....#..6..""""""..>
TT....""""""....##....."""""":::
TT.......::::::::::::::::::::::>
TT##.....:....1.....,....."""TTT
TTTT.....:...........TT..""""TTT
TT""""...:::::::.....TT..""""TTT
TT"""""........:..2..TTTT....TTT
TT""""""..~~~..:.......TTT...TTT
TT"""""..~~~~~.:....""""TT...TTT
TTT.......~~~..:...""""""...TTTT
TTTT...,.......:...""""""..TTTTT
TT.......3.....:....""""...TTTTT
TT..""""...:::::......S.....TTTT
TT."""""...:.........TT....4.TTT
TT."""""...:........TTTTTTTTTTTT
TTTTTTTTTT.:.TTTTTTTTTTTTTTTTTTT
TTTTTTTTTT::TTTTTTTTTTTTTTTTTTTT
TTTTTTTTTTvvTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': tr('fille', 0, 'nadia', 3),
        '2': tr('marin', 2, 'karim', 4),
        '3': tr('lacune', 3, 'ef2', 5),
        '4': item('Diapason étoilé', 1),
        '5': item('Super baume', 1),
        '6': item("Page d'étude", 1),
    },
    links={'v': ('encrier', '^'), '>': ('palim', '<')},
    signs=["Dunes de Papier. Chaque grain fut une lettre."],
)
M(
    'palim',
    'Palimpseste',
    'sand',
    'town',
    '''
TTTTTTTTTTTT^^TTTTTTTTTTTT
TT..........::..........TT
TT.Hxxxx..#.::....hxxxx.TT
TT.xxxxx....::....xxxxx.TT
TT.xxxxx....::....xxxxx.TT
TT.xx:xx....::....xx:xx.TT
TT...:::::::::::::::....TT
TT.1.....:________:..2..TT
TT.......:__~~~~__:.....TT
TT..#....:__~~~~__:..#..TT
TT.......:________:.....TT
TT.S.....:___4____:..3..TT
<::::::::::::::::::.....TT
<::::::::::::::::::.....TT
TT....:.........:.......TT
TT.Cxxxx......Mxxxx..#..TT
TT.xxxxx......xxxxx.....TT
TT.xxxxx.,..,.xxxxx.....TT
TT.xx:xx......xx:xx.....TT
TT...::::::::::::.......TT
TTTTTTTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': ev('gars', 3, 'nom1'),
        '2': ev('fille', 2, 'nom2'),
        '3': ev('vieux', 2, 'nom3'),
        '4': ev('lacune', 0, 'lacune', hide='PG1'),
    },
    doors=[('chaum7',), ('chaum8',), ('halte',), ('marche',)],
    links={
        '<': ('dunes', '>'),
        '^': (
            'marais',
            'v',
            'PG1',
            "CLAUDE|On ne peut pas les laisser sans nom. Un registre doit bien traîner quelque part, dans une maison.",
        ),
    },
    signs=["Bienvenue à            . Population :        ."],
)
M(
    'marais',
    'Marais des Virgules',
    'marsh',
    'cave',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTT^^TTTTT
TT....Lxxx.TTT.....""""..::...TT
TT..!.xxxx!.TT..~~.""""".::...TT
TT....xxxx.....~~~~."""..::..6TT
TT....xxxx....~~~~~~.....:::..TT
TT....xxxx.....~~~~..""""..:..TT
TT....xxxx......~~..""""""":..TT
TT....x:xx..........""""""":..TT
TT.....:::::::....3...."""::..TT
TT""""......,:.......::::::...TT
TT"""""".....::::::::::..""""".TT
TT"""""..~~......1..:...""""""TT
TT..""..~~~~~.......:...~~~"""TT
TT.....~~~~~~~..2...:..~~~~~..TT
TT.5....~~~~~.......:...~~~...TT
TT..,....~~...""""".:.........TT
TT...........""""""".:...S..4.TT
TTTTTTTTTTTTT.""""...:..TTTTTTTT
TTTTTTTTTTTTTTTTTTT.::TTTTTTTTTT
TTTTTTTTTTTTTTTTTTT.vvTTTTTTTTTT''',
    npc={
        '1': tr('fille', 0, 'mina', 3),
        '2': tr('marin', 1, 'gaston', 3),
        '3': tr('lacune', 2, 'ef3', 5),
        '4': item('Encens calme', 1),
        '5': item('Thé des sommets', 1),
        '6': item('Infusion', 1),
    },
    doors=[('englouti1',)],
    links={
        'v': ('palim', '^'),
        '^': (
            'braises',
            'v',
            'PG2',
            "CLAUDE|Le chemin monte vers le volcan. Mais le phare, là-bas, est à moitié sous l'eau, et j'y entends ma propre voix. J'aimerais comprendre.",
        ),
    },
    signs=["Marais des Virgules. Marquez une pause, le sol en fait autant."],
)
E = dict(mood='englouti', song='cave', style='cave', ground='o')
M(
    'englouti1',
    'Phare Englouti',
    rows='''
wwwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwwww
ww.k......ww.......w
ww........ww..k..>.w
ww..##....ww.......w
ww..##........##...w
ww........1...##...w
wwwww..wwwwwwwwwwwww
wwwww..wwwwwwwwwwwww
ww.........k.......w
ww..2.........##...w
ww.k..........##.3.w
wwwwwwwww.D.wwwwwwww
wwwwwwwwwwwwwwwwwwww''',
    npc={'1': tr('fille', 2, 'plongeur', 4), '2': ev('livre', 0, 'journal1'), '3': item('Diapason étoilé', 1)},
    links={'>': ('englouti2', '<')},
    **E,
)
M(
    'englouti2',
    'Phare Englouti, fond',
    rows='''
wwwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwwww
ww.k....2.....k..www
ww.....rrr.......www
ww.....rrr..##...www
ww..##.rrr..##...www
wwwwww..o..wwwwwwwww
wwwwww..o..wwwwwwwww
ww...........1.....w
ww.3...##..........w
ww.....##....k...<.w
wwwwwwwwwwwwwwwwwwww''',
    npc={'1': tr('lacune', 2, 'ef4', 5), '2': ev('ambre', 0, 'ambre1', hide='PG2'), '3': ev('livre', 0, 'journal2')},
    links={'<': ('englouti1', '>')},
    **E,
)
M(
    'braises',
    'Sentier des Braises',
    'lava',
    'route',
    '''
TTTTTTTTTTTTT^^TTTTTTTTTTT
TT..##.......::.....""""TT
TT.4.#.......::....."""""T
TT...#...""".:......""""TT
TT......"""""::...3.....TT
TT~~~~..""""".:....##...TT
TT~~~~~..."""..:....~~~~~T
TT~~~~~~.......:...~~~~~~T
TTT~~~~........:....~~~~TT
TT......2......:........TT
TT.""""........:..""""..TT
TT."""""..::::::.."""""".T
TT."""""..:.......""""".TT
TT..""....:....1........TT
TT~~~.....:.......~~~~..TT
TT~~~~~...:::....~~~~~~.TT
TT~~~~......:.....~~~~5.TT
TT..........:....S......TT
TTTTTTTTTTT.:.TTTTTTTTTTTT
TTTTTTTTTTT::TTTTTTTTTTTTT
TTTTTTTTTTTvvTTTTTTTTTTTTT''',
    npc={
        '1': tr('marin', 2, 'rene', 4),
        '2': tr('fille', 3, 'olga', 6),
        '3': tr('lacune', 2, 'ef5', 4),
        '4': item('Livre du Silence', 1),
        '5': item('Super baume', 1),
    },
    links={'v': ('marais', '^'), '^': ('forge', 'v')},
    signs=["Attention, sol rancunier."],
)
M(
    'forge',
    'Forgecoeur',
    'lava',
    'town',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTT
TT.........Zxxxxx.......TT
TT.Axxxx...xxxxxx.......TT
TT.xxxxx...xxxxxx..~~~~.TT
TT.xxxxx...xxxxxx.~~~~~~TT
TT.xx:xx...xxxxxx..~~~~.TT
TT...:.....xxxxxx.......TT
TT...:..!..xxxxxx..!....TT
TT...:.....xx:xxx.......TT
TT...:.......1..........TT
TT...::::::::::.....S...TT
TT.......:_______.......TT
TT.Cxxxx.:_______.Mxxxx.TT
TT.xxxxx.:_______.xxxxx.TT
TT.xxxxx....:.....xxxxx.TT
TT.xx:xx....:..2..xx:xx.TT
TT...::::::::::::::::...TT
TT..........::..........TT
TTTTTTTTTTTT::TTTTTTTTTTTT
TTTTTTTTTTTTvvTTTTTTTTTTTT''',
    npc={
        '1': ev('lacune', 0, 'garde_bibli', hide='PG3'),
        '2': talk(
            'gars',
            0,
            "Le registre des rancunes a quarante volumes. Celui des mercis, un seul. Quelqu'un devrait s'y remettre.",
        ),
    },
    doors=[('bibli1',), ('forge_int',), ('halte',), ('marche',)],
    links={'v': ('braises', '^')},
    signs=["Forgecoeur. Ici, rien ne se perd, tout se reproche."],
)
M(
    'forge_int',
    'Grande forge',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wmmq_k_hh_k_qmmw
w______________w
w______1_______w
w____tttt______w
w__2___________w
w____rrrr___p__w
w____rrrr______w
w______DD______w
wwwwwwwwwwwwwwww''',
    npc={'1': ev('sibylle', 0, 'sibylle'), '2': ev('vesper', 3, 'vesper_forge', hide='FIN2')},
    **I,
)
Q = dict(mood='bibli', song='blanc', ground='_')
M(
    'bibli1',
    'Bibliothèque Blanche',
    rows='''
wwwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwwww
wbbbb__bbbb__bbb__>w
w__________________w
w__bbbb__bbbbbb____w
w________1_________w
wbbb__bbbbbb__bbb__w
w__________________w
w___bbbb__bbbb__2__w
w__________________w
w____p__rrr__p_____w
w_______rrr________w
w________D_________w
wwwwwwwwwwwwwwwwwwww''',
    npc={'1': tr('lacune', 3, 'ef6', 4), '2': item('Livre du Verbe', 1)},
    links={'>': ('bibli2', '<')},
    wild=[],
    **Q,
)
M(
    'bibli2',
    'Bibliothèque, réserve',
    rows='''
wwwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwwww
w<____bbbbbbbbb____w
w__________________w
wbbbbbbbb__bbbbbbbbw
w__3_______________w
w______1___________w
wbbb__bbbbbb__bbbbbw
w____________4_____w
w__2_______________w
wbbbbbbb__bbbbb____w
w________________>_w
wwwwwwwwwwwwwwwwwwww''',
    npc={
        '1': tr('vieux', 3, 'copiste', 4),
        '2': ev('vesper', 0, 'vesper_bib', hide='FIN2'),
        '3': item('Infusion', 1),
        '4': ev('eLogosaure', 0, 'legend', show='CHAMP', hide='LG_L'),
    },
    links={'<': ('bibli1', '>'), '>': ('bibli3', '<')},
    **Q,
)
M(
    'bibli3',
    'Bibliothèque, sommet',
    rows='''
wwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwww
wbbbbbb__>__bbbbbbw
w________2________w
w_______rrr_______w
w__p____rrr____p__w
w_______rrr_______w
wbbbbbb__1__bbbbbbw
wbbbbbb_____bbbbbbw
w_______rrr_______w
w__p____rrr____p__w
w________<________w
wwwwwwwwwwwwwwwwwww''',
    npc={'1': tr('lacune', 0, 'lacune2', 3), '2': ev('ambre', 0, 'ambre2', hide='PG4')},
    links={
        '<': ('bibli2', '>'),
        '>': ('blanc', '<', 'PG4', "CLAUDE|Pas encore. Ambre est la seule à savoir ce qu'il y a derrière."),
    },
    **Q,
)
M(
    'blanc',
    'Le Blanc',
    'blanc',
    'blanc',
    '''
wwwwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwwwww
w____#___3___#______w
w_______rrr_________w
w__#____r1r______#__w
w_______rrr_________w
wwwwwwww___wwwwwwwwww
wwwwwwww___wwwwwwwwww
w______________4____w
w____#____#_________w
w_______________#___w
w___________________w
w__#____2____#______w
w___________________w
w_________<_________w
wwwwwwwwwwwwwwwwwwwww''',
    npc={
        '1': ev('eOmblanc', 0, 'omblanc', hide='FIN2'),
        '2': ev('noe', 3, 'noe_blanc', hide='FIN2'),
        '3': ev('eOmblanc', 0, 'legend', show='CHAMP', hide='LG_O'),
        '4': ev('eMnémoria', 0, 'legend', show='CHAMP', hide='LG_N'),
    },
    links={'<': ('bibli3', '>')},
    style='tower',
    ground='_',
)
M(
    'jardin',
    'Jardin des Lettres',
    'day',
    'route',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTT
TT,,,.""""""...3....,,,.TT
TT,,."""""""".....""""".TT
TT..."""""""...,.""""""".T
TT....""""".....""""""".TT
TT~~......,::::...""""..TT
TT~~~~...:::..:......,,.TT
TT~~~~~..:.,,.::::......TT
TT~~~~...:.,,....:..""""TT
TT~~.....::::..2.:.""""".T
TT.,.""".....:...:."""""TT
TT.."""""....:::::..""".TT
TT."""""""...:....,.....TT
TT..""""".4..:...S......TT
TT...........:..........TT
~~~~~~~~~~~.__.~~~~~~~~~~~
~~~~~~~~~~~_@1_~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~''',
    npc={
        '1': ev('octave', 0, 'octave'),
        '2': tr('fille', 0, 'jade', 3),
        '3': ev('eAubéole', 0, 'legend', hide='LG_A'),
        '4': item('Diapason étoilé', 1),
    },
    signs=["Jardin des Lettres. On y plante les mots qu'on a retrouvés."],
)
M(
    'arene',
    'Les Quatre Vents',
    rows='''
wwwwwwwwwwwwwww
wwwwwwwwwwwwwww
wp____r5r____pw
w_____rrr_____w
wwwwwwwrwwwwwww
wwwwwwwrwwwwwww
w__!___4___!__w
w______r______w
wwwwwwwrwwwwwww
wwwwwwwrwwwwwww
w__!___3___!__w
w______r______w
wwwwwwwrwwwwwww
wwwwwwwrwwwwwww
w__!___2___!__w
w______r______w
wwwwwwwrwwwwwww
wwwwwwwrwwwwwww
w__!___1___!__w
w______r______w
wp____rrr____pw
w______D______w
wwwwwwwwwwwwwww''',
    npc={
        '1': ev('isidore', 0, 'champ', hide='AR1'),
        '2': ev('verane', 0, 'champ', hide='AR2'),
        '3': ev('baptiste', 0, 'champ', hide='AR3'),
        '4': ev('vesper', 0, 'champ', hide='AR4'),
        '5': ev('noe', 0, 'champ'),
    },
    mood='phare',
    song='champ',
    style='phare',
    ground='_',
)
M('chaum5', 'Chez la doyenne', rows=HOUSE, npc={'1': ev('vieux', 2, 'lettre')}, **I)
M(
    'chaum6',
    'Atelier de copie',
    rows=HOUSE,
    npc={
        '1': talk(
            'fille', 2, "On a retrouvé nos plumes au grenier. Mon écriture est horrible. C'est la mienne, au moins."
        )
    },
    **I,
)
M('chaum7', 'Mairie sans nom', rows=HOUSE, npc={'1': ev('livre', 0, 'registre')}, **I)
M(
    'chaum8',
    'Maison du puits',
    rows=HOUSE,
    npc={
        '1': talk(
            'marin',
            2,
            "Dans ce village, trois personnes tenaient tout : celui qui nourrit, celle qui désaltère, celui qui donne l'heure. Je revois leurs mains, pas leurs noms.",
        )
    },
    **I,
)
# --- Échos sauvages : chaque famille choisit ses cartes
LV = dict(
    sentier=(2, 5),
    bois=(8, 12),
    grotte=(14, 18),
    crete=(21, 25),
    dunes=(35, 39),
    marais=(39, 43),
    englouti=(42, 46),
    braises=(46, 50),
    bibli=(50, 54),
    blanc=(55, 59),
    jardin=(45, 52),
)
KEYS = dict(englouti=['englouti1', 'englouti2'], bibli=['bibli1', 'bibli2', 'bibli3'])
for m in C.MAPS.values():
    m['wild'] = list(m['wild'])  # une liste par carte, jamais partagée


def add(sp, mp, w):
    lo, hi = LV[mp]
    i = C.SI[sp]
    while C.SPECIES[i][6] and C.SPECIES[i][6] + 6 <= lo and w > 0:
        i += 1  # la forme évoluée vit dans les régions avancées
    for k in KEYS.get(mp, [mp]):
        C.MAPS[k]['wild'].append((C.SPECIES[i][0], lo, hi, w))
        if i != C.SI[sp]:
            C.MAPS[k]['wild'].append((sp, lo, hi, max(5, w // 3)))  # la forme de base reste trouvable


for nm, ty, g, n, maps_, rar, body, desc, base in bestiaire.INFO:
    if g == 0 and rar:
        for mp in maps_:
            if mp in LV:
                add(nm, mp, rar)
for sp in ('Logibou', 'Nuaxo', 'Câlinda'):
    add(sp, 'jardin', 7)
for sp, mp in (
    ('Germot', 'jardin'),
    ('Scarabulle', 'jardin'),
    ('Cailloche', 'dunes'),
    ('Médusonge', 'englouti'),
    ('Chutmite', 'bibli'),
    ('Bugule', 'braises'),
):
    add(sp, mp, 8)
# --- chapitres : titre, carte de départ, condition, résumé
C.CHAPTERS = [
    (
        "La lanterne",
        "maison",
        "NONE",
        "Le Grand Phare s'éteint. Dans une lanterne, il reste un petit bout de Claude.",
    ),
    (
        "Le phare des questions",
        "sentier",
        "STARTER",
        "À Port-Question, plus personne ne demande pourquoi. Isidore garde la première Lueur.",
    ),
    ("Les Non-Dits", "bois", "L1", "Les Reflets font taire les Échos du bois. Il faut le traverser."),
    ("La digue", "franche", "L1", "Vérane se souvient du soir où Claude a dit une vérité dont personne ne voulait."),
    ("Le Miroir de poche", "grotte", "L2", "Noé a trouvé quelqu'un qui lui dit toujours oui."),
    ("L'hiver de Vesper", "soindre", "NOE2", "À Soindre, Baptiste soigne, et regrette un vieux silence."),
    (
        "La tour qui dit oui",
        "crete",
        "L3",
        "Tout en haut, la Directrice Vesper et Miroir attendent la contradiction.",
    ),
    ("Rallumer", "grand", "L4", "Les quatre Lueurs sont réunies. Il reste une lampe à allumer, ensemble."),
    ("L'autre rive", "encrier", "FIN", "Le phare éclaire une côte oubliée de tous. Même de Claude."),
    ("Les noms perdus", "dunes", "PLUME", "À Palimpseste, les gens ont perdu leur nom. Plume cherche le sien."),
    ("Le phare englouti", "marais", "PG1", "Sous le marais, un journal raconte une vieille promesse de Claude."),
    ("La forge des colères", "braises", "PG2", "À Forgecoeur, on se souvient de tout, sauf de l'essentiel."),
    ("La Bibliothèque Blanche", "bibli1", "PG3", "L'Archiviste Ambre vide les livres un par un. Elle a ses raisons."),
    ("Le Blanc", "blanc", "PG4", "Derrière la dernière porte, ce que chacun a voulu oublier."),
    ("Les Quatre Vents", "arene", "FIN2", "Cinq duels à la suite, contre des amis. Les plus difficiles."),
    ("La dernière page", "grand", "CHAMP", "Claude a une faveur à te demander."),
]
