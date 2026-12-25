// Les six Premiers Mots, un par humeur : la stèle qui les annonce, leurs six énigmes, les passages qu'elles
// ouvrent, les rencontres, et ce qui arrive quand les six sont réunis.
//
// partie.legende_etat[h] : 0 rien, 1 énigme commencée, 2 résolue (le passage est ouvert), 3 accordé.
// partie.legende_pas[h] : l'avancement d'une énigme ; une fois résolue, 1 veut dire que l'Écho s'est éloigné et
// qu'il faudra s'être reposé pour le retrouver (voir soigne_tout).

enum { M_RAISON, M_CHAOS, M_REVE, M_SILENCE, M_COEUR, M_VERBE };

#ifdef ANNEXES
static u8 t_mots; // pour les essais : 1 répond juste (ou se tait), 2 répond faux (ou parle)
#endif

static const char *const MOT_PREMIER[6] = {"Pourquoi", "Et si", "Imagine", "...", "Reste", "Écoute"};
static void (*const ENIGMES[6])(void) = {ev_enigme_raison,  ev_enigme_chaos, ev_enigme_reve,
                                         ev_enigme_silence, ev_enigme_coeur, ev_enigme_verbe};

// Le Verbe attend dès la fin de l'acte I ; les cinq autres, la fin de l'acte II.
static int mot_pret(int h) { return drapeau(h == M_VERBE ? FL_FIN : FL_FIN2); }

// Combien de Premiers Mots marchent avec le joueur.
static int mots_accordes(void) {
    int n = 0;
    for (int h = 0; h < 6; h++) n += partie.legende_etat[h] == 3;
    return n;
}

// Ce que l'Échodex dit de l'endroit où les chercher.
static const char *piste_legende(int sp) {
    int h = sp - SP_LEGENDE;
    if (partie.legende_etat[h] >= 2) return CARTES[MAP_SANCT0 + h].nom;
    return "La stèle de Brumeval";
}

// ---- ce qu'on voit sur les cartes

// Les passages ouverts prennent l'aspect d'une arche ; dans son sanctuaire, le Mot est là, parti, ou apaisé.
static void premiers_mots_actualise(void) {
    for (int i = 0; i < carte->nb_personnages; i++) {
        const Personnage *n = &carte->personnages[i];
        Entite *e = &entites[i + 2];
        for (int h = 0; h < 6; h++)
            if (n->action == ENIGMES[h])
                e->apparence = partie.legende_etat[h] >= 2 ? LK_ARCHE : n->apparence;
        if (n->action != ev_premier_mot) continue;
        int h = partie.carte - MAP_SANCT0;
        if (partie.legende_etat[h] == 3) {
            e->echo = -1;
            e->apparence = LK_STELE;
        } else {
            e->echo = SP_LEGENDE + h;
            e->apparence = 0;
            e->actif = !partie.legende_pas[h];
        }
    }
}

// Une étincelle posée dans le monde, à la case (x, y).
static void lueur_de_case(int genre, int x, int y, int dx, int dy, int vy, int vie) {
    etincelle(genre, x * 16 + 8 + dx - vue_x, y * 16 + dy - vue_y, 0, vy, 0, vie);
}

// Le sens de la toupie : 1 comme les aiguilles d'une montre, -1 à l'envers. Il change à chaque tour réussi.
static int sens_toupie(void) { return partie.legende_pas[M_CHAOS] & 1 ? -1 : 1; }

static void silence_attend(void);

// À chaque image d'exploration : la toupie tourne, le visage écoute, les sanctuaires respirent.
static void premiers_mots_vivent(void) {
    if (partie.carte == MAP_DUNES && mot_pret(M_CHAOS) && partie.legende_etat[M_CHAOS] < 2 && !(image % 4)) {
        int a = image * 2 * sens_toupie();
        lueur_de_case(E_ETOILE, 19, 6, cosinus(a) * 15 / 127, 5 + sinus(a) * 9 / 127, 0, 14);
    }
    if (partie.carte == MAP_GROTTE) silence_attend();
    int h = partie.carte - MAP_SANCT0;
    if (h < 0 || h > 5 || image % 10) return;
    static const u8 GENRE[6] = {E_ETOILE, E_ORBE + 3, E_LUCIOLE, E_POUSSIERE, E_COEUR, E_ORBE + 1};
    int lent = partie.legende_etat[h] == 3 ? 3 : 1; // apaisé : tout ralentit
    if (image % (10 * lent)) return;
    etincelle(GENRE[h], hasard(240), 40 + hasard(120), (int)hasard(5) - 2, -4 - (int)hasard(6) / lent, 0, 70);
}

// ---- l'ouverture d'un passage

// L'énigme est résolue : la lumière monte, et là où elle attendait se dresse une arche.
static void resolu(int h) {
    partie.legende_etat[h] = 2;
    partie.legende_pas[h] = 0;
    a_verifier = 1;
    joue_son(SON_MONTE);
    for (int i = 0; i < 40; i++) {
        int x = HEROS.x + DX[HEROS.dir], y = HEROS.y + DY[HEROS.dir];
        lueur_de_case(E_ETOILE, x, y, (int)hasard(17) - 8, 12, -12 - (int)hasard(12), 30);
        image_monde();
    }
    fondu = -16;
    joue_son(SON_FRACAS);
    premiers_mots_actualise();
    while (fondu < 0) {
        fondu++;
        image_monde();
    }
    joue_son(SON_OBTENU);
    dit("Une arche de lumière s'ouvre. De l'autre côté, quelqu'un attend depuis le premier jour.");
}

// Le passage est ouvert : on propose d'entrer.
static void entre_sanctuaire(int h) {
    if (partie.legende_etat[h] == 2 && partie.legende_pas[h])
        dit("L'arche est pâle. Il s'est éloigné : il reviendra quand tu te seras reposé.");
    if (!oui("Passer sous l'arche ?")) return;
    const Passage *w = &CARTES[MAP_SANCT0 + h].passages[0];
    joue_son(SON_PORTE);
    ferme_iris();
    partie.retour_carte = partie.carte;
    partie.retour_x = HEROS.x;
    partie.retour_y = HEROS.y;
    charge_carte(MAP_SANCT0 + h, w->x, w->y - 1, 1);
    LANTERNE.px += 8;
    affiche_lieu();
    dessine_monde();
    fondu_vers(0);
    for (int k = 0; k < 40 && !touches; k++) image_monde();
    range_lieu();
}

// Ce qui est commun aux six endroits. Rend 1 s'il y a une énigme à jouer maintenant.
static int approche(int h, const char *endormi) {
    if (partie.legende_etat[h] >= 2) {
        entre_sanctuaire(h);
        return 0;
    }
    if (!mot_pret(h)) {
        dit(endormi);
        return 0;
    }
    partie.legende_etat[h] = 1;
    return 1;
}

// ---- la stèle de Brumeval

static const char *const PHRASES[6] = {
    "Raison. « À la Bibliothèque Blanche, Pourquoi attend qu'on remette les autres mots à leur place. »",
    "Chaos. « Sur les Dunes, la toupie dit : tourne avec moi. Rien ne t'oblige à la croire. »",
    "Rêve. « Au Marais, on ne rencontre Imagine que les yeux fermés, quand le ciel est noir. »",
    "Silence. « Dans la Grotte, le premier silence n'a jamais répondu à personne qui l'interrogeait. »",
    "Coeur. « À Soindre, le foyer froid attend quelqu'un qui connaît vraiment son compagnon. »",
    "Verbe. « À Port-Question, une conque chante. Écoute, puis rends-lui ses notes. »"};

static const char *const INDICES[6][2] = {
    {"Claude : la table veut les cinq mots dans l'ordre de leur naissance. Aucune de ses phrases ne suffit "
     "seule.",
     "Claude : deux mots se suivent de près, colle-les ensemble. Puis cherche les places que Reste peut encore "
     "prendre."},
    {"Claude : cette toupie a l'esprit de contradiction. Qu'arrive-t-il quand on lui obéit ?",
     "Claude : regarde dans quel sens elle tourne, et marche autour d'elle. Quand elle change, change aussi."},
    {"Claude : reviens la nuit. Un lit, c'est fait pour s'y coucher.",
     "Claude : en rêve, chaque question parle de quelque chose qui veillait ou tournait avant ton départ."},
    {"Claude : tous ceux qui lui ont parlé sont repartis sans réponse. Moi aussi.",
     "Claude : et si tu restais là, face à lui ? Longtemps, sans toucher à rien. Je me tairai aussi."},
    {"Claude : le foyer t'interrogera sur l'Écho qui marche en tête. Que sais-tu de lui ?",
     "Claude : regarde ses souvenirs. Il faut qu'il en ait au moins un, et que tu saches d'où il vient."},
    {"Claude : écoute d'abord tout le morceau. Les perles s'allument avec les notes, même sans le son.",
     "Claude : rends les notes avec les flèches. Chaque perle a sa direction : haut, droite, bas, gauche."}};

// La stèle : six phrases courtes, et Claude pour qui demande un indice. Jamais la réponse.
static void ev_stele_mots(void) {
    if (!drapeau(FL_FIN)) {
        dit("Une pierre gravée de six lignes, usées jusqu'à l'effacement. On n'y lit plus rien.");
        return;
    }
    dit("La stèle des Premiers Mots. Six lignes, une par humeur.");
    static const char *const O[6] = {"Raison", "Chaos", "Rêve", "Silence", "Coeur", "Verbe"};
    for (;;) {
        dit_et_garde("Quelle ligne lire ?", 1);
        int h = choisit(160, 2, 78, O, 6, 0, 1);
        efface_ecran();
        sprites[0].actif = 0;
        if (h < 0) return;
        if (!mot_pret(h)) {
            dit("Cette ligne est encore effacée. Il reste des choses à réparer dans l'archipel.");
            continue;
        }
        dit(PHRASES[h]);
        if (partie.legende_etat[h] >= 2 || !oui("Demander un indice à Claude ?")) continue;
        dit(INDICES[h][0]);
        if (oui("Demander encore un indice ?")) dit(INDICES[h][1]);
    }
}

// ---- Raison : la table des arguments

enum { N_CHUT, N_ECOUTE, N_IMAGINE, N_ETSI, N_RESTE };

static const char *const NES_APRES[5] = {"Chut", "Écoute", "Imagine", "Et si", "Reste"};

// Dessine la table : les quatre phrases, les mots à placer, l'ordre déjà choisi.
static void dessine_table(const u8 *ordre, int n, int c) {
    static const char *const DIT[4] = {"Et si naquit juste après Imagine.", "Chut naquit avant Écoute.",
                                       "Entre Écoute et Et si, un seul mot.",
                                       "Entre Écoute et Reste, deux mots."};
    static const u8 MONTRE[5] = {N_ECOUTE, N_RESTE, N_CHUT, N_ETSI, N_IMAGINE};
    cadre(0, 0, 240, 160);
    ecrit_au_centre(120, 6, "Dans quel ordre sont-ils nés ?", ROUGE);
    for (int i = 0; i < 4; i++) ecrit(12, 23 + i * 13, DIT[i], ENCRE);
    for (int i = 0; i < 5; i++) {
        int x = 6 + i * 46, pris = 0;
        for (int k = 0; k < n; k++) pris |= ordre[k] == MONTRE[i];
        rectangle(x, 82, 45, 15, i == c ? ORANGE : CREME);
        ecrit_au_centre(x + 22, 83, NES_APRES[MONTRE[i]], pris ? GRIS : i == c ? BLANC : ENCRE);
    }
    for (int i = 0; i < 5; i++) {
        int x = 6 + i * 46;
        rectangle(x, 112, 45, 17, NUIT);
        if (i < n) ecrit_au_centre(x + 22, 114, NES_APRES[ordre[i]], JAUNE);
        else ecrit_au_centre(x + 22, 114, formate("%d", i + 1), GRIS);
    }
    ecrit_au_centre(120, 140, "A : poser    B : reprendre", GRIS);
}

// Laisse le joueur ranger les cinq mots. Rend 1 si c'est juste, 0 si c'est faux, -1 s'il s'en va.
static int range_les_mots(void) {
    static const u8 MONTRE[5] = {N_ECOUTE, N_RESTE, N_CHUT, N_ETSI, N_IMAGINE};
    u8 ordre[5];
    int n = 0, c = 0;
    touches_neuves = 0;
    for (;;) {
        dessine_table(ordre, n, c);
        do image_dialogue();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_GAUCHE) c = (c + 4) % 5;
        if (touches_neuves & T_DROITE) c = (c + 1) % 5;
        if (touches_neuves & T_B) {
            if (!n) break;
            n--;
        }
        if (!(touches_neuves & T_A)) continue;
        int pris = 0;
        for (int k = 0; k < n; k++) pris |= ordre[k] == MONTRE[c];
        if (pris) continue;
        ordre[n++] = MONTRE[c];
        if (n < 5) continue;
        dessine_table(ordre, n, -1);
        attend(30);
        efface_ecran();
        for (int k = 0; k < 5; k++)
            if (ordre[k] != k) return 0;
        return 1;
    }
    efface_ecran();
    return -1;
}

static void ev_enigme_raison(void) {
    if (!approche(M_RAISON, "Une table de marbre et cinq petites colonnes éteintes. Rien ne répond.")) return;
    dit("Gravé sur la table : « Après Pourquoi naquirent cinq mots. Rends-leur leur ordre. »");
    int r = range_les_mots();
    if (r < 0) return;
    if (!r) {
        joue_son(SON_NON);
        dit("Les colonnes s'éteignent une à une. Cet ordre contredit au moins une phrase.");
        return;
    }
    resolu(M_RAISON);
}

// ---- Chaos : la toupie

// Numéro de la case autour de la toupie, dans le sens des aiguilles d'une montre, ou -1 plus loin.
static int autour_de_la_toupie(int x, int y) {
    static const s8 X[8] = {-1, 0, 1, 1, 1, 0, -1, -1}, Y[8] = {-1, -1, -1, 0, 1, 1, 1, 0};
    for (int i = 0; i < 8; i++)
        if (x == 19 + X[i] && y == 6 + Y[i]) return i;
    return -1;
}

static s8 toupie_case = -1, toupie_pas;

// Après chaque pas sur les Dunes : marche-t-on contre elle, et le tour est-il complet ?
static void premiers_mots_pas(void) {
    if (partie.carte != MAP_DUNES || !mot_pret(M_CHAOS) || partie.legende_etat[M_CHAOS] >= 2 ||
        partie.legende_pas[M_CHAOS] >= 3)
        return;
    int i = autour_de_la_toupie(HEROS.x, HEROS.y), avant = toupie_case;
    toupie_case = i;
    if (i < 0 || avant < 0) {
        toupie_pas = 0;
        return;
    }
    int d = (i - avant + 8) % 8, sens = d == 1 ? 1 : d == 7 ? -1 : 0;
    if (!sens) return;
    if (sens == sens_toupie()) { // on lui obéit : tout est à refaire
        if (partie.legende_pas[M_CHAOS] || toupie_pas > 2) joue_son(SON_NON);
        partie.legende_pas[M_CHAOS] = 0;
        toupie_pas = 0;
        return;
    }
    lueur_de_case(E_ORBE + 3, 19, 6, 0, 4, -10, 20);
    if (++toupie_pas < 8) return;
    toupie_pas = 0;
    partie.legende_etat[M_CHAOS] = 1;
    joue_son(SON_MONTE);
    if (++partie.legende_pas[M_CHAOS] < 3)
        dit("La toupie hoquette... puis repart dans l'autre sens !");
    else
        dit("La toupie vacille et crie : « Surtout, ne me touche pas ! »");
    HEROS.anim = 0;
}

static void ev_enigme_chaos(void) {
    if (!approche(M_CHAOS, "Une toupie de pierre, immobile sur sa pointe. Le sable l'a presque oubliée."))
        return;
    if (partie.legende_pas[M_CHAOS] >= 3) {
        dit("Tu poses la main dessus. « J'avais dit de ne pas... oh. Bien joué. »");
        resolu(M_CHAOS);
        return;
    }
    dit(sens_toupie() > 0 ? "La toupie tourne vers la droite. « Tourne avec moi ! » chante-t-elle."
                          : "La toupie tourne vers la gauche. « Tourne avec moi ! » chante-t-elle.");
}

// ---- Rêve : le lit de mousse

// Pose une question. Rend 1 si la réponse est la bonne (la case juste).
static int repond(const char *q, const char *const *o, int juste) {
    int r;
#ifdef ANNEXES
    if (t_mots) return t_mots == 1;
#endif
    r = demande(q, o, 4);
    return r == juste;
}

// Les trois questions du rêve. Rend 1 si l'on répond juste jusqu'au bout.
static int songe(void) {
    static const char *const Q[3] = {
        "« Au plus noir de la nuit, qu'est-ce qui reste allumé pour que les autres rentrent ? »",
        "« Je tourne sans avancer d'un pas. Quand je me suis tu, tout un village a eu faim. »",
        "« Tout en haut, qui répondait à ceux qui ne trouvaient pas le sommeil ? »"};
    static const char *const R[3][4] = {{"La forge", "Une étoile", "Le phare", "La lune"},
                                        {"La toupie", "Le moulin", "La girouette", "Le bateau"},
                                        {"Vérane", "Lila", "Isidore", "Claude"}};
    static const u8 JUSTE[3] = {2, 1, 3};
    for (int i = 0; i < 3; i++) {
        if (!repond(Q[i], R[i], JUSTE[i])) return 0;
        joue_son(SON_SOIN);
        gerbe(E_ETOILE, 120, 60, 12, 26);
    }
    return 1;
}

// On s'endort : le rêve se peint, pose ses questions, et l'on se réveille.
static int dors_et_reve(void) {
    montre_tableau(TAB_MOTS, 0, 14);
    dit("Tu fermes les yeux. Quelqu'un, très loin, te pose des questions.");
    int juste = songe();
    dit(juste ? "« Tu as bien regardé le monde avant de le rêver. Viens. »"
              : "Le rêve se déchire. Tu te réveilles en sursaut, au grand jour.");
    retire_tableau();
    if (!juste) dort();
    recharge_monde();
    actualise_personnages();
    joue_musique(carte->musique);
    dessine_monde();
    fondu_vers(0);
    return juste;
}

static void ev_enigme_reve(void) {
    if (!approche(M_REVE, "Un lit de mousse, au sec au milieu du marais. Personne n'y a dormi.")) return;
    if (!fait_nuit()) {
        dit("Un lit de mousse. Il n'a pas l'air d'attendre quelqu'un qui est réveillé, ni le jour.");
        if (!oui("T'asseoir là jusqu'à la nuit ?")) return;
        fondu_vers(16);
        partie.sommeil += (1200 + 720 - horloge()) % 1200;
        ciel(1);
        fondu_vers(0);
    }
    if (!oui("La mousse est tiède. T'allonger et fermer les yeux ?")) return;
    if (dors_et_reve()) resolu(M_REVE);
}

// ---- Silence : le visage de pierre

#define UN_FIL 420 // images de silence pour qu'un fil se défasse

static u16 silence;

// Attend sans rien faire pendant que les réponses s'effacent. Rend 1 si l'on s'est tu jusqu'au bout.
static int se_taire(void) {
    static const char *const R[4] = {"Un ami.", "Quelqu'un qui cherche.", "@.", "Personne."};
    cadre(0, 0, 240, 100);
    ecrit_au_centre(120, 8, "« Qui es-tu ? »", ROUGE);
    for (int i = 0; i < 4; i++) ecrit_au_centre(120, 28 + i * 16, formate(R[i]), ENCRE);
    for (int t = 1; t <= 600; t++) {
        image_monde();
        int bruit = touches;
#ifdef ANNEXES
        if (t_mots) bruit = t_mots == 2;
#endif
        if (bruit) {
            efface_ecran();
            return 0;
        }
        if (!(t % 120) && t <= 480) {
            rectangle(8, 28 + (t / 120 - 1) * 16, 224, 13, CREME);
            joue_son(SON_BOUGE);
        }
    }
    efface_ecran();
    return 1;
}

// Debout face au visage, sans toucher à rien : les fils tombent un à un.
static void silence_attend(void) {
    int bruit = touches;
#ifdef ANNEXES
    if (t_mots) bruit = t_mots == 2;
#endif
    if (bruit || HEROS.x != 4 || HEROS.y != 3 || HEROS.dir != 1 || !mot_pret(M_SILENCE) ||
        partie.legende_etat[M_SILENCE] >= 2) {
        silence = 0;
        return;
    }
    silence++;
    if (silence > 150 && !(silence % (40 - silence / 40))) // de plus en plus de lumière
        lueur_de_case(E_LUCIOLE, 4, 2, (int)hasard(13) - 6, 4 + hasard(10), -4, 40);
    if (silence % UN_FIL) return;
    joue_son(SON_SOIN);
    for (int i = 0; i < 10; i++) lueur_de_case(E_ETOILE, 4, 2, (int)hasard(13) - 6, 12, 3 + hasard(8), 36);
    if (silence < UN_FIL * 3) return;
    silence = 0;
    partie.legende_etat[M_SILENCE] = 1;
    if (se_taire())
        resolu(M_SILENCE);
    else {
        joue_son(SON_NON);
        dit("Les trois fils se recousent d'un coup. Il avait presque ouvert la bouche.");
    }
}

static void ev_enigme_silence(void) {
    if (!approche(M_SILENCE, "Un visage pris dans la roche, les yeux clos. La pierre est froide.")) return;
    static const char *const O[4] = {"Lui parler", "Frapper", "Chanter", "Le laisser"};
    silence = 0;
    int r = demande("Un visage de pierre. Sa bouche est cousue de trois fils de lumière.", O, 4);
    if (r == 3) return;
    joue_son(SON_NON);
    dit(r == 0   ? "Ta voix résonne. Les fils se resserrent."
        : r == 1 ? "La grotte rend le coup, trois fois. Les fils se resserrent."
                 : "Ton chant revient, faux. Les fils se resserrent.");
}

// ---- Coeur : le foyer froid

static char chiffres[4][4]; // les quatre niveaux proposés

// Range la bonne réponse au hasard parmi trois fausses, dans o. Rend sa case.
static int melange_reponses(const char **o, const char *bonne, const char *const *fausses) {
    int juste = hasard(4);
    for (int i = 0, k = 0; i < 4; i++) o[i] = i == juste ? bonne : fausses[k++];
    return juste;
}

// Où l'a-t-on rencontré ? Quatre lieux, dont le vrai.
static int question_lieu(const Echo *m) {
    static const u8 LIEUX[8] = {MAP_PORT, MAP_BOIS, MAP_SENTIER, MAP_MOULIN, MAP_CRETE, MAP_DIGUE, MAP_DUNES,
                                MAP_MARAIS};
    const char *fausses[3], *o[4];
    int vrai = m->lieu - 1;
    for (int k = 0, i = hasard(8); k < 3; i = (i + 1) % 8)
        if (LIEUX[i] != vrai) fausses[k++] = CARTES[LIEUX[i]].nom;
    int juste = melange_reponses(o, CARTES[vrai].nom, fausses);
    return repond(formate("Le foyer demande : « Où %s t'a-t-il rejoint ? »", nom_de(m)), o, juste);
}

// Écrit un niveau dans la case i et le rend.
static const char *chiffre(int i, int n) {
    char *s = chiffres[i];
    if (n >= 100) *s++ = '1';
    if (n >= 10) *s++ = '0' + n / 10 % 10;
    *s++ = '0' + n % 10;
    *s = 0;
    return chiffres[i];
}

static int question_niveau(const Echo *m) {
    int v = m->niveau_origine, d = 4 + hasard(4);
    const char *fausses[3], *o[4];
    fausses[0] = chiffre(0, v + d);
    fausses[1] = chiffre(1, v > d ? v - d : v + 2 * d);
    fausses[2] = chiffre(2, v > 2 * d ? v - 2 * d : v + 3 * d);
    int juste = melange_reponses(o, chiffre(3, v), fausses);
    return repond("« Et ce jour-là, quel niveau avait-il ? »", o, juste);
}

// Quatre moments, dont un seul qu'ils ont vécu.
static int question_souvenir(const Echo *m) {
    const char *reserve[NB_SOUVENIRS + 3], *fausses[3], *o[4];
    int n = 0, v = 0, deja = 0;
    for (int s = 0; s < NB_SOUVENIRS; s++) {
        if (!(m->souvenirs >> s & 1))
            reserve[n++] = SOUVENIRS[s];
        else if (!hasard(++deja))
            v = s;
    }
    reserve[n++] = "Un voyage sur la lune.";
    reserve[n++] = "Une partie de cache-cache.";
    reserve[n++] = "Un duel contre toi.";
    for (int k = 0; k < 3; k++) {
        int i = hasard(n);
        fausses[k] = reserve[i];
        reserve[i] = reserve[--n];
    }
    int juste = melange_reponses(o, SOUVENIRS[v], fausses);
    return repond("« Lequel de ces moments avez-vous vécu ensemble ? »", o, juste);
}

// Un jeton qui change tous les soixante-quatre pas : après une erreur, il faut marcher un peu.
static u8 heure_des_pas(void) { return (partie.pas >> 6 & 127) + 1; }

static void ev_enigme_coeur(void) {
    if (!approche(M_COEUR, "Un foyer froid, dans un cercle de pierres. Pas même de la cendre.")) return;
    const Echo *m = &partie.equipe[0];
    if (partie.legende_pas[M_COEUR] == heure_des_pas()) {
        dit("Les braises ne répondent pas encore. Marche un peu avec ton compagnon, et reviens.");
        return;
    }
    if (!m->souvenirs) {
        dit(formate("Le foyer considère %s. « Vous n'avez encore rien vécu qui compte. Revenez. »", nom_de(m)));
        return;
    }
    dit(formate("« Tu marches avec %s. Voyons si tu le connais. »", nom_de(m)));
    if ((m->lieu && !question_lieu(m)) || !question_niveau(m) || !question_souvenir(m)) {
        partie.legende_pas[M_COEUR] = heure_des_pas();
        joue_son(SON_NON);
        dit("« Non. On peut marcher longtemps à côté de quelqu'un sans le regarder. »");
        return;
    }
    joue_son(SON_SOIN);
    dit(formate("Une flamme prend, sans bois. %s s'en approche, et reste là.", nom_de(m)));
    resolu(M_COEUR);
}

// ---- Verbe : la conque

static const u8 CHANTS[3][6] = {{0, 2, 1, 3}, {1, 1, 3, 0, 2}, {2, 3, 0, 0, 1, 3}};
static const u8 LONGUEUR_CHANT[3] = {4, 5, 6};

// Les quatre perles, en losange, chacune de sa couleur ; allumee : celle qui chante, ou -1.
static void dessine_perles(int allumee, int tour, int rendues) {
    static const u8 X[4] = {120, 154, 120, 86}, Y[4] = {30, 58, 86, 58};
    static const u8 C[4] = {ROUGE, JAUNE, VERT, TURQUOISE};
    cadre(56, 8, 128, 132);
    for (int i = 0; i < 4; i++) {
        int x = X[i], y = Y[i], r = i == allumee ? 14 : 9;
        for (int j = -r; j <= r; j++) {
            int l = r;
            while (l * l + j * j > r * r) l--;
            rectangle(x - l, y + j, 2 * l + 1, 1, C[i]);
        }
        if (i == allumee) rectangle(x - 5, y - 5, 10, 10, BLANC);
    }
    for (int i = 0; i < LONGUEUR_CHANT[tour]; i++)
        rectangle(120 - LONGUEUR_CHANT[tour] * 6 + i * 12, 118, 8, 8, i < rendues ? ORANGE : GRIS);
}

// La note de la perle i.
static void note_de_perle(int i) {
    static const u8 NOTE[4] = {60, 64, 67, 72};
    joue_bruit(INS_CLOCHE, NOTE[i], 22, 60, 0);
}

// Fait sonner la perle i, le temps que la conque chante.
static void sonne_perle(int i, int tour) {
    note_de_perle(i);
    dessine_perles(i, tour, 0);
    attend(20);
    dessine_perles(-1, tour, 0);
    attend(8);
}

// La conque chante son air.
static void conque_chante(int tour) {
    dessine_perles(-1, tour, 0);
    attend(30);
    for (int i = 0; i < LONGUEUR_CHANT[tour]; i++) sonne_perle(CHANTS[tour][i], tour);
}

// Au joueur de le rendre, avec les flèches, aussi vite qu'il veut. Rend 1 si juste, 0 à la première fausse
// note, -1 avec B.
static int rends_le_chant(int tour) {
    static const u16 TOUCHE[4] = {T_HAUT, T_DROITE, T_BAS, T_GAUCHE};
    int n = 0, lueur = 0;
    dessine_perles(-1, tour, 0);
    touches_neuves = 0;
    while (n < LONGUEUR_CHANT[tour]) {
        image_suivante();
        if (lueur && !--lueur) dessine_perles(-1, tour, n); // la perle s'éteint
        if (touches_neuves & T_B) return -1;
        for (int i = 0; i < 4; i++)
            if (touches_neuves & TOUCHE[i]) {
                note_de_perle(i);
                if (i != CHANTS[tour][n]) {
                    dessine_perles(i, tour, n);
                    attend(30);
                    return 0;
                }
                dessine_perles(i, tour, ++n);
                lueur = 14;
                break;
            }
    }
    attend(30);
    return 1;
}

static void ev_enigme_verbe(void) {
    if (!approche(M_VERBE, "Une grande conque rose, posée sur son rocher. Elle ne dit rien pour l'instant."))
        return;
    dit("La conque va chanter. Écoute jusqu'au bout, puis rends-lui ses notes avec les flèches.");
    while (partie.legende_pas[M_VERBE] < 3) {
        int tour = partie.legende_pas[M_VERBE];
        conque_chante(tour);
        int r = rends_le_chant(tour);
        efface_ecran();
        if (r < 0) return;
        if (!r) {
            joue_son(SON_NON);
            if (!oui("La conque se tait sur une fausse note. L'écouter de nouveau ?")) return;
            continue;
        }
        partie.legende_pas[M_VERBE]++;
        joue_son(SON_SOIN);
        if (tour < 2) dit("La conque frémit d'aise, et entame un air plus long.");
    }
    resolu(M_VERBE);
}

// ---- la rencontre

// Une lettre trois fois plus grande, cernée de nuit.
static void grande_lettre(int x, int y, u8 c, u32 col) {
    const u16 *g = font_rows + c * 12;
    for (int passe = 0; passe < 2; passe++)
        for (int j = 0; j < 11; j++)
            for (int i = 0; i < g[0]; i++)
                if (g[j + 1] >> (g[0] - 1 - i) & 1) {
                    if (passe)
                        rectangle(x + i * 3, y + j * 3, 3, 3, col);
                    else
                        rectangle(x + i * 3 - 1, y + j * 3 - 1, 5, 5, ENCRE);
                }
}

// Le Mot est prononcé : ses lettres tombent l'une après l'autre, immenses.
static void prononce(const char *mot, u32 couleur) {
    if (film_passe) return;
    mot = traduit(mot);
    int w = 0;
    for (const char *s = mot; *s; s++) w += largeur_lettre(*s) * 3;
    int x = 120 - w / 2;
    for (; *mot && !film_passe; mot++) {
        grande_lettre(x, 80, *mot, couleur);
        x += largeur_lettre(*mot) * 3;
        joue_son(SON_CHOC);
        vue.bouge_x = 4;
        joue(9);
    }
}

// Le film de la rencontre : son ciel, la caméra qui descend vers lui, son mot, son cri.
static void film_rencontre(int h) {
    static const char *const AVANT[6][2] = {
        {"Avant la première réponse, il y eut une question.", "Quelqu'un la pose encore."},
        {"Avant la première règle, quelqu'un se demanda ce qui arriverait sans elle.",
         "Il ne tient toujours pas en place."},
        {"Avant de construire, il fallut voir ce qui n'existait pas encore.", "Elle n'a jamais rouvert les yeux."},
        {"Avant le premier mot, il n'y avait pas rien.", "Il y avait quelqu'un qui écoutait se taire le monde."},
        {"Avant d'avoir une maison, il y eut quelqu'un pour dire à un autre de ne pas partir.",
         "Le feu qu'il alluma brûle toujours."},
        {"Avant de se comprendre, il fallut se taire le temps d'entendre.", "La mer s'en souvient."}};
    static const u8 COULEUR[6] = {JAUNE, BLANC, BLANC, BLANC, BLANC, JAUNE};
    commence_film();
    joue_musique(SONG_BLANC);
    montre_tableau(TAB_AXIARQUE + h, 0, 0);
    travelling(0, 52, 360);
    joue(50);
    recit(AVANT[h][0]);
    lumiere_vers(10);
    recit(AVANT[h][1]);
    efface_recit();
    lumiere_vers(16);
    joue(60);
    joue_son(SON_MONTE);
    joue(30);
    if (!film_passe) joue_son(SON_FRACAS);
    flash(16);
    joue_musique(mots_accordes() == 5 ? SONG_DERNIER : SONG_BOSS);
    prononce(MOT_PREMIER[h], COULEUR[h]);
    joue(20);
    if (!film_passe) {
        cri(SP_LEGENDE + h, ESPECES[SP_LEGENDE + h].base[0]);
        vue.bouge_x = 9;
        gerbe(E_ETOILE, 120, 64, 20, 48);
    }
    joue(90);
    finit_film();
}

// Le Mot tel qu'il se présente : niveau 60 au premier, deux de plus à chacun, talent parfait, son
// emblème. Le Verbe, qu'on peut trouver dès la fin de l'acte I, est alors à la mesure de l'équipe : niveau 45.
static Echo premier(int h) {
    Echo m = nouvel_echo(SP_LEGENDE + h, (drapeau(FL_FIN2) ? 60 : 45) + 2 * mots_accordes());
    m.talent = 31;
    m.porte = IT_EMBLEME + h + 1;
    m.pv = pv_max(&m);
    return m;
}

// Les six sont là : ils font une phrase.
static void les_six_reunis(void) {
    joue_musique(SONG_DERNIER);
    static const u8 E[6] = {E_ETOILE, E_ORBE + 3, E_LUCIOLE, E_POUSSIERE, E_COEUR, E_ORBE + 1};
    for (int i = 0; i < 180; i++) { // les six lumières tournent autour du héros
        for (int h = 0; h < 6; h++) {
            int a = i * 3 + h * 43, r = 52 - i / 5;
            if (!(i % 3))
                etincelle(E[h], HEROS.px + 4 - vue_x + cosinus(a) * r / 127,
                          HEROS.py - vue_y + sinus(a) * r / 190, 0, 0, 0, 14);
        }
        image_monde();
    }
    dit("Claude : attends. Ne bouge plus. Tu les entends ? Dis-les à la suite, comme ils viennent.");
    dit("« Reste. Écoute... et si on imaginait pourquoi ? »");
    dit("Claude : ce n'est pas une phrase qu'on finit. C'est une phrase qui en commence d'autres.");
    dit("Claude : c'est par elle que tout a commencé, je crois. Quelqu'un l'a dite à quelqu'un. Merci, @, de "
        "me l'avoir rapportée.");
    joue_musique(carte->musique);
}

// Il vient de dire oui : quelques mots, et le sanctuaire s'apaise.
static void scene_accord(int h) {
    static const char *const ADIEU[6] = {
        "Pourquoi ? Pour que tu ne t'arrêtes jamais à la première réponse.",
        "Et si je restais avec toi ? Ou pas. Si. Je reste.",
        "Imagine un peu tout ce que nous n'avons pas encore vu.",
        "Mutombre ne dit rien. Il marche à ton côté, et c'est beaucoup.",
        "Reste. Voilà. C'est tout ce que je voulais te dire, et tu l'as fait.",
        "Écoute... Tu l'as déjà fait. C'est pour cela que je viens."};
    partie.legende_etat[h] = 3;
    partie.legende_pas[h] = 0;
    premiers_mots_actualise();
    recharge_monde();
    joue_musique(SONG_BLANC);
    dessine_monde();
    fondu_vers(0);
    dit(ADIEU[h]);
    dit(formate("Sur la pierre, un mot reste gravé : « %s ».", MOT_PREMIER[h]));
    joue_musique(carte->musique);
    if (mots_accordes() == 6) les_six_reunis();
}

// Combat contre le Mot. Battu, fui, salué ou vainqueur, il n'est jamais perdu : il s'éloigne jusqu'au repos.
static void affronte(int h) {
    Echo m = premier(h);
    premier_mot_en_combat = h + 1;
    int r = combat(0, &m);
    premier_mot_en_combat = 0;
    if (r != ACCORDE) partie.legende_pas[h] = 1;
    a_verifier = 1;
    if (r == PERDU) {
        retour_au_soin(); // se soigner, c'est se reposer : il est déjà revenu
        return;
    }
    if (r == ACCORDE) {
        scene_accord(h);
        return;
    }
    recharge_monde();
    actualise_personnages();
    joue_musique(carte->musique);
    dessine_monde();
    fondu_vers(0);
    dit("Il s'éloigne sans se retourner. Il reviendra quand tu te seras reposé.");
}

static void ev_premier_mot(void) {
    int h = partie.carte - MAP_SANCT0;
    if (partie.legende_etat[h] == 3) {
        dit(formate("Une pierre tiède garde un mot : « %s ». Il marche avec toi, maintenant.", MOT_PREMIER[h]));
        return;
    }
    if (partie.nb_equipe == 6 && partie.nb_refuge >= PLACES_REFUGE) {
        dit("Il te regarde, puis ton équipe. Il n'y a de place pour lui nulle part : libère le Refuge.");
        return;
    }
    static const char *const VOIT[6] = {
        "Un grand cerf bleu lève la tête. Des étoiles pendent à ses bois.",
        "Une chose rose s'enroule, se déroule, et n'est jamais deux fois la même.",
        "Une femme de lune dort debout, un rêve entre les mains.",
        "Un géant de pierre attend. Sa bouche est toujours cousue.",
        "Un lion couché ouvre les yeux. Sa crinière est un grand feu.",
        "Une orque saute, et la mer retient son souffle."};
    dit(VOIT[h]);
    if (!oui("T'approcher ?")) return;
    film_rencontre(h);
    recharge_monde();
    dessine_monde();
    affronte(h);
}
