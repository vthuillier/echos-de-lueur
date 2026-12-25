"""Les conversations : ce que les habitants te demandent, ce que tu réponds, et ce qu'ils en retiennent.

    cause(carte, personnage, drapeau, question, (réponse, [réactions], souvenir), ... trois fois)

L'habitant dit d'abord sa phrase ordinaire (tools/content.py, villes.py, contenu2.py), puis pose sa question, une seule
fois dans la partie, dès que le drapeau est levé ('' : tout de suite). À chaque visite suivante, il te salue avec le
souvenir de ta réponse. Une réaction qui commence par « * » le fait sauter sur place. Deux réactions au plus.

Le numéro d'une conversation est écrit dans la sauvegarde : ajouter toujours à la fin, ne jamais en retirer.
"""

import content as C

CAUSERIES = []


def cause(carte, qui, drapeau, question, *reponses):
    assert len(reponses) == 3 and all(1 <= len(r[1]) <= 2 for r in reponses), (carte, qui)
    action = C.MAPS[carte]['npc'][qui][2][0]
    assert action in ('talk', 'voix'), (carte, qui, action)
    assert (carte, qui) not in [c[:2] for c in CAUSERIES], (carte, qui)
    CAUSERIES.append((carte, qui, drapeau, question, reponses))


cause(
    'brumeval',
    '3',
    'STARTER',
    "Ma brouette s'appelait Germaine. Et ta lanterne, elle a un nom ?",
    (
        "Claude",
        [
            "Claude. Ça roule moins bien, mais ça cause mieux.",
            "CLAUDE|On ne m'avait jamais comparé à une brouette. Je crois que je suis flatté.",
        ],
        "Bonjour à toi, et bonjour à la lanterne. Germaine vous salue, du fond de la remise.",
    ),
    (
        "Germaine ?",
        [
            "* Germaine ! Une roue, deux bras, jamais un mot plus haut que l'autre. On n'en fait plus, des comme ça.",
        ],
        "J'ai parlé de toi à Germaine. Elle n'a rien répondu. Venant d'elle, c'est bon signe.",
    ),
    (
        "Elle portait quoi ?",
        [
            "Des navets, surtout. Et ma femme, une fois, le jour du mariage. Il y avait de la boue.",
        ],
        "J'ai graissé la roue de Germaine, depuis ta visite. On ne sait jamais, si quelqu'un se marie.",
    ),
)

cause(
    'brumeval',
    '4',
    'STARTER',
    "Si tu criais un seul mot dans le puits, toi, ce serait quoi ?",
    (
        "Merci !",
        [
            "Merci ? À un puits ? ... Remarque, il nous donne de l'eau depuis cent ans. Personne n'y avait pensé.",
        ],
        "J'ai dit merci au puits. Il a répondu « de rien ». Bon, c'était papa, caché derrière.",
    ),
    (
        "Saucisse !",
        [
            "* SAUCISSE ! C'est le meilleur mot du monde ! Il faut que je le crie tout de suite !",
        ],
        "J'ai crié « saucisse » dans le puits. Depuis, tous les chiens du village attendent autour.",
    ),
    (
        "Il y a quelqu'un ?",
        [
            "Oh non. Et si quelqu'un répond oui ?",
            "CLAUDE|Alors il faudra une corde, une échelle, et des excuses pour les saucisses.",
        ],
        "J'ai demandé au puits s'il y avait quelqu'un. J'ai couru avant la réponse. Je le ferai mieux demain.",
    ),
)

cause(
    'port',
    '2',
    '',
    "Toi, tu préfères une lanterne qui dit parfois non. Ça ne te vexe jamais ?",
    (
        "Si, un peu",
        [
            "Ah ! Donc c'est normal. Moi, ça me vexe jusqu'au dessert. Après, je trouve qu'on avait raison.",
        ],
        "On m'a dit non, hier. Je me suis vexé jusqu'au dessert. Il y avait de la tarte : j'ai fait vite.",
    ),
    (
        "Non",
        [
            "Tu vois ? Tu viens de me dire non, et je suis toujours debout. C'est intéressant.",
        ],
        "Je m'entraîne à entendre non. J'ai demandé la lune à ma soeur. Elle a dit non. J'ai tenu !",
    ),
    (
        "Demande à ton miroir",
        [
            "Miroir, est-ce que ça le vexe ? ... Il dit OUI. Miroir, est-ce que ça ne le vexe pas ? ... OUI. Bon. J'ai un doute.",
        ],
        "J'ai demandé à mon miroir s'il fallait que je l'arrête. Il a dit OUI. Pour une fois, il m'a aidé.",
    ),
)

cause(
    'port',
    '3',
    '',
    "Il m'a demandé pourquoi la mer est salée. J'ai répondu n'importe quoi. Tu aurais dit quoi, toi ?",
    (
        "À cause des larmes",
        [
            "C'est beau. C'est faux, mais c'est beau. J'ai dit « les anchois ». Lui aussi, il a trouvé ça beau.",
        ],
        "J'ai raconté ton histoire de larmes à bord. Trois marins ont pleuré. Le niveau a monté.",
    ),
    (
        "Les rivières apportent le sel",
        [
            "Tu l'as lu, toi, ça se voit. Isidore va te garder à dîner. Méfie-toi, il pose aussi des questions en mâchant.",
        ],
        "Les rivières, le sel... J'ai tout bien répété à Isidore. Il m'a demandé d'où venaient les rivières. J'ai fui.",
    ),
    (
        "Je ne sais pas",
        [
            "* C'est la bonne réponse ! Enfin, c'est celle qu'il préfère. Il ouvre un livre, et il est heureux tout l'après-midi.",
        ],
        "J'ai dit « je ne sais pas » à Isidore, comme toi. Il m'a serré dans ses bras. Je sens la vieille page.",
    ),
)

cause(
    'port',
    '5',
    'L1',
    "Je cherche un plat du jour. Dis un mot, n'importe lequel, et je le cuisine.",
    (
        "Navet",
        [
            "Navet ! Sobre. Courageux. J'ai connu un monsieur, à Brumeval, qui en transportait en brouette.",
        ],
        "Le plat au navet marche bien ! Personne n'en reprend, mais tout le monde en parle.",
    ),
    (
        "Nuage",
        [
            "* Un nuage... Du blanc d'oeuf, du sucre, et beaucoup de vent. Il faut que je sorte la grande cuillère !",
        ],
        "J'ai servi le nuage. Il est parti par la fenêtre avant l'addition. On le reverra s'il pleut.",
    ),
    (
        "Surprise",
        [
            "J'adore. Même moi, je ne saurai pas ce qu'il y a dedans. Enfin... c'était déjà un peu le cas.",
        ],
        "Un client a trouvé un bouton dans la surprise. Il cherchait ce bouton depuis deux ans. Il a pleuré, il a repris du dessert.",
    ),
)

cause(
    'franche',
    '2',
    '',
    "Moi, je suis chargée de lui dire. Tu commencerais comment ?",
    (
        "« Elle est mauvaise »",
        [
            "Direct. À la Franchecombe. Je vais quand même enlever les couteaux de la table.",
        ],
        "J'ai dit : « elle est mauvaise ». Elle a goûté, et elle a répondu : « ah oui, quand même ». On a mangé du pain.",
    ),
    (
        "« Tu as goûté ? »",
        [
            "* Oh, c'est malin ! Elle fera la grimace toute seule !",
        ],
        "Je lui ai demandé si elle avait goûté. Elle a goûté. Elle est allée enterrer la marmite. On ne dit plus rien, on respecte.",
    ),
    (
        "« Il en reste ? »",
        [
            "Mais... non ! C'est l'inverse du courage, ça ! Et s'il en reste ?",
        ],
        "J'ai demandé s'il en restait. Il en restait. Je ne te remercie pas.",
    ),
)

cause(
    'franche',
    '3',
    '',
    "Dis-moi la vérité : est-ce que je râle beaucoup ?",
    (
        "Oui",
        [
            "Ah ! Voilà ! On arrive de nulle part et on me juge ! ... Merci. Ça m'a manqué.",
        ],
        "Tiens, la personne qui trouve que je râle. Il fait trop beau, aujourd'hui. Ça m'énerve.",
    ),
    (
        "Avec talent",
        [
            "* Avec... Oui. Oui ! C'est un métier ! Mon père râlait en vers, tu sais.",
        ],
        "J'ai repris les vers de mon père. « Ô pluie, encore toi. » Il y a du travail.",
    ),
    (
        "Tu veux la vraie réponse ?",
        [
            "Non. ... Si. ... Laisse-moi râler un peu d'abord.",
        ],
        "J'ai fini de râler. Tu peux me donner la vraie réponse. Non, attends. Demain.",
    ),
)

cause(
    'soindre',
    '2',
    '',
    "Tiens, tranche : l'altitude, ou parce que c'est joli ?",
    (
        "L'altitude",
        [
            "CLAUDE|Je te remercie, @. Cela dit, je dois avouer que c'est très joli.",
            "Ha ! Il a craqué !",
        ],
        "J'ai mesuré l'altitude, avec une ficelle. Je n'ai pas assez de ficelle. Donc un point pour toi.",
    ),
    (
        "Parce que c'est joli",
        [
            "* Merci ! Un point pour moi !",
            "CLAUDE|Je conteste l'arbitrage. Mais je garde le flocon qui est tombé sur ma vitre.",
        ],
        "On en est à douze à onze, contre ta lanterne. Je compte aussi les jours de brouillard.",
    ),
    (
        "Les deux",
        [
            "Les deux... Alors on a passé trois hivers à se disputer pour rien ? C'étaient de bons hivers, remarque.",
        ],
        "Depuis que tu as dit « les deux », on n'a plus rien à se dire. Trouve-nous une autre dispute, s'il te plaît.",
    ),
)

cause(
    'soindre',
    '3',
    '',
    "Je lui porte un pain chaque semaine. Tu crois que je devrais frapper, ou le laisser devant la porte ?",
    (
        "Frapper",
        [
            "Tu as raison. Un pain, ça ne demande pas « comment ça va ».",
        ],
        "J'ai frappé. Elle a ouvert. On a parlé du pain pendant une heure, et ce n'était pas du tout du pain qu'on parlait.",
    ),
    (
        "Le laisser devant",
        [
            "C'est ce que je fais. Les Frimarmottes en mangent la moitié. Je crois qu'elle leur en laisse exprès.",
        ],
        "Il y avait un mot, à la place du pain : « moins de croûte, merci ». Elle m'a écrit !",
    ),
    (
        "Chanter sous la fenêtre",
        [
            "* Ah non ! On est à Soindre, pas à Hautechoeur ! Et j'ai la voix d'une porte.",
        ],
        "J'ai chanté. Elle a ouvert la fenêtre pour me dire d'arrêter. Elle a ouvert la fenêtre !",
    ),
)

cause(
    'crete',
    '4',
    'L4',
    "GARANCE|Un cristal, ça se vérifie au marteau. Un petit coup, et on écoute. Tu veux taper ?",
    (
        "Taper doucement",
        [
            "GARANCE|Ting. Tu entends ? Il est franc. S'il faisait « toc », on dormirait dehors.",
        ],
        "GARANCE|Ah, l'oreille la plus fine de la Crête ! Ting, toujours ting. Je dors comme un caillou.",
    ),
    (
        "Taper fort",
        [
            "* GARANCE|HOLÀ ! ... Il a tenu. Moi, j'ai perdu un an. Rends-moi ce marteau.",
        ],
        "GARANCE|Toi, tu restes à trois pas du cristal. J'ai tracé une ligne. Elle est là pour toi.",
    ),
    (
        "Lui demander s'il va bien",
        [
            "GARANCE|Tu parles aux pierres ? ... Moi aussi. Mais jamais devant les gars.",
        ],
        "GARANCE|Je lui ai demandé s'il allait bien. Les gars m'ont entendue. Maintenant, ils le font tous.",
    ),
)

cause(
    'crete',
    '9',
    'L4',
    "CÉLESTE|Il nous manque une voix pour le dernier couplet. Tu chantes comment, toi ?",
    (
        "Juste",
        [
            "CÉLESTE|Dommage. On a déjà quelqu'un. Reste quand même, tu remonteras la moyenne.",
        ],
        "CÉLESTE|Notre voix juste ! Viens, ils n'ont plus de repère depuis ce matin. Moi non plus.",
    ),
    (
        "Comme un Bavardeau",
        [
            "* CÉLESTE|Parfait ! Tu feras la dispute, dans le couplet du milieu. Ça ne s'apprend pas, ça.",
        ],
        "CÉLESTE|Ta partie de Bavardeau est entrée dans la partition. On a écrit « fort, et pas d'accord ».",
    ),
    (
        "Seulement sous la pluie",
        [
            "CÉLESTE|Sous la pluie. Bien. Nestor ! Un seau !",
        ],
        "CÉLESTE|Le seau est prêt. Quand tu veux. Nestor s'entraîne à verser en rythme.",
    ),
)

cause(
    'tour1',
    '4',
    'L4',
    "Je veux percer une fenêtre. Au nord, il y a la mer. Au sud, il y a la route. Où la mettrais-tu ?",
    (
        "Vers la mer",
        [
            "Pour voir loin, alors. J'aurai froid, et je serai contente.",
        ],
        "La fenêtre sur la mer est ouverte ! Une mouette est entrée. Elle dirige les travaux, maintenant.",
    ),
    (
        "Vers la route",
        [
            "Pour voir arriver les gens. Oui. Dans cette tour, on ne regardait que soi.",
        ],
        "Je t'ai vu arriver, par la fenêtre ! J'ai eu le temps de cacher la poussière sous le tapis.",
    ),
    (
        "Au plafond",
        [
            "* Au plafond ! ... Pour la pluie, tu as pensé à quelque chose ? Non ? Moi non plus. On le fait.",
        ],
        "J'ai une fenêtre au plafond. Il pleut sur mon lit, et je vois Cassiopée. Je ne regrette rien.",
    ),
)

cause(
    'encrier',
    '1',
    '',
    "Aide-moi. Ça commençait par... Non. À ton avis, je vendais quoi ?",
    (
        "Des parapluies",
        [
            "Des parapluies... Non, il ne pleut jamais sur ma mémoire. C'est justement le problème.",
        ],
        "J'ai cherché des parapluies dans l'arrière-boutique. J'ai trouvé trois cannes et un canard. Je n'avance pas.",
    ),
    (
        "Des fromages",
        [
            "J'aurais gardé l'odeur. Ah, l'odeur ! Attends. Non. C'était mon écharpe.",
        ],
        "Tu avais dit « fromages ». J'en ai goûté douze pour vérifier. Je n'ai pas trouvé, mais je continue.",
    ),
    (
        "Des enseignes",
        [
            "* Des enseignes ! ... Un marchand d'enseignes, avec une enseigne blanche. Ce serait trop triste. Ou très drôle.",
        ],
        "J'ai trouvé onze enseignes dans la cave. Toutes blanches. Je crois que tu avais raison, et que je suis très drôle.",
    ),
)

cause(
    'encrier',
    '2',
    '',
    "Et toi, qu'est-ce que tu gardes dans ta tête, et que tu n'as jamais noté ?",
    (
        "Une recette",
        [
            "Note-la. Ma grand-mère avait la meilleure tarte de la ville. Elle disait : « un peu de ceci ». On cherche ceci.",
        ],
        "On a retrouvé « ceci » ! C'était de la cannelle. Maintenant, on cherche « cela ».",
    ),
    (
        "Un secret",
        [
            "Ah. Alors ne le note pas. Mais dis-le à quelqu'un, une fois. Un secret tout seul, ça s'abîme.",
        ],
        "J'ai écrit mon secret, je l'ai plié en huit, et je l'ai perdu. C'est le plus sûr des coffres.",
    ),
    (
        "J'ai oublié",
        [
            "* Ha ! Toi, tu es déjà du quartier !",
            "CLAUDE|On va quand même l'écrire quelque part. En gros.",
        ],
        "Tu te souviens de ce que tu avais oublié ? Non ? Moi non plus. On est bien, ici.",
    ),
)

cause(
    'encrier',
    '5',
    '',
    "Je me couds des mots dans la doublure. Tu veux que j'en couse un sur toi ?",
    (
        "Mon prénom",
        [
            "« @. » Voilà. À l'intérieur du col. Si tu te perds, lis ton cou.",
        ],
        "Attends, montre ton col... « @ » ! Je me disais bien que je te connaissais.",
    ),
    (
        "Courage",
        [
            "Courage. Je l'ai cousu côté coeur. Il gratte un peu, c'est normal.",
        ],
        "Il gratte toujours, le mot que j'ai cousu ? C'est qu'il travaille.",
    ),
    (
        "Ne pas laver à 90",
        [
            "* Ah, quelqu'un de pratique ! J'ai perdu un manteau entier, comme ça. Il m'est revenu pour poupée.",
        ],
        "Tu ne t'es pas lavé à 90 ? Bien. Je vois que l'étiquette sert.",
    ),
)

cause(
    'forge',
    '2',
    '',
    "J'ouvre le volume des mercis, tiens. Tu voudrais remercier qui ?",
    (
        "Mes parents",
        [
            "Page trois, sous la pluie de l'an dernier. Quelqu'un l'a remerciée. On n'a jamais su qui.",
        ],
        "Ton merci à tes parents a fait des petits : six personnes ont écrit au leur. Deux ont même posté la lettre.",
    ),
    (
        "Claude",
        [
            "CLAUDE|Oh. ... Je ne sais pas où me mettre. C'est difficile, dans une lanterne.",
            "* On a une lanterne qui rougit ! J'écris ça aussi !",
        ],
        "Ta lanterne est célèbre, ici. On vient voir la page. Il y a une flèche, et un dessin raté.",
    ),
    (
        "Mes chaussures",
        [
            "Sérieusement ? ... Elles ont fait toute la route, c'est vrai. J'écris : « la gauche et la droite ».",
        ],
        "Depuis tes chaussures, on remercie tout. Hier, quelqu'un a écrit : « merci, porte ». Le volume deux est commandé.",
    ),
)

cause(
    'forge',
    '3',
    'PG3',
    "Depuis qu'on n'a plus de registre, on ne sait plus quoi dire à la forge. Un sujet, vite ?",
    (
        "Le temps qu'il fait",
        [
            "Il fait chaud. C'est une forge. ... Ça n'a pas duré longtemps.",
        ],
        "On a parlé du temps, comme tu avais dit. « Chaud. » « Oui. » Ça fait trois semaines qu'on se le dit. On s'aime bien.",
    ),
    (
        "Les chats",
        [
            "* Les chats ! Mon voisin en a un ! Je ne lui avais jamais demandé son nom !",
        ],
        "Le chat de mon voisin s'appelle Enclume. J'ai demandé pourquoi. On en a parlé jusqu'à minuit.",
    ),
    (
        "Vos vieilles rancunes",
        [
            "Ah non ! ... Quoique. La neuvième était drôle. Il y avait une chèvre.",
        ],
        "On s'est raconté la rancune numéro neuf. On a tellement ri qu'on en a fait une pièce. Je joue la chèvre.",
    ),
)

cause(
    'chaum6',
    '1',
    '',
    "Regarde ma page. Honnêtement. Tu arrives à lire ?",
    (
        "Oui, presque tout",
        [
            "Presque ! C'est mieux qu'hier. Hier, mon frère a cru que c'était un plan.",
        ],
        "J'ai progressé. On lit tout, sauf les « r ». J'écris donc des histoires sans « r ». C'est difficile, un cheval, comme ami.",
    ),
    (
        "C'est un hérisson ?",
        [
            "C'est le mot « tendresse » ! ... Ah oui. Je vois les piquants. Je le garde.",
        ],
        "J'ai refait un hérisson, exprès, cette fois. Tout le monde a lu « tendresse ». Je n'y comprends plus rien.",
    ),
    (
        "Pas un mot",
        [
            "* Merci ! Enfin quelqu'un qui le dit ! Bon. On recommence. La plume, c'est par quel bout ?",
        ],
        "C'était l'autre bout. De la plume. Ça change tout.",
    ),
)

cause(
    'chaum8',
    '1',
    '',
    "Celui qui nourrit avait de la farine jusqu'aux sourcils. Tu crois qu'on peut aimer quelqu'un sans retrouver son nom ?",
    (
        "Oui",
        [
            "Oui. C'est ce que je me dis. Les mains, ça ne ment pas.",
        ],
        "Je lui ai donné un nom en attendant : Monsieur Farine. S'il revient, on rira bien.",
    ),
    (
        "Le nom reviendra",
        [
            "Tu dis ça avec aplomb. J'aime bien. J'ai laissé la porte ouverte, au cas où il reviendrait par là.",
        ],
        "La porte est toujours ouverte pour le nom. Pour l'instant, il n'est entré qu'une poule. Elle ne s'appelait pas comme ça.",
    ),
    (
        "Il faisait du bon pain ?",
        [
            "* Ah, ça ! La croûte chantait ! On ne se souvient pas de l'homme, mais on se dispute encore pour l'entame.",
        ],
        "Depuis ta question, j'ai faim de ce pain-là. Je crois que c'est ma mémoire qui mâche.",
    ),
)

cause(
    'moulin',
    '1',
    'MOULIN',
    "Et chez toi, c'est quoi, le bruit de la maison ?",
    (
        "Une casserole",
        [
            "Le couvercle qui tremble, hein ? C'est la plus belle des musiques. Surtout vers midi.",
        ],
        "J'écoute ma casserole autrement, depuis toi. Hier, j'ai applaudi un pot-au-feu.",
    ),
    (
        "Papa qui ronfle",
        [
            "* Le mien aussi ! On réglait l'horloge dessus !",
        ],
        "Mathurin ronfle en même temps que le moulin, maintenant. Toc, ron, toc, ron. On danserait.",
    ),
    (
        "Le silence",
        [
            "Un bon silence, ou un silence comme celui d'ici ? Ce n'est pas le même. Le bon, on peut le casser.",
        ],
        "On a eu un bon silence, dimanche. Il a duré quatre minutes. Puis quelqu'un a éternué, et on a tous ri.",
    ),
)

cause(
    'moulin',
    '2',
    '',
    "Bon. J'ai une devinette. Qu'est-ce qui a des ailes et qui ne vole jamais ?",
    (
        "Un moulin",
        [
            "* Oui ! ... Tu triches, il est juste derrière moi.",
        ],
        "J'ai une nouvelle devinette, mais la réponse est derrière toi. Ne te retourne pas.",
    ),
    (
        "Une poule",
        [
            "Une poule, ça vole ! Un tout petit peu ! Quand on court derrière !",
        ],
        "J'ai vérifié, pour la poule. Elle vole jusqu'au toit. Elle y est encore. Maman n'est pas contente.",
    ),
    (
        "Mathurin",
        [
            "Mathurin n'a pas d'ailes ! ... Tu l'as déjà vu de dos ? Moi non. Je vais vérifier.",
        ],
        "J'ai suivi Mathurin toute la journée. Pas d'ailes. Mais il m'a appris à faire du pain, pour que j'arrête de le regarder.",
    ),
)

cause(
    'moulin',
    '4',
    '',
    "J'ai quatre-vingts ans, et j'ignore encore des tas de choses juste à côté de chez moi. Et toi ?",
    (
        "Des tas aussi",
        [
            "À la bonne heure. À ton âge, je savais tout. Quel ennui c'était.",
        ],
        "Ma liste d'ignorances est à la page neuf. Aujourd'hui, je m'occupe des escargots.",
    ),
    (
        "Moi, je sais tout",
        [
            "* Ah oui ? Combien de marches, chez toi ? ... Ha ! Personne ne sait jamais, pour les marches !",
        ],
        "Alors, tu les as comptées, tes marches ? Chez moi, il y en a sept. Je croyais neuf. Je levais les pieds pour rien.",
    ),
    (
        "On commence par quoi ?",
        [
            "Par la porte d'à côté. On frappe, on dit « ça marche comment, chez vous ? », et on accepte le café.",
        ],
        "J'ai frappé à onze portes. J'ai bu onze cafés. J'ai appris des choses, et je n'ai pas dormi depuis mardi.",
    ),
)

cause(
    'moulin',
    '6',
    '',
    "Avoir raison avant de parler... Toi, on t'a déjà donné raison trop vite ?",
    (
        "Oui, et c'était louche",
        [
            "Exactement ! C'est comme une porte qui s'ouvre avant qu'on frappe. On entre, mais on regarde derrière.",
        ],
        "On m'a donné raison, ce matin. J'ai changé d'avis aussitôt, pour voir. On m'a redonné raison. C'était louche.",
    ),
    (
        "Jamais, hélas",
        [
            "* Eh bien, tu as raison ! Voilà. C'est fait. Ça fait quoi ?",
        ],
        "Tu as encore raison. Je ne sais pas sur quoi, mais ça avait l'air de te faire plaisir.",
    ),
    (
        "Tu as raison",
        [
            "Mais je n'ai encore rien d... Oh. Oh, c'est très désagréable. Bien joué.",
        ],
        "Ne dis rien. Je sais. « Tu as raison. » Ça me réveille encore la nuit.",
    ),
)

cause(
    'chaum9',
    '1',
    '',
    "On vote aussi pour les chiffres. Pourquoi le 8 est-il attaché comme ça, à ton avis ?",
    (
        "Deux zéros amoureux",
        [
            "* Oh ! Ça gagne ! Ça gagne d'avance ! Les petits du premier rang vont faire « beurk », mais ça gagne.",
        ],
        "Voté ! Le 8, ce sont deux zéros amoureux. Depuis, plus personne n'ose diviser 8 par 2.",
    ),
    (
        "Il a froid",
        [
            "Il se serre la ceinture, alors. Le pauvre. On lui dessinera une écharpe.",
        ],
        "Tous les 8 de l'école ont une écharpe. Maîtresse Craie n'a rien dit. Elle en a tricoté une vraie.",
    ),
    (
        "C'est un sablier",
        [
            "Sérieux et poétique. Tu dois être bon élève, ou alors tu dors en classe.",
        ],
        "On a retourné le 8 pour voir le sable couler. Il ne s'est rien passé, et c'était passionnant.",
    ),
)

cause(
    'digue',
    '3',
    'DIGUE',
    "Un petit souci, ça se dit tout de suite. Tu en as un, là, maintenant ?",
    (
        "J'ai un caillou dans la botte",
        [
            "* Voilà ! C'est exactement comme ça que ça commence ! Enlève-le ! J'attends. ... Alors, on ne se sent pas mieux ?",
        ],
        "Et le caillou ? J'ai gardé le mien, d'une promenade. Je l'ai posé à gauche de la digue. On ne sait jamais.",
    ),
    (
        "J'ai oublié une porte ouverte",
        [
            "Ah. À Brumeval ? Bon. Ce n'est pas l'eau qui entrera, ce sera une poule. On s'en remet.",
        ],
        "J'ai repensé à ta porte ouverte. J'en ai fermé trois en venant. Aucune n'était à moi.",
    ),
    (
        "Aucun",
        [
            "Aucun ? C'est ce que je disais, moi. À côté d'une flaque.",
        ],
        "Toujours aucun souci ? Bien. Je te regarde les chaussures, au cas où. Sèches. Bien.",
    ),
)

cause(
    'digue',
    '4',
    'DIGUE',
    "Ma femme entend tout, maintenant je l'écoute. Elle dit que la bouilloire est triste. Tu t'y connais ?",
    (
        "Changez-la de place",
        [
            "Près de la fenêtre ? ... Oui. Moi aussi, je suis mieux près de la fenêtre.",
        ],
        "La bouilloire est à la fenêtre. Elle siffle en majeur. Ma femme dit que c'est moi qui suis triste, maintenant. Je bouge mon fauteuil.",
    ),
    (
        "Une bouilloire, ça siffle",
        [
            "Et le vent, c'était juste du vent. On a vu où ça mène. Je préfère consoler une bouilloire pour rien.",
        ],
        "La bouilloire fuyait. Tout doucement. Ma femme n'a rien dit, elle a juste levé un sourcil.",
    ),
    (
        "Offrez-lui un thé",
        [
            "* À une bouilloire ? ... C'est comme offrir un pain à un boulanger. C'est gentil, en fait.",
        ],
        "On a pris le thé tous les trois. Ma femme, la bouilloire et moi. C'est surtout elles qui ont parlé.",
    ),
)

cause(
    'chaum10',
    '1',
    'DIGUE',
    "Il a mal au dos, et il ne veut rien dire. Comment on aide quelqu'un qui dit « ça va » ?",
    (
        "Lui prendre sa caisse",
        [
            "Sans rien demander. Juste, hop, la caisse. Il va râler. Il adore râler.",
        ],
        "J'ai pris sa caisse. Il a dit « ça va ». J'ai dit « moi aussi ». Maintenant, on a tous les deux mal au dos.",
    ),
    (
        "Lui redemander",
        [
            "Deux fois. Oui. La première, on répond par politesse. La deuxième, on répond.",
        ],
        "J'ai demandé deux fois. À la deuxième, il s'est assis. À la troisième, il a pleuré. À la quatrième, il a demandé une tarte.",
    ),
    (
        "Lui chanter une chanson",
        [
            "* Papa déteste les chansons ! ... Il les déteste en tapant du pied. Tu as raison, on va essayer.",
        ],
        "Papa chante en portant ses caisses, maintenant. Très faux. Son dos va mieux, le mien moins : j'ai ri.",
    ),
)

cause(
    'chaum11',
    '1',
    'DIGUE',
    "Cette femme dans la nuit... Si tu la croises, tu lui diras quoi ?",
    (
        "Que quelqu'un l'a vue",
        [
            "Oui. Ça paraît peu. Quand on pleure dehors, c'est énorme.",
        ],
        "Je laisse la lampe allumée, le soir. Si quelqu'un pleure dehors, qu'il voie au moins où poser ses pieds.",
    ),
    (
        "Rien, je resterai à côté",
        [
            "C'est ce que je n'ai pas osé faire. J'avais mis mes chaussures. J'avais même la main sur la porte.",
        ],
        "L'autre soir, le voisin était assis dehors. Je n'ai rien dit. Je me suis assise. On a compté les canards.",
    ),
    (
        "Qu'il y a de la soupe",
        [
            "* Ah ! Quelqu'un de concret ! Une bonne soupe, ça n'arrange rien, mais ça l'arrange au chaud.",
        ],
        "J'ai fait trop de soupe, exprès. Il y a toujours un bol de plus. Tiens, c'est le tien, celui-là.",
    ),
)

cause(
    'filon',
    '2',
    'FILON',
    "Le soir, on dit chacun une peur. Je commence : les araignées. À toi.",
    (
        "Le noir",
        [
            "Mon mari aussi. Un mineur ! Il descend avec trois lampes, et il dit que c'est pour les autres.",
        ],
        "Mon mari te prête une lampe, contre le noir. Il lui en reste deux. « Pour les autres », il dit.",
    ),
    (
        "Décevoir quelqu'un",
        [
            "Celle-là, elle est grande. Pose-la là un moment. ... Voilà. À deux, elle pèse moins.",
        ],
        "Tu m'avais confié une grosse peur. Je l'ai gardée au chaud. Elle a un peu rétréci, regarde.",
    ),
    (
        "Les araignées aussi",
        [
            "* Ah ! On est deux ! Alors, qui va dire à celle du plafond de descendre ?",
        ],
        "L'araignée est toujours au plafond. On lui a donné un nom, Solange. On ose presque la regarder.",
    ),
)

cause(
    'filon',
    '3',
    'FILON',
    "Mon casque pend à la porte, et maintenant je me cogne dedans. Je fais quoi ?",
    (
        "Le mettre sur la tête",
        [
            "...",
            "* Oh. OH.",
        ],
        "Je le porte tout le temps. Même au lit. Ma femme dort avec un oreiller sur les oreilles, je tinte.",
    ),
    (
        "Un deuxième casque",
        [
            "Pour me protéger du premier ! C'est brillant. Je l'accrocherai où ?",
        ],
        "J'en suis à cinq casques. Chacun protège du précédent. La porte ne s'ouvre plus, mais quelle sécurité.",
    ),
    (
        "Se baisser",
        [
            "Me baisser... À chaque fois ? C'est comme saluer mon casque. Il l'a bien mérité, note.",
        ],
        "Je salue mon casque matin et soir. Mes voisins me croient très poli. J'ai de nouveaux amis.",
    ),
)

cause(
    'filon',
    '4',
    'FILON',
    "FAUSTIN|Pour un client difficile, imaginons. Tu dirais quoi pour vendre une poutre ?",
    (
        "« Elle tient »",
        [
            "FAUSTIN|C'est tout ? Pas d'adjectif ? ... C'est nu. C'est effrayant. Ça marcherait.",
        ],
        "FAUSTIN|« Elle tient. » Je l'ai dit à Garance. Elle a tapé dessus, elle a hoché la tête. J'ai failli pleurer.",
    ),
    (
        "« Quelle allure ! »",
        [
            "FAUSTIN|Aïe. C'était mon slogan. Je le reconnais. Il a vieilli, non ? C'est moi, tu crois ?",
        ],
        "FAUSTIN|J'ai regardé une poutre, et je lui ai dit : « quelle allure ! ». Elle n'a pas bougé. Le meilleur public de ma carrière.",
    ),
    (
        "« Elle a un noeud, ici »",
        [
            "* FAUSTIN|Montrer le défaut ? D'abord ? Mais c'est... On te croirait pour tout le reste ! C'est diabolique !",
            "CLAUDE|On appelle ça l'honnêteté, monsieur Faustin.",
        ],
        "FAUSTIN|J'ai commencé par le défaut, comme tu disais. J'ai vendu ma première poutre. À Garance. Elle a négocié.",
    ),
)

cause(
    'chaum12',
    '1',
    '',
    "Pour tailler, il faut choisir ce qu'on enlève. Que veux-tu, dans ce petit éclat ?",
    (
        "Une étoile",
        [
            "Tout le monde demande une étoile. Je sais très bien faire les étoiles. C'est reposant, merci.",
        ],
        "Ton étoile est finie. Je l'ai pendue dehors, la nuit. On m'a félicité pour la mauvaise.",
    ),
    (
        "Un navet",
        [
            "* Un navet ! Soixante ans de métier, et personne ne m'avait jamais... Apporte la grande loupe !",
        ],
        "Le navet de cristal est mon chef-d'oeuvre. Un vieux monsieur est venu de Brumeval pour le voir. En brouette.",
    ),
    (
        "N'enlevez rien",
        [
            "Rien ? ... Hm. Regarde, en le tournant, il fait déjà de la lumière. Tu as l'oeil.",
        ],
        "Le petit éclat est toujours là, sans une taille. Des fois, le plus dur du métier, c'est de poser l'outil.",
    ),
)

cause(
    'choeur',
    '1',
    'CHOEUR',
    "Une voix de cave, ça sert à quoi, dans la vie, à part chanter ?",
    (
        "Dire bonsoir",
        [
            "Bonsoir. ... Oh, ça résonne. Bonsoir ! ... Les volets ont tremblé. Bonsoir !",
        ],
        "BONSOIR. Pardon, il est midi. Je m'exerce. Les vitriers de la ville m'adorent.",
    ),
    (
        "Imiter un Ourageux",
        [
            "* Grrrooooh ! ... Ma mère vient de monter sur la table. Je crois que c'est réussi.",
        ],
        "J'ai fait « grrrooooh » dans les bois. Quelque chose a répondu. On s'écrit, maintenant.",
    ),
    (
        "Lire des histoires",
        [
            "Aux petits, le soir... Oui. Une voix comme une couverture. Je n'avais jamais pensé que c'était utile.",
        ],
        "Je lis des histoires le soir. Les petits dorment à la deuxième page. Personne ne connaît la fin. Même pas moi.",
    ),
)

cause(
    'choeur',
    '3',
    '',
    "À mon âge, on applaudit ce qu'on peut. Toi, tu applaudirais quoi, aujourd'hui ?",
    (
        "Mes jambes",
        [
            "Ah, les jambes, on n'y pense qu'en haut des côtes. Bravo, les jambes !",
        ],
        "J'applaudis mes genoux, le matin. Ils craquent. On dirait qu'ils applaudissent aussi.",
    ),
    (
        "La soupe",
        [
            "* La soupe ! Debout, tout le monde ! Bravo, la soupe ! ... Ça fait du bien. Et ça réchauffe les mains.",
        ],
        "On applaudit la soupe tous les soirs. La cuisinière salue. Elle a demandé un rideau.",
    ),
    (
        "Vous",
        [
            "Moi ? ... Oh. Il y a du vent, hein. J'ai quelque chose dans l'oeil. Les deux yeux.",
        ],
        "Tu m'as applaudi, l'autre fois. J'y pense en montant l'escalier. Je monte plus vite.",
    ),
)

cause(
    'choeur',
    '4',
    'CHOEUR',
    "Céleste m'apprend une note par semaine. Je connais déjà sol. Tu la reconnais ? « Laaa. »",
    (
        "C'est un la",
        [
            "Un la ? Déjà ? Mais on est mardi ! J'ai pris de l'avance !",
        ],
        "Je connais trois notes. Le la, le sol, et une que Céleste a appelée « non ». C'est ma préférée.",
    ),
    (
        "C'est une porte",
        [
            "* Une porte... Céleste a dit pareil ! Vous vous êtes concertés ?",
        ],
        "On m'a donné un solo ! Dans la scène où quelqu'un ouvre une vieille porte. Je répète sans arrêt.",
    ),
    (
        "Très joli sol",
        [
            "Merci. ... Attends. Tu dis ça pour me faire plaisir ? On a eu des ennuis, ici, avec ça.",
        ],
        "Céleste m'a dit la vérité sur mon sol. C'était un la. Tu me dois une note.",
    ),
)

cause(
    'choeur',
    '5',
    'CHOEUR',
    "Elle a besoin d'un nom, ma note bizarre. Tu trouves quoi ?",
    (
        "Gaston",
        [
            "* Gaston ! « Et maintenant, mesdames et messieurs, Gaston ! » Oui !",
        ],
        "Gaston a été applaudi ! Une dame a demandé un autographe. J'ai signé « Gaston, note ».",
    ),
    (
        "La note perdue",
        [
            "C'est beau. Un peu triste. Elle n'est plus perdue, remarque, elle est avec moi.",
        ],
        "J'ai changé : maintenant, c'est « la note retrouvée ». Elle chante plus fort depuis.",
    ),
    (
        "Do bémol et demi",
        [
            "Ça n'existe pas ! ... Si ? CÉLESTE ! ... Elle s'assied. Elle boit de l'eau. Je crois que ça n'existe pas.",
        ],
        "Céleste a fini par trouver « do bémol et demi ». C'est entre deux touches du piano. Il a fallu écarter.",
    ),
)

cause(
    'salle',
    '2',
    'CHOEUR',
    "Do, tout en bas. Mes chaussures vibrent. Tu veux essayer ?",
    (
        "Doooo",
        [
            "Plus bas. ... Plus bas. ... Là, on cherche tes chaussures, pas ton nez.",
        ],
        "Alors, ce do ? Il est descendu jusqu'aux genoux, au moins ? C'est déjà bien, les genoux.",
    ),
    (
        "J'enlève mes chaussures",
        [
            "* Ah, on voit les professionnels ! ... Remets-les. Remets-les, s'il te plaît.",
        ],
        "On a aéré la salle. Je dis ça sans reproche. Garde tes chaussures.",
    ),
    (
        "Je préfère écouter",
        [
            "C'est le meilleur poste. Sans quelqu'un qui écoute, on fait juste du bruit chacun de son côté.",
        ],
        "Ta place est gardée, au premier rang. Il y a un mot dessus : « oreilles ».",
    ),
)

cause(
    'salle',
    '3',
    'CHOEUR',
    "Avant, on était tous pareils et je me perdais. Toi, tu te reconnais à quoi ?",
    (
        "À ma lanterne",
        [
            "CLAUDE|On me prend parfois pour un lampadaire. Mais les lampadaires font moins de remarques.",
        ],
        "Je t'ai reconnu de loin : une lumière qui discute, et des pas qui répondent.",
    ),
    (
        "À mes questions",
        [
            "Oui. On t'entend arriver avant de te voir. C'est comme un petit air à toi.",
        ],
        "Tu as une nouvelle question ? Non ? Tu couves quelque chose. Assieds-toi.",
    ),
    (
        "À ma démarche",
        [
            "* Montre ! ... Ah oui. Tu marches en zigzag dans les hautes herbes. On dirait que tu cherches un bouton.",
        ],
        "J'ai imité ta démarche. Trois Échos m'ont attaquée. Je ne sais pas comment tu fais.",
    ),
)

cause(
    'salle',
    '4',
    'CHOEUR',
    "J'ai cassé neuf verres et une carafe. On me demande d'arrêter. Tu en penses quoi ?",
    (
        "Chantez dehors",
        [
            "Dehors ! Au grand air ! ... Il y a des serres, dehors ? Non ? Alors j'y vais.",
        ],
        "J'ai chanté dehors. Un glaçon est tombé du toit, juste à côté du maire. Il a dit : « belle attaque ».",
    ),
    (
        "Buvez au bol",
        [
            "* Au bol ! Du bois ! De la terre cuite ! Toute la vaisselle à refaire ! Quelle belle vie !",
        ],
        "Nous mangeons dans du bois. J'ai fendu une assiette hier. En chêne. Je progresse.",
    ),
    (
        "Dix, ça ferait un compte",
        [
            "Tu es de mauvaise influence. ... Passe-moi ce verre.",
        ],
        "Dix ! Le compte est rond ! J'ai arrêté. J'en suis à onze, mais j'ai arrêté.",
    ),
)

cause(
    'chaum13',
    '1',
    '',
    "Je suis souffleur : je dis tout bas ce que les autres ont oublié. Et toi, on te souffle quoi ?",
    (
        "« Tourne à gauche »",
        [
            "CLAUDE|C'est moi, ça. Et en général, c'était à droite.",
        ],
        "(tout bas) À droite. ... Pardon, réflexe.",
    ),
    (
        "« Prends un pull »",
        [
            "Ah, ton père. Tous les pères soufflent la même réplique. C'est une pièce très ancienne.",
        ],
        "(tout bas) Ton pull. ... Ne me regarde pas, il m'a écrit.",
    ),
    (
        "Rien, j'improvise",
        [
            "* Tu improvises ! Tout ça ? Sans texte ? ... Je dois m'asseoir. C'est toute ma vie que tu mets en danger.",
        ],
        "J'ai essayé d'improviser. J'ai dit « bonjour ». Puis plus rien, pendant une heure. Respect.",
    ),
)

cause(
    'chaum14',
    '1',
    '',
    "Mon grand-père avait un air pour chaque chemin. Tu fredonnes quoi, toi, quand tu marches ?",
    (
        "Un air de courage",
        [
            "Ta, ta, taaa ! Oui. Celui-là, il monte tout seul. Attention, dans les descentes, on tombe.",
        ],
        "Ta, ta, taaa ! Je descends au marché avec ton air. J'ai déjà renversé deux étals.",
    ),
    (
        "La chanson des navets",
        [
            "* « Un navet dans la neige » ! Tu connais ça ? Il y a trente couplets ! Assieds-toi !",
        ],
        "J'ai retrouvé le couplet dix-neuf. Le navet se marie. C'est très beau. Tu as une heure ?",
    ),
    (
        "Rien, j'écoute",
        [
            "Le vent, tes pas, la lanterne qui bavarde... Oui, il y a déjà du monde, dans ta chanson.",
        ],
        "J'ai fait la route sans chanter, comme toi. J'ai entendu un oiseau que j'avais toujours couvert. Je lui ai présenté mes excuses.",
    ),
)

cause(
    'oasis',
    '5',
    '',
    "Il me faut une rime en « chameau » pour la carte du sud. Vite, la caravane attend.",
    (
        "Chapeau",
        [
            "« À droite du chameau, la dune en chapeau. » C'est exact, en plus ! Tu connais le coin ?",
        ],
        "Onze personnes ont trouvé la dune grâce à toi. Une douzième a trouvé un chapeau. Elle est contente aussi.",
    ),
    (
        "Grumeau",
        [
            "* « Méfie-toi du chameau, il crache des grumeaux. » Ça, ça peut sauver des vies !",
        ],
        "Ton couplet a sauvé un marchand. Il a levé son écharpe juste à temps. Le chameau est vexé.",
    ),
    (
        "Le chameau est obligatoire ?",
        [
            "On ne contourne pas un chameau. Ni dans une chanson, ni sur une piste. Crois-moi.",
        ],
        "J'ai essayé un couplet sans chameau. Le chameau l'a su. On n'en parle plus.",
    ),
)

cause(
    'tente2',
    '1',
    '',
    "Un bon récit commence toujours par une bêtise. Tu m'en donnes une des tiennes ?",
    (
        "J'ai parlé à un miroir",
        [
            "Et il a répondu. C'est là que ça devient une histoire. Avant, c'était de la coiffure.",
        ],
        "Je raconte ton histoire de miroir, le soir. Les gens rentrent et tournent les leurs contre le mur.",
    ),
    (
        "J'ai fui un escargot",
        [
            "* De combien l'as-tu battu ? ... De peu ?!",
        ],
        "Ton escargot est célèbre. Dans ma version, il fait la taille d'une tente. Il gagne toujours à la fin.",
    ),
    (
        "Je ne fais pas de bêtises",
        [
            "Voilà une très belle première phrase. On sent que la suite va mal tourner.",
        ],
        "« Il était une fois quelqu'un qui ne faisait pas de bêtises. » Ils rient déjà. Merci.",
    ),
)

cause(
    'barques',
    '4',
    '',
    "On cherche un nom pour ma barque. Elle s'appelle « la verte ». Elle est bleue.",
    (
        "La Bleue",
        [
            "Trop simple. On la repeint au printemps, et hop, il faut tout recommencer.",
        ],
        "On l'a appelée « la Bleue ». Puis on l'a repeinte. En jaune. Je n'ai rien à ajouter.",
    ),
    (
        "La Botte",
        [
            "* La Botte ! Ah, ça, ça sent la mer ! Enfin, le pied. Enfin, la mer.",
        ],
        "« La Botte » flotte très bien. L'autre botte est arrivée hier, dans le filet. Je crois qu'elle la cherchait.",
    ),
    (
        "La Verte quand même",
        [
            "Par fidélité. Oui. On ne change pas de nom parce qu'on a changé de couleur.",
        ],
        "Elle est restée « la verte ». Les touristes se disputent dessus. Ça fait marcher le port.",
    ),
)

cause(
    'barques',
    '5',
    '',
    "Dans mon rêve, je rame. Dans le tien, tu fais quoi ?",
    (
        "Je vole",
        [
            "Sans barque ? Quelle économie. Fais attention, au réveil. C'est le lit qui est dur.",
        ],
        "Cette nuit, je t'ai croisé au-dessus de l'eau. Tu m'as fait signe. Je ramais, moi, comme d'habitude.",
    ),
    (
        "Je cherche mes chaussures",
        [
            "Ah, le grand classique. Regarde sous le navet. ... Je ne sais pas pourquoi j'ai dit ça.",
        ],
        "Je les ai trouvées ! Tes chaussures ! Dans mon rêve ! Je les ai laissées au bord. Repasse cette nuit.",
    ),
    (
        "Je dors",
        [
            "* Tu rêves que tu dors ? Mais alors, qui se repose ?",
        ],
        "J'ai rêvé que je dormais, comme toi. C'est merveilleux. Je me suis réveillée deux fois, une par étage.",
    ),
)

cause(
    'barques',
    '6',
    'BARQUES',
    "Garder une lampe toute la nuit, c'est long. Tu ferais quoi, à ma place ?",
    (
        "Compter les étoiles",
        [
            "J'ai essayé. À quatre cent douze, il y en a une qui a bougé. J'ai repris à un.",
        ],
        "Quatre cent treize ! Tu m'as fait perdre... Non. Quatre cent treize. Je tiens bon.",
    ),
    (
        "Parler à la lampe",
        [
            "CLAUDE|Je recommande. Nous sommes de très bonne compagnie.",
            "* J'ai cru que c'était la mienne qui répondait !",
        ],
        "Je lui raconte mes journées. Elle grésille aux bons moments. On s'entend bien, elle et moi.",
    ),
    (
        "Dormir un peu",
        [
            "Et si quelqu'un arrive juste à ce moment-là ? Non. On a déjà trop dormi, ici.",
        ],
        "Je n'ai pas dormi. Une barque est rentrée à quatre heures. Il a dit : « ah, c'est allumé ». Ça valait la nuit.",
    ),
)

cause(
    'chaum16',
    '1',
    '',
    "J'ai fait un filet avec un trou au milieu, exprès. Devine pourquoi.",
    (
        "Pour les petits poissons",
        [
            "Oui ! Ils ont leur porte. Les gros aussi l'ont trouvée, mais c'est le principe qui compte.",
        ],
        "Le filet à porte marche très bien. On n'attrape rien, mais les poissons nous disent bonjour.",
    ),
    (
        "Pour regarder à travers",
        [
            "* C'est ça ! La mer dans un rond ! Tu es la première personne à voir le tableau et pas le trou.",
        ],
        "On vient voir mon trou de très loin. J'ai mis une chaise en face. Dimanche, il y avait la queue.",
    ),
    (
        "Vous avez oublié ?",
        [
            "... Chut. Je disais « exprès ». C'était bien parti.",
        ],
        "Je l'ai bouché, le trou. Personne n'avait rien vu, à part toi. Tu veux un hareng, contre ton silence ?",
    ),
)

cause(
    'memoire',
    '5',
    '',
    "Une odeur, ça ne parle pas, d'habitude. Moi si. Je te rappelle quelque chose ?",
    (
        "Un matin chez moi",
        [
            "Alors je suis un peu à toi aussi. C'est l'avantage, avec les odeurs. On peut être à tout le monde.",
        ],
        "Ah, c'est toi, le matin chez toi. J'ai gardé un peu de croûte, au cas où tu aurais faim de là-bas.",
    ),
    (
        "J'ai faim, maintenant",
        [
            "* C'est le plus beau compliment qu'on puisse faire à une odeur !",
        ],
        "Tu as encore faim ? Moi, je suis toujours là. Ça ne nourrit pas, mais ça tient compagnie.",
    ),
    (
        "J'ai le nez bouché",
        [
            "Oh. ... Croustillant. Doré. Un peu brûlé dessous. Voilà, je te l'ai raconté.",
        ],
        "Et ce nez ? Ah ! Respire ! ... Juillet. Tu le sens ? C'est du juillet pur.",
    ),
)

cause(
    'memoire',
    '6',
    '',
    "Essaie-moi. Dis-moi à voix haute, comme si tu m'appelais pour manger. Je te souffle : A...",
    (
        "« À table ! »",
        [
            "* J'arrive ! ... Ah, non. Ce n'était pas moi. Mais j'ai eu envie de courir, c'est bon signe.",
        ],
        "Depuis « à table », je me lave les mains tous les soirs. Je n'ai pas de mains. C'est l'intention.",
    ),
    (
        "« Artichaut ? »",
        [
            "Je suis un prénom ! ... Remarque, ce serait un beau prénom. Artichaut, viens dire bonjour à la dame.",
        ],
        "Bonjour. Ici, on m'appelle Artichaut, en attendant. J'ai du succès. J'ai du coeur, il paraît.",
    ),
    (
        "« @ ! »",
        [
            "Non, celui-là, c'est le tien. Il te va bien. Garde-le, surtout. Ça se perd si vite.",
        ],
        "@. Tu vois, je le garde aussi. Un prénom, c'est plus sûr quand on est deux à le tenir.",
    ),
)

cause(
    'memoire',
    '7',
    '',
    "Tu veux voir ma collection ? J'ai trois choses pour toi. Choisis.",
    (
        "Le parapluie qui rit",
        [
            "On l'a jeté parce qu'il riait aux enterrements. Il pleuvait, remarque. Il était content de servir.",
        ],
        "Le parapluie rit encore quand tu passes. Je crois que c'est ta coiffure. Il ne pense pas à mal.",
    ),
    (
        "Le premier jour d'école",
        [
            "Quelqu'un tenait une main très fort. Et puis, il a lâché, et il est entré. Regarde, la main est encore tiède.",
        ],
        "La petite main est toujours là. J'ai l'impression qu'elle me tient, maintenant. C'est idiot, pour une ombre.",
    ),
    (
        "Une dispute idiote",
        [
            "* Ah ! Celle du « on dit une crêpe ou deux crêpes » ! Ils ont jeté la dispute. Ils ont gardé les crêpes.",
        ],
        "La dispute continue toute seule, dans son coin. Hier, elle s'est donné raison. Elle a l'air triste.",
    ),
)
