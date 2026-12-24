// Les promesses. Des habitants demandent ta parole. On peut refuser, tenir, avouer qu'on a échoué, ou mentir.
// Un mensonge marche sur le moment, puis finit par se savoir. Ta réputation change les prix du Marché.

enum { P_NUIT, P_REPOS, P_SECRET, P_FUIR, P_PARLER, P_CLAUDE, NB_PROMESSES };

enum { JAMAIS, PROMISE, ROMPUE, TENUE, MENTIE, DECOUVERTE }; // état, dans partie.promesse

typedef struct {
    const char *qui, *resume; // pour le menu
    u8 but, objet, quantite;  // nombre à atteindre, puis récompense
    const char *demande, *question, *merci, *refus, *attente;
    const char *tenue, *doute, *aveu, *crue, *decouverte, *apres;
} Promesse;

static const Promesse PROMESSES[NB_PROMESSES] = {
    {"Le marin de Brumeval", "Aller à Port-Question et revenir avant la nuit.", 1, IT_BOUFFEE, 5,
     "MARIN|Hier soir encore, le Grand Phare éclairait la baie. Mon frère tient un bateau à Port-Question. "
     "Je "
     "voudrais savoir s'il va bien. Mais les chemins sont noirs, maintenant.",
     "Promettre d'aller au port et de revenir avant la nuit ?",
     "MARIN|Merci. Je reste ici. Je surveille le soleil.",
     "MARIN|Tu as raison de le dire. Une promesse en l'air, c'est pire qu'un non.",
     "MARIN|Va au port, et reviens avant la nuit. Tu as promis.",
     "MARIN|Tu es revenu, et il fait encore jour ! Mon frère va bien ? Alors ce soir, je dors.",
     "MARIN|La nuit est tombée. Je t'ai attendu sur le quai. Il s'est passé quelque chose ?",
     "MARIN|Tu t'es laissé surprendre. Ça arrive. Au moins, je sais que quand tu dis oui, c'est oui.",
     "MARIN|Ah, tu étais là, de l'autre côté du quai ? Je ne t'ai pas vu. Bon. Tant mieux.",
     "MARIN|Il n'y a pas d'autre côté du quai, @. J'ai fait le tour. Dis-le-moi, la prochaine fois.",
     "MARIN|Mon frère a accroché une lampe à son bateau. Il dit que c'est pour toi."},
    {"La fille de Soindre", "Laisser ton premier Écho se reposer pendant 5 combats gagnés.", 5, IT_SBAUME, 3,
     "FILLE|Baptiste dit que prendre soin de quelqu'un, ce n'est pas lui donner tout ce qu'il réclame. Ton "
     "premier Écho réclame toujours d'y aller. Regarde ses pattes.",
     "Promettre de le laisser au repos pendant 5 combats ?",
     "FILLE|Il va râler. C'est bon signe. Mets-en un autre devant.",
     "FILLE|D'accord. Mais regarde ses pattes quand même.",
     "FILLE|Il se repose encore ? Cinq combats gagnés sans lui, tu as promis.",
     "FILLE|Regarde-le ! Il a dormi, il a mangé, il s'est ennuyé. C'est exactement ce qu'il fallait.",
     "FILLE|Il a de la boue fraîche jusqu'aux genoux. Il s'est battu ?",
     "FILLE|C'est dur de dire non à quelqu'un qu'on aime. Merci de ne pas me raconter d'histoires.",
     "FILLE|De la boue de promenade ? Bon. Si tu le dis.",
     "FILLE|Baptiste a vu tes combats, @. J'avais cru à la boue de promenade. Je me suis sentie bête.",
     "FILLE|Il me fait la fête quand il me voit. Il a compris, je crois."},
    {"Le grand-père de Noé", "Garder le secret de Noé.", 1, IT_DIAPOR, 5,
     "GRAND-PÈRE|Noé est mon petit-fils. Il veut tant qu'on lui dise qu'il est fort qu'il oublie de demander "
     "comment le devenir. Je sais une chose sur lui. Tu saurais la garder ?",
     "Promettre de garder le secret ?",
     "GRAND-PÈRE|Chaque soir, il écrit à Claude pour lui demander s'il est assez bien. Et il n'envoie jamais "
     "la "
     "lettre. Garde ça pour toi.",
     "GRAND-PÈRE|Alors je ne te le dirai pas. C'est bien aussi, de connaître ses limites.",
     "GRAND-PÈRE|Personne ne doit savoir, pour les lettres. La petite d'à côté est très curieuse, méfie-toi.",
     "GRAND-PÈRE|La petite m'a dit que tu n'avais rien lâché. Elle était furieuse. Merci pour lui.",
     "GRAND-PÈRE|Tout le village parle des lettres de Noé. Il s'est enfermé. Tu sais d'où ça vient ?",
     "GRAND-PÈRE|Il fallait du cran pour me le dire en face. Va lui parler. Il comprendra plus vite que toi.",
     "GRAND-PÈRE|Alors c'est quelqu'un d'autre. Je cherche encore qui.",
     "GRAND-PÈRE|La petite m'a tout raconté, @. Le secret, je te l'aurais pardonné. Le mensonge, c'est plus "
     "long.",
     "GRAND-PÈRE|Hier, il a envoyé la lettre. Une seule. Claude a répondu trois pages."},
    {"L'ancien de Franchecombe", "Ne fuir aucun combat, dix fois de suite.", 10, IT_SOUVENIR, 3,
     "ANCIEN|Un jour, Claude nous a dit que la digue allait céder. Personne ne voulait l'entendre. On l'a "
     "réparée quand même. Elle a tenu, parce que personne n'est parti.",
     "Promettre de ne pas fuir pendant 10 combats ?",
     "ANCIEN|Dix fois. Ce n'est pas grand-chose, une fois qu'on a commencé.",
     "ANCIEN|Savoir partir, c'est un talent aussi. Je ne t'en veux pas.",
     "ANCIEN|Tiens bon. Dix combats sans tourner le dos.",
     "ANCIEN|Dix fois, et tu es resté. Tu aurais fait du bon travail, sur la digue.",
     "ANCIEN|On m'a parlé de quelqu'un qui courait très vite. Ce n'était pas toi ?",
     "ANCIEN|Moi aussi, j'ai couru, le premier soir. Je ne l'ai dit à personne. Tu fais mieux que moi.",
     "ANCIEN|Il y a beaucoup de gens qui courent, c'est vrai.",
     "ANCIEN|C'était toi, @. Une digue, ça cède toujours par le petit trou qu'on a caché.",
     "ANCIEN|J'ai gravé ton nom sur la digue. Tout petit. Mais du côté de l'eau."},
    {"Le vieux du Sentier", "Gagner la confiance de 3 Échos sauvages en leur parlant.", 3, IT_DIAP, 10,
     "ANCIEN|Les Échos naissent des mots qu'on se dit. Un Diapason les accorde quand ils fatiguent. Mais "
     "avant "
     "les Diapasons, tu sais comment on faisait ? On leur parlait.",
     "Promettre de parler à 3 Échos sauvages, sans te battre ?",
     "ANCIEN|En combat, choisis Parler. Et regarde-les bien avant d'ouvrir la bouche.",
     "ANCIEN|Comme tu veux. Ils ne t'en voudront pas. Ils attendent depuis longtemps.",
     "ANCIEN|Trois Échos, rien qu'avec des mots. Prends ton temps.",
     "ANCIEN|Trois ! On les entend chanter jusqu'ici. Tu vois, ça marche encore.", "", "", "", "",
     "ANCIEN|Depuis ton passage, ils s'approchent de mon banc. On discute."},
    {"Claude", "Dire à Claude quand il se trompe.", 1, IT_DIAPET, 2,
     "CLAUDE|Je peux te demander quelque chose ? Je parle avec assurance même quand j'ai tort. J'aimerais "
     "que "
     "quelqu'un me le dise.",
     "Promettre à Claude de lui dire quand il se trompe ?",
     "CLAUDE|Merci. Même si je fais une phrase très bien tournée. Surtout là.",
     "CLAUDE|C'est honnête. Alors je continuerai à te dire de vérifier.", "",
     "CLAUDE|Huit pattes, oui ! Et ce n'est pas un insecte. J'avais tort, et tu me l'as dit. C'est le plus "
     "beau "
     "cadeau qu'on m'ait fait depuis le phare.",
     "CLAUDE|J'ai relu mes notes. L'araignée a huit pattes. Tu l'avais remarqué, quand je t'ai dit six ?",
     "CLAUDE|Tu n'as pas osé. Je comprends. Tu peux oser. Je ne casse pas.",
     "CLAUDE|D'accord, on s'est trompés tous les deux, alors.",
     "CLAUDE|Tu avais remarqué, pour l'araignée. Je préfère un ami qui me corrige à un ami qui me ménage.",
     "CLAUDE|Au fait, tu avais encore raison, pour l'araignée. J'y repense souvent."}};

// ---- suivi

static void rompt(int p) {
    if (partie.promesse[p] == PROMISE) partie.promesse[p] = ROMPUE;
}

static void avance_promesse(int p) {
    if (partie.promesse[p] == PROMISE && partie.promesse_fait[p] < PROMESSES[p].but)
        partie.promesse_fait[p]++;
}

static int promesse_atteinte(int p) {
    return partie.promesse[p] == PROMISE && partie.promesse_fait[p] >= PROMESSES[p].but;
}

// Un Écho entre en combat : était-il censé se reposer ?
static void promesse_entree(const Echo *m) {
    if (m->au_repos && !promesse_atteinte(P_REPOS)) rompt(P_REPOS);
}

static void promesse_combat(int resultat) {
    if (resultat == FUITE) {
        if (!promesse_atteinte(P_FUIR)) rompt(P_FUIR);
        return;
    }
    if (resultat == PERDU) return;
    avance_promesse(P_FUIR);
    if (resultat == GAGNE) avance_promesse(P_REPOS);
    if (!dresseur && resultat >= ACCORDE && parole.confiance >= confiance_requise(adverse.echo))
        avance_promesse(P_PARLER);
}

// Appelée à chaque pas : la nuit qui tombe, et les mensonges qui remontent.
static void suit_promesses(void) {
    if (partie.promesse[P_NUIT] == PROMISE) {
        if (partie.carte == MAP_PORT) avance_promesse(P_NUIT);
        if (fait_nuit() || partie.temps / 1200 != partie.promesse_jour) {
            rompt(P_NUIT);
            HEROS.anim = 0;
            dit("La nuit est là. Au village, un marin regarde le chemin. Tu avais promis.");
        }
    }
    if (!partie.mensonge_pas || partie.pas < partie.mensonge_pas) return;
    partie.mensonge_pas = 0;
    int n = 0;
    for (int p = 0; p < NB_PROMESSES; p++)
        if (partie.promesse[p] == MENTIE) {
            partie.promesse[p] = DECOUVERTE;
            partie.reputation -= 2;
            n++;
        }
    if (!n) return;
    HEROS.anim = 0;
    dit("CLAUDE|@, on parle de toi. Quelqu'un a compris que tu lui avais menti. Va le voir. Ce sera "
        "désagréable, puis ça ira mieux.");
}

// Prix d'un objet, selon ta réputation : moins 10 % ou moins 20 %, ou plus 15 %.
static int prix_de(int it) {
    int r = partie.reputation, p = OBJETS[it].prix;
    return r >= 4 ? p * 4 / 5 : r >= 2 ? p * 9 / 10 : r <= -2 ? p * 23 / 20 : p;
}

// ---- conversation

static void fait_promettre(int p) {
    const Promesse *q = &PROMESSES[p];
    dit(q->demande);
    if (!oui(q->question)) {
        dit(q->refus);
        return;
    }
    partie.promesse[p] = PROMISE;
    partie.promesse_fait[p] = 0;
    partie.promesse_jour = p == P_NUIT ? partie.temps / 1200 : partie.promesse_jour;
    if (p == P_REPOS)
        for (int i = 0; i < partie.nb_equipe; i++) partie.equipe[i].au_repos = i == 0;
    joue_son(SON_OBTENU);
    dit(q->merci);
}

static void promesse_tenue(int p) {
    const Promesse *q = &PROMESSES[p];
    partie.promesse[p] = TENUE;
    partie.reputation++;
    dit(q->tenue);
    ajoute_objet(q->objet, q->quantite);
    int nouveau = 0;
    for (int i = 0; i < partie.nb_equipe; i++) {
        nouveau |= note_souvenir(&partie.equipe[i], S_PROMESSE);
        if (p == P_REPOS) partie.equipe[i].au_repos = 0;
    }
    if (nouveau) dit("Toute l'équipe a vu que tu tenais parole. Elle s'en souviendra.");
}

// Avouer efface tout, et permet de recommencer. Mentir marche, un temps.
static void promesse_rompue(int p) {
    static const char *const O[] = {"Avouer", "Mentir"};
    const Promesse *q = &PROMESSES[p];
    if (demande(q->doute, O, 2) == 0) {
        partie.promesse[p] = JAMAIS;
        dit(q->aveu);
        return;
    }
    partie.promesse[p] = MENTIE;
    partie.mensonge_pas = partie.pas + 500 + hasard(500);
    dit(q->crue);
}

static void parle_promesse(int p) {
    const Promesse *q = &PROMESSES[p];
    if (promesse_atteinte(p)) {
        promesse_tenue(p);
        return;
    }
    switch (partie.promesse[p]) {
        case JAMAIS: fait_promettre(p); break;
        case PROMISE: dit(q->attente); break;
        case ROMPUE: promesse_rompue(p); break;
        case TENUE: dit(q->apres); break;
        case MENTIE: dit(q->crue); break;
        case DECOUVERTE:
            dit(q->decouverte);
            partie.promesse[p] = JAMAIS; // on peut toujours recommencer
            break;
    }
}

static void ev_promesse_nuit(void) {
    if (partie.promesse[P_NUIT] == JAMAIS && (!partie.nb_equipe || heure() >= 500)) {
        dit("MARIN|Hier soir encore, le Grand Phare éclairait toute la baie. Ce matin, plus rien. Même les "
            "mouettes chuchotent.");
        return;
    }
    parle_promesse(P_NUIT);
}

static void ev_promesse_repos(void) {
    if (partie.nb_equipe < 2 && partie.promesse[P_REPOS] == JAMAIS) {
        dit("FILLE|Baptiste dit que prendre soin de quelqu'un, ce n'est pas lui donner tout ce qu'il "
            "réclame.");
        return;
    }
    parle_promesse(P_REPOS);
}

static void ev_promesse_secret(void) { parle_promesse(P_SECRET); }

static void ev_promesse_fuir(void) { parle_promesse(P_FUIR); }

static void ev_promesse_parler(void) {
    if (!partie.nb_equipe || !partie.objets[IT_DIAP]) {
        dit("ANCIEN|Les Échos naissent des mots qu'on se dit. Affaiblis-les, puis fais sonner un Diapason. "
            "S'ils "
            "sont d'accord, ils te suivent.");
        return;
    }
    parle_promesse(P_PARLER);
}

// La petite curieuse de Brumeval, qui voudrait bien connaître le secret de Noé.
static void ev_secret_curieuse(void) {
    if (partie.promesse[P_SECRET] != PROMISE || promesse_atteinte(P_SECRET)) {
        dit("FILLE|Avant, je demandais à Claude pourquoi la mer est salée. Il me répondait, puis il me "
            "demandait "
            "ce que MOI j'en pensais.");
        return;
    }
    static const char *const O[] = {"Je ne dirai rien", "Il écrit à Claude..."};
    if (demande("FILLE|Le grand-père de Noé t'a dit un truc ! Je l'ai vu ! Allez, dis ! Je le répéterai à "
                "personne.",
                O, 2)) {
        rompt(P_SECRET);
        dit("FILLE|Des LETTRES ? Tous les SOIRS ? Il faut que je le dise à tout le monde !");
    } else {
        avance_promesse(P_SECRET);
        dit("FILLE|Pff. Tu es comme une armoire. Une armoire fermée.");
    }
}

// En bavardant, Claude demande qu'on le corrige, puis glisse une vraie erreur. Rend 1 s'il a parlé de ça.
static int bavarde_promesse(void) {
    int e = partie.promesse[P_CLAUDE];
    if (e == TENUE && hasard(4)) return 0;
    if (e != PROMISE) {
        parle_promesse(P_CLAUDE);
        return 1;
    }
    static const char *const O[] = {"Elle en a huit", "Tu sais tout !"};
    if (demande("CLAUDE|Je regardais une araignée, tout à l'heure. Six pattes, comme tous les insectes. "
                "Fascinant, non ?",
                O, 2)) {
        rompt(P_CLAUDE);
        dit("CLAUDE|Oh, tout, non. Mais merci.");
    } else {
        avance_promesse(P_CLAUDE);
        promesse_tenue(P_CLAUDE);
    }
    return 1;
}

// ---- menu

static int promesses_connues(void) {
    for (int p = 0; p < NB_PROMESSES; p++)
        if (partie.promesse[p]) return 1;
    return partie.reputation != 0;
}

static void menu_promesses(void) {
    static const char *const ETAT[] = {"à faire", "promis", "rompue", "tenue", "tenue ?", "menti"};
    static const u8 COULEUR[] = {GRIS, BLEU, ROUGE, TURQUOISE, VIOLET, ROUGE};
    int c = 0, r = partie.reputation;
    for (;;) {
        fond_menu("Promesses");
        cadre(6, 22, 228, 92);
        for (int p = 0; p < NB_PROMESSES; p++) {
            int y = 27 + p * 14, e = partie.promesse[p];
            if (p == c) rectangle(12, y, 216, 14, ORANGE);
            ecrit(18, y, e ? PROMESSES[p].qui : "- - -", p == c ? BLANC : e ? ENCRE : GRIS);
            if (e) ecrit_a_droite(222, y, ETAT[e], p == c ? BLANC : COULEUR[e]);
        }
        if (partie.promesse[c]) {
            ecrit_lignes(10, 117, 222, PROMESSES[c].resume, CLAIR, 12);
            if (partie.promesse[c] == PROMISE && PROMESSES[c].but > 1)
                ecrit_a_droite(232, 129, formate("%d/%d", partie.promesse_fait[c], PROMESSES[c].but), BLANC);
        }
        ecrit(10, 145,
              r >= 4    ? "Ta parole vaut de l'or : Marché à -20 %."
              : r >= 2  ? "On te fait confiance : Marché à -10 %."
              : r <= -2 ? "On se méfie de toi : Marché à +15 %."
                        : "Ta réputation reste à faire.",
              BLANC);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_HAUT) c = (c + NB_PROMESSES - 1) % NB_PROMESSES;
        if (touches_neuves & T_BAS) c = (c + 1) % NB_PROMESSES;
        if (touches_neuves & (T_A | T_B)) {
            efface_ecran();
            return;
        }
    }
}
