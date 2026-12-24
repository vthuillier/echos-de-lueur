// Les villes de l'acte I : Moulin-Soufflé, Digue-Haute, Filon-Clair, l'hiver de Soindre, Hautechoeur.

// ---------------------------------------------------------------- Brumeval et le bois

// Une souche creuse à qui l'on confie ce qu'on n'ose pas dire.
static void ev_souche(void) {
    static const char *const O[] = {"J'ai peur de me tromper", "J'aurais dû dire merci", "Rien du tout"};
    int r = demande("Une souche creuse. On raconte qu'on peut y déposer un non-dit. Que lui dis-tu ?", O, 3);
    if (r == 2) {
        dit("Tu ne dis rien. La souche connaît bien ce silence-là. Elle en a plein.");
        return;
    }
    gerbe(E_LUCIOLE, ecran_x(&entites[personnage_actif]), ecran_y(&entites[personnage_actif]) + 4, 10, 18);
    dit(r ? "CLAUDE|On peut encore le dire. Un merci en retard arrive quand même."
          : "CLAUDE|Moi aussi. Ça ne m'empêche pas de répondre. Ça m'aide à vérifier.");
}

// ---------------------------------------------------------------- Moulin-Soufflé

static int classe_ecoutee(void) { return drapeau(FL_ELEVE1) && drapeau(FL_ELEVE2) && drapeau(FL_ELEVE3); }

static void ev_faustin1(void) {
    dit("FAUSTIN|Approche, approche ! Faustin, marchand de réconfort. Un Miroir de poche ? Tu lui parles, il "
        "t'approuve. Premier modèle gratuit !");
    static const char *const O[] = {"Et s'il se trompe ?", "Non merci", "Je peux essayer ?"};
    int r = demande("FAUSTIN|Alors, qu'en dis-tu ?", O, 3);
    if (r == 0)
        dit("FAUSTIN|S'il se... Quelle drôle d'idée. Personne ne me l'a jamais demandé. Il ne se trompe pas, "
            "voyons. Il est toujours d'accord !");
    else if (r == 1)
        dit("FAUSTIN|Non ? Tiens. Ça faisait longtemps que je n'avais pas entendu ce mot.");
    else {
        dit("Tu demandes au miroir si tu as de la confiture sur le nez. « Quelle allure ! » Tu as de la "
            "confiture sur le nez.");
        dit("CLAUDE|À gauche. Un peu plus haut. Voilà.");
    }
    dit("CLAUDE|Monsieur Faustin, depuis combien de temps le moulin est-il arrêté ?");
    dit("FAUSTIN|Quel moulin ?");
}

static void ev_craie(void) {
    if (drapeau(FL_MOULIN)) {
        dit("CRAIE|Vingt-six questions depuis ce matin, dont quatre très gênantes. Une journée magnifique.");
        return;
    }
    if (classe_ecoutee()) {
        dit("CRAIE|Tu les as entendus ? Le moulin est arrêté depuis neuf jours, et il a fallu un enfant pour "
            "le "
            "demander tout haut. Va voir Mathurin. Pose-lui la question. La vraie.");
        return;
    }
    dit("CRAIE|Entre, il reste des chaises. D'habitude, ils lèvent la main avant que j'aie fini ma phrase. "
        "Depuis que ce marchand est passé, plus rien. Ils ont tous une réponse dans la poche.");
    dit("CLAUDE|Une réponse, ou un compliment ?");
    dit("CRAIE|Ah. Toi, je sens qu'on va s'entendre. Mes trois élèves du premier rang ont chacun une "
        "question "
        "coincée dans la gorge. Avec moi, ils n'osent plus. Avec toi, peut-être ?");
}

static void ev_eleve1(void) {
    if (drapeau(FL_ELEVE1)) {
        dit("TIM|Pourquoi le moulin ne tourne plus ? Pourquoi personne ne le dit ? Pourquoi il y a des "
            "pourquoi ? "
            "Oh, ça fait du bien !");
        return;
    }
    static const char *const O[] = {"Pose-la quand même", "Alors garde-la"};
    if (demande("TIM|J'ai une question, mais elle est bête. Mon miroir dit que je n'en ai pas besoin.", O,
                2)) {
        dit("Tim range sa question dans sa poche. On dirait qu'elle pèse lourd.");
        return;
    }
    leve(FL_ELEVE1);
    joue_son(SON_OBTENU);
    saute(&entites[personnage_actif]);
    dit("TIM|Pourquoi le moulin ne tourne plus ?");
    dit("CLAUDE|Ce n'est pas bête du tout. C'est même la seule question que tout le village évite.");
}

static void ev_eleve2(void) {
    if (drapeau(FL_ELEVE2)) {
        dit("LOU|Cinquante-six ! Je préfère avoir faux et le savoir. Au moins, après, j'ai juste.");
        return;
    }
    static const char *const O[] = {"54", "56", "Bravo !"};
    int r =
        demande("LOU|J'ai demandé à mon miroir combien font sept fois huit. Il a répondu : bravo. Toi, tu "
                "dis combien ?",
                O, 3);
    if (r != 1) {
        dit(r ? "LOU|Bravo, bravo... Ça ne se mange pas, bravo."
              : "LOU|J'ai compté sur mes doigts et ceux de Tim. Ça ne tombe pas juste.");
        return;
    }
    leve(FL_ELEVE2);
    joue_son(SON_OBTENU);
    saute(&entites[personnage_actif]);
    dit("LOU|Cinquante-six. J'avais trouvé cinquante-quatre. Il m'a dit bravo, à cinquante-quatre !");
}

static void ev_eleve3(void) {
    if (drapeau(FL_ELEVE3)) {
        dit("SAMI|J'ai une liste de choses que personne ne sait. Je commence par laquelle ?");
        return;
    }
    static const char *const O[] = {"On cherche ensemble", "On parle d'autre chose", "On invente"};
    int r = demande("SAMI|Et si je pose une question, et que personne ne connaît la réponse ? On fait quoi ?",
                    O, 3);
    if (r) {
        dit(r == 1
                ? "SAMI|C'est ce que font les grands. Ça ne répond pas."
                : "SAMI|Mon oncle invente. C'est drôle, mais une fois on s'est perdus pendant deux jours.");
        return;
    }
    leve(FL_ELEVE3);
    joue_son(SON_OBTENU);
    saute(&entites[personnage_actif]);
    dit("SAMI|Ensemble ? Alors on n'est jamais tout seul avec une question. Je n'y avais pas pensé.");
}

static void ev_nid(void) {
    if (drapeau(FL_NID)) {
        dit("Le Bavardeau range ses brindilles. Il raconte tout ce qu'il fait, dans l'ordre.");
        return;
    }
    if (!classe_ecoutee()) {
        dit("Un Bavardeau est coincé entre deux roues. Il te regarde sans un bruit. Un Bavardeau silencieux, "
            "ce "
            "n'est pas normal.");
        dit("CLAUDE|Il attend qu'on lui demande quelque chose, je crois. Écoutons d'abord les enfants de "
            "l'école : "
            "eux savent sûrement quoi demander.");
        return;
    }
    static const char *const O[] = {"Pourquoi tu es là ?", "Le pousser", "Relancer la roue"};
    int r =
        demande("Le Bavardeau est assis au milieu de l'engrenage, sur un drôle de tas. Que fais-tu ?", O, 3);
    if (r) {
        dit(r == 1 ? "Il se laisse pousser, puis revient exactement au même endroit. Il a l'air très sérieux."
                   : "CLAUDE|Non ! Il est assis dedans, @. Une roue ne sait pas s'arrêter pour quelqu'un.");
        return;
    }
    leve(FL_NID);
    cri(SP_BAVARDEAU, 40);
    saute(&entites[personnage_actif]);
    dit("Il soulève une aile. Dessous, il y a trois oeufs, bien au chaud contre le bois.");
    dit("CLAUDE|Voilà. Le moulin n'est pas en panne. Il attend. Quelqu'un, là-haut, retient les ailes depuis "
        "neuf "
        "jours pour ne pas les écraser. Et il ne l'a dit à personne.");
}

static void ev_mathurin(void) {
    if (drapeau(FL_MOULIN)) {
        dit(drapeau(FL_FIN2)
                ? "MATHURIN|Anselme met trop de sel. Je le lui ai dit. Il m'a dit que je pétrissais comme un "
                  "bûcheron. Mon cousin est de retour, je te jure !"
                : "MATHURIN|Les trois petits sont nés. Ils parlent déjà tous en même temps. Tiens, prends "
                  "ton "
                  "souffle, et bonne route.");
        return;
    }
    if (!drapeau(FL_NID)) {
        dit("MATHURIN|Le moulin ? Il va très bien. Très bien. Tout va très bien. Le miroir est d'accord avec "
            "moi.");
        dit("CLAUDE|Vous avez les mains en sang, Mathurin. Qu'est-ce que vous tenez, comme ça, toute la nuit "
            "?");
        dit("MATHURIN|... Rien. Regarde la roue, là-haut, si tu y tiens. Mais demande poliment.");
        return;
    }
    dit("MATHURIN|Tu les as vus. Si je lâche la corde, les ailes tournent, et les petits... Alors je tiens. "
        "Neuf "
        "jours. Mon miroir me répète que je suis courageux.");
    dit("CLAUDE|Vous l'êtes. Mais vous n'aviez pas besoin de courage. Vous aviez besoin de quelqu'un qui "
        "tienne "
        "l'autre bout.");
    dit("MATHURIN|Je n'ai pas demandé. J'avais peur qu'on me dise de les enlever.");
    bandes_vers(14, 7);
    joue_son(SON_PORTE);
    Entite *c = entre_personnage(LK_CRAIE, HEROS.x, HEROS.y + 1, 1);
    saute(c);
    dit("CRAIE|Mathurin, espèce de tête de bois ! Il y a vingt personnes sur la place, et une échelle. On "
        "déménage "
        "ce nid, tous ensemble, et tout de suite !");
    leve(FL_MOULIN);
    sort_de_scene();
    film_moulin();
    soigne_tout();
    actualise_personnages();
    retour_au_monde();
    bandes_vers(0, 7);
    dit("MATHURIN|J'ai gardé un secret neuf jours, et il a fallu dix minutes pour le régler. Prends du pain. "
        "Prends "
        "ça aussi. Tu l'as bien demandé.");
    donne(IT_BAUME, 5);
    donne(IT_DIAP, 5);
    dit("CLAUDE|La route de Port-Question est libre, au nord. Tu as remarqué ? Le marchand au grand chapeau "
        "est "
        "parti sans dire au revoir.");
}

// ---------------------------------------------------------------- Digue-Haute

static int fuites_vues(void) { return drapeau(FL_FUITE1) + drapeau(FL_FUITE2) + drapeau(FL_FUITE3); }

static void fuite(int f, const char *t) {
    if (drapeau(f)) {
        dit("Ton repère est bien en place. L'eau continue, goutte après goutte.");
        return;
    }
    dit(t);
    leve(f);
    joue_son(SON_OBTENU);
    pluie_d_etincelles(E_GOUTTE, ecran_x(&entites[personnage_actif]) - 6, ecran_y(&entites[personnage_actif]),
                       12, 8, 1);
    dit(formate("Tu poses un repère. Fuites trouvées : %d sur 3.", fuites_vues()));
    if (fuites_vues() == 3)
        dit("CLAUDE|Trois fuites, trois personnes qui savaient, et trois silences. Chacun a cru qu'il était "
            "le seul. "
            "Nestor doit voir ça d'un seul coup.");
}

static void ev_fuite1(void) {
    fuite(FL_FUITE1,
          "Un filet d'eau entre deux pierres. Quelqu'un a mis une bassine dessous, puis un mot : « ne "
          "rien dire à Nestor ».");
}

static void ev_fuite2(void) {
    fuite(FL_FUITE2, "Ploc. Ploc. Ploc. On a bourré la fente avec un vieux chapeau. Il est trempé.");
}

static void ev_fuite3(void) {
    fuite(FL_FUITE3,
          "La pierre est froide et brillante. À côté, un Miroir de poche est posé par terre. « Quelle belle "
          "digue ! », dit-il.");
}

static void ev_nestor(void) {
    if (drapeau(FL_DIGUE)) {
        dit(drapeau(FL_FIN) ? "NESTOR|J'ai un cahier, maintenant. « Petits soucis du jour ». Le plus gros, "
                              "cette semaine, c'est un "
                              "canard. On s'en occupe."
                            : "NESTOR|Dis à Vérane que la digue tient. Et dis-lui pourquoi elle tient. C'est "
                              "surtout ça qui compte.");
        return;
    }
    if (fuites_vues() < 3) {
        dit("NESTOR|Nestor, maçon. C'est moi qui ai refait ce mur, l'an dernier, la nuit où ta lanterne a "
            "donné "
            "l'alerte. On était quarante. On a porté des pierres jusqu'à l'aube.");
        dit("NESTOR|Depuis, les gens m'évitent. Ils baissent les yeux, et ils disent que tout va bien. Quand "
            "on me dit "
            "trois fois que tout va bien, moi, je prends ma truelle.");
        dit("CLAUDE|Faisons le tour de la digue, @. Tout en haut, le long de l'eau. Trois regards valent "
            "mieux qu'un.");
        return;
    }
    dit("NESTOR|Trois fuites ? Et ils le savaient tous ? ... Ce n'est pas grave, si on s'y met ce soir. Ce "
        "sera très "
        "grave si on attend dimanche. Ils sont sur la place. Qu'est-ce que je leur dis ?");
    static const char *const O[] = {"Ce qu'on sait, et quoi faire", "Que tout va bien", "Sauve qui peut !"};
    for (;;) {
        int r = demande("NESTOR|Souffle-moi. Je suis bon avec les pierres, pas avec les phrases.", O, 3);
        if (!r) break;
        dit(r == 1 ? "NESTOR|C'est ce qu'ils se répètent depuis un mois. Et l'eau, elle, ne nous écoute pas."
                   : "NESTOR|S'ils courent tous, qui porte les pierres ? Non. Vrai, mais pas comme ça.");
    }
    dit("NESTOR|« Il y a trois fuites. Elles sont petites. Il nous faut dix paires de bras et quatre heures. "
        "Ensuite, "
        "soupe. » ... Tiens. Dit comme ça, ça a l'air faisable.");
    dit("CLAUDE|C'est faisable. C'est ce que j'aurais aimé dire, l'an dernier. J'avais donné le danger. "
        "J'avais oublié "
        "de donner la suite.");
    leve(FL_DIGUE);
    film_digue();
    actualise_personnages();
    retour_au_monde();
    dit("NESTOR|Quatre heures et dix minutes ! Le mur est sec. Et moi, je suis trop réveillé pour dormir. Un "
        "petit duel "
        "de maçons ?");
    if (!drapeau(DRAPEAU_DRESSEUR(TR_NESTOR)) && duel(TR_NESTOR)) {
        leve(DRAPEAU_DRESSEUR(TR_NESTOR));
        dit("NESTOR|Du solide. Pas une fissure ! Tiens, c'est de bon coeur.");
        donne(IT_GBAUME, 3);
    } else
        return;
    dit("NESTOR|Une dernière chose. Le soir de l'alerte, une femme en noir était là, toute blanche. Ta "
        "lumière a "
        "éclaté en mille reflets sur le lac. Elle en a ramassé un. Je n'ai rien dit. J'aurais dû.");
    dit("CLAUDE|Un morceau de moi, ramassé par quelqu'un qui avait mal. ... Retournons voir Vérane.");
}

// ---------------------------------------------------------------- Filon-Clair

static int mineurs_sauves(void) { return drapeau(FL_MINEUR1) + drapeau(FL_MINEUR2) + drapeau(FL_MINEUR3); }

static void ev_garance(void) {
    if (drapeau(FL_FILON)) {
        dit(drapeau(FL_FIN) ? "GARANCE|La veine est belle, le plafond est vieux, et on se le dit tous les "
                              "matins. Descends quand tu "
                              "veux. Avec un casque."
                            : "GARANCE|Soindre est tout droit. Là-haut, on ne parle plus beaucoup non plus. "
                              "Mais ce n'est pas la même "
                              "histoire.");
        return;
    }
    if (mineurs_sauves() == 3) {
        dit("GARANCE|Trois casques sur trois ! Il en manque un qui n'a pas de casque : le vendeur. Il est "
            "encore en bas, "
            "près de la sortie. J'arrive.");
        return;
    }
    dit("GARANCE|Toi, avec la lanterne ! Elle éclaire vraiment, ou elle décore ? La galerie est tombée ce "
        "matin. "
        "J'ai trois hommes en dessous.");
    dit("GARANCE|La veille, le plafond craquait. Ils l'ont tous entendu. Ils ont demandé à leur Miroir de "
        "poche. Il a "
        "dit : « Solide comme vous ! » Alors ils sont descendus.");
    dit("CLAUDE|Je ne connais pas cette galerie, et je ne peux pas te promettre qu'elle tiendra. Je peux "
        "éclairer, et "
        "te dire dès que j'entends un craquement. C'est tout ce que j'ai.");
    dit("GARANCE|C'est déjà une vraie réponse. L'entrée est derrière moi, dans la roche. Ramène-les-moi.");
}

// Un mineur retrouvé remonte à la surface.
static void remonte(int f, const char *t) {
    leve(f);
    joue_son(SON_OBTENU);
    dit(t);
    disparait();
    dit(formate("Mineurs remontés : %d sur 3.", mineurs_sauves()));
    if (mineurs_sauves() == 3)
        dit("CLAUDE|C'étaient les trois. Écoute... il reste quelqu'un, près de l'entrée. Il pleure.");
}

static void ev_mineur1(void) {
    static const char *const O[] = {"Et toi, tu en penses quoi ?", "Tant mieux, alors"};
    if (demande("ARMAND|Tout va bien ! Tout va bien. Le miroir l'a dit. Il l'a dit quand le mur est tombé, "
                "aussi.",
                O, 2)) {
        dit("ARMAND|Oui. Tant mieux. ... Tu pars ?");
        return;
    }
    remonte(
        FL_MINEUR1,
        "ARMAND|Moi ? Je pense que j'ai peur, et que je veux rentrer. ... Oh. J'ai le droit de le dire ?");
}

static void ev_mineur2(void) {
    static const char *const O[] = {"L'aider à marcher", "Lui dire de courir"};
    if (demande("BRUNO|Ma cheville a doublé de volume. J'ai demandé au miroir. Il trouve que ça me donne de "
                "l'allure.",
                O, 2)) {
        dit("BRUNO|Courir. Oui. Bien sûr. Tu n'aurais pas vendu des miroirs, toi, dans une autre vie ?");
        return;
    }
    remonte(FL_MINEUR2, "BRUNO|Doucement... Voilà. Tu ne m'as pas dit que ça ne faisait pas mal. Merci. "
                        "J'aurais arrêté de te croire.");
}

static void ev_mineur3(void) {
    static const char *const O[] = {"Avancer avec la lanterne", "Lui dire qu'il n'y a rien"};
    if (demande("CÔME|Ma lampe est morte. J'ai compté six cents gouttes. Il y a quelque chose, dans le noir, "
                "à droite.",
                O, 2)) {
        dit("CÔME|Tu n'as même pas regardé.");
        return;
    }
    for (int i = 0; i < 40; i++) {
        if (i % 3 == 0)
            etincelle(E_LUCIOLE, ecran_x(&LANTERNE), ecran_y(&LANTERNE), (int)hasard(31) - 15,
                      (int)hasard(21) - 10, 0, 40);
        image_monde();
    }
    remonte(FL_MINEUR3, "CÔME|Une brouette. C'était une brouette ! Je l'ai saluée tout à l'heure. Ne le "
                        "raconte pas à Armand.");
}

static void ev_faustin2(void) {
    if (mineurs_sauves() < 3) {
        dit("FAUSTIN|Je ne bouge pas. Si je sors, ils me tuent. Si je reste, je m'ennuie. Occupe-toi d'eux "
            "d'abord. "
            "S'il te plaît.");
        return;
    }
    if (!drapeau(DRAPEAU_DRESSEUR(TR_FAUSTIN))) {
        dit("FAUSTIN|Ils sont remontés ? Tous les trois ? ... Ne me regarde pas. Je n'ai fait que vendre ! "
            "Personne ne m'a "
            "obligé à vérifier !");
        dit("CLAUDE|Personne ne vous a obligé, non. Vous aviez entendu craquer, vous aussi ?");
        dit("FAUSTIN|J'ai demandé à mon miroir. Il a dit que j'avais l'oreille musicale. Assez ! En garde !");
        if (!duel(TR_FAUSTIN)) return;
        leve(DRAPEAU_DRESSEUR(TR_FAUSTIN));
    }
    dit("FAUSTIN|J'en ai vendu quatre cent douze. Je leur demandais s'ils étaient contents. Ils disaient "
        "oui. J'aurais "
        "dû demander à leurs voisins.");
    bandes_vers(14, 7);
    joue_son(SON_PORTE);
    Entite *g = entre_personnage(LK_GARANCE, HEROS.x > 9 ? HEROS.x - 1 : HEROS.x + 1, HEROS.y, 2);
    bulle(g);
    dit("GARANCE|C'est lui ?");
    dit("FAUSTIN|C'est moi. Je n'ai pas d'excuse. J'en ai cherché une, en bas, il n'y en avait pas.");
    dit("GARANCE|Bon. Il manque un homme pour étayer la galerie, trois semaines, tous les matins à six "
        "heures. Tu "
        "entendras craquer. Tu sauras ce que ça veut dire. Tu commences demain.");
    dit("FAUSTIN|Ce n'est pas une prison ?");
    dit("GARANCE|C'est du travail. La prison, tu y étais déjà : tout le monde y était d'accord avec toi.");
    leve(FL_FILON);
    disparait();
    dit("GARANCE|Et toi, la lanterne, tu n'as rien promis, et tu les as tous ramenés. Voilà de quoi "
        "continuer. La route "
        "de Soindre est rouverte.");
    sort_de_scene();
    bandes_vers(0, 7);
    donne(IT_DIAPOR, 5);
    donne(IT_SOUVENIR, 2);
    actualise_personnages();
}

// ---------------------------------------------------------------- Soindre, chez Honorine

static void ev_honorine(void) {
    if (drapeau(FL_FIN2)) {
        dit("HONORINE|Vesper m'écrit de l'autre rive. Elle dit qu'elle l'entend rire, la nuit. Que ça ne "
            "fait plus mal, ou "
            "alors du bon côté.");
        return;
    }
    if (drapeau(FL_L4)) {
        dit("HONORINE|Elle est venue. Elle m'a engueulée une heure. Puis elle a lavé les bols. Elle met "
            "l'écharpe, tu as vu ?");
        return;
    }
    if (drapeau(FL_HIVER)) {
        dit("HONORINE|Si tu la vois, là-haut, ne lui dis pas que je l'attends. Si. Dis-le-lui. J'ai assez "
            "perdu de temps "
            "avec ce que je ne dis pas.");
        return;
    }
    dit("HONORINE|Pose ton manteau. Assieds-toi. Trois bols, oui. Un pour moi. Un pour Vesper, ma "
        "petite-fille. Et un "
        "pour Lucien.");
    dit("HONORINE|C'était son petit frère. Tu veux que je te raconte ? Personne ne veut, d'habitude. On me "
        "répond qu'il "
        "faut aller de l'avant.");
    dit("CLAUDE|On a le temps. Racontez-le comme vous voulez, même dans le désordre.");
    film_hiver();
    retour_au_monde();
    dit("HONORINE|On a cru la protéger. Moi, Baptiste, tout le village. On lui a volé son au revoir. Le "
        "lendemain, elle a "
        "cessé de nous croire. Même quand on lui disait bonjour.");
    dit("CLAUDE|Vous vouliez lui éviter une peine. C'est très humain. Elle l'a eue quand même, et elle l'a "
        "portée toute "
        "seule.");
    dit("HONORINE|C'est la première fois qu'on me le dit sans me gronder. ... J'ai fini de tricoter cette "
        "écharpe hier. Il "
        "y a onze ans que je l'ai commencée. Tu veux bien la lui porter ?");
    leve(FL_HIVER);
    joue_son(SON_OBTENU);
    dit("Tu reçois : l'écharpe d'Honorine ! Elle sent la neige et la soupe.");
    dit("CLAUDE|Allons voir Baptiste, au phare. Il en sait plus qu'il n'en dit.");
}

// ---------------------------------------------------------------- Hautechoeur

// Une flèche de 24 pixels. d : 0 bas, 1 haut, 2 gauche, 3 droite.
static void fleche(int x, int y, int d, int couleur) {
    for (int k = 0; k < 12; k++) {
        int w = 2 * k + 2;
        if (d == 0) rectangle(x + 12 - w / 2, y + 17 - k, w, 1, couleur);
        if (d == 1) rectangle(x + 12 - w / 2, y + 6 + k, w, 1, couleur);
        if (d == 2) rectangle(x + 6 + k, y + 12 - w / 2, 1, w, couleur);
        if (d == 3) rectangle(x + 17 - k, y + 12 - w / 2, 1, w, couleur);
    }
}

// Une consigne sous les flèches.
static void consigne(const char *t) {
    rectangle(74, 92, 92, 12, NUIT);
    ecrit(120 - largeur_texte(t) / 2, 92, t, CREME);
}

static void dessine_fleches(int allumee) {
    static const u8 X[4] = {108, 108, 78, 138}, Y[4] = {66, 26, 46, 46},
                    C[4] = {ORANGE, TURQUOISE, ROSE, VERT};
    for (int d = 0; d < 4; d++) {
        rectangle(X[d], Y[d], 24, 24, d == allumee ? BLANC : ENCRE);
        fleche(X[d], Y[d], d, C[d]);
    }
}

// Joue la note d'une flèche, qui s'illumine.
static void note(int d, int duree) {
    static const u8 NOTES[4] = {55, 67, 60, 64};
    dessine_fleches(d);
    joue_bruit(INS_CHOEUR, NOTES[d], 16, 116, 0);
    joue_bruit(INS_CELESTA, NOTES[d] + 12, 20, 80, 0);
    for (int i = 0; i < duree; i++) image_monde();
    dessine_fleches(-1);
    for (int i = 0; i < 5; i++) image_monde();
}

// Le chant à plusieurs voix : écouter une suite de notes, puis la refaire avec les flèches. Rend 1 si réussi.
static int chant(int longueur) {
#if defined TEST && !defined VITRINE
    return 1; // le robot ne sait pas chanter
#endif
    u8 suite[8];
    for (int i = 0; i < longueur; i++) suite[i] = hasard(4);
    rectangle(70, 18, 100, 90, ENCRE);
    rectangle(72, 20, 96, 86, NUIT);
    consigne("Écoute...");
    dessine_fleches(-1);
    for (int i = 0; i < 24; i++) image_monde();
    for (int i = 0; i < longueur; i++) note(suite[i], 22);
    int juste = 1;
    consigne("À toi !");
    for (int i = 0; i < longueur && juste; i++) {
        touches_neuves = 0;
        int d = -1;
        while (d < 0) {
            image_monde();
            d = touches_neuves & T_BAS      ? 0
                : touches_neuves & T_HAUT   ? 1
                : touches_neuves & T_GAUCHE ? 2
                : touches_neuves & T_DROITE ? 3
                                            : -1;
        }
        note(d, 12);
        juste = d == suite[i];
    }
    joue_son(juste ? SON_OBTENU : SON_NON);
    for (int i = 0; i < 20; i++) image_monde();
    efface_ecran();
    return juste;
}

static void ev_celeste(void) {
    if (drapeau(FL_CHOEUR)) {
        if (oui("CÉLESTE|Envie de chanter, pour le plaisir ?")) {
            int n = 3;
            while (n < 8 && chant(n)) n++;
            dit(formate("CÉLESTE|%d notes justes ! Et un joli raté à la fin. On garde les deux.", n - 1));
        }
        return;
    }
    dit("CÉLESTE|Bravo, bravo ! Pardon. C'est ce que je dis à tout le monde. C'est ce que Miroir me dit à "
        "moi. On finit "
        "par le dire aux portes.");
    dit("CÉLESTE|Je dirige ce choeur depuis quinze ans. Avant, je les reprenais. « Plus bas, Marius. Plus "
        "vite, Odile. » "
        "Puis un soir, après le concert, Miroir a dit que tout était parfait. Alors j'ai arrêté d'écouter.");
    dit("CLAUDE|Ils chantent tous la même note. Elle est jolie. Mais vous avez trois voix cachées au premier "
        "rang, et "
        "un enfant qui avait raison.");
    dit("CÉLESTE|... Un accord. Ça fait un an que je n'ai pas entendu un accord. Aide-moi. Écoute la phrase, "
        "puis "
        "refais-la avec les flèches. On se trompera, et on recommencera.");
    for (int n = 3; n < 6;) {
        dit(n == 3   ? "CÉLESTE|D'abord les voix graves. Trois notes."
            : n == 4 ? "CÉLESTE|Les voix du milieu. Quatre notes."
                     : "CÉLESTE|Et l'aiguë, toute seule, par-dessus. Cinq notes !");
        if (chant(n)) {
            n++;
            gerbe(E_ETOILE, 120, 60, 14, 26);
        } else
            dit("CÉLESTE|Non ! Pas du tout ! ... Oh, comme c'est bon de pouvoir le dire. Encore une fois.");
    }
    dit("CÉLESTE|Vous l'avez entendu ? Ça frotte, ça tremble, c'est vivant ! Une dernière chose : je veux "
        "savoir si ton "
        "équipe sait aussi jouer à plusieurs voix.");
    if (!duel(TR_CELESTE)) return;
    leve(FL_CHOEUR);
    film_choeur();
    actualise_personnages();
    retour_au_monde();
    dit("CÉLESTE|Le col est ouvert. Prends garde, là-haut : dans la Tour, on t'applaudira avant même que tu "
        "aies commencé.");
    donne(IT_SBAUME, 3);
    dit("CLAUDE|J'ai retenu quelque chose. Être d'accord, ce n'est pas chanter la même note. C'est chanter "
        "la sienne en "
        "écoutant les autres.");
}
