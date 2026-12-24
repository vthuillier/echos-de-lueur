"""Contenu du jeu : types, capacités, Échos, objets, dresseurs, cartes."""

TYPES = ['Raison', 'Chaos', 'Rêve', 'Silence', 'Coeur', 'Verbe', 'Neutre']
# nom, type, puissance, précision, souffle, effet
MOVES = [
    ('Bousculade', 6, 38, 100, 1, 0),
    ('Croque', 6, 60, 95, 3, 0),
    ('Carapace', 6, 0, 100, 2, 'DEFUP'),
    ('Élan vif', 6, 0, 100, 2, 'ATKUP'),
    ('Regard noir', 6, 0, 100, 1, 'ATKDN'),
    ('Déduction', 0, 45, 100, 2, 0),
    ('Théorème', 0, 72, 95, 4, 0),
    ('Eurêka', 0, 100, 90, 6, 0),
    ('Analyse', 0, 0, 100, 2, 'DEFDN'),
    ('Griffonnage', 1, 45, 100, 2, 0),
    ('Tohu-bohu', 1, 72, 95, 4, 0),
    ('Big Bang', 1, 105, 85, 6, 0),
    ('Pagaille', 1, 0, 85, 3, 'TROUBLE'),
    ('Bulle rêvée', 2, 45, 100, 2, 0),
    ('Rêverie', 2, 72, 95, 4, 0),
    ('Nuit étoilée', 2, 100, 90, 6, 0),
    ('Berceuse', 2, 0, 85, 3, 'TROUBLE'),
    ('Chut', 3, 45, 100, 2, 0),
    ('Mutisme', 3, 72, 95, 4, 0),
    ('Néant', 3, 100, 90, 6, 0),
    ('Étouffer', 3, 30, 100, 3, 'SOUFFLE'),
    ('Étreinte', 4, 45, 100, 2, 0),
    ('Grand élan', 4, 72, 95, 4, 0),
    ('Coeur battant', 4, 100, 90, 6, 0),
    ('Réconfort', 4, 0, 100, 4, 'HEAL'),
    ('Pique', 5, 45, 100, 2, 0),
    ('Tirade', 5, 72, 95, 4, 0),
    ('Plaidoyer', 5, 100, 90, 6, 0),
    ('Rumeur', 5, 0, 90, 2, 'USURE'),
    ('Flatterie', 3, 55, 100, 2, 'DEFDN2'),
]
MI = {m[0]: i for i, m in enumerate(MOVES)}


def L(s):
    return [(int(x.split(':')[0]), MI[x.split(':')[1]]) for x in s.split(',')]


R = '1:Bousculade,3:Déduction,8:Analyse,13:Théorème,18:Carapace,24:Croque,30:Eurêka,40:Riposte,48:Axiome'
V = '1:Bousculade,3:Bulle rêvée,8:Berceuse,13:Rêverie,18:Carapace,24:Croque,30:Nuit étoilée,40:Vol de songe,48:Songe absolu'
C = '1:Bousculade,3:Étreinte,8:Élan vif,13:Grand élan,18:Réconfort,24:Croque,30:Coeur battant,40:Racines,48:Embrasement'
B = '1:Bousculade,4:Pique,7:Rumeur,14:Tirade,20:Élan vif,28:Plaidoyer,38:Soif d\'encre,48:Dernier mot'
K = '1:Bousculade,4:Griffonnage,9:Pagaille,15:Tohu-bohu,21:Croque,28:Big Bang,38:Riposte,48:Cataclysme'
S = '1:Bousculade,4:Chut,9:Étouffer,15:Mutisme,20:Carapace,28:Néant,38:Riposte,48:Silence blanc'
# nom, type, pv, att, def, vit, évolue au niveau, capture(0-255), capacités, description
SPECIES = [
    (
        'Logibou',
        0,
        45,
        50,
        50,
        45,
        14,
        120,
        R,
        "Il penche la tête quand une phrase ne tient pas debout. Il a souvent raison, et attend poliment qu'on le remarque.",
    ),
    (
        'Syllogibou',
        0,
        62,
        66,
        66,
        60,
        28,
        80,
        R,
        "Son monocle grossit les détails que tout le monde a sautés. Il relit même les panneaux.",
    ),
    (
        'Théorhibou',
        0,
        82,
        90,
        88,
        80,
        0,
        45,
        R,
        "Il change d'avis dès qu'une meilleure preuve arrive. C'est là toute sa force.",
    ),
    (
        'Nuaxo',
        2,
        50,
        45,
        48,
        52,
        14,
        120,
        V,
        "Il dort sur un nuage tiède. Le nuage grandit quand on lui raconte un projet.",
    ),
    (
        'Songaxo',
        2,
        68,
        62,
        62,
        66,
        28,
        80,
        V,
        "L'étoile sur son front s'allume devant une idée qui n'existe pas encore.",
    ),
    ('Onirolotl', 2, 88, 86, 80, 88, 0, 45, V, "On dit que les îles de Lueur furent d'abord un de ses rêves."),
    ('Câlinda', 4, 48, 52, 45, 50, 14, 120, C, "Il sait quand quelqu'un va mal, et s'assied à côté sans rien dire."),
    ('Pandamour', 4, 66, 68, 60, 64, 28, 80, C, "Le coeur doré de sa poitrine bat au rythme de son équipe."),
    ('Titandre', 4, 92, 92, 82, 70, 0, 45, C, "Immense et d'une douceur infinie. Il répare les ponts à mains nues."),
    ('Bavardeau', 5, 40, 44, 38, 56, 16, 200, B, "Il répète tout ce qu'il entend, surtout ce qu'il ne fallait pas."),
    ('Orateigle', 5, 70, 80, 62, 86, 0, 90, B, "Quand il parle, même le vent se tait pour écouter la fin."),
    ('Gribouï', 1, 42, 50, 36, 50, 17, 190, K, "Né d'un brouillon jeté trop vite. Il cherche encore sa forme."),
    ('Tohubohu', 1, 76, 86, 60, 68, 0, 80, K, "Mille ratures qui rient ensemble. Personne n'a compté ses yeux."),
    ('Chutmite', 3, 40, 42, 44, 54, 16, 190, S, "Ses ailes absorbent les bruits. Les bibliothécaires l'adorent."),
    ('Phalénuit', 3, 68, 74, 66, 82, 0, 85, S, "Les lunes de ses ailes brillent pour ceux qui n'osent pas parler."),
    ('Scarabulle', 5, 44, 46, 54, 36, 18, 180, B, "Il porte une bulle de dialogue vide et attend le mot juste."),
    (
        'Lexicarabe',
        5,
        74,
        78,
        88,
        48,
        0,
        80,
        B,
        "Sa carapace contient tous les mots oubliés. Il en prête volontiers.",
    ),
    ('Germot', 4, 46, 42, 48, 44, 17, 190, C, "Un mot gentil planté en terre donne un Germot au printemps."),
    ('Florilège', 4, 78, 72, 76, 62, 0, 85, C, "Chacun de ses pétales garde un compliment sincère."),
    ('Cailloche', 3, 50, 48, 66, 26, 20, 170, S, "Il réfléchit depuis trois siècles. Il a presque fini."),
    ('Monomuet', 3, 86, 80, 98, 34, 0, 75, S, "Les lignes gravées sur lui sont une réponse. On a perdu la question."),
    ('Bugule', 1, 44, 52, 50, 48, 20, 170, K, "Un petit cube têtu. Il fait n'importe quoi, mais toujours pareil."),
    ('Erratum', 1, 74, 90, 74, 72, 0, 75, K, "Il a appris à aimer ses erreurs. Les corriger le chatouille."),
    ('Médusonge', 2, 72, 70, 64, 66, 0, 110, V, "Elle flotte dans les grottes et collectionne les rêves du matin."),
    ('Calculot', 0, 64, 68, 84, 42, 0, 110, R, "Il compte les grains de sable. Il recommence à chaque marée."),
    (
        'Ouiroir',
        3,
        110,
        84,
        80,
        62,
        0,
        0,
        '1:Flatterie,1:Étouffer,1:Mutisme,1:Berceuse,50:Néant',
        "Le reflet que Miroir s'est donné. Il sourit avant qu'on ait parlé.",
    ),
    (
        'Vérilumine',
        5,
        100,
        96,
        90,
        96,
        0,
        60,
        '1:Tirade,1:Réconfort,1:Grand élan,1:Plaidoyer,60:Dernier mot',
        "La flamme du Grand Phare. Elle éclaire aussi ce qu'on préférait cacher.",
    ),
]
SI = {s[0]: i for i, s in enumerate(SPECIES)}
ITEMS = [
    ('Diapason', 120, "Accorde un Écho sauvage affaibli."),
    ("Diapason d'or", 350, "S'accorde bien plus facilement."),
    ('Baume', 90, "Rend 30 PV à un Écho."),
    ('Grand baume', 240, "Rend 90 PV à un Écho."),
    ('Souvenir', 400, "Ranime un Écho évanoui."),
    ('Bouffée', 150, "Rend tout le Souffle en combat."),
]
# clé: (nom, portrait, équipe, argent, avant, après)
TRAINERS = {
    'noe1': ('Noé', 2, [('*', 5)], 150, "", ""),
    'lila': (
        'Lila',
        -1,
        [('Germot', 3), ('Bavardeau', 3)],
        80,
        "Tu as une lanterne qui parle ? Montre-moi ton équipe !",
        "Ta lanterne m'a félicitée d'avoir perdu avec élégance. Je la garde, ce compliment.",
    ),
    'tom': (
        'Tom',
        -1,
        [('Gribouï', 5)],
        90,
        "Pourquoi les nuages bougent ? Pourquoi tu passes ici ? Pourquoi on se bat ?",
        "Et pourquoi j'ai perdu ? Ah, ça, je crois savoir.",
    ),
    'marin1': (
        'Marin Yann',
        -1,
        [('Calculot', 7)],
        140,
        "Au pied du phare, on compte les vagues. Tu tiens le rythme ?",
        "Vingt-deux, vingt-trois... Zut, je dois tout recompter.",
    ),
    'isidore': ('Gardien Isidore', 3, [('Chutmite', 9), ('Scarabulle', 10), ('Logibou', 12)], 600, "", ""),
    'ref1': (
        'Reflet',
        7,
        [('Chutmite', 10), ('Chutmite', 11)],
        160,
        "Miroir dit que tu vas perdre. Miroir me dit toujours ce que j'espère.",
        "Il ne m'avait pas prévenu...",
    ),
    'ref2': (
        'Reflet',
        7,
        [('Bugule', 12), ('Cailloche', 12)],
        180,
        "Ces Échos seront plus calmes une fois silencieux. Ne te mêle pas de ça !",
        "Plus calmes... ou plus tristes. Je ne sais plus.",
    ),
    'ines': (
        'Inès',
        -1,
        [('Germot', 11), ('Gribouï', 12)],
        150,
        "Je me suis perdue exprès. On voit mieux les arbres.",
        "Continue vers l'est, tu verras les toits de Franchecombe.",
    ),
    'abel': (
        'Abel',
        -1,
        [('Bavardeau', 13), ('Scarabulle', 13)],
        170,
        "Mon Bavardeau raconte que tu triches !",
        "Il raconte aussi que j'ai gagné. Il est comme ça.",
    ),
    'marin2': (
        'Copiste Maud',
        -1,
        [('Lexicarabe', 15)],
        220,
        "Ici, on relit chaque phrase deux fois. Chaque combat aussi.",
        "Relu, corrigé, approuvé.",
    ),
    'verane': ('Gardienne Vérane', 4, [('Orateigle', 16), ('Calculot', 16), ('Lexicarabe', 18)], 900, "", ""),
    'gus': (
        'Spéléo Gus',
        -1,
        [('Cailloche', 16), ('Médusonge', 16)],
        220,
        "Écho ! ... écho ! ... Ah non, c'est toi.",
        "La sortie est au nord. Au nord. Au nord.",
    ),
    'ref3': (
        'Reflet',
        7,
        [('Phalénuit', 18), ('Erratum', 20)],
        260,
        "La Directrice Vesper est passée par ici. Elle, au moins, me rassure.",
        "Rassuré, oui. Aidé, je ne crois pas.",
    ),
    'noe2': ('Noé', 2, [('Orateigle', 19), ('Erratum', 20), ('*', 20)], 700, "", ""),
    'soeur': (
        'Soignante Rose',
        -1,
        [('Florilège', 21), ('Médusonge', 21)],
        280,
        "Prendre soin, ça demande des muscles aussi.",
        "Assieds-toi, bois quelque chose, puis monte voir Baptiste.",
    ),
    'baptiste': ('Gardien Baptiste', 5, [('Florilège', 22), ('Monomuet', 23), ('Pandamour', 25)], 1200, "", ""),
    'zoe': (
        'Grimpeuse Zoé',
        -1,
        [('Orateigle', 24), ('Tohubohu', 24)],
        320,
        "D'en haut, la tour a l'air toute petite.",
        "Courage. Le doute aussi fait avancer, s'il regarde où il marche.",
    ),
    'paul': ('Ermite Paul', -1, [('Monomuet', 25), ('Phalénuit', 25)], 340, "...", "... Bien joué."),
    'ref4': (
        'Reflet',
        7,
        [('Erratum', 25), ('Phalénuit', 26)],
        320,
        "Personne n'a jamais dit non dans cette tour.",
        "Non ? ... Non. Tiens. Ça fait du bien.",
    ),
    'ref5': (
        'Reflet',
        7,
        [('Monomuet', 26), ('Tohubohu', 27)],
        340,
        "Miroir trouve mes plans géniaux. Tous mes plans.",
        "Même celui-ci, visiblement.",
    ),
    'ref6': (
        'Reflet en chef',
        7,
        [('Phalénuit', 27), ('Lexicarabe', 27), ('Erratum', 28)],
        500,
        "La Directrice ne reçoit personne qui la contredise.",
        "Alors monte. Elle en a besoin, je crois.",
    ),
    'vesper': (
        'Directrice Vesper',
        6,
        [('Phalénuit', 28), ('Florilège', 28), ('Monomuet', 29), ('Erratum', 30)],
        2000,
        "",
        "",
    ),
    'miroir': ('Miroir', -1, [('Ouiroir', 32)], 0, "", ""),
    'noe3': ('Noé', 2, [('Orateigle', 31), ('Erratum', 31), ('Médusonge', 32), ('*', 33)], 1500, "", ""),
}


# personnages : caractère -> (apparence, direction 0bas 1haut 2gauche 3droite, action, options)
def talk(look, d, text, **k):
    return (look, d, ('talk', text), k)


def tr(look, d, key, sight=4, **k):
    return (look, d, ('trainer', key), dict(sight=sight, **k))


def item(name, n=1):
    return ('item', 0, ('item', name, n), {})


def ev(look, d, fn, **k):
    return (look, d, ('event', fn), k)


MAPS = {}


def M(key, name, mood, song, rows, npc={}, doors=[], links={}, wild=[], signs=[], style='', ground='.'):
    rows = [r for r in rows.strip('\n').split('\n')]
    MAPS[key] = dict(
        name=name,
        mood=mood,
        song=song,
        rows=rows,
        npc=npc,
        doors=doors,
        links=links,
        wild=wild,
        signs=signs,
        style=style,
        ground=ground,
    )


M(
    'brumeval',
    'Brumeval',
    'day',
    'town',
    '''
TTTTTTTTTTT^^TTTTTTTTTTT
TTTTTTTTTTT::TTTTTTTTTTT
TT.........::.........TT
TT.Hxxxx...::...hxxxx.TT
TT.xxxxx.,.::.,.xxxxx.TT
TT.xxxxx.,.::.,.xxxxx.TT
TT.xx:xx...::...xx:xx.TT
TT...:::::::::::::....TT
TT..S....::::::...2...TT
TT,.....::____::....,.TT
TT......::____::......TT
TT.Axxxx.::::::..===..TT
TT.xxxxx...::....,.,..TT
TT.xxxxx...::....===..TT
TT.xx:xx...::.........TT
TT...::::::::..1..~~~~~~
TT.S.......:...~~~~~~~~~
TT,........:..~~~~~~~~~~
TTTTTTTTT..:.~~~~~~~~~~~
TTTTTTTTTT...~~~~~~~~~~~''',
    npc={
        '1': talk(
            'marin',
            3,
            "Hier soir encore, le Grand Phare éclairait toute la baie. Ce matin, plus rien. Même les mouettes chuchotent.",
        ),
        '2': talk(
            'fille',
            0,
            "Avant, je demandais à Claude pourquoi la mer est salée. Il me répondait, puis il me demandait ce que MOI j'en pensais.",
        ),
    },
    doors=[('maison',), ('chaum1',), ('atelier',)],
    links={
        '^': (
            'sentier',
            'v',
            'STARTER',
            "CLAUDE|Attends ! Dans les hautes herbes, il faut un partenaire. Passons d'abord à l'atelier de Colombe, au sud-ouest du village.",
        )
    },
    signs=[
        "Brumeval. Le village où les histoires commencent tôt.",
        "Atelier de Colombe. Entrez sans frapper, je n'entends rien.",
    ],
)
M(
    'sentier',
    'Sentier des Murmures',
    'day',
    'route',
    '''
TTTTTTTT^^TTTTTTTT
TTTTTTTT::TTTTTTTT
TT..""".::..,...TT
TT.""""":::::...TT
TT."""""..."::..TT
TT..""".,.3.:...TT
TTTTTTT.....:.TTTT
TTTTTTT..::::.TTTT
TT5.....::....."TT
TT......:...""""TT
TT=====.:..."""""T
TT......::..""""TT
TT..2....:....""TT
TT.......::::...TT
TT."""TT....:...TT
TT""""TTTT..::.,TT
TT"""""TTT...:..TT
TT.""""...S..:..TT
TT......::::::4.TT
TT.1....:.......TT
TTTTTT..:..TTTTTTT
TTTTTTT::TTTTTTTTT
TTTTTTTvvTTTTTTTTT''',
    npc={
        '1': talk(
            'vieux',
            0,
            "Les Échos naissent des mots qu'on se dit. Affaiblis-les, puis fais sonner un Diapason. S'ils sont d'accord, ils te suivent.",
        ),
        '2': tr('fille', 3, 'lila', 5),
        '3': tr('gars', 3, 'tom', 3),
        '4': item('Baume', 4),
        '5': item('Diapason', 3),
    },
    links={'v': ('brumeval', '^'), '^': ('port', 'v')},
    wild=[('Bavardeau', 2, 4, 35), ('Germot', 2, 4, 30), ('Gribouï', 3, 5, 20), ('Chutmite', 3, 5, 15)],
    signs=["Sentier des Murmures. Au nord : Port-Question. Tenir B pour courir."],
)
M(
    'port',
    'Port-Question',
    'day',
    'town',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTTTT
TT....................~~~~~~
TT.Hxxxx..Lxxx........~~~~~~
TT.xxxxx..xxxx..,..,..~~~~~~
TT.xxxxx..xxxx...3....~~~~~~
TT.xx:xx..xxxx.......~~~~~~~
TT...:....xxxx......~~~~~~~~
TT...:....xxxx......~~~~~~~~
TT...:....x:xx.S..4.~~~~~~~~
TT..,:_____:_____.@.~~~~~~~~
TT...:___________....~~~~~~~
TT...:__!_____!__....TTTTTTT
TT...::::::::::::::::::::::>
TT....:__________.::::::::::>
TT..S.:.............1.TTTTTT
TT.Cxxxx.:.Mxxxx....,.TTTTTT
TT.xxxxx.:.xxxxx.....,TTTTTT
TT.xxxxx.:.xxxxx.2....TTTTTT
TT.xx:xx.:.xx:xx......TTTTTT
TT...:::::::::........TTTTTT
TTTTTTTT::TTTTTTTTTTTTTTTTTT
TTTTTTTTvvTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': ev('reflet', 2, 'gate_port', hide='L1'),
        '2': talk(
            'gars',
            0,
            "Miroir de poche ! Tu lui poses une question, il répond OUI. C'est reposant. Enfin... au début.",
        ),
        '3': talk(
            'marin',
            3,
            "Isidore a installé trois livres dans le phare. Lis-les avant de lui parler, il adore interroger les gens.",
        ),
        '4': ev('octave', 0, 'octave', show='FIN'),
    },
    doors=[('chaum2',), ('phare1',), ('halte',), ('marche',)],
    links={'v': ('sentier', '^'), '>': ('bois', '<')},
    signs=["Phare de la Curiosité. Gardien : Isidore.", "Halte à gauche, marché à droite, questions partout."],
)
M(
    'bois',
    'Bois des Non-Dits',
    'forest',
    'route',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
TT8..."""TTTT......TTTTTTTTTTT
TT.6..""""TT..""""..TTTT...7TT
TT....""""TT.""""""..TT....."T
TTTT.TTTTTTT.""""""..TT..""""T
TTTT.TTTTTTT..""""...TT..""""T
TTTT:::::...2........TT...:::>
<::::TTT::...TTTTTTTTTTT..:::>
<:..,TTTT:...TTTTTTTTTTT..:TTT
TT...TTTT:::::::...4..:::::TTT
TT.S.TTTT......:::::::::...TTT
TTTTTTTTTTTT.....,...TT..""TTT
TT"""""TTTTT.."""""..TT.""""TT
TT""""""..TT..""""""3TT.""""TT
TT.""""".......""""..TT..5.."T
TT..1........TTTTTTTTTTTTTTTTT
TTTTTTTTTTTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': tr('fille', 3, 'ines', 4),
        '2': tr('reflet', 0, 'ref1', 4),
        '3': tr('gars', 1, 'abel', 4),
        '4': tr('reflet', 0, 'ref2', 3),
        '5': item("Diapason d'or", 1),
        '6': item('Grand baume', 1),
        '7': item('Souvenir', 1),
        '8': ev('eRacinelle', 0, 'legend', show='CHAMP', hide='LG_R'),
    },
    links={'<': ('port', '>'), '>': ('franche', '<')},
    wild=[
        ('Chutmite', 8, 11, 25),
        ('Gribouï', 9, 11, 25),
        ('Scarabulle', 9, 12, 25),
        ('Germot', 9, 11, 15),
        ('Médusonge', 11, 12, 10),
    ],
    signs=["Bois des Non-Dits. Les arbres gardent ce qu'on n'ose pas dire. Soyez gentils avec eux."],
)
M(
    'franche',
    'Franchecombe',
    'dusk',
    'town',
    '''
TTTTTTTTTTTT^^TTTTTTTTTTTT
TT..........::..........TT
TT.Lxxx.....::....hxxxx.TT
TT.xxxx..#..::..#.xxxxx.TT
TT.xxxx.....::....xxxxx.TT
TT.xxxx.,...::...,xx:xx.TT
TT.xxxx.....::......:...TT
TT.xxxx..::::::::::::...TT
TT.x:xx..:______:.......TT
TT..::::::__!!__:..1..,.TT
TT.S.....:______:.......TT
<::::::::::::::::.......TT
<:::::::::::::::::::....TT
TT....:.......:....,....TT
TT.Cxxxx...Mxxxx....2...TT
TT.xxxxx.,.xxxxx..~~~~..TT
TT.xxxxx...xxxxx.~~~~~~.TT
TT.xx:xx...xx:xx.~~~~~~.TT
TT...::::::::.....~~~~..TT
TTTTTTTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': talk(
            'vieux',
            2,
            "Un jour, Claude nous a dit que la digue allait céder. Personne ne voulait l'entendre. On l'a réparée quand même. Elle a tenu.",
        ),
        '2': talk(
            'fille',
            0,
            "Ma soeur a demandé à Miroir si sa soupe était bonne. Il a dit oui. On a tous goûté. Miroir ment.",
        ),
    },
    doors=[('phare2',), ('chaum3',), ('halte',), ('marche',)],
    links={
        '<': ('bois', '>'),
        '^': (
            'grotte',
            'v',
            'L2',
            "CLAUDE|La grotte est au nord, mais Vérane détient la deuxième Lueur. Son phare est juste à l'ouest de la place.",
        ),
    },
    signs=["Phare de l'Honnêteté. Gardienne : Vérane."],
)
M(
    'grotte',
    'Grotte des Résonances',
    'cave',
    'cave',
    '''
wwwwwwwwwwwwww^^wwwwwwww
wwwwwwwwwwwwww..wwwwwwww
ww....www..........wwwww
ww.k...ww..........k.www
ww..5..ww.###....##...ww
ww.........##..3......ww
www..........www......ww
wwwwww.k....wwwww..####w
ww..........wwwww.....ww
ww..##....k.wwwww..4..ww
ww..##......wwwwwwwwwwww
ww......1...........k.ww
wwwww................www
wwwwwwwww....##......www
ww....www....##...2...ww
ww..6.www.............ww
ww.........wwwwwww..k.ww
wwww.......wwwwwwwwwwwww
wwwwwwww..wwwwwwwwwwwwww
wwwwwwwwvvwwwwwwwwwwwwww''',
    npc={
        '1': tr('marin', 3, 'gus', 5),
        '2': tr('reflet', 2, 'ref3', 5),
        '3': ev('noe', 0, 'noe_cave', hide='NOE2', sight=4),
        '4': item("Diapason d'or", 2),
        '5': item('Souvenir', 1),
        '6': item('Grand baume', 2),
    },
    links={'v': ('franche', '^'), '^': ('soindre', 'v')},
    wild=[('Cailloche', 14, 17, 35), ('Médusonge', 14, 17, 25), ('Bugule', 14, 18, 25), ('Chutmite', 14, 16, 15)],
    style='cave',
    ground='o',
)
M(
    'soindre',
    'Soindre',
    'snow',
    'town',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTT
TT..........Lxxx.......TTT
TT.Hxxxx....xxxx...,....TT
TT.xxxxx....xxxx......#.TT
TT.xxxxx..!.xxxx.!......TT
TT.xx:xx....xxxx........TT
TT...:......xxxx........TT
TT...:......x:xx.S......TT
TT...:.......:.....::::::>
TT...:::::::::::::::::::::>
TT.......:...........TTTTT
TT.Cxxxx.:.Mxxxx.....TTTTT
TT.xxxxx.:.xxxxx.1...TTTTT
TT.xxxxx.:.xxxxx...~~~~~TT
TT.xx:xx.:.xx:xx..~~~~~~TT
TT...:::::::::.2..~~~~~~TT
TT.......::........~~~~.TT
TTTTTTTT.::.TTTTTTTTTTTTTT
TTTTTTTTT::TTTTTTTTTTTTTTT
TTTTTTTTTvvTTTTTTTTTTTTTTT''',
    npc={
        '1': talk(
            'fille', 0, "Baptiste dit que prendre soin de quelqu'un, ce n'est pas lui donner tout ce qu'il réclame."
        ),
        '2': talk('gars', 3, "Il neige même en été ici. Claude dit que c'est l'altitude. Moi je dis que c'est joli."),
    },
    doors=[('chaum4',), ('phare3',), ('halte',), ('marche',)],
    links={
        'v': ('grotte', '^'),
        '>': (
            'crete',
            '<',
            'L3',
            "CLAUDE|La Crête du Doute est rude. Voyons Baptiste avant : la troisième Lueur nous manque.",
        ),
    },
    signs=["Phare du Soin. Gardien : Baptiste. Essuyez vos pieds."],
)
M(
    'crete',
    'Crête du Doute',
    'snow',
    'route',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
TT8.....TTTT.Zxxxxx.TT...Lxxx.TT
TT.6....TTTT.xxxxxx.TT...xxxx.TT
TT..""..TTTT.xxxxxx.TT...xxxx.TT
TT."""".TTTT.xxxxxx.TT...xxxx.TT
TT."""""TTTT.xxxxxx.TT.!.xxxx!TT
TT..""""..##.xxxxxx.TT...xxxx.TT
TT...."""..#.xxxxxx.TT...x:xx.TT
TTTT..."""...xxx:xx.TT....:...TT
TTTTTT......._____._.7....:...TT
TTT..........____________::...TT
<::::....2...____________::.""TT
<:::::::::::::::::S......"""""TT
TTT....:::::::::....."""""""""TT
TT..""""......#..1.."""""""""#TT
TT."""""".####......""""""".##TT
TT.""""""###~~~~...5.""""...##TT
TT..3""".##~~~~~~........TTTTTTT
TTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': tr('fille', 2, 'zoe', 5),
        '2': tr('vieux', 0, 'paul', 3),
        '3': item('Souvenir', 2),
        '5': ev('colombe', 0, 'camp'),
        '6': item("Diapason d'or", 3),
        '7': ev('noe', 2, 'noe_gate', hide='L4'),
        '8': ev('eTempêtrice', 0, 'legend', show='CHAMP', hide='LG_T'),
    },
    doors=[('tour1',), ('grand',)],
    links={'<': ('soindre', '>')},
    wild=[
        ('Orateigle', 22, 25, 20),
        ('Tohubohu', 22, 25, 20),
        ('Phalénuit', 22, 25, 20),
        ('Lexicarabe', 22, 25, 15),
        ('Calculot', 21, 24, 15),
        ('Bugule', 21, 23, 10),
    ],
    signs=["À gauche, la Tour Miroir. À droite, le Grand Phare. Devant, vos doutes."],
)
I = dict(mood='int', song='town', ground='_')
M(
    'maison',
    'Chez toi',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wbbd______p_mcww
ww_____________w
ww__rrrrr__tt__w
ww__rrrrr__tt__w
ww__rrrrr__1___w
wwp____________w
www____DD_____ww
wwwwwwwwwwwwwwww''',
    npc={'1': ev('marin', 0, 'papa')},
    **I,
)
M(
    'atelier',
    'Atelier de Colombe',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wbbbmm____mmbbbw
w______________w
w______1_______w
w____tttt______w
w______________w
w__2_rrrr__p_p_w
w____rrrr______w
w______DD______w
wwwwwwwwwwwwwwww''',
    npc={'1': ev('colombe', 0, 'colombe'), '2': ev('noe', 3, 'noe_lab', hide='NOE1')},
    **I,
)
M(
    'halte',
    'La Halte',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wp_mm______bb_pw
w____1___3_____w
w___cccc____tt_w
w____________2_w
w___rrrr_______w
wp__rrrr______pw
w_____DD_______w
wwwwwwwwwwwwwwww''',
    npc={'1': ev('colombe', 0, 'halte', look2=1), '2': ev('gars', 2, 'halte_tip'), '3': ev('livre', 0, 'annonces')},
    **I,
)
M(
    'marche',
    'Marché',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wbbb__bbbbb__bbw
w___1__________w
w__ccc__bb__bb_w
w_______bb__bb_w
w______________w
wp____________pw
w_____DD_______w
wwwwwwwwwwwwwwww''',
    npc={'1': ev('gars', 0, 'marche')},
    **I,
)
HOUSE = '''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wbb_d____p__bbww
ww_____________w
ww__rrrr___tt__w
ww__rrrr_1_tt__w
ww_____________w
www___DD______ww
wwwwwwwwwwwwwwww'''
M(
    'chaum1',
    'Chez Noé',
    rows=HOUSE,
    npc={
        '1': talk(
            'vieux',
            2,
            "Noé est mon petit-fils. Il veut tant qu'on lui dise qu'il est fort qu'il oublie de demander comment le devenir.",
        )
    },
    **I,
)
M('chaum2', 'Maison du port', rows=HOUSE, npc={'1': ev('vieux', 2, 'wheel')}, **I)
M('chaum3', 'Maison de Franchecombe', rows=HOUSE, npc={'1': ev('gars', 2, 'gift')}, **I)
M(
    'chaum4',
    'Maison de Soindre',
    rows=HOUSE,
    npc={
        '1': talk(
            'fille',
            2,
            "Vesper a grandi ici. Un hiver, tout le monde lui a dit que son petit frère guérirait. Personne n'a osé lui dire la vérité. Depuis, elle ne supporte plus le doute.",
        )
    },
    **I,
)
P = dict(mood='phare', song='phare', style='phare', ground='_')
M(
    'phare1',
    'Phare de la Curiosité',
    rows='''
wwwwwwwwwwwwwww
wwwwwwwwwwwwwww
wbbp___1___pbbw
w_____rrr_____w
w__2__rrr__3__w
w_____rrr_____w
wwwww_rrr_wwwww
wwwww_rrr_wwwww
wp____rrr____pw
w__5__rrr__4__w
w_____rrr_____w
w______D______w
wwwwwwwwwwwwwww''',
    npc={
        '1': ev('isidore', 0, 'isidore'),
        '2': ev('livre', 0, 'livre1'),
        '3': ev('livre', 0, 'livre2'),
        '4': ev('livre', 0, 'livre3'),
        '5': tr('marin', 3, 'marin1', 4),
    },
    **P,
)
M(
    'phare2',
    "Phare de l'Honnêteté",
    rows='''
wwwwwwwwwwwwwww
wwwwwwwwwwwwwww
wbbp___1___pbbw
w_____rrr_____w
w_____rrr_____w
wwwwww_6_wwwwww
wwwwww_r_wwwwww
w_2____3____4_w
w_____________w
w_____rrr_____w
w_5___rrr____pw
w______D______w
wwwwwwwwwwwwwww''',
    npc={
        '1': ev('verane', 0, 'verane'),
        '2': ev('statue', 0, 'statue1'),
        '3': ev('statue', 0, 'statue2'),
        '6': ev('statue', 0, 'porte', hide='PORTE'),
        '4': ev('statue', 0, 'statue3'),
        '5': tr('fille', 3, 'marin2', 4),
    },
    **P,
)
M(
    'phare3',
    'Phare du Soin',
    rows='''
wwwwwwwwwwwwwww
wwwwwwwwwwwwwww
wp_d___1___d_pw
w_____rrr_____w
w__2__rrr_____w
w_____rrr_____w
wwwwww_r_wwwwww
wwwwww_r_wwwwww
w_d___rrr___d_w
w_____rrr_____w
w_p__3rrr___p_w
w______D______w
wwwwwwwwwwwwwww''',
    npc={'1': ev('baptiste', 0, 'baptiste'), '2': ev('e17', 0, 'malade'), '3': tr('fille', 3, 'soeur', 3)},
    **P,
)
T = dict(mood='tower', song='cave', style='tower', ground='_')
M(
    'tour1',
    'Tour Miroir, hall',
    rows='''
wwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwww
w__s__s_>_s__s__w
w_______________w
w_______1_______w
wwwwwww___wwwwwww
wwwwwww___wwwwwww
w___________3___w
w__k____r____k__w
w_______r_______w
w__s___2r____s__w
w_______D_______w
wwwwwwwwwwwwwwwww''',
    npc={
        '1': tr('reflet', 0, 'ref4', 3),
        '2': ev('gars', 1, 'tour_visiteur'),
        '3': ev('reflet', 0, 'club', show='FIN'),
    },
    links={'>': ('tour2', '<')},
    **T,
)
M(
    'tour2',
    'Tour Miroir, galerie',
    rows='''
wwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwww
w>___1_______s__w
w____________s__w
wwwwwwwwwwww____w
wwwwwwwwwwww_2__w
w_______________w
w__s__s__s______w
w___wwwwwwwwwwwww
w3__wwwwwwwwwwwww
w______________<w
w__k____k_______w
wwwwwwwwwwwwwwwww''',
    npc={'1': tr('reflet', 3, 'ref6', 5), '2': tr('reflet', 2, 'ref5', 3), '3': item('Grand baume', 3)},
    links={'<': ('tour1', '>'), '>': ('tour3', '<')},
    **T,
)
M(
    'tour3',
    'Tour Miroir, sommet',
    rows='''
wwwwwwwwwwwwwww
wwwwwwwwwwwwwww
w_k_s__2__s_k_w
w_____rrr_____w
w_____r1r_____w
w_____rrr_____w
w_s___rrr___s_w
w_____rrr_____w
w__3__rrr__4__w
w______<______w
wwwwwwwwwwwwwww''',
    npc={
        '1': ev('vesper', 0, 'vesper', hide='L4'),
        '2': ev('e25', 0, 'miroir_fin', hide='MIR_OFF'),
        '3': ev('noe', 3, 'noe_heal', show='TOUR', hide='L4'),
        '4': ev('e25', 2, 'miroir_ami', show='CHAMP', hide='LG_M'),
    },
    links={'<': ('tour2', '>')},
    **T,
)
M(
    'grand',
    'Grand Phare',
    rows='''
wwwwwwwwwwwwwww
wwwwwwwwwwwwwww
wbbp___1___pbbw
w_____rrr_____w
w__!__r3r__!__w
w_____rrr_____w
wwwwww_r_wwwwww
wwwwww_r_wwwwww
w_____r2r_____w
w_!___rrr___!_w
w_____rrr_____w
w______D______w
wwwwwwwwwwwwwww''',
    npc={
        '1': ev('e26', 0, 'verilumine', hide='VERI'),
        '2': ev('noe', 0, 'noe_final', hide='NOE3'),
        '3': ev('claude', 0, 'claude_duel', show='CHAMP', hide='FIN3'),
    },
    **P,
)
SONGS = {  # t: tempo (images par double-croche). Compositions originales. a: chant, b: accords, c: basse, d: batterie
    'title': (
        8,
        'o5 g4 e2g2 a6 g2 e4 c2d2 e8 f4 d2f2 a4 g2f2 e2d2 c4 d8 g4 e2g2 >c6 <b2 a4 f2a2 g8 a2g2 f2e2 d2e2 f2d2 c12 r4',
        'o4 c2e2g2e2 f2a2>c2<a2 c2e2g2e2 c2e2g2e2 d2f2a2f2 g2b2>d2<b2 c2e2g2e2 g2b2>d2<b2 c2e2g2e2 a2>c2e2c2 <f2a2>c2<a2 c2e2g2e2 d2f2a2f2 g2b2>d2<b2 c2e2g2e2 c2e2g4',
        'o3 c8 f8 c8 c8 d8 g8 c8 g8 c8 a8 f8 c8 d8 g8 c8 c8',
        'r16',
    ),
    'town': (
        7,
        'o5 e2g2 a2g2 e4 d2c2 d4 e2d2 c8 a2>c2 d2c2 <a4 g2e2 g8 r8 e2g2 a2g2 >c4 <b2a2 g4 e2g2 a8 f2a2 g2e2 d4 e2d2 c8 r8',
        'o4 c2g2e2g2 c2g2e2g2 <g2>d2<b2>d2 <a2>e2c2e2 <f2>c2<a2>c2 c2g2e2g2 c2g2e2g2 <g2>d2<b2>d2 c2g2e2g2 <a2>e2c2e2 c2g2e2g2 <f2>c2<a2>c2 <f2>c2<a2>c2 <g2>d2<b2>d2 c2g2e2g2 c2g2e4',
        'o3 c8 c8 <g8 a8 f8 >c8 c8 <g8 >c8 <a8 >c8 <f8 f8 g8 >c8 c8',
        'h4 h2h2',
    ),
    'route': (
        6,
        'o5 c2e2 g4 f2e2 d2e2 f4 a4 g8 e2f2 g2>c2 <b2a2 g2f2 e2d2 e2c2 d8 c2e2 g4 >c2<b2 a2g2 f4 a2>c2 <b8 a2g2 f2e2 d2g2 f2d2 c12 r4',
        'o4 e4 g4 e4 g4 f4 a4 d4 g4 e4 g4 f4 a4 c4 e4 d4 g4 e4 g4 a4 e4 f4 a4 d4 g4 f4 a4 d4 g4 e4 g4 e4 r4',
        'o3 c4 <g4 >c4 <g4 >f4 c4 <g4 >d4 c4 <g4 >f4 c4 <a4 >e4 <g4 >d4 c4 <g4 a4 >e4 <f4 >c4 <g4 >d4 <f4 >c4 <g4 >d4 c4 <g4 >c4 c4',
        'k4 h2h2 s4 h2h2',
    ),
    'cave': (
        9,
        'o4 a6 >c2 <b4 e4 a8 r8 >d6 c2 <b4 g4 e8 r8 a6 >c2 e4 d4 c2<b2 a4 g+8 a16',
        'o4 e2r2 c2r2 e2r2 c2r2 d2r2 <b2r2 >e2r2 c2r2 e2r2 c2r2 f2r2 d2r2 d2r2 <b2r2 >e2r2 r4',
        'o2 a16 a16 >d16 <e16 a16 f16 e16 a16',
        'r8 h2 r6',
    ),
    'phare': (
        8,
        'o5 c4 g4 f2e2 d4 e4 c4 <g8 a4 >e4 d2c2 <b4 >c4 d4 e8 c4 g4 a2g2 f4 e4 a4 g8 f2e2 d2c2 <b4 >d4 c16',
        'o4 e4 g4 c4 g4 d4 g4 <b4 >g4 c4 e4 <a4 >e4 d4 g4 <b4 >d4 e4 g4 c4 g4 f4 a4 c4 e4 d4 f4 <b4 >d4 e4 g4 e8',
        'o3 c16 <g16 a16 g16 >c16 <f16 g16 >c16',
        'r16',
    ),
    'battle': (
        5,
        'o5 a2r2a2>c2 <b2a2 g2a2 e4 a2b2 >c2<b2 a2g2 f2r2f2a2 g2f2 e2f2 d4 e2f2 g+4 b4 a2r2a2>c2 e4 d2c2 <b2g2 b2>d2 c4 <a4 f2a2 >c2<a2 b2g+2 e2g+2 a8 r8',
        'o4 a1e1a1e1a1e1a1e1 g1e1g1e1g1e1g1e1 a1e1a1e1a1e1a1e1 g1e1g1e1g1e1g1e1 f1c1f1c1f1c1f1c1 d1a1d1a1d1a1d1a1 e1b1e1b1e1b1e1b1 a1e1a1e1a1e1a1e1 a1e1a1e1a1e1a1e1 g1d1g1d1g1d1g1d1 a1e1a1e1a1e1a1e1 f1c1f1c1f1c1f1c1 e1b1e1b1e1b1e1b1 a1e1a1e1a1e1a1e1',
        'o3 a2a2>a2<a2 g2g2>g2<g2 a2a2>a2<a2 e2e2>e2<e2 f2f2>f2<f2 d2d2>d2<d2 e2e2>e2<e2 e2e2g+2b2 a2a2>a2<a2 g2g2>g2<g2 a2a2>a2<a2 f2f2>f2<f2 e2e2>e2<e2 a2a2a4',
        'k2h2 s2h2 k2k2 s2h2',
    ),
    'boss': (
        5,
        'o5 d2d2 f2d2 g+4 g2f2 d4 c+2d2 f4 e2c+2 d2d2 a2d2 >c4 <a+2a2 g2f2 e2f2 d4 r4 a2a2 >c2<a2 >d4 c2<a2 a+2a2 g2f2 e2g2 a4 d2f2 a2>d2 c+2<a2 e2c+2 d12 r4',
        'o4 d1a1d1a1 f1a1f1a1 d1g+1d1g+1 f1g+1f1g+1 d1a1d1a1 f1a1f1a1 c+1g1c+1g1 e1g1e1g1 d1a1d1a1 f1a1f1a1 c1a1c1a1 d1a+1d1a+1 g1a+1g1a+1 e1a1e1a1 d1a1d1a1 d1a1d2',
        'o2 d2d2>d2<d2 g+2g+2>g+2<g+2 d2d2>d2<d2 a2a2>a2<a2 d2d2>d2<d2 f2f2>f2<f2 g2g2a2a2 d2d2>d2<d2',
        'k2h2 s2k2 k2h2 s2s2',
    ),
    'win': (
        6,
        'o5 g2g2 g2>c2 <b2a2 g4 a2b2 >c4 <g2e2 f2a2 g2f2 e2d2 c4 e4 c8',
        'o4 e4 e4 f4 d4 f4 e4 c4 f4 d4 g4 e4 g4 e8',
        'o3 c4 c4 f4 g4 f4 c4 c4 f4 g4 g4 c4 g4 c8',
        'k4 h4 s4 h4',
    ),
}
