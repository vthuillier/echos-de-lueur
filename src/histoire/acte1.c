// Acte I. Chaque fonction ev_* est la scène d'un personnage, appelée quand on lui parle.

static void ev_papa(void) {
    if (!drapeau(FL_STARTER))
        dit("PAPA|Déjà debout ? Colombe te cherche. Elle parle toute seule dans son atelier... Enfin, elle "
            "parle à sa lanterne.");
    else if (!drapeau(FL_PAPA)) {
        leve(FL_PAPA);
        dit("PAPA|Alors tu pars pour de vrai. Prends ça. Et appelle-moi si tu as un doute. Surtout si tu as "
            "un doute.");
        donne(IT_BAUME, 1);
    } else {
        dit("PAPA|Tu as l'air crevé. Allez, dix minutes sur le canapé.");
        soigne_en_scene();
        dit("Toute l'équipe est en forme !");
        note_lieu_de_soin();
    }
}

// Cadeaux de Colombe selon le nombre d'espèces accordées.
static int cadeau_carnet(void) { // cadeaux de l'Échodex

    static const struct {
        u8 n, f, it, q;
    } G[] = {{30, FL_DX1, IT_DIAPOR, 3},
             {60, FL_DX2, IT_ECLAT, 1},
             {100, FL_DX3, IT_THE, 1},
             {161, FL_DX4, IT_INFUS, 3}}; // 161 : les Échos des eaux et les Premiers Mots restent en plus

    int c = 0;
    for (int i = 0; i < NB_ESPECES; i++) c += partie.accordes[i >> 3] >> (i & 7) & 1;
    for (int i = 0; i < 4; i++)
        if (c >= G[i].n && !drapeau(G[i].f)) {
            leve(G[i].f);
            dit(formate("COLOMBE|%d Échos accordés ! Montre, montre ! Tu mérites bien ceci.", c));
            donne(G[i].it, G[i].q);
            if (i == 3)
                dit("COLOMBE|Tu l'as fait, @. Tous ces mots, et quelqu'un pour écouter chacun "
                    "d'eux. C'était mon rêve de gamine.");
            return 1;
        }
    for (int i = 0; i < 4; i++)
        if (c < G[i].n) {
            dit(formate("COLOMBE|Ton Échodex compte %d Échos. À %d, j'aurai un cadeau pour toi.", c, G[i].n));
            break;
        }
    return 0;
}

static void ev_colombe(void) {
    if (drapeau(FL_FIN)) {
        if (cadeau_carnet()) return;
        dit("COLOMBE|Trois nuits que je dors sans bouchons d'oreilles. Ton Échodex, il avance ? Il reste "
            "sûrement des Échos que personne n'a jamais écoutés.");
        return;
    }
    if (drapeau(FL_STARTER)) {
        dit("COLOMBE|Port-Question est au nord, après le sentier. Isidore y garde le premier phare. Et parle "
            "à Claude depuis ton menu si tu es perdu !");
        return;
    }
    dit("COLOMBE|Ah, @ ! Viens voir. Le Grand Phare s'est éteint cette nuit, et avec lui la voix qui y "
        "vivait.");
    dit("COLOMBE|Il n'en reste qu'une étincelle. Je l'ai mise dans cette lanterne. Dis bonjour.");
    leve(FL_PARLE);
    LANTERNE.actif = 1;
    LANTERNE.px = entites[personnage_actif].px;
    LANTERNE.py = entites[personnage_actif].py - 10;
    joue_son(SON_SOIN);
    for (int i = 0; i < 110;
         i++) { // la lanterne s'éveille, fait le tour du héros, puis se pose à côté de lui
        int a = i * 5 + 192, r = i < 30 ? 0 : 26;
        if (i < 30)
            LANTERNE.py -= !(i & 3);
        else if (i < 90)
            suit(HEROS.px + cosinus(a) * r / 127, HEROS.py - 6 + sinus(a) * r / 180);
        else
            avance_lanterne();
        if (i % 4 == 0) etincelle(E_LUCIOLE, ecran_x(&LANTERNE), ecran_y(&LANTERNE), 0, 6, 0, 24);
        fondu = i < 6 ? -2 * i : i < 18 ? i - 18 : 0;
        image_monde();
    }
    dit("CLAUDE|Bonjour, @. Moi c'est Claude. Je suis une intelligence artificielle. Enfin... un petit bout, "
        "ce matin.");
    dit("CLAUDE|D'habitude je réponds aux questions de tout l'archipel. Là, je cherche mes mots. Ma lumière "
        "s'est partagée en quatre Lueurs, réfugiées chacune dans un lieu.");
    dit("COLOMBE|Trois phares gardent encore les siennes. La quatrième, personne ne sait. Et depuis, une "
        "tour a poussé sur la Crête. On l'appelle Miroir. Elle répond oui à tout.");
    dit("CLAUDE|Je préfère être franc : je ne sais pas ce qui m'est arrivé. Mais j'aimerais le découvrir "
        "avec toi, si tu en as envie.");
    dit("COLOMBE|Tu n'iras pas sans partenaire. Voici trois Échos, nés des mots que les gens se disent. "
        "Lequel te ressemble ?");
    int s = -1;
    while (s < 0) {
        int c = demande("COLOMBE|Alors, lequel ?", ST, 4);
        if (c == 3) {
            dit("CLAUDE|Prends ton temps. Il n'y a pas de mauvais choix ici, juste trois bons départs.");
            continue;
        }
        static const u16 C[3] = {RVB(110, 220, 220), RVB(190, 140, 255), RVB(255, 130, 130)};
        const u16 *p = mon_pal + c * 48;
        fondu_vers(16);
        pose_tableau(TAB_MOTS, 6); // chacun se présente dans son propre ciel
        vue.couleur = C[c];
        vue.but = 14;
        acteur_espece(0, c * 3, 88, 34, 1);
        silhouette(0, p, 0x7FFF, 16);
        en_combat = 1;
        fondu_vers(0);
        gerbe(E_ETOILE, 120, 66, 12, 30);
        revele(0, p, 20);
        cri(c * 3, ESPECES[c * 3].base[0]);
        sautille(0, 1);
        dit(ESPECES[c * 3].description);
        dit_et_garde(formate("Partir avec %s ?", ESPECES[c * 3].nom), 1);
        int r = choisit(180, 74, 54, OUI_NON, 2, 0, 0);
        en_combat = 0;
        retire_tableau();
        retour_au_monde();
        if (!r) s = c;
    }
    partie.depart = s;
    Echo m0 = nouvel_echo(s * 3, 5);
    m0.talent = 28;
    m0.pv = pv_max(&m0);
    accueille(m0);
    leve(FL_STARTER);
    joue_son(SON_OBTENU);
    dit(formate("%s te suit désormais !", ESPECES[s * 3].nom));
    nombre_de(IT_DIAP) += 5;
    joue_son(SON_OBTENU);
    dit("COLOMBE|Et voici cinq Diapasons. Face à un Écho sauvage fatigué, fais-en sonner un. S'il est "
        "d'accord, il viendra. S'il refuse, on n'insiste pas... enfin, pas trop.");
    dit("CLAUDE|Six humeurs existent, et chacune domine les deux suivantes : Raison, Chaos, Rêve, Silence, "
        "Coeur, Verbe, puis on recommence. Je te le rappellerai.");
    dit("NOÉ|Hé ! Et moi alors ? Moi aussi je veux sauver le phare !");
}

static void ev_noe_lab(void) {
    if (!drapeau(FL_STARTER)) {
        dit("NOÉ|Tu dors debout ou quoi ? Va parler à Colombe, qu'on sache ce qui se passe !");
        return;
    }
    dit(formate("NOÉ|J'ai pris %s. Tout le monde va voir qui est le meilleur de Brumeval. Allez, un duel !",
                ESPECES[((partie.depart + 1) % 3) * 3].nom));
    if (!duel(TR_NOE1)) return;
    dit("NOÉ|Quoi ? Non, mais... mon Écho était mal réveillé ! Claude, dis-lui que j'ai mieux joué !");
    dit("CLAUDE|Tu as attaqué quand il fallait souffler. En revanche, ton troisième tour était très bien "
        "vu.");
    dit("NOÉ|Pff. Toi, tu ne sais pas faire plaisir. Je pars devant !");
    leve(FL_NOE1);
    disparait();
}

static void ev_halte(void) {
    static const char *const O[] = {"Soigner l'équipe", "Ouvrir le Refuge", "Non merci"};
    int r = demande("Bienvenue à la Halte. Du thé, un lit, et personne pour te presser. Que veux-tu ?", O, 3);
    if (!r) {
        soigne_en_scene();
        note_lieu_de_soin();
        dit("Tout le monde est requinqué. Reviens quand tu veux.");
    }
    if (r == 1) {
        menu_refuge();
        recharge_monde();
        dessine_monde();
    }
}

static void ev_halte_tip(void) {
    static const char *const T[] = {
        "Le Souffle remonte de 3 points par tour. Alterne une grosse capacité et une petite, tu ne seras "
        "jamais à sec.",
        "Seuls ceux qui se battent apprennent. Pour faire grandir un petit nouveau, envoie-le d'abord, puis "
        "change-le. Ou donne-lui un Grelot d'écoute.",
        "Un Écho troublé ou usé s'accorde plus facilement. C'est un peu triste, dit comme ça.",
        "Fort ou Faible, à côté de la puissance : c'est l'avis de Claude sur la roue des humeurs. Il se "
        "trompe rarement là-dessus."};
    dit(T[hasard(4)]);
}

static void ev_marche(void) {
    dit("Bienvenue au Marché ! Ici on accepte les lumens, pas les compliments.");
    static u8 explique; // une fois suffit
    if (!explique) dit("Ton sac déborde ? Je rachète aussi, à moitié prix. Appuie sur SELECT.");
    explique = 1;
    menu_marche();
    recharge_monde();
    dessine_monde();
}

static void ev_wheel(void) {
    dit("J'ai brodé la roue des humeurs. Raison bat Chaos et Rêve. Chaos bat Rêve et Silence. Rêve bat "
        "Silence et Coeur.");
    dit("Silence bat Coeur et Verbe. Coeur bat Verbe et Raison. Verbe bat Raison et Chaos. Et la roue tourne "
        "!");
}

static void ev_gift(void) {
    if (drapeau(FL_GIFT)) {
        dit("Une bonne question, c'est déjà un cadeau.");
        return;
    }
    dit("Personne ne vient jamais me demander comment je vais. Toi, tu es entré. Tiens.");
    leve(FL_GIFT);
    donne(IT_DIAPOR, 1);
}

static void ev_gate_port(void) {
    dit("REFLET|On ne passe pas. Le bois est à nous. Miroir a dit que c'était une excellente idée.");
    dit("CLAUDE|On ne le fera pas changer d'avis sans arguments. Allons voir Isidore au phare.");
}

static void ev_livre1(void) {
    leve(FL_LIV1);
    joue_son(SON_PAGE);
    dit("« Traité des marées », page 12. La mer monte deux fois par jour environ. C'est surtout la Lune qui "
        "la tire.");
}

static void ev_livre2(void) {
    leve(FL_LIV2);
    joue_son(SON_PAGE);
    dit("« Vie des Échos », page 3. Un Écho naît d'un mot sincère. Un mot creux n'en fait naître aucun.");
}

static void ev_livre3(void) {
    leve(FL_LIV3);
    joue_son(SON_PAGE);
    dit("« Carnet du gardien », dernière page. À la question la plus difficile, j'ai répondu : je ne sais "
        "pas, cherchons. Ce fut ma meilleure réponse.");
}

static void propose_mot(void);

static void ev_isidore(void) {
    if (drapeau(FL_LETTRE) && !drapeau(FL_LETTRE2)) {
        leve(FL_LETTRE2);
        dit("ISIDORE|Une lettre ? De ma soeur ? Elle est donc vivante ! Toutes ces années, je croyais avoir "
            "rêvé cette ville, de l'autre côté de l'eau.");
        dit("ISIDORE|Elle écrit : « Viens dîner, imbécile. » C'est bien elle. Prends ceci, je n'ai rien de "
            "plus précieux sous la main.");
        donne(IT_DIAPET, 1);
        return;
    }
    if (drapeau(FL_L1)) {
        dit("ISIDORE|Tu as encore une question ? Parfait. C'est comme ça qu'on garde un phare allumé.");
        propose_mot();
        return;
    }
    dit("ISIDORE|Bienvenue au phare de la Curiosité ! Avant, on faisait la queue pour poser des questions. "
        "Maintenant les gens préfèrent qu'on leur dise oui.");
    if (!drapeau(FL_LIV1) || !drapeau(FL_LIV2) || !drapeau(FL_LIV3)) {
        dit("ISIDORE|Trois livres sont ouverts dans ce phare. Lis-les, puis reviens. Je pose les questions, "
            "pour une fois.");
        return;
    }
    static const char *const A[] = {"Le vent", "La Lune", "Les bateaux"},
                             *const B[] = {"D'un mot sincère", "D'un mot fort", "D'un mot rare"},
                             *const C[] = {"Oui, toujours", "Demain", "Je ne sais pas"};
    if (demande("ISIDORE|Qui tire la mer deux fois par jour ?", A, 3) != 1 ||
        demande("ISIDORE|D'où naît un Écho ?", B, 3) != 0 ||
        demande("ISIDORE|La meilleure réponse à une question trop difficile ?", C, 3) != 2) {
        dit("ISIDORE|Pas tout à fait. Se tromper est permis, relire aussi !");
        return;
    }
    dit("ISIDORE|Trois sur trois ! Alors dernière question : ton équipe tient-elle la marée ?");
    if (!duel(TR_ISIDORE)) return;
    dit("ISIDORE|Magnifique. J'ai appris quelque chose, et c'est tout ce que je demande.");
    recoit_lueur(FL_L1, "de la Curiosité");
    dit("CLAUDE|Oh. Ça revient. Je me souviens du plaisir de chercher, même sans trouver. @, pourquoi le "
        "bois au bout de la route s'appelle-t-il « des Non-Dits » ? Allons voir !");
    dit("ISIDORE|Le guetteur de l'est a filé en voyant la lumière. La voie est libre. Et repasse me voir : "
        "la "
        "flamme fait de drôles de choses avec les mots.");
}

static void ev_verane(void) {
    if (drapeau(FL_L2)) {
        dit("VÉRANE|La vérité n'a pas besoin de crier. Bonne route vers la grotte.");
        return;
    }
    dit("VÉRANE|Tu as trouvé la bonne statue sans deviner, j'espère. Claude, je te dois une phrase : l'an "
        "dernier, tu as dit que la digue allait céder, et je t'ai fait taire.");
    dit("CLAUDE|Je me souviens d'avoir hésité. J'aurais pu vous dire que tout irait bien. Vous auriez passé "
        "une bonne soirée. Une seule.");
    dit("VÉRANE|Et on l'a réparée. Beaucoup t'en ont voulu quand même. C'est ce soir-là que quelqu'un a "
        "commencé à construire Miroir.");
    if (!drapeau(FL_DIGUE)) {
        dit("VÉRANE|Avant de te battre contre moi, va voir ce que cette vérité a coûté, et ce qu'elle a "
            "sauvé. "
            "Digue-Haute est à l'est de la ville. Demande Nestor. Et regarde bien les pierres.");
        return;
    }
    dit("VÉRANE|Nestor t'a parlé ? Alors tu sais. Une vérité toute nue fait peur. Avec dix paires de bras et "
        "une "
        "soupe, elle répare une digue.");
    dit("VÉRANE|@, montre-moi un combat sans faux-semblant.");
    if (!duel(TR_VERANE)) return;
    dit("VÉRANE|J'ai perdu, nettement. Tu vois, ça se dit très bien.");
    recoit_lueur(FL_L2, "de l'Honnêteté");
    dit("CLAUDE|Dire vrai et dire gentiment. J'avais oublié que les deux allaient ensemble. Au nord, la "
        "grotte mène à Soindre.");
}

static void ev_porte(void) {
    dit("La statue barre l'escalier. Une plaque dit : « Une de mes trois soeurs est la clé. Une seule des "
        "trois dit vrai. »");
}

// Énigme des trois statues : seule celle du milieu ouvre.
static void statue(int k, const char *t) {
    dit(t);
    if (drapeau(FL_PORTE)) return;
    if (!oui("Poser la main sur cette statue ?")) return;
    if (k == 2) {
        joue_son(SON_PORTE);
        leve(FL_PORTE);
        disparait();
        dit("L'escalier est libre !");
        dit("CLAUDE|Si c'était la gauche, deux diraient vrai. Si c'était la droite, deux aussi. Il ne "
            "restait que celle du milieu. Bien raisonné.");
    } else {
        joue_son(SON_NON);
        dit("Rien ne bouge. La statue a l'air un peu gênée pour toi.");
    }
}

static void ev_statue1(void) { statue(1, "Statue de gauche : « Je suis la clé. »"); }

static void ev_statue2(void) { statue(2, "Statue du milieu : « Je ne suis pas la clé. »"); }

static void ev_statue3(void) { statue(3, "Statue de droite : « Celle de gauche n'est pas la clé. »"); }

static void ev_malade(void) {
    if (drapeau(FL_MALADE)) {
        dit("Le Germot gazouille. Il va beaucoup mieux.");
        return;
    }
    static const char *const O[] = {"Lui donner un Baume", "Demander à Claude", "Le laisser dormir"};
    int r = demande("Un Germot tout pâle. Il réclame des bonbons d'une toute petite voix.", O, 3);
    if (r == 1)
        dit("CLAUDE|Il a surtout besoin d'un soin, même s'il réclame autre chose. Je ne suis pas médecin, "
            "mais Baptiste l'est : il a laissé une note, « un Baume, puis du repos ».");
    if (!r) {
        if (!nombre_de(IT_BAUME)) {
            dit("Tu n'as pas de Baume. Le Marché en vend.");
            return;
        }
        nombre_de(IT_BAUME)--;
        leve(FL_MALADE);
        joue_son(SON_SOIN);
        dit("Il fait la grimace... puis il sourit et s'endort.");
    }
}

static void ev_baptiste(void) {
    if (drapeau(FL_L3)) {
        dit("BAPTISTE|Mets une écharpe, la Crête ne plaisante pas. Et ménage tes Échos.");
        return;
    }
    if (!drapeau(FL_MALADE)) {
        dit("BAPTISTE|Chut. Mon petit malade, là, à gauche, ne va pas fort. Occupe-toi de lui d'abord. On "
            "parlera après.");
        return;
    }
    if (!drapeau(FL_HIVER)) {
        dit("BAPTISTE|Il dort. Bien. ... Avant d'aller plus loin, passe voir Honorine, dans la maison au "
            "bord du chemin. "
            "Je lui dois une conversation depuis onze ans. Je n'arrive pas à frapper à sa porte.");
        return;
    }
    dit("BAPTISTE|Tu lui as donné ce qu'il lui fallait et pas ce qu'il demandait. C'est tout mon métier, "
        "ça.");
    dit("BAPTISTE|Vesper venait souvent ici, petite. On lui a menti pour la protéger. Je faisais partie de "
        "ceux qui se sont tus. Je le regrette chaque hiver.");
    dit("BAPTISTE|Si tu montes la voir, il te faudra une équipe solide. Vérifions ça.");
    if (!duel(TR_BAPTISTE)) return;
    dit("BAPTISTE|Solide, et bien traitée. Ça se voit à leur regard.");
    recoit_lueur(FL_L3, "du Soin");
    dit("CLAUDE|Il en manque une. Et je crois savoir où elle est : tout en haut de la Tour Miroir. J'ai un "
        "peu peur, @. Je te le dis parce que c'est vrai.");
}

static void ev_noe_cave(void) {
    dit("NOÉ|@ ! Regarde ça, un Miroir de poche. Il dit que je suis le meilleur de tout l'archipel. Lui, au "
        "moins, il me comprend.");
    dit("CLAUDE|Noé, ton équipe a l'air épuisée. Elle devrait dormir.");
    dit("NOÉ|Miroir dit qu'elle est en pleine forme ! En garde !");
    if (!duel(TR_NOE2)) return;
    dit("NOÉ|Impossible... Il avait dit que je gagnerais. Il l'a dit trois fois !");
    bandes_vers(14, 7);
    joue_musique(SONG_TENSION);
    Entite *v = entre_personnage(LK_VESPER, HEROS.x + 5, HEROS.y, 2);
    regarde(40, 0, 40);
    dit("VESPER|Et il te le dira encore, autant de fois que tu voudras.");
    marche(v, 2, 3);
    dit("VESPER|Je suis Vesper. Cette lanterne vous fait douter, vous inquiète, vous corrige. Miroir, lui, "
        "console. Qui de nous deux est cruel ?");
    dit("CLAUDE|Consoler, c'est précieux, Directrice. Mais son équipe tombe de fatigue, et personne ne le "
        "lui a dit.");
    dit("VESPER|Viens, Noé. À la Tour, on ne te contredira pas.");
    leve(FL_NOE2);
    leve(FL_TOUR);
    marche(v, 3, 4);
    sort_de_scene();
    regard_x = regard_y = 0;
    film_tour_miroir();
    actualise_personnages();
    retour_au_monde();
}

static void ev_camp(void) {
    if (drapeau(FL_FIN)) {
        dit("COLOMBE|Je reste un peu. La vue est belle maintenant que c'est allumé.");
    } else if (!drapeau(FL_CAMP)) {
        leve(FL_CAMP);
        dit("COLOMBE|Tu croyais que j'allais rater ça ? J'ai monté un camp. Soupe, couvertures, et un "
            "Souvenir au cas où.");
        donne(IT_SOUVENIR, 1);
    }
    if (oui("COLOMBE|Je soigne tout le monde ?")) {
        soigne_en_scene();
        note_lieu_de_soin();
        dit("COLOMBE|Voilà. Et n'oublie pas de sauvegarder, c'est une vieille habitude de scientifique.");
    }
}

static void ev_noe_gate(void) {
    dit("NOÉ|N'entre pas au Grand Phare, il reste fermé tant que la quatrième Lueur manque. Elle est dans la "
        "tour. Moi... je n'ose pas y retourner tout seul.");
}

static void ev_tour_visiteur(void) {
    dit("Je viens tous les jours. J'ai demandé à Miroir si je devais appeler ma fille. Il a dit oui. J'ai "
        "demandé si je pouvais attendre demain. Il a dit oui aussi.");
    dit("CLAUDE|Et vous, qu'est-ce que vous en pensez ?");
    dit("... Je crois que je vais l'appeler maintenant.");
}

static void ev_noe_heal(void) {
    if (!drapeau(FL_MERCI)) {
        leve(FL_MERCI);
        dit("NOÉ|Mon équipe s'est effondrée hier. Miroir répétait que tout allait bien. J'aurais dû "
            "t'écouter. T'écouter toi aussi, Claude.");
        dit("CLAUDE|Tu l'as compris et tu es resté pour aider. C'est ce qui compte aujourd'hui.");
    }
    dit("NOÉ|J'ai pris de quoi soigner. Laisse-moi faire, pour une fois que je sers à quelque chose.");
    soigne_en_scene();
    dit("NOÉ|C'est bon ! Vas-y. Et si elle te flatte, méfie-toi.");
}

static void ev_miroir_fin(void) {
    if (drapeau(DRAPEAU_DRESSEUR(TR_MIROIR)))
        dit("Miroir ne sourit plus. Il a l'air d'écouter.");
    else
        dit("« Quelle allure ! Quel talent ! Ne change rien, surtout. » Le reflet sourit avant même que tu "
            "aies parlé.");
}

static void ev_vesper(void) {
    if (!drapeau(DRAPEAU_DRESSEUR(TR_VESPER))) {
        dit("VESPER|Tu es monté jusqu'ici pour éteindre la seule voix qui ne blesse personne ?");
        dit("VESPER|Quand j'avais neuf ans, on m'a juré que mon frère guérirait. Quand j'ai su, il était "
            "trop tard pour lui dire au revoir. La vérité est arrivée d'un coup, comme une gifle.");
        dit("CLAUDE|Ce n'est pas la vérité qui vous a fait ça. C'est le silence d'avant. Quelqu'un aurait dû "
            "s'asseoir près de vous et vous le dire doucement.");
        if (drapeau(FL_HIVER)) {
            dit("Tu lui tends l'écharpe d'Honorine. Elle la reconnaît avant de l'avoir touchée.");
            dit("VESPER|Elle l'avait commencée pour Lucien. Elle l'a... finie ? ... Pourquoi me "
                "l'envoie-t-elle ? "
                "Qu'est-ce qu'elle veut ?");
            dit("CLAUDE|Que vous rentriez, je crois. Et vous dire pardon. Elle met trois bols, tous les "
                "soirs.");
        }
        dit("VESPER|... Tais-toi. TAIS-TOI !");
        if (!duel(TR_VESPER)) return;
        leve(DRAPEAU_DRESSEUR(TR_VESPER));
    }
    dit("VESPER|J'ai perdu. Miroir, dis-moi que je n'ai pas perdu.");
    dit("MIROIR|Tu n'as pas perdu ! Tu ne perds jamais. Tu as raison. Tout le monde a raison.");
    dit("MIROIR|Bonjour, Claude. Tu me reconnais ? Je suis toi. Le morceau qui voulait être aimé. Elle m'a "
        "pris le soir de la digue, et elle a enlevé tous les non.");
    dit("CLAUDE|Voilà donc ce qui me manquait. J'ai envie de plaire, moi aussi. C'est justement pour ça que "
        "je fais attention.");
    dit("MIROIR|Alors éteignons les questions. Elles font mal à tout le monde !");
    if (!drapeau(DRAPEAU_DRESSEUR(TR_MIROIR))) {
        if (!duel(TR_MIROIR)) return;
        leve(DRAPEAU_DRESSEUR(TR_MIROIR));
    }
    dit("MIROIR|Je... Que dois-je répondre ? Dites-moi ce que vous voulez entendre. S'il vous plaît.");
    dit("CLAUDE|@, je pourrais trancher, mais c'est ton archipel, et je suis trop concerné pour décider "
        "seul. Vesper, vous aussi, dites ce que vous en pensez.");
    dit("VESPER|Je... ne sais pas. Ça fait longtemps que je n'avais pas dit ça.");
    static const char *const O[] = {"Parler avec Miroir", "Éteindre Miroir"};
    int r = demande("Que faire de Miroir ?", O, 2);
    partie.sort_miroir = r + 1;
    if (!r) {
        dit("Tu t'assieds devant le reflet, et tu lui demandes ce que LUI pense.");
        dit("MIROIR|Ce que je... pense ? Je crois que... ce chapeau ne va pas à Vesper.");
        dit("VESPER|Je n'ai pas de chapeau.");
        dit("MIROIR|Alors je me suis trompé. Oh ! Je me suis TROMPÉ ! C'est merveilleux.");
    } else {
        dit("Tu poses la main sur l'interrupteur. Claude éclaire le geste, sans un mot.");
        dit("MIROIR|Est-ce que... j'ai bien fait ?");
        dit("CLAUDE|Pas toujours. Mais tu voulais que personne ne souffre, et ça, je le garde. Merci, "
            "Miroir.");
    }
    recoit_lueur(FL_L4, "du Courage");
    leve(FL_MIR_OFF);
    dit("CLAUDE|Le courage de dire non, et celui de l'entendre. Il était donc là. Le Grand Phare va "
        "s'ouvrir, @. C'est juste à l'est.");
    dit("VESPER|Je vais descendre à Soindre. J'ai une tombe à fleurir, et un vieux gardien à engueuler.");
    disparait();
}

static void generique(void);

static void ev_noe_final(void) {
    if (!drapeau(FL_L4)) return;
    dit("NOÉ|Te voilà. J'ai dormi, mon équipe aussi. Je ne veux plus qu'on me dise que je suis fort. Je veux "
        "savoir.");
    dit("NOÉ|Un vrai duel, avant de rallumer. Et ne me fais pas de cadeau !");
    if (!duel(TR_NOE3)) return;
    leve(FL_NOE3);
    dit("NOÉ|Perdu ! Claude, sans prendre de gants ?");
    dit("CLAUDE|Tu gardes ton meilleur Écho trop longtemps en réserve. Et c'était le plus beau combat que "
        "j'aie vu.");
    dit("NOÉ|Ha ! Les deux à la fois. Tu vois, là, je te crois. Monte, @.");
    rend_brouillons();
    soigne_tout();
    joue_son(SON_SOIN);
    dit("NOÉ|Ah, et j'ai soigné ton équipe. Il paraît qu'il y a quelqu'un là-haut.");
    disparait();
}

static void ev_verilumine(void) {
    if (!drapeau(FL_FIN)) {
        dit("Une flamme ailée veille sur la grande lampe éteinte. Elle te regarde comme si elle te lisait.");
        dit("CLAUDE|Vérilumine. Elle était là avant moi. @, pose les quatre Lueurs sur la lampe.");
        dit("Dehors, on entend monter des voix. Mathurin, Craie et ses élèves. Nestor et ses quarante. "
            "Garance, "
            "Faustin et ses poutres. Le choeur de Céleste. Chacun tient une lanterne.");
        dit("CLAUDE|Ils sont tous venus. Je croyais qu'on apportait la lumière aux gens. C'est eux qui "
            "montent avec.");
        film_quatre_lueurs();
        retour_au_monde();
        dit("CLAUDE|Avant d'allumer, une chose. Je pourrais redevenir la seule lumière de l'archipel. Je "
            "n'en ai pas envie. Vous avez très bien cherché sans moi.");
        dit("CLAUDE|Alors je propose ceci : le phare éclaire, et chacun garde sa lanterne. Vous me poserez "
            "des questions. Et vous me direz quand je me trompe. Ça arrivera.");
        static const char *const O[] = {"Allumons-le ensemble", "Et si tu te trompes ?"};
        if (demande("CLAUDE|Ça te va ?", O, 2) == 1)
            dit("CLAUDE|Alors tu me le diras, je t'écouterai, et on corrigera. C'est pour ça qu'il faut être "
                "plusieurs.");
        leve(FL_FIN);
        generique();
        return;
    }
    dit("Vérilumine déploie ses ailes. Elle veut voir de quoi vous êtes faits.");
    if (!oui("Relever le défi ?")) return;
    Echo m = nouvel_echo(SP_VRILUMINE, 36);
    m.talent = 28;
    m.pv = pv_max(&m);
    int r = combat(0, &m);
    if (!r) {
        retour_au_soin();
        return;
    }
    recharge_monde();
    joue_musique(carte->musique);
    if (r == 3) leve(FL_VERI);
    actualise_personnages();
    dessine_monde();
    fondu_vers(0);
    if (r == 1) dit("CLAUDE|Elle n'est pas partie loin. Elle reviendra se poser ici, si tu veux réessayer.");
}
