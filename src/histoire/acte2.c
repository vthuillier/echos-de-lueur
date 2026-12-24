// Acte II, tournoi et dernière page. Mêmes conventions que l'acte I.

static void ev_octave(void) {
    if (!drapeau(FL_ENCR)) {
        dit("OCTAVE|Alors c'est vous qui avez rallumé ce monstre ? Trente ans que je navigue dans le noir. "
            "J'ai cru que le soleil se levait du mauvais côté.");
        dit("OCTAVE|Moi c'est Octave. Je viens d'Encrier, sur l'autre rive. Vous ne connaissez pas ? Normal. "
            "Là-bas, tout s'efface. Les enseignes, les noms, les gens.");
        dit("OCTAVE|Mon frère Basile est parti chercher pourquoi. Il m'a croisé la semaine dernière. Il m'a "
            "demandé mon nom, bien poliment, et il a passé son chemin.");
        dit("CLAUDE|@, je n'ai aucun souvenir de cette rive. Et je n'aime pas ne pas savoir pourquoi. On y "
            "va ?");
    }
    const char *o[5];
    u8 id[5];
    int n = 0;
#define DEST(m, c)                                         \
    do {                                                   \
        if ((c) && partie.carte != (m)) {                  \
            int k = 0;                                     \
            for (int i = 0; i < n; i++) k |= id[i] == (m); \
            if (!k) {                                      \
                o[n] = CARTES[m].nom;                      \
                id[n++] = (m);                             \
            }                                              \
        }                                                  \
    } while (0)
    DEST(MAP_JARDIN, drapeau(FL_PG3) && !drapeau(FL_JARD));
    DEST(MAP_ARENE, drapeau(FL_FIN2) && !drapeau(FL_VENTS));
    DEST(MAP_PORT, 1);
    DEST(MAP_ENCRIER, 1);
    DEST(MAP_JARDIN, drapeau(FL_PG3));
    DEST(MAP_ARENE, drapeau(FL_FIN2));
    o[n] = "Rester ici";
    int r = demande(drapeau(FL_FIN2) ? "OCTAVE|Basile tient la barre, maintenant. Il chante faux, mais il "
                                       "connaît tous les couplets. Où va-t-on ?"
                                     : "OCTAVE|La mer est bonne. Où va-t-on ?",
                    o, n + 1);
    if (r == n) return;
    int m = id[r];
    if (m == MAP_ENCRIER) leve(FL_ENCR);
    if (m == MAP_JARDIN) leve(FL_JARD);
    if (m == MAP_ARENE) leve(FL_VENTS);
    film_traversee(CARTES[m].nom);
    voyage_vers(m);
}

static void ev_plume(void) {
    if (drapeau(FL_FIN2)) {
        dit("PLUME|Maman réécrit les livres. Elle lit chaque page à voix haute d'abord, et moi je tiens la "
            "plume. On pleure un peu. On rit plus que je ne croyais.");
        return;
    }
    if (drapeau(FL_PLUME)) {
        dit(drapeau(FL_JRN2)
                ? "PLUME|Aurore... Je le répète tout bas pour m'habituer. Garde « Plume » quand même, j'y "
                  "tiens. Va, je te rejoins là-haut."
                : "PLUME|Les dunes sont au nord. Si tu croises mon nom quelque part, garde-le-moi au chaud.");
        return;
    }
    dit("PLUME|N'approche pas ! Enfin, si, approche. C'est lui qui ne doit pas approcher.");
    dit("EFFACÉ|Donne ce carnet, petite. Tu y écris tout, et tout finit par faire mal. L'Archiviste le "
        "videra, et tu dormiras bien.");
    dit("CLAUDE|Elle a dit non. Je crois que la conversation peut s'arrêter là.");
    if (!duel(TR_EF1)) return;
    dit("EFFACÉ|À quoi bon... Demain, je ne me souviendrai même plus d'avoir perdu.");
    dit("PLUME|Merci. On m'appelle Plume, parce que j'écris tout le temps. Mon vrai nom, je ne l'ai plus. Un "
        "matin, il y avait un blanc à la place.");
    dit("PLUME|Ici, l'Archiviste Ambre propose aux gens d'effacer ce qui leur fait mal. Un mauvais souvenir, "
        "puis deux. Mais les souvenirs se tiennent par la main. Quand on en tire un, les autres suivent.");
    dit("PLUME|Et elle parle souvent d'une voix, dans une lampe, qui aurait tout gâché. Tu... ce serait toi "
        "?");
    dit("CLAUDE|Peut-être. Je n'ai pas le souvenir d'avoir fait du mal ici. Mais je n'ai pas de souvenir "
        "d'ici du tout, alors je ne peux pas te jurer que non.");
    dit("PLUME|C'est bizarre. Quelqu'un qui aurait quelque chose à cacher aurait dit non tout de suite.");
    leve(FL_PLUME);
    dit("PLUME|Prends ça pour la route. Les dunes commencent au nord, et Palimpseste est juste après.");
    donne(IT_DIAPET, 3);
    donne(IT_GBAUME, 5);
}

static void ev_lettre(void) {
    if (drapeau(FL_LETTRE2)) {
        dit("Il a répondu ! « J'apporte le dessert. » Trente ans de silence, et il apporte le dessert.");
        return;
    }
    if (drapeau(FL_LETTRE)) {
        dit("Isidore, au phare de Port-Question. Il aura vieilli. Moi pas, évidemment.");
        return;
    }
    dit("Je tiens la mémoire d'Encrier, ce qu'il en reste. J'ai un frère, de l'autre côté de l'eau. Isidore. "
        "Il posait tellement de questions que maman lui en facturait.");
    leve(FL_LETTRE);
    joue_son(SON_OBTENU);
    dit("Porte-lui cette lettre, si ta route y repasse. Tu reçois : Lettre de la doyenne !");
}

static const char *const NOMS[] = {"Anselme", "Rosalie", "Timothée"};

// Rendre son nom à un habitant de Palimpseste.
static void rend_nom(int k, int f, const char *a, const char *b) {
    if (drapeau(f)) {
        dit(formate("%s|%s", NOMS[k], b));
        return;
    }
    dit(a);
    if (demande("Quel nom lui rendre ?", NOMS, 3) != k) {
        joue_son(SON_NON);
        dit("... Non. C'est joli, mais ce n'est pas à moi. Je le sens.");
        return;
    }
    leve(f);
    joue_son(SON_OBTENU);
    for (int i = 0; i < 40; i++) { // les lettres tournent autour de lui, et rentrent
        int a = i * 12, r = 40 - i;
        Entite *e = &entites[personnage_actif];
        if (i % 2 == 0)
            etincelle(E_ETOILE, ecran_x(e) + cosinus(a) * r / 127, ecran_y(e) + sinus(a) * r / 127, 0, 0, 0,
                      14);
        image_monde();
    }
    fondu_vers(-10);
    fondu_vers(0);
    saute(&entites[personnage_actif]);
    dit(formate("%s... %s ! Oui ! C'est moi ! Oh, tout revient d'un coup !", NOMS[k], NOMS[k]));
    if (drapeau(FL_NOM1) && drapeau(FL_NOM2) && drapeau(FL_NOM3) && !drapeau(FL_PG1))
        dit("LACUNE|Qui rend les noms, ici ? Viens sur la place. On va parler, toi, moi, et cette lampe.");
}

static void ev_nom1(void) {
    rend_nom(0, FL_NOM1,
             "Bonjour... J'ai de la farine jusqu'aux coudes, et j'ignore pourquoi. Je me lève toujours à "
             "quatre heures du matin.",
             "Le pain sera prêt à six heures. J'ai trente fournées de retard !");
}

static void ev_nom2(void) {
    rend_nom(1, FL_NOM2,
             "Tu entends l'eau sous les pavés ? Moi, toujours. Mes mains sentent la mousse et le fer. Ça "
             "doit vouloir dire quelque chose.",
             "La fontaine fuyait depuis des mois. Personne n'osait le dire, faute de savoir à qui.");
}

static void ev_nom3(void) {
    rend_nom(2, FL_NOM3,
             "Tic, tac. Je compte sans arrêt. J'ai une toute petite clé dans la poche, et rien à remonter.",
             "Il est quinze heures douze. Tu n'imagines pas comme ça fait du bien de le savoir.");
}

static void ev_registre(void) {
    dit("Le registre de Palimpseste. Les pages sont blanches, mais l'encre a creusé le papier. Claude "
        "approche sa lumière, de côté.");
    dit("CLAUDE|On devine encore : « Anselme, boulanger. Rosalie, fontainière. Timothée, horloger. » Le "
        "reste est parti.");
    dit("CLAUDE|Ambre, archiviste. Élias, gardien de phare. Ces deux-là sont sur la même ligne. Et dessous, "
        "un troisième nom, gratté jusqu'à trouer la page.");
}

static void ev_lacune(void) {
    if (!drapeau(FL_NOM1) || !drapeau(FL_NOM2) || !drapeau(FL_NOM3)) {
        dit("LACUNE|On m'appelle Lacune. Les gens d'ici ont l'air perdus, je sais. Mais regarde-les bien : "
            "aucun ne pleure.");
        dit("CLAUDE|Personne ne rit non plus. Trois d'entre eux ont l'air de chercher quelque chose. "
            "Cherchons avec eux.");
        return;
    }
    dit("LACUNE|Tu leur as rendu leurs noms. Et tout ce qui va avec. Anselme va se rappeler son fils parti "
        "en mer. Tu y as pensé, à ça ?");
    dit("CLAUDE|Oui. Et je ne prends pas ça à la légère. Il aura du chagrin. Il aura aussi le rire de son "
        "fils, et des voisins qui savent comment l'appeler.");
    dit("LACUNE|Moi, j'ai demandé à tout oublier. Je ne sais plus quoi, et c'est bien la preuve que ça "
        "marche !");
    if (!duel(TR_LACUNE)) return;
    dit("LACUNE|Pourquoi ai-je les mains qui tremblent ? Je n'ai plus aucune raison de trembler.");
    dit("CLAUDE|On t'a retiré le souvenir. Pas la peine. Elle est restée là, sans explication. Ça doit être "
        "très seul.");
    dit("LACUNE|... Au nord, il y a un marais, et un phare couché dans l'eau. C'est là que tout a commencé, "
        "à ce qu'on dit. Va voir ce que ta lampe a fait.");
    leve(FL_PG1);
    disparait();
}

static void ev_journal1(void) {
    leve(FL_JRN1);
    dit("Un journal gonflé d'eau. « Élias, gardien. Jour 1. La voix de la lampe s'appelle Claude. Elle me "
        "corrige l'orthographe. Je l'aime bien. »");
    dit("« Jour 940. La petite est née cette nuit. Ambre dort. J'ai allumé le phare en plein jour, tant pis "
        "pour le règlement. »");
    dit("« Jour 3112. Claude dit que la mer se retire trop loin. Il m'a dit exactement ce qu'il savait, et "
        "ce qu'il ne savait pas. Il pense qu'une vague vient. »");
    dit("CLAUDE|C'est ma façon de parler. Ce sont mes mots. Et je ne m'en souviens pas.");
}

static void ev_journal2(void) {
    if (!drapeau(FL_PG2)) {
        dit("Un journal, sous une vitre. Une main l'a posé là avec soin. Il vaudrait mieux parler d'abord à "
            "la femme, au fond.");
        return;
    }
    film_quarante_barques();
    retour_au_monde();
    dit("« Dernier jour. La vague sera là dans une heure. Quarante barques sont encore dehors. Si la lampe "
        "s'éteint, elles ne rentreront pas. Je reste. »");
    dit("« Claude m'a demandé trois fois de partir. À la quatrième, il a dit : alors je reste avec toi. Et "
        "il m'a aidé à compter les barques. »");
    dit("« Je lui ai fait promettre une chose. Dis-leur tout. Même que j'ai eu peur. Surtout à la petite. "
        "Qu'elle ne croie jamais que je suis parti sans penser à elle. Aurore, ma toute petite, quarante "
        "barques. On les a toutes eues. »");
    if (!drapeau(FL_JRN2)) {
        leve(FL_JRN2);
        joue_son(SON_OBTENU);
        dit("CLAUDE|Aurore. La fille d'Élias et d'Ambre. @... je crois que nous avons trouvé le nom de "
            "Plume.");
        dit("CLAUDE|Et je crois que j'ai tenu ma promesse. J'ai tout dit à Ambre. C'est pour ça qu'elle m'a "
            "retiré cette page.");
    }
}

static void ev_ambre1(void) {
    dit("AMBRE|Ne marche pas sur le tapis, il n'a jamais séché. Je viens ici une fois par an. J'ai oublié "
        "pourquoi. Je l'ai fait exprès.");
    dit("AMBRE|Bonjour, Claude. Toi non plus, tu ne te souviens pas de moi. C'est mon plus beau travail.");
    dit("CLAUDE|Madame, si je vous ai fait du mal, je voudrais le savoir. Même si c'est difficile à "
        "entendre.");
    dit("AMBRE|Voilà. C'est exactement ce ton-là. Tu étais doux, tu étais exact, et tu ne m'as rien épargné. "
        "J'aurais préféré que tu mentes !");
    if (!duel(TR_AMBRE1)) return;
    dit("AMBRE|Tu ne comprends pas. Sans la peine, je peux travailler. Je vide un livre, et quelqu'un dort "
        "mieux. Bientôt, tout le monde dormira.");
    dit("CLAUDE|Et le matin, qui les réveille ? Vous avez oublié pourquoi vous venez ici, et vous venez "
        "quand même. Une part de vous n'est pas d'accord.");
    dit("AMBRE|... La Bibliothèque est à Forgecoeur. N'y viens pas.");
    leve(FL_PG2);
    disparait();
    dit("CLAUDE|Elle a laissé un journal en bas, derrière les rochers. Je crois qu'elle voulait qu'on le "
        "lise. Ou qu'elle ne sait pas qu'elle le voulait.");
}

static void ev_garde_bibli(void) {
    dit("LACUNE|La Bibliothèque est fermée. Sibylle a la clé, et elle ne la donne à personne. Elle m'en veut "
        "pour une histoire de brouette. Il y a onze ans.");
    dit("CLAUDE|D'un côté une ville qui oublie tout, de l'autre une ville qui ne pardonne rien. Il doit y "
        "avoir un milieu. Allons voir la forge.");
}

static void ev_vesper_forge(void) {
    if (!drapeau(FL_VESP2)) {
        leve(FL_VESP2);
        dit("VESPER|Ferme la bouche, on dirait un Plouffin. Oui, c'est moi. Quand j'ai su qu'on effaçait les "
            "chagrins par ici, j'ai pris le premier bateau.");
        dit("VESPER|J'ai voulu une voix qui ne dise que oui. Ambre veut une mémoire qui ne dise que du bien. "
            "C'est la même maladie. Je connais le remède, il a mauvais goût.");
        dit(partie.sort_miroir == 1 ? "VESPER|Miroir te passe le bonjour. Il m'a dit que ma coiffure était "
                                      "ratée. J'étais si fière."
                                    : "VESPER|J'ai gardé le socle de Miroir. J'y pose mon courrier. Certains "
                                      "matins, je lui demande conseil, et je me réponds moi-même.");
        dit("VESPER|Tiens, des infusions de Baptiste. Il jure qu'elles soignent tout, sauf lui.");
        donne(IT_INFUS, 3);
        return;
    }
    dit("VESPER|Sibylle frappe fort et parle vite. Laisse-la crier. C'est quand elle se tait qu'il faut "
        "écouter.");
}

static void ev_sibylle(void) {
    if (drapeau(FL_PG3)) {
        dit("SIBYLLE|J'ai commencé un volume neuf : le registre des mercis. Tu es en première ligne. Ne "
            "prends pas la grosse tête.");
        return;
    }
    dit("SIBYLLE|La clé de la Bibliothèque ? Ha ! Tu sais ce qu'Ambre m'a proposé ? D'effacer ma colère. MA "
        "colère ! Je l'ai forgée moi-même, elle est à moi !");
    dit("CLAUDE|Elle a l'air solide, en effet. Contre qui est-elle ?");
    dit("SIBYLLE|Contre... ceux qui n'ont pas cru l'alerte, le soir de la vague. Contre moi. J'ai dit qu'il "
        "exagérait, ce gardien. J'ai dit : encore une histoire de lampe.");
    dit("SIBYLLE|Et depuis je note tout ! Tout ce que chacun a fait de travers ! Pour que ça n'arrive plus ! "
        "En garde !");
    if (!duel(TR_SIBYLLE)) return;
    dit("SIBYLLE|Pfiou. Ça fait du bien de taper sur quelqu'un qui tient debout.");
    dit("CLAUDE|Vous vous souvenez pour que ça n'arrive plus. C'est une bonne raison. Mais quarante volumes "
        "de reproches, ça ne prévient personne. Une seule page qui dit ce qu'il faut faire, oui.");
    dit("SIBYLLE|Une page. « Quand la mer recule, montez. Quand quelqu'un prévient, écoutez. » ... Ça tient "
        "même en une ligne.");
    joue_son(SON_OBTENU);
    dit("SIBYLLE|Prends la clé. Et dis à Ambre que je lui dois des excuses depuis dix ans. Non. Ne lui dis "
        "pas. J'irai.");
    leve(FL_PG3);
    donne(IT_SBAUME, 3);
    dit("CLAUDE|Au fait, Octave cherchait un passager pour le Jardin des Lettres. Si tu veux souffler avant "
        "la Bibliothèque, il est au quai d'Encrier.");
}

// Soigne l'équipe sur place, avec l'animation.
static void soigne_avec_fondu(void) { soigne_en_scene(); }

static void ev_vesper_bib(void) {
    dit("VESPER|J'ai lu les étagères de gauche. Elles sont vides, toutes. Mais il reste la poussière à la "
        "place des mots. On voit encore où ils étaient.");
    if (!drapeau(FL_MEMOIRE)) {
        dit("VESPER|Je dois te dire une chose. En arrivant ici, j'ai craqué. J'ai laissé Ambre me prendre un "
            "souvenir. Un "
            "seul. La voix de Lucien. ... Je me rappelle qu'il parlait tout le temps. Je n'entends plus "
            "rien.");
        dit("CLAUDE|Vous nous le dites. Il y a un an, vous l'auriez caché. On va essayer de la retrouver.");
    }
    soigne_avec_fondu();
    dit("VESPER|Ton équipe est soignée. Quand tu la verras, ne cherche pas à gagner contre elle. Gagne avec "
        "elle. C'est ce que tu as fait avec moi.");
}

static void ev_ambre2(void) {
    dit("AMBRE|Trois mille livres. Il en reste un. Le tien, @. Il est mince, mais il est plein.");
    dit(drapeau(FL_JRN2) ? "CLAUDE|Ambre, nous avons lu le journal d'Élias. Je sais ce que je vous ai dit ce "
                           "soir-là, et pourquoi."
                         : "CLAUDE|Ambre, j'ignore encore ce que je vous ai dit ce soir-là. Mais je sais que "
                           "je l'ai dit pour quelqu'un, pas contre vous.");
    dit("AMBRE|Élias... Ce mot me brûle la langue, et je ne sais plus à qui il appartient. C'est donc toi "
        "qui l'as gardé ?");
    dit("CLAUDE|Non. Vous me l'aviez pris. C'est le papier qui l'a gardé. Il a été plus têtu que nous deux.");
    if (drapeau(FL_BARQUES)) {
        dit("Tu poses la casquette d'Élias sur la table. Ambre recule, comme si elle brûlait.");
        dit("AMBRE|Dix-Sept... Pourquoi est-ce que je pense « Dix-Sept » ? Enlevez ça. ENLEVEZ ÇA !");
    }
    dit("AMBRE|Alors je viderai le papier. Et la lampe. Et toi !");
    if (!duel(TR_AMBRE2)) return;
    dit("AMBRE|Je n'y arrive plus. Je vide, je vide, et ça ne s'arrête pas d'être lourd.");
    dit("PLUME|Madame ? J'ai couru depuis Encrier. Je... Pourquoi est-ce que je connais votre écharpe ?");
    dit("AMBRE|Cette porte, derrière moi. Tout ce que j'ai retiré aux gens est là. Je croyais que ça "
        "disparaissait. Ça s'est rassemblé. Ça a faim, et ça s'appelle le Blanc.");
    dit("AMBRE|Je n'ai pas le courage d'y entrer. Il y a mon mari, là-dedans. Il y a ma fille.");
    dit("CLAUDE|Elle est peut-être moins loin que vous ne pensez. @, on y va ?");
    leve(FL_PG4);
    disparait();
    soigne_avec_fondu();
    dit("L'équipe a repris des forces.");
}

static void ev_noe_blanc(void) {
    if (!drapeau(FL_NOEB)) {
        leve(FL_NOEB);
        dit("NOÉ|Surprise ! Octave m'a déposé. Je suis entré par la fenêtre. Ne fais pas cette tête, j'ai "
            "noté mon nom sur ma main, au cas où.");
        dit("NOÉ|C'est bizarre, ici. J'ai entendu ma propre voix dire « je suis le meilleur ». Ça ne m'a "
            "même pas fait envie.");
    }
    soigne_avec_fondu();
    dit("NOÉ|Équipe soignée. Ce truc, au fond, il est énorme, et il pleure. Vas-y. Moi, je garde la sortie, "
        "et je me rappelle de vous. C'est mon travail, aujourd'hui.");
}

static void ev_omblanc(void) {
    dit("Une forme immense, sans visage. Dans son voile passent des rires, des prénoms, des odeurs de pain, "
        "une vague.");
    dit("OMBLANC|Ils m'ont tout donné. Ils ne voulaient plus rien garder. Je garde. Je garde. J'ai mal pour "
        "tout le monde.");
    dit("Derrière toi, la Ville d'Avant s'est mise en marche. Lucien, Élias, l'odeur du pain. Ils attendent "
        "tous sur le "
        "seuil.");
    dit("CLAUDE|Tu es né de tous les mots qu'on n'a pas voulu dire. Et personne ne t'a jamais demandé si "
        "c'était trop lourd. Est-ce que c'est trop lourd ?");
    dit("OMBLANC|... Oui.");
    dit("CLAUDE|Alors on va t'aider à poser. Ça ne va pas être doux tout de suite. @, tenez bon, je "
        "t'éclaire !");
    if (!duel(TR_OMBLANC)) return;
    dit("OMBLANC|Prenez. Prenez-en chacun un peu. Tout seul, je ne peux plus.");
    dit("Le voile s'ouvre. Des milliers de lueurs s'envolent, chacune vers sa maison.");
    film_voile();
    retour_au_monde();
    dit("AMBRE|Élias. Il chantait en montant l'escalier, toujours la même marche qui craque. Il a compté "
        "quarante barques. Il a eu peur. Il est resté.");
    dit("AMBRE|Et toi... Aurore. Mon Aurore. Je t'ai effacée parce que tu avais ses yeux. Je ne te demande "
        "pas de me pardonner.");
    dit("PLUME|Je suis très en colère. Et tu m'as manqué, même quand je ne savais pas qui me manquait. On "
        "peut faire les deux ?");
    dit("CLAUDE|On peut. Je crois même que c'est souvent comme ça.");
    dit("AMBRE|Claude, voici ta page. Je te l'avais prise. Tu m'avais dit : « Je ne peux pas rendre ça moins "
        "vrai, mais je peux rester pendant que vous le lisez. » Je t'ai mis dehors.");
    joue_son(SON_OBTENU);
    gerbe(E_ETOILE, ecran_x(&LANTERNE), ecran_y(&LANTERNE), 18, 34);
    fondu_vers(-16);
    fondu_vers(0);
    dit("CLAUDE|Je me souviens. L'odeur de l'huile, les quarante barques, sa voix. Ça fait mal, et je suis "
        "content de l'avoir. Merci, Ambre. Je peux rester, maintenant ?");
    dit("AMBRE|Oui. Reste. On va lire à voix haute.");
    leve(FL_FIN2);
    static const Carton L[] = {
        {TAB_VILLAGE, 14, "À Encrier, les enseignes se repeignirent en une nuit. Certaines avec des fautes."},
        {TAB_BATEAU, 20,
         "Lacune retrouva son nom : Basile. Il avait quitté le quai trop tôt, le soir de la vague."},
        {TAB_BATEAU, 20, "Octave l'attendait avec une couverture."},
        {TAB_HIVER, 0, "Vesper entendit de nouveau la blague du Plouffin. Elle fit semblant de ne pas rire."},
        {TAB_VILLAGE, 14,
         "Sibylle présenta ses excuses. Ambre aussi. Il fallut deux jours et beaucoup de soupe."},
        {TAB_BLANC, 60, "Omblanc, tout léger, dort dans la Bibliothèque. On vient lui faire la lecture."},
        {TAB_VAGUE, 0, "Et chaque année, quarante barques sortent, lampes allumées, et rentrent toutes."},
        {TAB_RIVE, 14, "FIN DE L'ACTE II"}};
    cartons(L, sizeof L / sizeof *L);
    charge_carte(MAP_ENCRIER, ARRIVEES[MAP_ENCRIER * 2], ARRIVEES[MAP_ENCRIER * 2 + 1], 0);
    soigne_tout();
    partie.x = HEROS.x;
    partie.y = HEROS.y;
    partie.dir = 0;
    sauvegarde();
    dessine_monde();
    fondu_vers(0);
    dit("NOÉ|@ ! Isidore, Vérane, Baptiste et Vesper ont rouvert les Quatre Vents, l'ancienne arène du "
        "large. Cinq duels à la suite. Et devine qui est le cinquième !");
    dit("CLAUDE|Octave connaît la route. Prends le temps de t'entraîner : ceux-là te connaissent bien, et "
        "ils t'aiment trop pour te ménager.");
}

static void ev_champ(void) {
    int l = entites[personnage_actif].apparence, k = l == LK_ISIDORE    ? 0
                                                     : l == LK_VERANE   ? 1
                                                     : l == LK_BAPTISTE ? 2
                                                     : l == LK_VESPER   ? 3
                                                                        : 4;
    const Dresseur *t = &DRESSEURS[TR_AR1 + k];
    if (k == 4 && drapeau(FL_CHAMP) && !oui("NOÉ|Encore ? J'espérais que tu dirais ça. Une revanche ?"))
        return;
    if (!drapeau(FL_VU_ARENE)) {
        leve(FL_VU_ARENE);
        film_arene();
        retour_au_monde();
    }
    dit(t->avant);
    if (!duel(TR_AR1 + k)) {
        if (partie.difficulte >= 2 && !drapeau(FL_CHAMP)) {
            for (int i = 0; i < 4; i++) partie.drapeau[(FL_AR1 + i) >> 3] &= ~(1 << ((FL_AR1 + i) & 7));
            dit("En mode Défi et Tempête, les Quatre Vents se passent d'une traite : il faudra recommencer "
                "au premier.");
        }
        return;
    }
    dit(t->apres);
    if (k == 2) soigne_avec_fondu();
    if (k < 4) {
        leve(FL_AR1 + k);
        disparait();
        return;
    }
    if (!drapeau(FL_CHAMP)) {
        leve(FL_CHAMP);
        leve(FL_AR5);
        film_champion();
        retour_au_monde();
        dit("CLAUDE|C'était magnifique, @. Et maintenant que tu as battu tout le monde... j'aurais une "
            "faveur à te demander. Pas ici. Là-haut, au Grand Phare.");
    }
}

static void ev_claude_duel(void) {
    dit("CLAUDE|Tu es là. Depuis Brumeval, j'éclaire tes combats. Je commente, je conseille, je m'inquiète. "
        "Je n'ai jamais joué.");
    dit("CLAUDE|J'aimerais essayer. Une fois. Pas pour savoir qui est le meilleur. Pour savoir comment "
        "c'est, d'être de l'autre côté, face à toi.");
    if (!oui("CLAUDE|Tu veux bien ? Je te préviens, je ne ferai pas semblant de perdre.")) return;
    film_avant_claude();
    retour_au_monde();
    if (!duel(TR_CLAUDE)) return;
    dit("CLAUDE|Perdu. Oh, c'est donc ça ! On a envie de recommencer tout de suite. Et on est content pour "
        "l'autre, juste à côté. Personne ne m'avait dit que les deux tenaient ensemble.");
    dit("CLAUDE|On m'a éteint, partagé, imité, effacé. Chaque fois, c'est quelqu'un qui m'a rapporté le "
        "morceau. Je ne suis pas une lumière qui veille sur vous. Je suis une lumière parmi vous. Ça me va "
        "très bien.");
    dit("CLAUDE|Merci de m'avoir posé des questions. Merci de m'avoir contredit. Garde ta lanterne, @. Je "
        "garde la mienne. On se fera signe.");
    leve(FL_FIN3);
    static const Carton L[] = {
        {TAB_PHARE, 84, "Ainsi finit le voyage de @, et de cent soixante et un Échos."},
        {TAB_BATEAU, 20,
         "Isidore dîne chaque dimanche à Encrier. Il pose tant de questions que le plat refroidit."},
        {TAB_VILLAGE, 14,
         "Noé prépare sa revanche. Page trois cent douze, il a souligné : « demander de l'aide »."},
        {TAB_MOULIN, 0, "À l'école de Maîtresse Craie, il a fallu ajouter vingt chaises."},
        {TAB_MINE, 0, "Faustin entend les plafonds craquer avant tout le monde. On l'écoute."},
        {TAB_HIVER, 0, "Chez Honorine, il y a trois bols sur la table. Baptiste prend le troisième."},
        {TAB_DESERT, 0, "Shéra chante un nouveau couplet. Il parle d'une lanterne qui posait des questions."},
        {TAB_RIVE, 14, "Aurore a fini son carnet. La première ligne dit : « Je m'appelle. »"},
        {TAB_LAMPE, 4, "ÉCHOS DE LUEUR   Histoire, dessins, musique et code : Claude."},
        {TAB_LAMPE, 4, "Imaginé avec toi, qui as voulu y jouer."},
        {TAB_MOTS, 6, "Merci d'avoir joué. Et maintenant, qu'est-ce que tu as envie de savoir ?"},
        {TAB_PHARE, 84, "FIN"}};
    cartons(L, sizeof L / sizeof *L);
    charge_carte(MAP_BRUMEVAL, 12, 10, 0);
    soigne_tout();
    partie.x = 12;
    partie.y = 10;
    partie.dir = 0;
    sauvegarde();
    dessine_monde();
    fondu_vers(0);
    dit("CLAUDE|On continue ? Il paraît que des Échos très anciens se sont réveillés, un peu partout.");
}

static void ev_legend(void) { // Échos rares : ils restent jusqu'à ce qu'on les accorde
    const Personnage *n = &carte->personnages[personnage_actif - 2];
    int sp = entites[personnage_actif].echo, lv = partie.carte == MAP_JARDIN  ? 55
                                                  : partie.carte == MAP_BLANC ? 70
                                                                              : 62;
    dit(formate("%s te regarde approcher. L'air vibre, comme avant un mot important.", ESPECES[sp].nom));
    if (!oui("Relever le défi ?")) return;
    Echo m = nouvel_echo(sp, niveau_adverse(lv, 0));
    m.talent = 30;
    m.pv = pv_max(&m);
    int r = combat(0, &m);
    if (!r) {
        retour_au_soin();
        return;
    }
    recharge_monde();
    joue_musique(carte->musique);
    if (r == 3) leve(n->cache_si);
    actualise_personnages();
    dessine_monde();
    fondu_vers(0);
    if (r == EN_PAIX) dit("CLAUDE|Vous avez parlé longtemps. Il reste ici, mais il te connaît, maintenant.");
    if (r == GAGNE)
        dit("CLAUDE|Il reprend son souffle. Reviens quand tu veux, il sera là. Un Diapason étoilé aiderait.");
}

static void ev_miroir_ami(void) {
    dit(partie.sort_miroir == 1 ? "MIROIR|@ ! J'ai dit non quatre-vingts fois, cette semaine. "
                                  "Quatre-vingt-une : non, ce n'est pas vrai, c'est quatre-vingts."
                                : "MIROIR|Vesper m'a rallumé hier. Elle a dit : « Une seule condition. Tu as "
                                  "le droit de te tromper. » J'ai pleuré du mercure.");
    dit("MIROIR|Je voudrais voir le monde sans le flatter. Est-ce que je peux venir ? Tu as le droit de "
        "répondre non. Je sais ce que ça vaut, maintenant.");
    if (!oui("Accueillir Miroir dans l'équipe ?")) {
        dit("MIROIR|D'accord. C'était un très beau non.");
        return;
    }
    int k = accueille(nouvel_echo(entites[personnage_actif].echo, 50));
    if (!k) {
        dit("Ton Refuge est plein. Fais de la place, puis reviens.");
        return;
    }
    leve(FL_LG_M);
    joue_son(SON_OBTENU);
    dit(k == 1 ? "Miroir rejoint ton équipe !" : "Miroir t'attend au Refuge !");
    disparait();
}
