"""Les villes ajoutées au voyage, leurs maisons, leurs habitants et leurs dresseurs.

Chaque ville est un chapitre : un lieu, une personne qui le porte, un problème, et ce qu'on en apprend. Les scènes
jouées sont dans src/histoire/villes1.c et villes2.c ; ici, on place les gens et on écrit ce qu'ils disent en passant.
Les listes s'allongent toujours par la fin : les sauvegardes en dépendent.
"""

import content as C
from content import M, voix, tr, ev, item, HOUSE, I
from contenu2 import E

C.FLAGS2 += [
    # acte I
    'MOULIN', 'NID', 'ELEVE1', 'ELEVE2', 'ELEVE3',
    'FUITE1', 'FUITE2', 'FUITE3', 'DIGUE',
    'MINEUR1', 'MINEUR2', 'MINEUR3', 'FILON',
    'HIVER', 'CHOEUR',
    # acte II
    'COUPLET1', 'COUPLET2', 'COUPLET3', 'OASIS',
    'LAMPE1', 'LAMPE2', 'LAMPE3', 'BARQUES',
    'MEM_LUCIEN', 'MEM_ELIAS', 'MEM_PAGE', 'MEMOIRE',
]  # fmt: skip

C.TRAINERS.update(
    {
        'colin': (
            'Apprenti Colin',
            -1,
            [('Germot', 5), ('Chutmite', 6)],
            110,
            "Le moulin ne tourne plus, alors je m'entraîne. À quoi ? Je n'ai pas demandé.",
            "J'aurais dû poser la question avant de commencer.",
        ),
        'maelle': (
            'Éclusière Maëlle',
            -1,
            [('Médusonge', 15), ('Bavardeau', 15)],
            230,
            "Je surveille le niveau de l'eau. Et le tien, tant qu'on y est.",
            "Niveau correct. Le tien, je veux dire. Pour l'eau, il y a des jours où je dors mal.",
        ),
        'nestor': (
            'Maçon Nestor',
            18,
            [('Cailloche', 16), ('Scarabulle', 16), ('Cailloche', 18)],
            700,
            "",
            "",
        ),
        'ref7': (
            'Reflet',
            7,
            [('Bugule', 19), ('Phalénuit', 20)],
            280,
            "On ferme la galerie. Ordre de personne. Miroir a dit que c'était une bonne idée.",
            "S'il y a encore des gens dedans, il aurait pu le préciser...",
        ),
        'faustin': (
            'Faustin',
            20,
            [('Erratum', 20), ('Orateigle', 21), ('Phalénuit', 22)],
            1500,
            "",
            "",
        ),
        'odile': (
            'Choriste Odile',
            -1,
            [('Orateigle', 24), ('Carillourd', 25)],
            330,
            "Ici, on chante tous pareil. Pour se battre aussi, tu verras, je fais comme tout le monde.",
            "J'ai changé d'attaque au dernier moment. Toute seule ! Tu as vu ?",
        ),
        'celeste': (
            'Céleste',
            17,
            [('Florilège', 25), ('Carillourd', 25), ('Orateigle', 27)],
            1300,
            "",
            "",
        ),
        'idir': (
            'Caravanier Idir',
            -1,
            [('Dunard', 37), ('Cactounet', 38)],
            460,
            "Trois jours qu'on tourne en rond. Ça donne envie de se battre avec quelqu'un.",
            "Ça va mieux. Je tourne toujours en rond, mais de bonne humeur.",
        ),
        'shera': (
            'Caravanière Shéra',
            22,
            [('Origrue', 38), ('Dunard', 39), ('Oasilence', 39), ('Boussolin', 40)],
            1700,
            "",
            "",
        ),
        'soizic': (
            'Matelote Soizic',
            -1,
            [('Ondulune', 46), ('Crapolémique', 46)],
            600,
            "Personne ne sort en mer. Personne ne sait pourquoi. Alors on s'entraîne sur le quai.",
            "Bien envoyé. Tu ferais un bon équipage.",
        ),
        'corentin': (
            'Capitaine Corentin',
            23,
            [('Homardeur', 47), ('Murénigme', 47), ('Récifée', 48), ('Encrevague', 49)],
            2600,
            "",
            "",
        ),
        'oubli': (
            'Souvenir perdu',
            -1,
            [('Gommorphe', 56), ('Moutonoir', 56), ('Loubrouillard', 57)],
            800,
            "Je suis le souvenir d'une dispute. Personne ne se rappelle avec qui. Toi, peut-être ?",
            "C'était pour une histoire de chaise. Je te remercie, je vais pouvoir me calmer.",
        ),
    }
)

# ---------------------------------------------------------------- Moulin-Soufflé
M(
    'moulin',
    'Moulin-Soufflé',
    'day',
    'town',
    '''
TTTTTTTTTTTT^^TTTTTTTTTTTT
TT..........::....,,,...TT
TT.,,,......::...hxxxx..TT
TT.Vxxx..,..::...xxxxx..TT
TT.xxxx.....::...xxxxx..TT
TT.xxxx..!..::.!.xx:xx..TT
TT.xxxx.....::.....:....TT
TT.x:xx..4..::.....:....TT
TT..:::::::::::::::::...TT
TT.......:______:..2....TT
TT.S..1..:__3___:.....S.TT
TT.......:______:..5....TT
TT..""...:::::::::::....TT
TT.Cxxxx....::....Mxxxx.TT
TT.xxxxx....::....xxxxx.TT
TT.xxxxx.6..::..7.xxxxx.TT
TT.xx:xx....::....xx:xx.TT
TT...::::::::::::::::...TT
TT,,........::..Hxxxx,,.TT
TT""".......::..xxxxx...TT
TT""""...,..::..xxxxx...TT
TT""""......::..xx:xx...TT
TT."""......:::::::.....TT
TTTTTTTTTTTT::TTTTTTTTTTTT
TTTTTTTTTTTTvvTTTTTTTTTTTT''',
    npc={
        '1': voix(
            'dame',
            0,
            ('', "Le moulin s'est arrêté il y a neuf jours. On ne l'a pas remarqué tout de suite. On s'est juste mis à parler moins fort."),
            ('MOULIN', "Tu entends ? Toc, toc, toc. Ça m'agaçait, avant. Je ne savais pas que c'était le bruit de la maison."),
            ('FIN', "On a mis une lanterne en haut du moulin. La nuit, elle tourne avec les ailes. Les enfants comptent les tours."),
            ('FIN2', "Mathurin est parti trois jours voir son cousin, de l'autre côté de l'eau. Il est revenu avec quatorze pains et une dispute."),
        ),
        '2': voix(
            'enfant',
            0,
            ('', "Avant, je demandais pourquoi à tout le monde. Maintenant j'ai un Miroir de poche. Il dit que j'ai déjà tout compris."),
            ('MOULIN', "J'ai rendu mon Miroir de poche. Je préfère Maîtresse Craie : elle, au moins, elle dit que j'ai faux."),
            ('FIN', "Plus tard, je serai gardien de phare. Ou un moulin. Je n'ai pas décidé."),
        ),
        '3': ev('faustin', 0, 'faustin1', hide='MOULIN'),
        '4': voix(
            'vieux',
            3,
            ('', "Le moulin de Mathurin est là, juste à l'ouest. Il n'ouvre plus aux curieux. Enfin, il n'y a plus de curieux."),
            ('MOULIN', "J'ai demandé à Mathurin comment marchait son moulin. Quarante ans que je passe devant. C'est passionnant !"),
        ),
        '5': tr('gars', 2, 'colin', 4),
        '6': voix(
            'choriste',
            0,
            ('', "Il y a un monsieur au grand chapeau sur la place. Il est charmant. Il m'a dit que j'avais raison avant que je parle."),
            ('MOULIN', "Le monsieur au chapeau est parti vers le nord, avec sa valise. Elle tintait."),
            ('FILON', "On raconte que l'homme au chapeau porte des pierres, là-haut, à Filon-Clair. Ça lui fera les bras."),
        ),
        '7': item('Baume', 1),
    },
    doors=[('ecole',), ('moulin_int',), ('halte',), ('marche',), ('chaum9',)],
    links={
        'v': ('sentier', '^'),
        '^': (
            'port',
            'v',
            'MOULIN',
            "CLAUDE|On pourrait passer. Mais tout un village a cessé de poser des questions, et son moulin s'est tu. J'aimerais comprendre. L'école est au nord-est, le moulin au nord-ouest.",
        ),
    },
    signs=[
        "Moulin-Soufflé. Farine, vent et bavardages.",
        "École de Maîtresse Craie. Toute question mérite une chaise.",
    ],
)
M(
    'ecole',
    'École de Maîtresse Craie',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wbbbj_mmmm_ubbpw
w______1_______w
w______________w
w__2___3____4__w
w__tt__tt___tt_w
w______________w
w__tt__tt___tt_w
wp____________pw
w______DD______w
wwwwwwwwwwwwwwww''',
    npc={
        '1': ev('craie', 0, 'craie'),
        '2': ev('enfant', 0, 'eleve1'),
        '3': ev('fille', 0, 'eleve2'),
        '4': ev('gars', 0, 'eleve3'),
    },
    **I,
)
M(
    'moulin_int',
    'Moulin de Mathurin',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wpqbb__2___bbqpw
w______________w
w__cc______cc__w
w______1_______w
w______________w
w____rrrr______w
w______DD______w
wwwwwwwwwwwwwwww''',
    npc={'1': ev('mathurin', 0, 'mathurin'), '2': ev('eBavardeau', 0, 'nid', hide='MOULIN')},
    **I,
)
M(
    'chaum9',
    'Chez Lison',
    rows=HOUSE,
    npc={
        '1': voix(
            'fille',
            2,
            ('', "Colombe a appris à lire dans l'école d'en face. Elle demandait pourquoi le A pointait vers le haut. On cherche encore."),
            ('FIN', "Colombe est passée ! Elle a posé sa question à la classe. Le A pointe vers le haut parce qu'il regarde les étoiles. C'est voté."),
        )
    },
    **I,
)

# ---------------------------------------------------------------- Digue-Haute
M(
    'digue',
    'Digue-Haute',
    'dusk',
    'town',
    '''
~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~
==========================
__________________________
_!___5________6_______7_!_
TT:.................::..TT
TT:.Hxxxx..,,,.hxxxx:...TT
TT:.xxxxx......xxxxx:...TT
TT:.xxxxx..S...xxxxx:...TT
TT:.xx:xx......xx:xx:...TT
TT:::::::::::::::::::...TT
<::::::::____1___:::.2..TT
<::::::::________:::....TT
TT.Cxxxx.________.Mxxxx.TT
TT.xxxxx...3......xxxxx.TT
TT.xxxxx....::..4.xxxxx.TT
TT.xx:xx....::....xx:xx.TT
TT...::::::::::::::::...TT
TTTTTTTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': ev('nestor', 0, 'nestor'),
        '2': tr('dame', 2, 'maelle', 3),
        '3': voix(
            'vieux',
            0,
            ('', "Je n'ai rien vu sur la digue. Rien du tout. Enfin, une petite flaque. À gauche. J'en ai parlé à personne, pour ne pas inquiéter."),
            ('DIGUE', "J'aurais dû parler de la flaque tout de suite. On se croit prudent, et on est juste tout seul."),
            ('FIN', "On fait le tour de la digue ensemble, maintenant, le dimanche. On appelle ça la promenade des petits soucis."),
        ),
        '4': voix(
            'gars',
            1,
            ('', "Ma femme a entendu goutter, au milieu de la digue. Je lui ai dit que c'était le vent. Elle m'a dit d'accord. On n'a pas dormi."),
            ('DIGUE', "J'ai porté des sacs toute la nuit. Je n'ai jamais aussi bien dormi le lendemain."),
        ),
        '5': ev('fuite', 0, 'fuite1', hide='DIGUE'),
        '6': ev('fuite', 0, 'fuite2', hide='DIGUE'),
        '7': ev('fuite', 0, 'fuite3', hide='DIGUE'),
    },
    doors=[('chaum10',), ('chaum11',), ('halte',), ('marche',)],
    links={'<': ('franche', '>')},
    signs=["Digue-Haute. Derrière ce mur, il y a un lac. Devant, il y a nous."],
)
M(
    'chaum10',
    'Chez Nestor',
    rows=HOUSE,
    npc={
        '1': voix(
            'choriste',
            2,
            ('', "Mon père a refait la moitié de la digue à la main, l'an dernier. Il ne le raconte pas. Il dit juste qu'il a mal au dos."),
            ('DIGUE', "Mon père a dormi douze heures. Il a ronflé si fort qu'on a cru que la digue lâchait."),
        )
    },
    **I,
)
M(
    'chaum11',
    "Maison de l'écluse",
    rows=HOUSE,
    npc={
        '1': voix(
            'dame',
            2,
            ('', "Tout à droite de la digue, la pierre est mouillée. Je l'ai dit à Miroir. Il m'a répondu que l'humidité m'allait bien."),
            ('DIGUE', "Il y a une chose que je n'ai dite à personne : le soir de la digue, une femme pleurait devant la lanterne. Elle a ramassé un éclat de lumière, et elle est partie vers la neige."),
        )
    },
    **I,
)

# ---------------------------------------------------------------- Filon-Clair
M(
    'filon',
    'Filon-Clair',
    'dusk',
    'town',
    '''
TTTTTTTTTTTT^^TTTTTTTTTTTT
TT.#........::........#.TT
TT..Gxxxx...::...Hxxxx..TT
TT.#xxxxx...::...xxxxx.#TT
TT..xxxxx...::...xxxxx..TT
TT..xx:xx...::...xx:xx..TT
TT....::::::::::::::....TT
TT.!..:..______:....!...TT
TT..1.:.._____2:........TT
TT.S..:..______:....#...TT
TT..::::::::::::::::....TT
TT.Cxxxx....::...Mxxxx..TT
TT.xxxxx.3..::...xxxxx..TT
TT.xxxxx....::.4.xxxxx..TT
TT.xx:xx....::...xx:xx..TT
TT...:::::::::::::::....TT
TT.#........::......#5..TT
TTTTTTTTTTTT::TTTTTTTTTTTT
TTTTTTTTTTTTvvTTTTTTTTTTTT''',
    npc={
        '1': ev('garance', 3, 'garance'),
        '2': voix(
            'dame',
            2,
            ('', "Mon mari est dans la galerie. Son Miroir de poche lui avait juré que le plafond tenait."),
            ('FILON', "Il est rentré. Il a mangé trois assiettes. Puis il m'a dit : « j'ai eu très peur ». Dix ans de mariage, et c'est la première fois."),
            ('FIN', "Tous les soirs, chacun dit une chose qui l'a inquiété. Ça prend dix minutes. On dort beaucoup mieux."),
        ),
        '3': voix(
            'mineur',
            0,
            ('', "Je devais descendre, ce matin-là. J'avais oublié mon casque. Je n'arrête pas d'y penser."),
            ('FILON', "Tout le monde est remonté. J'ai accroché mon casque à la porte. Je ne l'oublierai plus."),
        ),
        '4': voix(
            'faustin',
            1,
            ('', "..."),
            ('FILON', "FAUSTIN|Ne ris pas. J'étaye. Garance dit que je porte mal les poutres. Elle me le dit douze fois par jour. C'est épuisant. C'est... honnête."),
            ('FIN2', "FAUSTIN|J'ai repris la vente. Des miroirs ordinaires. Slogan : « ils montrent votre tête, et c'est tout ». Ça se vend très mal. Je suis ravi."),
            show='FILON',
        ),
        '5': item("Diapason d'or", 2),
    },
    doors=[('galerie',), ('chaum12',), ('halte',), ('marche',)],
    links={
        'v': ('grotte', '^'),
        '^': (
            'soindre',
            'v',
            'FILON',
            "CLAUDE|Soindre est juste au-dessus. Mais il y a des gens sous la terre, @. Parlons à Garance, celle qui porte un casque jaune, à l'ouest.",
        ),
    },
    signs=["Filon-Clair. On extrait ici le cristal des lanternes. Casque obligatoire, doute conseillé."],
)
M(
    'galerie',
    'La galerie',
    rows='''
wwwwwwwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwwwwwwww
ww..k.....ww.......k..ww
ww..1.....ww..5.......ww
ww....##......##...2..ww
ww....##......##......ww
wwwwww..wwwwwwwww..wwwww
wwwwww..wwwwwwwww..wwwww
ww.........4..........ww
ww..k..##........##.k.ww
ww.....##........##...ww
ww.3..............6...ww
wwwwwwwwww..wwwwwwwwwwww
wwwwwwwwww..wwwwwwwwwwww
ww......7.......k.....ww
ww...k..........##....ww
wwwwwwwwwww.D.wwwwwwwwww
wwwwwwwwwwwwwwwwwwwwwwww''',
    npc={
        '1': ev('mineur', 0, 'mineur1', hide='MINEUR1'),
        '2': ev('mineur', 2, 'mineur2', hide='MINEUR2'),
        '3': ev('mineur', 3, 'mineur3', hide='MINEUR3'),
        '4': tr('reflet', 0, 'ref7', 4),
        '5': item('Grand baume', 1),
        '6': item('Livre du Coeur', 1),
        '7': ev('faustin', 3, 'faustin2', hide='FILON'),
    },
    wild=[('Cailloche', 17, 20, 40), ('Chutmite', 16, 19, 20), ('Bugule', 17, 20, 20), ('Médusonge', 17, 20, 20)],
    mood='cave',
    song='cave',
    style='cave',
    ground='o',
)
M(
    'chaum12',
    'Maison du filon',
    rows=HOUSE,
    npc={
        '1': voix(
            'vieux',
            2,
            ('', "Le cristal de ta lanterne vient d'ici. Je l'ai taillé moi-même. Il ne grossit rien, il ne cache rien. C'est tout un métier."),
            ('L4', "Miroir aussi, c'était du cristal de chez nous. Le même bloc que ta lanterne. Tout dépend de ce qu'on met derrière."),
        )
    },
    **I,
)

# ---------------------------------------------------------------- Hautechoeur
M(
    'choeur',
    'Hautechoeur',
    'snow',
    'town',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTT
TT..#...............#...TT
TT..........Nxxxx.......TT
TT.Hxxxx....xxxxx.hxxxx.TT
TT.xxxxx....xxxxx.xxxxx.TT
TT.xxxxx.!..xx:xx!xxxxx.TT
TT.xx:xx......:...xx:xx.TT
TT...:...________...:...TT
TT...::::________::::...TT
TT..1....________..2....TT
TT..S....___3____.......TT
<::::::::::::::::::::::::>
<::::::::::::::::::::::::>
TT.Cxxxx....::....Mxxxx.TT
TT.xxxxx....::..4.xxxxx.TT
TT.xxxxx.5..::....xxxxx.TT
TT.xx:xx....::....xx:xx.TT
TT...::::::::::::::::...TT
TT..#.........#.........TT
TTTTTTTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': voix(
            'choriste',
            0,
            ('', "On répète le Chant du Col. Miroir trouve ça parfait. Avant, il y avait trois voix. Maintenant il n'y en a qu'une, mais on la fait très fort."),
            ('CHOEUR', "J'ai une voix grave ! Une voix de cave ! Vingt ans que je chantais trop haut pour faire comme les autres !"),
        ),
        '2': tr('choriste', 2, 'odile', 5),
        '3': voix(
            'vieux',
            0,
            ('', "Le col est fermé par la neige. Autrefois, le choeur le rouvrait. Une note toute seule ne fait pas bouger la neige. Il en faut plusieurs, différentes, ensemble."),
            ('CHOEUR', "La neige est tombée du col d'un seul coup. J'ai soixante-dix ans, et j'ai applaudi une avalanche."),
        ),
        '4': voix(
            'gars',
            2,
            ('', "La salle de concert est au nord. Céleste ne reçoit que les compliments, en ce moment. Entre quand même."),
            ('CHOEUR', "Céleste m'a dit que je chantais faux. Puis elle m'a appris. Personne n'avait fait la deuxième partie."),
        ),
        '5': voix(
            'enfant',
            0,
            ('', "J'ai chanté autre chose, une fois, au milieu du concert. Tout le monde m'a regardé. C'était pourtant la bonne note."),
            ('CHOEUR', "C'est moi qui fais la note bizarre, maintenant ! Céleste dit que sans elle, le reste ne tient pas."),
        ),
    },
    doors=[('salle',), ('chaum13',), ('chaum14',), ('halte',), ('marche',)],
    links={
        '<': ('soindre', '>'),
        '>': (
            'crete',
            '<',
            'CHOEUR',
            "CLAUDE|Le col est bouché par la neige. Le vieil homme, sur la place, dit que le choeur pouvait la faire tomber. Allons voir Céleste, dans la salle de concert.",
        ),
    },
    signs=["Hautechoeur. Le col s'ouvre quand on chante juste. C'est-à-dire pas tous pareil."],
)
M(
    'salle',
    'Salle de concert',
    rows='''
wwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwww
wp______________pw
w_____2__3__4____w
w______rrrr______w
w______r1rr______w
w______rrrr______w
w________________w
w__tt__tt__tt_tt_w
w________________w
w__tt__tt__tt_tt_w
wp______________pw
w_______DD_______w
wwwwwwwwwwwwwwwwww''',
    npc={
        '1': ev('celeste', 0, 'celeste'),
        '2': voix(
            'choriste',
            0,
            ('', "Je chante la note du milieu. Comme les autres. J'aimerais bien descendre, un jour."),
            ('CHOEUR', "Do, tout en bas. Je le sens jusque dans mes chaussures."),
        ),
        '3': voix(
            'fille',
            0,
            ('', "Je chante la note du milieu. C'est la mienne, moi. Mais depuis que tout le monde la fait, je ne m'entends plus."),
            ('CHOEUR', "Je m'entends de nouveau, parce que les autres chantent autre chose !"),
        ),
        '4': voix(
            'dame',
            0,
            ('', "Je chante la note du milieu. J'ai une note très aiguë, en réserve. Miroir dit que ce n'est pas la peine."),
            ('CHOEUR', "J'ai cassé un verre ! Avec ma voix ! C'est le plus beau jour de ma vie."),
        ),
    },
    **I,
)
M(
    'chaum13',
    'Maison du souffleur',
    rows=HOUSE,
    npc={
        '1': voix(
            'gars',
            2,
            ('', "Vesper est montée à la Tour en passant par ici, il y a un an. Elle a écouté la répétition jusqu'au bout. Elle pleurait. On lui a dit que tout allait bien. Elle est repartie."),
            ('L4', "Vesper est redescendue. Elle a écouté le choeur, le vrai. Elle a dit : « c'est moins joli, et c'est mieux ». Venant d'elle, c'est énorme."),
        )
    },
    **I,
)
M(
    'chaum14',
    'Chez Odilon',
    rows=HOUSE,
    npc={
        '1': voix(
            'vieux',
            2,
            ('', "La Crête, la Tour, puis le Grand Phare. Mon grand-père faisait le chemin en chantant. Il disait que le doute marche mieux quand on lui donne un rythme."),
            ('FIN', "La nuit, le Grand Phare fait le tour de ma chambre. Toutes les douze secondes. Je me suis remis à compter, ça m'endort."),
        )
    },
    **I,
)

# ---------------------------------------------------------------- Mille-Tentes
M(
    'oasis',
    'Mille-Tentes',
    'sand',
    'desert',
    '''
TTTTTTTTTTTTTTTTTTTTTTTTTT
TT..#..............#....TT
TT.Yxxxx...,..,...Yxxxx.TT
TT.xxxxx..........xxxxx.TT
TT.xxxxx....!.....xxxxx.TT
TT.xx:xx...~~~~...xx:xx.TT
TT...:....~~~~~~....:...TT
TT...:.1..~~~~~~..2.:...TT
TT...:.....~~~~.....:...TT
TT...::::::::::::::::...TT
TT.S.....________.......TT
<::::::::________::::::::>
<::::::::___3____::::::::>
TT.Cxxxx.________.Mxxxx.TT
TT.xxxxx....::....xxxxx.TT
TT.xxxxx.4..::..5.xxxxx.TT
TT.xx:xx....::....xx:xx.TT
TT...::::::::::::::::...TT
TT..#.........6....#....TT
TTTTTTTTTTTTTTTTTTTTTTTTTT''',
    npc={
        '1': ev('vieux', 0, 'couplet1'),
        '2': ev('nomade', 0, 'couplet2'),
        '3': tr('nomade', 0, 'idir', 0),
        '4': ev('enfant', 0, 'couplet3'),
        '5': voix(
            'dame',
            2,
            ('', "Nos cartes sont des chansons. Le sable bouge, une carte ment. Une chanson, on la corrige en marchant."),
            ('OASIS', "La caravane repart demain. Shéra a ajouté un couplet sur toi. Il est un peu long, mais on a le temps."),
            ('FIN2', "On a retrouvé onze couplets que personne ne se rappelait avoir perdus. Il y en a un très drôle sur un chameau."),
        ),
        '6': item('Super baume', 1),
    },
    doors=[('tente',), ('tente2',), ('halte',), ('marche',)],
    links={
        '<': ('dunes', '>'),
        '>': (
            'palim',
            '<',
            'OASIS',
            "CLAUDE|Sans la route, on va tourner en rond, comme la caravane. Shéra est dans la tente du nord-ouest. Sa chanson contient le chemin, s'il en reste.",
        ),
    },
    signs=["Mille-Tentes. On en a compté neuf cent douze, mais c'est moins joli."],
)
M(
    'tente',
    'Tente de Shéra',
    rows='''
wwwwwwwwwwwwwwww
wwwwwwwwwwwwwwww
wpqbb_j__j_bbqpw
w____rrrrrr____w
w____rr1rrr____w
w_tt_rrrrrr_tt_w
w____rrrrrr____w
w______________w
w______DD______w
wwwwwwwwwwwwwwww''',
    npc={'1': ev('shera', 0, 'shera')},
    **I,
)
M(
    'tente2',
    'Tente des récits',
    rows=HOUSE,
    npc={
        '1': voix(
            'nomade',
            2,
            ('', "Une femme aux cheveux rouges est passée, l'an dernier. Très polie. Elle a proposé d'enlever les couplets tristes. Personne n'a pensé que les couplets tristes disent où sont les puits à sec."),
            ('OASIS', "On a remis les couplets tristes. On les chante moins fort, c'est tout."),
        )
    },
    **I,
)

# ---------------------------------------------------------------- Quarante-Barques
M(
    'barques',
    'Quarante-Barques',
    'dawn',
    'town',
    '''
TTTTTTTTTTTTTTTTTTTT^^TTTT
TT..................::..TT
TT.Bxxxx...Hxxxx....::..TT
TT.xxxxx...xxxxx..,.::..TT
TT.xxxxx.,.xxxxx....::..TT
TT.xx:xx...xx:xx....::..TT
TT...:.......:......::..TT
TT...::::::::::::::::::.TT
TT.S.:___________:...3..TT
TT...:___4___5___:......TT
TT.Cxxxx.::.Mxxxx.......TT
TT.xxxxx.::.xxxxx...6...TT
TT.xxxxx.::.xxxxx.......TT
TT.xx:xx.::.xx:xx.::::..TT
TT...::::::::::::::..:..TT
______________________..TT
~~_~~~~~_~~~~~~_~~~~_::.TT
~~7~~~~~8~~~~~~9~~~~~.::TT
~~~~~~~~~~~~~~~~~~~~~TvvTT
~~~~~~~~~~~~~~~~~~~~~TTTTT''',
    npc={
        '3': tr('choriste', 2, 'soizic', 4),
        '4': voix(
            'pecheur',
            0,
            ('', "On a de beaux bateaux. Quarante. On les repeint chaque printemps. On ne les sort jamais. Ne me demande pas pourquoi, j'ai déjà mal à la tête."),
            ('BARQUES', "J'ai pêché ce matin ! Une botte. Je l'ai gardée, c'est ma première prise depuis dix ans."),
            ('FIN2', "Hier, Ambre est venue. Elle a touché chaque barque, une par une, en comptant. On a tous enlevé notre chapeau."),
        ),
        '5': voix(
            'dame',
            0,
            ('', "Chaque nuit, je rêve que je rame vers une lumière. Et je me réveille avant d'arriver."),
            ('BARQUES', "J'ai rêvé encore. Cette fois, je suis arrivée. Il y avait un homme en haut du phare. Il faisait de grands signes."),
        ),
        '6': voix(
            'marin',
            2,
            ('', "Les lampes du quai sont éteintes, toutes les trois. Il suffirait de les allumer. Personne ne le fait. Quand on s'approche, on a froid."),
            ('BARQUES', "Les lampes brûlent toute la nuit. C'est mon tour de garde. Je l'ai demandé."),
        ),
        '7': ev('lampion', 0, 'lampe1'),
        '8': ev('lampion', 0, 'lampe2'),
        '9': ev('lampion', 0, 'lampe3'),
    },
    doors=[('chaum15',), ('chaum16',), ('halte',), ('marche',)],
    links={
        'v': ('marais', '^'),
        '^': (
            'braises',
            'v',
            'BARQUES',
            "CLAUDE|Le journal d'Élias parlait de quarante barques. Elles sont là, @, juste sous nos yeux. Je ne peux pas partir sans avoir parlé à leur capitaine. La maison à la bouée.",
        ),
    },
    signs=["Quarante-Barques. Port de pêche. Le mot « pêche » a été rayé."],
)
M(
    'chaum15',
    'Maison du capitaine',
    rows=HOUSE,
    npc={'1': ev('corentin', 2, 'corentin')},
    **I,
)
M(
    'chaum16',
    'Atelier des filets',
    rows=HOUSE,
    npc={
        '1': voix(
            'vieux',
            2,
            ('', "Je répare des filets qui n'ont jamais servi. C'est reposant. C'est un peu triste aussi. Je ne sais pas de quoi."),
            ('BARQUES', "Le filet numéro dix-sept est revenu déchiré. J'en ai pleuré de joie. Du vrai travail !"),
        )
    },
    **I,
)

# ---------------------------------------------------------------- La Ville d'Avant
M(
    'memoire',
    "La Ville d'Avant",
    'blanc',
    'blanc',
    '''
wwwwwwwwwwwwwwwwwwwwwwww
wwwwwwwwwwwwwwwwwwwwwwww
w_____wwww____#________w
w__1__wwww_________2___w
w_____wwww__tt_________w
w__p________________p__w
wwww__wwwwwww___wwwwwwww
wwww__wwwwwww___wwwwwwww
w______________________w
w__#____4_______5____#_w
<______________________>
<______________________>
w__p_______6________p__w
wwwwwww___wwwwwwwww__www
wwwwwww___wwwwwwwww__www
w______________w_______w
w__tt____7_____w___3___w
w______________w_______w
w__p________p__w_#___p_w
wwwwwwwwwwwwwwwwwwwwwwww''',
    npc={
        '1': ev('lucien', 0, 'lucien', hide='FIN2'),
        '2': ev('elias', 0, 'elias', hide='FIN2'),
        '3': ev('claude', 0, 'page', hide='FIN2'),
        '4': tr('ombre2', 0, 'oubli', 3),
        '5': voix(
            'ombre',
            0,
            ('', "Je suis l'odeur du pain d'Anselme, un matin de juillet. Quelqu'un m'a donnée parce que j'allais avec un autre souvenir."),
            ('MEMOIRE', "Tu vas ouvrir la porte ? Alors je vais rentrer. Il doit être bientôt six heures, là-bas."),
            ('FIN2', "Je suis restée. Il faut bien que quelqu'un garde la ville. On visite, maintenant."),
        ),
        '6': voix(
            'ombre2',
            0,
            ('', "Je suis un prénom. Je ne sais plus de qui. Je suis joli, pourtant. J'attends qu'on m'appelle."),
            ('MEMOIRE', "Il y a du bruit, derrière. On dirait des gens qui cherchent. Peut-être moi."),
            ('FIN2', "Une petite fille est née, à Encrier. On m'a donné à elle. Je pars demain !"),
        ),
        '7': voix(
            'ombre',
            0,
            ('', "Ici, il n'y a que ce que les gens ont jeté. C'est drôle : on trouve surtout des choses auxquelles ils tenaient."),
        ),
    },
    links={
        '<': ('bibli3', '>'),
        '>': (
            'blanc',
            '<',
            'MEMOIRE',
            "CLAUDE|Pas encore. Trois personnes, ici, ont l'air de nous attendre : un petit garçon au nord-ouest, un gardien au nord-est, et... moi, je crois. Au sud-est.",
        ),
    },
    style='tower',
    ground='_',
)

# ---------------------------------------------------------------- raccords avec les cartes d'origine
C.MAPS['sentier']['links']['^'] = ('moulin', 'v')
C.MAPS['port']['links']['v'] = ('moulin', '^')
C.MAPS['grotte']['links']['^'] = ('filon', 'v')
C.MAPS['soindre']['links']['v'] = ('filon', '^')
C.MAPS['soindre']['links']['>'] = (
    'choeur',
    '<',
    'L3',
    "CLAUDE|Au-delà de Hautechoeur, la Crête du Doute est rude. Voyons Baptiste avant : la troisième Lueur nous manque.",
)
C.MAPS['crete']['links']['<'] = ('choeur', '>')
C.MAPS['dunes']['links']['>'] = ('oasis', '<')
C.MAPS['palim']['links']['<'] = ('oasis', '>')
C.MAPS['marais']['links']['^'] = ('barques', 'v', *C.MAPS['marais']['links']['^'][2:])
C.MAPS['braises']['links']['v'] = ('barques', '^')
C.MAPS['bibli3']['links']['>'] = ('memoire', '<', *C.MAPS['bibli3']['links']['>'][2:])
C.MAPS['blanc']['links']['<'] = ('memoire', '>')


def change(carte, avant, apres):
    r = '\n'.join(C.MAPS[carte]['rows'])
    assert r.count(avant) == 1, (carte, avant)
    C.MAPS[carte]['rows'] = r.replace(avant, apres).split('\n')


def ajoute(carte, c, qui):
    assert c not in C.MAPS[carte]['npc'], (carte, c)
    C.MAPS[carte]['npc'][c] = qui


# Franchecombe s'ouvre à l'est, vers la digue
change('franche', '<::::::::::::::::.......TT\n<:::::::::::::::::::....TT', '<::::::::::::::::::::::::>\n<::::::::::::::::::::::::>')
C.MAPS['franche']['links']['>'] = ('digue', '<')

# --- des habitants de plus dans les lieux d'origine
change('brumeval', 'TT,.....::____::....,.TT', 'TT,..3..::____::....,.TT')
ajoute(
    'brumeval',
    '3',
    voix(
        'vieux',
        0,
        ('', "J'ai vu la lumière du Grand Phare s'éteindre, cette nuit. Pas d'un coup. Comme quelqu'un qui cherche un mot, et qui ne le trouve pas."),
        ('STARTER', "Tu pars avec une lanterne et un Écho ? À ton âge, j'avais une brouette. Bonne route, @."),
        ('L1', "On entend de nouveau le moulin, quand le vent vient du nord. Je ne savais pas qu'il m'avait manqué."),
        ('FIN', "Le phare est revenu ! J'ai reconnu son clignement. Un peu plus lent qu'avant. Il réfléchit, sans doute."),
        ('FIN2', "Il paraît qu'il y a une autre rive. Toute ma vie, j'ai regardé la mer en pensant que c'était le bord."),
    ),
)
change('brumeval', 'TT.S.......:...~~~~~~~~~', 'TT.S...4...:...~~~~~~~~~')
ajoute(
    'brumeval',
    '4',
    voix(
        'enfant',
        0,
        ('', "J'ai crié « bonjour » dans le puits. D'habitude, il en sort un Bavardeau. Là, rien. Même les Échos se taisent."),
        ('STARTER', "Un Écho ! Un vrai ! Il est né de quel mot ? Tu lui as demandé ?"),
        ('FIN', "J'ai recommencé, dans le puits. Il en est sorti trois Bavardeaux. Ils parlaient en même temps. C'était parfait."),
    ),
)
change('port', 'TT...:....xxxx......~~~~~~~~\nTT...:....x', 'TT...:.5..xxxx......~~~~~~~~\nTT...:....x')
ajoute(
    'port',
    '5',
    voix(
        'dame',
        0,
        ('', "Mon petit restaurant s'appelait « Et avec ça ? ». Plus personne ne me répond. Ils disent tous « comme d'habitude »."),
        ('L1', "Un client m'a demandé ce qu'il y avait dans la soupe ! J'ai dû aller vérifier. Quelle journée !"),
        ('FIN', "J'ai rebaptisé mon restaurant « Pourquoi pas ? ». C'est plein tous les soirs."),
    ),
)
change('bois', 'TT.S.TTTT......:::::::::...TTT', 'TT.S.TTTT....9.:::::::::...TTT')
ajoute('bois', '9', ev('souche', 0, 'souche'))
change('franche', 'TT....:.......:....,....TT', 'TT....:.......:....,.3..TT')
ajoute(
    'franche',
    '3',
    voix(
        'gars',
        2,
        ('', "La vérité, la vérité... Elle est bien gentille, la vérité, mais c'est à deux heures du matin qu'elle m'a fait porter des sacs de sable."),
        ('DIGUE', "Nestor nous a tout expliqué, à Digue-Haute. J'ai râlé, et j'y suis allé. C'est mieux dans cet ordre."),
        ('FIN', "J'ai demandé à Claude si j'étais un râleur. Il a dit oui, et que je venais toujours quand même. J'ai encadré la réponse."),
    ),
)
change('soindre', 'TT...:......xxxx........TT', 'TT...:.3....xxxx........TT')
ajoute(
    'soindre',
    '3',
    voix(
        'dame',
        0,
        ('', "Honorine habite la maison au bord du chemin. Elle ne reçoit plus grand monde. Elle met pourtant toujours trois bols sur la table."),
        ('HIVER', "Honorine a parlé, alors. Trois ans que je lui apporte du pain sans oser demander."),
        ('L4', "Vesper est rentrée. On a entendu crier, puis pleurer, puis rire. Il manquait un bol. Elles l'ont acheté ensemble."),
    ),
)
C.MAPS['chaum4']['npc'] = {'1': ev('honorine', 2, 'honorine')}
# la veille du rallumage, les villes montent à la Crête
change('crete', 'TTT..........____________::...TT', 'TTT..........____________::.4.TT')
change('crete', '<::::....2...____________::.""TT', '<::::....2...___________9::.""TT')
ajoute(
    'crete',
    '4',
    voix(
        'garance',
        2,
        ('', "GARANCE|On a vu la Tour s'éteindre depuis la mine. Alors on a apporté du cristal neuf pour la grande lampe. Personne ne nous l'a demandé. C'est une surprise."),
        ('FIN', "GARANCE|Il tient bien, notre cristal ! Je viens vérifier tous les mois. Sans miroir. Avec un marteau."),
        show='L4',
    ),
)
ajoute(
    'crete',
    '9',
    voix(
        'celeste',
        0,
        ('', "CÉLESTE|Le choeur est en bas, dans la neige. Mathurin a fait du pain pour tout le monde, Nestor porte les bancs. Quand la lampe s'allumera, on chantera. Pas tous pareil."),
        ('FIN', "CÉLESTE|Un choeur répète ici, le jeudi. Le phare bat la mesure. Il est un peu en retard, on ne lui dit pas. Si, en fait. On le lui dit."),
        show='L4',
    ),
)
change('tour1', 'w___________3___w', 'w___4_______3___w')
ajoute(
    'tour1',
    '4',
    voix(
        'dame',
        3,
        ('', "J'ai demandé à Miroir s'il m'aimait bien. Il a dit oui. Puis j'ai demandé au suivant ce qu'on lui avait dit. Oui aussi. Je me suis sentie très seule, d'un coup."),
        ('L4', "Je suis restée pour ranger. C'est une belle tour, au fond. Il lui manquait juste des fenêtres."),
    ),
)
change('forge', 'TT...:.......1..........TT', 'TT...:.......1....3.....TT')
ajoute(
    'forge',
    '3',
    voix(
        'mineur',
        2,
        ('', "Tu vois cette enclume ? Mon voisin me l'a rendue avec une rayure. En telle année, tel mois, tel jour. Volume douze, page six."),
        ('PG3', "Sibylle a brûlé les quarante volumes. On s'est chauffés trois nuits. On n'avait jamais été aussi bien ensemble."),
        ('FIN2', "J'ai offert l'enclume à mon voisin. Il a pleuré dessus. Ça va rouiller, je m'en moque."),
    ),
)
change('encrier', 'TT..........::..3.......TT', 'TT......5...::..3.......TT')
ajoute(
    'encrier',
    '5',
    voix(
        'dame',
        3,
        ('', "J'ai cousu mon adresse dans mon manteau. C'est prudent. Hier, j'avais oublié que j'avais un manteau."),
        ('PLUME', "La petite Plume a repris son carnet. Elle a écrit mon nom sur ma porte. Je le lis chaque fois que je rentre."),
        ('FIN2', "Tout m'est revenu, même les choses bêtes. Le numéro de ma première école. Une chanson sur les navets. Je garde tout."),
    ),
)

# --- chaque maison a ses meubles, son papier peint et son sol. Le tapis, la table, la porte et l'habitant ne bougent pas.
RANGEES = [
    ('wbbud_hh__p_bbbw', 'wj____DD______pw'),
    ('wd_iii__u_bbb_dw', 'wq____DD______fw'),
    ('wubbb_d__iii_p_w', 'wnn___DD____j_pw'),
    ('wjnn_bbbb_hh_d_w', 'wp____DD_____ffw'),
    ('wiii_p_hh_ud_bbw', 'wfq___DD_____nnw'),
]
STYLES = [('int', ''), ('logis2', 'fleurs'), ('logis3', 'briques'), ('int', 'planches'), ('logis2', 'losanges'), ('logis3', '')]
for n in range(1, 17):
    m = C.MAPS[f'chaum{n}']
    haut, bas = RANGEES[n * 3 % 5]
    m['rows'] = [haut if r == 'wbbud_hh__p_bbbw' else bas if 'DD' in r else r for r in m['rows']]
    m['mood'], m['style'] = STYLES[n % 6]
C.MAPS['halte']['mood'], C.MAPS['marche']['mood'] = 'halte', 'marche'
C.MAPS['ecole']['mood'], C.MAPS['moulin_int']['style'] = 'logis2', 'planches'
C.MAPS['atelier']['style'], C.MAPS['forge_int']['style'] = 'losanges', 'briques'

# --- plus de visages parmi les dresseurs et les habitants
for carte, c, look in (
    ('grotte', '1', 'mineur'), ('dunes', '1', 'dame'), ('dunes', '2', 'nomade'), ('marais', '2', 'pecheur'),
    ('braises', '1', 'mineur'), ('crete', '1', 'choriste'), ('bois', '1', 'choriste'), ('phare3', '3', 'dame'),
    ('jardin', '2', 'choriste'), ('englouti1', '1', 'choriste'), ('chaum1', '1', 'baptiste'),
    ('sentier', '1', 'corentin'),
):  # fmt: skip
    n = C.MAPS[carte]['npc'][c]
    C.MAPS[carte]['npc'][c] = (look, *n[1:])

# --- chapitres, dans l'ordre du voyage
_A = {t[0]: t for t in C.CHAPTERS}
C.CHAPTERS[:] = [
    _A['La lanterne'],
    ('Le moulin muet', 'moulin', 'STARTER', "À Moulin-Soufflé, plus rien ne tourne, et personne ne demande pourquoi."),
    ('Le phare des questions', 'port', 'MOULIN', "Isidore garde la première Lueur. Encore faut-il savoir l'interroger."),
    _A['Les Non-Dits'],
    _A['La digue'],
    ('Les petites fuites', 'digue', 'L1', "Trois personnes ont vu l'eau passer. Aucune n'a osé le dire."),
    _A['Le Miroir de poche'],
    ('Sous la montagne', 'filon', 'NOE2', "Un miroir a juré que le plafond tiendrait. Trois mineurs l'ont cru."),
    ("L'hiver de Vesper", 'soindre', 'FILON', "Honorine met trois bols sur la table. Baptiste regrette un vieux silence."),
    ("Le choeur d'accord", 'choeur', 'L3', "À Hautechoeur, tout le monde chante la même note. Très fort."),
    ('La tour qui dit oui', 'crete', 'CHOEUR', _A['La tour qui dit oui'][3]),
    _A['Rallumer'],
    _A["L'autre rive"],
    ('La chanson trouée', 'dunes', 'PLUME', "Une caravane tourne en rond : sa chanson a perdu des couplets."),
    ('Les noms perdus', 'palim', 'OASIS', _A['Les noms perdus'][3]),
    _A['Le phare englouti'],
    ('Quarante lampes', 'barques', 'PG2', "Les barques sont toutes rentrées, ce soir-là. Plus personne ne sait pourquoi."),
    ('La forge des colères', 'braises', 'BARQUES', _A['La forge des colères'][3]),
    _A['La Bibliothèque Blanche'],
    ("La ville d'avant", 'memoire', 'PG4', "Derrière la porte, une ville faite de tout ce qu'on a jeté."),
    ('Le Blanc', 'blanc', 'MEMOIRE', "Au bout de la ville, celui qui porte tout, tout seul."),
    _A['Les Quatre Vents'],
    _A['La dernière page'],
]  # fmt: skip
