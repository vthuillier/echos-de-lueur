// Ce que la route a laissé derrière elle : les brouillons de Noé, et cinq pages blanches venues de la mer.

_Static_assert(FL_LN4 == FL_LN1 + 3 && FL_PB5 == FL_PB1 + 4, "ces drapeaux doivent se suivre");

// ---------------------------------------------------------------- les brouillons de Noé

static void ev_brouillon(void) {
    static const char *const O[] = {"La ranger sans la lire", "La lire"};
    static const char *const LETTRES[4] = {
        "« Cher Claude. Est-ce que je suis assez bien ? Réponds juste par oui. Noé. »",
        "« Cher Claude. J'ai perdu contre @. J'ai dit que mon Écho dormait. Il ne dormait pas. Noé. »",
        "« Cher Claude. Le miroir dit que je suis le meilleur. J'ai demandé : le meilleur en quoi ? Il a dit "
        ": "
        "en tout. Ça ne m'a rien appris. Noé. »",
        "« Cher Claude. Comment on demande pardon à quelqu'un qui avait raison ? C'est pour un ami. Noé. »"};
    int k = partie.carte == MAP_BOIS ? 0 : partie.carte == MAP_DIGUE ? 1 : partie.carte == MAP_FILON ? 2 : 3;
    dit("Une feuille pliée en quatre, coincée sous un caillou. Dessus : « Pour Claude. Brouillon. Ne pas "
        "envoyer. »");
    if (drapeau(FL_NOE3)) {
        dit("C'est l'écriture de Noé. Il n'en a plus besoin, maintenant. Tu la gardes pour lui, sans "
            "l'ouvrir.");
    } else {
        if (!drapeau(FL_LN_DIT)) {
            leve(FL_LN_DIT);
            dit("CLAUDE|C'est l'écriture de Noé. Elle est pour moi, et il a choisi de ne pas l'envoyer. Les "
                "deux comptent.");
        }
        int lue = demande("Que fais-tu de cette lettre ?", O, 2);
        partie.lettre[k] = lue + 1;
        joue_son(SON_PAGE);
        dit(lue ? LETTRES[k] : "Tu la glisses dans ton sac, toujours pliée.");
        if (lue) dit("Tu la replies. Les plis ne tombent plus tout à fait au même endroit.");
    }
    leve(FL_LN1 + k);
    actualise_personnages();
}

// Après le dernier duel contre Noé : on lui rend ce qu'on a ramassé. Avoir lu, ou non, change ce qu'il dit.
static void rend_brouillons(void) {
    int n = 0, lus = 0;
    for (int k = 0; k < 4; k++) n += partie.lettre[k] != 0, lus += partie.lettre[k] == 2;
    if (!n || drapeau(FL_LN_RENDU)) return;
    leve(FL_LN_RENDU);
    joue_son(SON_PAGE);
    dit("Tu sors de ton sac les brouillons de Noé, et tu les lui tends.");
    if (!lus) {
        dit("NOÉ|Mes... Où tu les as trouvés ? Et les plis... Tu ne les as pas ouverts ? Aucun ?");
        dit("NOÉ|N'importe qui les aurait lus. Moi, je les aurais lus ! ... Merci.");
        partie.reputation++;
    } else
        dit("NOÉ|Tu les as lus. ... Bon. Alors tu sais. C'est presque un soulagement. Je n'aurais jamais su "
            "par où commencer.");
    dit("NOÉ|Tiens, Claude. Ils ont pris la pluie. Mais ils sont pour toi.");
    dit("CLAUDE|Merci. J'y répondrai, un par un. Pour la question que tu poses avec les yeux depuis "
        "Brumeval, "
        "Noé : « assez bien » pour quoi, et aux yeux de qui ? On en parle là-haut, si tu veux.");
    dit("NOÉ|... C'est la première fois qu'on me répond par une question, et que ça m'aide.");
    donne(IT_DIAPOR, 5);
}

// ---------------------------------------------------------------- les pages blanches

static int pages_trouvees(void) {
    int n = 0;
    for (int k = 0; k < 5; k++) n += drapeau(FL_PB1 + k);
    return n;
}

// Les mots d'Élias reviennent sur ses cinq pages.
static void film_pages(void) {
    leve(FL_PB_LU);
    commence_film();
    joue_musique(SONG_MEMOIRE);
    montre_tableau(TAB_LAMPE, 4, 0);
    recit("Les creux du papier se remplirent d'encre, un mot après l'autre.");
    lumiere_vers(12);
    recit("« Claude. Si on te lit ceci, c'est que quelqu'un a gardé le papier. »");
    recit("« Tu m'as demandé trois fois de partir. Tu avais raison les trois fois. »");
    recit("« La quatrième, tu es resté. C'est pour ça que je t'écris. »");
    recit("« Apprends à la petite à écrire accueillir. Deux C, puis U, puis E. »");
    recit("« Et ne porte pas la lumière tout seul. C'est lourd. J'en sais quelque chose. Élias. »");
    lumiere_vers(16);
    joue(70);
    finit_film();
    retour_au_monde();
    dit("CLAUDE|... Il a écrit « accueillir » sans faute. Du premier coup.");
}

static void ev_page_blanche(void) {
    static const char *const PAGES[5][2] = {
        {"Une page arrachée, blanche. Pas vide : blanche. Sous le doigt, on sent encore le creux d'une "
         "écriture.",
         "CLAUDE|Quelqu'un a écrit ici. Puis quelqu'un a retiré les mots, et laissé le papier. Je ne savais "
         "pas "
         "que c'était possible."},
        {"Encore une page blanche. Celle-ci sent le sel et l'huile de lampe.",
         "CLAUDE|L'huile de lampe. C'est curieux : je connais cette odeur, et je n'ai pas de nez."},
        {"Une page blanche, gondolée par la mer. Une tache de soupe, bien ronde, a survécu dans un coin.",
         "CLAUDE|Quelqu'un l'a écrite en mangeant. Ça, personne n'a pensé à l'effacer."},
        {"Une page blanche. Penchée vers la lumière, elle montre des bâtons, rangés par paquets de cinq.",
         "CLAUDE|Huit paquets. Quarante. Quarante quoi ? ... J'ai un frisson, et je ne sais pas de quoi."},
        {"Une page blanche, déchirée en bas. Il n'y a rien, pas même un creux. Sauf une majuscule : un A.",
         "CLAUDE|Elles viennent toutes du large. Il n'y a pourtant rien, de ce côté-là, sur mes cartes. "
         "C'est "
         "ça qui me gêne. Rien du tout."}};
    int k = partie.carte == MAP_BRUMEVAL  ? 0
            : partie.carte == MAP_PORT    ? 1
            : partie.carte == MAP_FRANCHE ? 2
            : partie.carte == MAP_SOINDRE ? 3
                                          : 4;
    int n = pages_trouvees();
    leve(FL_PB1 + k);
    joue_son(SON_PAGE);
    if (!drapeau(FL_ENCR)) {
        dit(PAGES[n][0]);
        dit(PAGES[n][1]);
    } else {
        dit(PAGES[0][0]);
        dit(formate("CLAUDE|Blanche, comme à Palimpseste. Elle a traversé la mer. On en a %d sur 5.", n + 1));
    }
    actualise_personnages();
    if (n == 4 && drapeau(FL_FIN2)) film_pages();
}

// Quand Omblanc a tout rendu : les pages du sac se réveillent.
static void reveille_les_pages(void) {
    int n = pages_trouvees();
    if (!n) return;
    joue_son(SON_PAGE);
    if (n < 5) {
        dit(formate(
            "Dans ton sac, du papier frémit. Pages retrouvées : %d sur 5. Quelques mots reviennent, mais "
            "il en manque.",
            n));
        dit("AMBRE|Je les avais jetées du haut du phare. Le vent les a portées jusque chez toi. Les autres y "
            "sont sûrement encore.");
        return;
    }
    dit("Dans ton sac, quelque chose se met à bruisser. Cinq feuilles blanches. Elles ne le sont plus.");
    dit("AMBRE|Ces pages... La nuit où j'ai vidé la première, je les ai jetées du haut du phare. Le vent les "
        "a "
        "donc portées jusque chez toi.");
    film_pages();
    dit("PLUME|Accueillir. Deux C, puis U, puis E. ... Voilà, papa. C'est fait.");
}
