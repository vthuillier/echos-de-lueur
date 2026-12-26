// Déroulement d'un combat, tour par tour. Commence par lire combat(), tout en bas.

// Résultats d'un combat.
enum { EN_COURS = -1, PERDU, GAGNE, FUITE, ACCORDE, EN_PAIX };

// Ce que le joueur a fait de son tour.
enum { RIEN = -1, ATTAQUE, SAC, CHANGE, FUIT, PARLE };

static struct {
    Echo ennemis[6];
    int nb_ennemis, numero; // numero : celui qui se bat en ce moment
    int resultat, fuites;
    int toniques;              // soins que peut encore utiliser un grand dresseur
    int choix, choix_capacite; // position des curseurs, gardée d'un tour à l'autre
    int capacite;              // capacité choisie par le joueur
} duel_;

static void note_combat(int resultat);
static void note_defaite(Echo *m);
static void promesse_combat(int resultat);
static void promesse_entree(const Echo *m);

// Envoie un Écho du joueur sur le terrain.
static void envoie_allie(int i) {
    entre_en_scene(&allie, &partie.equipe[i], 1);
    ont_combattu[i] = 1;
    if (!en_tour.actif) promesse_entree(&partie.equipe[i]);
}

// ---- le temps qu'il fait

static void annonce_temps(void) {
    if (ciel_combat.temps) message(TEMPS[ciel_combat.temps].annonce);
}

// Le décor et l'étiquette suivent le temps qu'il fait, puis on le dit.
static void montre_temps(const char *calme) {
    colore_decor();
    affiche_etats();
    if (ciel_combat.temps)
        annonce_temps();
    else {
        cache_sprites(PREMIER_SPRITE_CIEL, PREMIER_SPRITE_CIEL + 16);
        message(calme);
    }
}

// La Girouette : le temps favorable à l'Écho qui se bat.
static void tourne_girouette(void) {
    cache_sprites(PREMIER_SPRITE_CIEL, PREMIER_SPRITE_CIEL + 16);
    appelle_temps(temps_de(ESPECES[allie.echo->espece].type));
    joue_son(SON_MONTE);
    message("La Girouette tourne... Le ciel change !");
    montre_temps("Le ciel se calme.");
}

// ---- avant le combat

static void prepare_ennemis(Echo *sauvage) {
    duel_.nb_ennemis = 1;
    if (!dresseur) {
        duel_.ennemis[0] = *sauvage;
        return;
    }
    if (en_tour.actif) { // la Tour a déjà composé les siens
        duel_.nb_ennemis = en_tour.nb;
        memcpy(duel_.ennemis, en_tour.ennemis, sizeof en_tour.ennemis);
        return;
    }
    duel_.nb_ennemis = dresseur->n;
    for (int i = 0; i < dresseur->n; i++) {
        int sp = dresseur->equipe[i].espece, prevu = dresseur->equipe[i].niveau,
            lv = niveau_adverse(prevu, dresseur->lumens >= 1600);
        // 255 : le partenaire de Noé, celui qui a l'avantage sur le tien
        if (sp == 255) sp = ((partie.depart + 1) % 3) * 3 + (lv >= 28 ? 2 : lv >= 14 ? 1 : 0);
        Echo *m = &duel_.ennemis[i];
        *m = nouvel_echo(sp, lv);
        if (prevu < 15)
            m->talent = prevu < 10 || partie.difficulte < 2 ? 0 : 12;
        else if (partie.difficulte == 3)
            m->talent = 31;
        m->pv = pv_max(m);
    }
    equipe_adversaires(dresseur, duel_.ennemis, dresseur->n);
    if (partie.difficulte >= 2 && dresseur->portrait >= 0 && dresseur->equipe[0].niveau > 9)
        duel_.toniques = partie.difficulte - 1;
}

static int musique_de_combat(void) {
    const Dresseur *t = dresseur;
    if (premier_mot_en_combat) return SONG_BOSS;
    if (!t) return SONG_BATTLE;
    if (t == &DRESSEURS[TR_CLAUDE] || t == &DRESSEURS[TR_OMBLANC]) return SONG_DERNIER;
    if (t >= &DRESSEURS[TR_AR1] && t <= &DRESSEURS[TR_AR5]) return SONG_CHAMP;
    if (t == &DRESSEURS[TR_VESPER] || t == &DRESSEURS[TR_MIROIR]) return SONG_BOSS;
    if (t == &DRESSEURS[TR_VERANE] || t == &DRESSEURS[TR_ISIDORE] || t == &DRESSEURS[TR_BAPTISTE] ||
        t == &DRESSEURS[TR_NOE3])
        return SONG_GARDIEN;
    return t->lumens >= 1600 ? SONG_GARDIEN : SONG_DUEL;
}

// Le portrait du dresseur, puis il s'écarte.
static void presente_dresseur(void) {
    charge_sprites(448, face_gfx + dresseur->portrait * 512, 512);
    memcpy(palette + 256 + 2 * 16, face_pal + dresseur->portrait * 16, 32);
    place_sprite(4, 152, 10, 448, 3, 2, 1);
    fondu_vers(0);
    for (int i = 10; i > 0; i--) { // il entre en glissant
        sprites[4].x = 152 + i * i;
        image_suivante();
    }
    sprites[4].x = 152;
    en_combat = 2;
    ecrit(10, 118, formate("%s veut se battre !", dresseur->nom), ENCRE);
    for (int i = 0; i < 60 && !(i > 10 && touches_neuves & T_A); i++) image_suivante();
    for (int i = 0; i < 24; i++) {
        sprites[4].x += 4;
        image_suivante();
    }
}

static void ouvre_combat(void) {
    int m = musique_de_combat();
    joue_musique(m);
    joue_ambiance(-1, 0);
    if (premier_mot_en_combat)
        transition_premier_mot();
    else
        transition(m == SONG_BATTLE ? 0 : m == SONG_DUEL ? 1 : 2);
    charge_combat();
    efface_ecran();
    entre_en_scene(&adverse, &duel_.ennemis[0], 0);
    envoie_allie(premier_debout());
    note_vu(adverse.echo->espece, 0);
    adverse.x = 240;
    allie.x = -64;
    cadre(0, 112, 240, 48);
    if (dresseur && dresseur->portrait >= 0)
        presente_dresseur();
    else
        fondu = 0;
    commence_temps();
    colore_decor();
    for (int i = 0; i < 26; i++) {
        if (!premier_mot_en_combat) adverse.x = 240 - (88 * i / 25);
        allie.x = -64 + 92 * i / 25;
        images_combat(1);
    }
    if (premier_mot_en_combat) apparition_premier_mot(&adverse);
    affiche_etats();
    cri_de(adverse.echo);
    gerbe(dresseur ? E_ETOILE : E_FEUILLE, milieu_x(&adverse), 68, 9, 24);
    message(premier_mot_en_combat ? formate("%s se dresse devant toi !", nom_de(adverse.echo))
            : dresseur ? formate("%s envoie %s !", dresseur->nom, nom_de(adverse.echo))
                     : formate("Un %s sauvage apparaît !", nom_de(adverse.echo)));
    if (adverse.echo->iris) {
        eclat(&adverse);
        message("Il est irisé ! C'est très, très rare.");
    }
    annonce_temps();
    annonce_objet_adverse();
}

// Une leçon de Claude, donnée une seule fois.
static void lecon(int drapeau_lecon, const char *a, const char *b) {
    leve(drapeau_lecon);
    redessine_combat();
    dit(a);
    if (b) dit(b);
}

static void lecons_du_debut(void) {
    if (en_tour.actif) return;
    if (!dresseur && !drapeau(FL_TUTO1))
        lecon(
            FL_TUTO1,
            "Claude : ton premier Écho sauvage ! Choisis Attaque. Chaque capacité coûte du Souffle, la barre "
            "bleue. Il en revient trois points par tour.",
            "Claude : à droite de la capacité, je t'écris Fort ou Faible. Fort, c'est moitié plus de "
            "dégâts. Et si tu ne veux pas te battre, essaie Parler.");
    if (dresseur && !drapeau(FL_TUTO2))
        lecon(FL_TUTO2,
              "Claude : un duel ! On ne peut ni fuir, ni accorder l'Écho de quelqu'un d'autre. Vide sa barre "
              "de PV, et surveille la tienne.",
              0);
}

static void lecon_du_diapason(void) {
    if (!dresseur && !drapeau(FL_TUTO3) && nombre_de(IT_DIAP) &&
        adverse.echo->pv * 2 < pv_max(adverse.echo))
        lecon(FL_TUTO3,
              "Claude : il fatigue. C'est le bon moment ! Ouvre le Sac et choisis Diapason pour lui "
              "proposer de venir. Si tu continues d'attaquer, il partira.",
              0);
}

// ---- le tour du joueur

// Dessine la capacité sous le curseur : humeur, coût, puissance, avantage.
static void detaille_capacite(int k) {
    int t = humeur_capacite(k, allie.echo);
    rectangle(168, 117, 66, 13, COULEUR_HUMEUR[t]);
    ecrit_au_centre(201, 117, HUMEURS[t], ENCRE);
    ecrit(168, 131, formate("Souffle %d", CAPACITES[k].cout),
          CAPACITES[k].cout > allie.souffle ? ROUGE : ENCRE);
    if (!CAPACITES[k].puissance) {
        ecrit(168, 143, "Soutien", ENCRE);
        return;
    }
    int e = efficacite(t, ESPECES[adverse.echo->espece].type);
    ecrit(168, 143, formate("P. %d", CAPACITES[k].puissance), ENCRE);
    if (e != 2) ecrit_a_droite(234, 143, e == 3 ? "Fort" : "Faible", e == 3 ? TURQUOISE : ROUGE);
}

// Une petite flèche : le temps aide la capacité (vers le haut) ou la gêne (vers le bas).
static void fleche_du_temps(int k) {
    int f = CAPACITES[k].puissance ? force_du_temps(humeur_capacite(k, allie.echo))
            : CAPACITES[k].effet == EF_HEAL && ciel_combat.temps == SOLEIL ? 120
                                                                           : 100;
    if (f == 100) return;
    rectangle(223, 131, 11, 11, CREME);
    for (int i = 0; i < 4; i++) rectangle(228 - i, f > 100 ? 133 + i : 139 - i, 1 + 2 * i, 1, f > 100 ? VERT : ROUGE);
    rectangle(227, f > 100 ? 137 : 133, 3, 3, f > 100 ? VERT : ROUGE);
}

static int choisit_capacite(void) {
    int possible = 0;
    for (int i = 0; i < 4; i++) {
        int k = allie.echo->capacites[i];
        if (k != 255 && CAPACITES[k].cout <= allie.souffle) possible = 1;
    }
    if (!possible) { // plus rien à lancer : attaque() le fera reprendre haleine
        duel_.capacite = allie.echo->capacites[0];
        return ATTAQUE;
    }
    for (;;) {
        cadre(0, 112, 240, 48);
        for (int i = 0; i < 4; i++) {
            int k = allie.echo->capacites[i], x = 7 + (i & 1) * 77, y = 118 + (i >> 1) * 18;
            if (i == duel_.choix_capacite) rectangle(x - 1, y - 1, 76, 16, ORANGE);
            if (k == 255)
                ecrit(x + 2, y, "-", GRIS);
            else
                ecrit(x + 2, y, CAPACITES[k].nom,
                      CAPACITES[k].cout > allie.souffle ? GRIS
                      : i == duel_.choix_capacite       ? BLANC
                                                        : ENCRE);
        }
        int k = allie.echo->capacites[duel_.choix_capacite];
        rectangle(163, 116, 1, 40, ORANGE);
        if (k != 255) detaille_capacite(k), fleche_du_temps(k);
        annonce_au_bas(BAS_CAPACITES, 0);
        do images_combat(1);
        while (!touches_neuves);
        int doigt = bas_fin();
        if (doigt >= 0) {
            duel_.choix_capacite = doigt;
            k = allie.echo->capacites[doigt];
        }
        if (touches_neuves & (T_GAUCHE | T_DROITE)) duel_.choix_capacite ^= 1;
        if (touches_neuves & (T_HAUT | T_BAS)) duel_.choix_capacite ^= 2;
        joue_son(SON_BOUGE);
        if (touches_neuves & T_B) return RIEN;
        if (touches_neuves & T_A && k != 255) {
            if (CAPACITES[k].cout > allie.souffle) {
                joue_son(SON_NON);
                message("Pas assez de Souffle ! Il en revient trois points par tour.");
                continue;
            }
            duel_.capacite = k;
            return ATTAQUE;
        }
    }
}

static int ouvre_sac(void) {
    if (en_tour.actif) {
        joue_son(SON_NON);
        redessine_combat();
        message("Dans la Tour, le Sac reste fermé.");
        return RIEN;
    }
    if (dresseur && partie.difficulte == 3) {
        joue_son(SON_NON);
        redessine_combat();
        message("Mode Tempête : pas de sac pendant un duel !");
        return RIEN;
    }
    int cible = -1, it = menu_sac(1, &cible);
    retour_au_combat();
    if (it < 0) return RIEN;
    nombre_de(it)--;
    if (IS_DIAP(it)) {
        if (capture(it)) duel_.resultat = ACCORDE;
        return SAC;
    }
    if (it == IT_BOUFFEE)
        allie.souffle = 10;
    else if (it == IT_TISANE)
        allie.trouble = allie.usure = 0;
    else if (it == IT_SIROP)
        allie.attaque = allie.attaque > 2 ? 4 : allie.attaque + 2;
    else if (it == IT_CIRE)
        allie.defense = allie.defense > 2 ? 4 : allie.defense + 2;
    else if (it == IT_GOURDE)
        allie.souffle = allie.souffle > 5 ? 10 : allie.souffle + 5;
    else if (it == IT_POIVRE)
        adverse.attaque = adverse.attaque < -2 ? -4 : adverse.attaque - 2;
    else if (it == IT_SAVON)
        adverse.defense = adverse.defense < -2 ? -4 : adverse.defense - 2;
    else if (it == IT_BRUIT)
        adverse.trouble = 3;
    else if (it == IT_GIROUETTE) {
        tourne_girouette();
        return SAC;
    } else if (it == IT_FUMEE) {
        joue_son(SON_PORTE);
        message("Un nuage de fumée ! Tu t'éclipses.");
        duel_.resultat = FUITE;
        return SAC;
    } else
        allie.pv_affiches = allie.echo->pv;
    affiche_etats();
    if (it == IT_POIVRE || it == IT_SAVON || it == IT_BRUIT) {
        joue_son(SON_BAISSE);
        if (it != IT_BRUIT) fleches(&adverse, 0);
        message(formate(it == IT_POIVRE  ? "L'Attaque de %s baisse !"
                        : it == IT_SAVON ? "La Défense de %s baisse !"
                                         : "%s est troublé !",
                        nom_de(adverse.echo)));
        return SAC;
    }
    joue_son(SON_SOIN);
    message(it == IT_BOUFFEE ? "Le Souffle est revenu !" : formate("%s : c'est fait.", OBJETS[it].nom));
    return SAC;
}

static int change_echo(void) {
    int k = menu_equipe(1);
    retour_au_combat();
    if (k < 0) return RIEN;
    redessine_combat();
    message(formate("%s, repose-toi !", nom_de(allie.echo)));
    for (int i = 0; i < 12; i++) {
        allie.x -= 8;
        images_combat(1);
    }
    envoie_allie(k);
    for (int i = 0; i <= 12; i++) {
        allie.x = -68 + 8 * i;
        images_combat(1);
    }
    affiche_etats();
    message(formate("À toi, %s !", nom_de(allie.echo)));
    return CHANGE;
}

static int tente_fuite(void) {
    if (dresseur) {
        message("On ne fuit pas un duel !");
        return RIEN;
    }
    duel_.fuites++;
    int reussie =
        vitesse(allie.echo) >= vitesse(adverse.echo) || hasard(100) < (u32)(45 + duel_.fuites * 25);
    if (reussie) joue_son(SON_PORTE);
    redessine_combat();
    message(reussie ? "Fuite réussie !" : "Impossible de fuir !");
    if (reussie) duel_.resultat = FUITE;
    return FUIT;
}

static int discute(void) {
    if (dresseur) {
        message("Il écoute son dresseur, pas toi.");
        return RIEN;
    }
    int r = parle();
    if (r < 0) return RIEN;
    if (r) {
        static const char *const O[] = {"Viens avec moi", "Va en paix"};
        redessine_combat();
        duel_.resultat =
            demande(formate("Que dis-tu à %s ?", nom_de(adverse.echo)), O, 2) ? EN_PAIX : ACCORDE;
        redessine_combat();
        message(formate(duel_.resultat == ACCORDE ? "%s décide de te suivre !"
                                                  : "%s te salue, et repart d'un pas léger.",
                        nom_de(adverse.echo)));
    }
    return PARLE;
}

// Le menu principal du combat. Rend le numéro choisi.
static int choisit_action(void) {
#ifdef ANNEXES
    extern u8 t_parle;
    if (t_parle) return 2;
#endif
    static const char *const MENU[5] = {"Attaque", "Sac", "Parler", "Équipe", "Fuir"};
    redessine_combat();
    ecrit(10, 118, "Que doit faire", GRIS);
    ecrit(10, 131, formate("%s ?", nom_de(allie.echo)), ENCRE);
    cadre(120, 112, 120, 48);
    for (;;) {
        for (int i = 0; i < 5; i++) {
            int x = 126 + (i & 1) * 55, y = 116 + (i >> 1) * 13, choisi = i == duel_.choix;
            rectangle(x, y, 53, 13, choisi ? ORANGE : CREME);
            ecrit(x + 4, y, MENU[i], choisi ? BLANC : i == 2 && dresseur ? GRIS : ENCRE);
        }
        annonce_au_bas(BAS_ACTIONS, 0);
        do images_combat(1);
        while (!touches_neuves);
        int c = duel_.choix, doigt = bas_fin();
        if (doigt >= 0) c = doigt;
        if (touches_neuves & (T_GAUCHE | T_DROITE) && c < 4) c ^= 1;
        if (touches_neuves & T_BAS) c = c == 4 ? 0 : c > 1 ? 4 : c + 2;
        if (touches_neuves & T_HAUT) c = c < 2 ? 4 : c - 2;
        duel_.choix = c;
        joue_son(SON_BOUGE);
        if (touches_neuves & T_A) return c;
    }
}

// Laisse le joueur choisir jusqu'à ce qu'il ait vraiment agi.
static int tour_du_joueur(void) {
    static int (*const ACTIONS[5])(void) = {choisit_capacite, ouvre_sac, discute, change_echo, tente_fuite};
    int fait = RIEN;
    while (fait == RIEN) fait = ACTIONS[choisit_action()]();
    return fait;
}

// ---- le reste du tour

static void tour_adverse(int fait, int k) {
    if (duel_.toniques && adverse.echo->pv * 4 < pv_max(adverse.echo)) {
        duel_.toniques--;
        adverse.echo->pv = pv_max(adverse.echo) * 3 / 4;
        redessine_combat();
        joue_son(SON_SOIN);
        anime_pv(&adverse);
        message(formate("%s soigne %s !", dresseur->nom, nom_de(adverse.echo)));
    } else if (fait == PARLE && !parole.vexe && hasard(4) < parole.confiance)
        message(formate("%s hésite, et ne fait rien.", nom_de(adverse.echo)));
    else
        attaque(&adverse, &allie, k);
}

static void attaque_du_joueur(void) {
    if (parole.confiance) {
        parole.confiance = 0;
        redessine_combat();
        message(formate("%s ne te croit plus.", nom_de(adverse.echo)));
    }
    attaque(&allie, &adverse, duel_.capacite);
}

static void echange_de_coups(int fait) {
    int malin = dresseur ? 1 + (partie.difficulte >= 2 && adverse.echo->niveau > 9) : 0;
    int k = meilleure_capacite(&adverse, &allie, malin);
    int va = vitesse(allie.echo), vb = vitesse(adverse.echo);
    int premier = fait == ATTAQUE && (va > vb || (va == vb && hasard(2)));
    if (premier) attaque_du_joueur();
    if (allie.echo->pv && adverse.echo->pv) tour_adverse(fait, k);
    if (fait == ATTAQUE && !premier && allie.echo->pv && adverse.echo->pv) attaque_du_joueur();
}

// Usure, puis trois points de Souffle rendus à chacun.
static void fin_de_tour(void) {
    for (int i = 0; i < 2; i++) {
        Camp *s = i ? &adverse : &allie;
        if (s->usure && ciel_combat.temps != PLUIE && allie.echo->pv && adverse.echo->pv) {
            int d = pv_max(s->echo) / 12 + 1;
            s->echo->pv = s->echo->pv > d ? s->echo->pv - d : 0;
            redessine_combat();
            anime_pv(s);
            message(formate("%s s'use un peu...", nom_de(s->echo)));
        }
        if (porte(s->echo, IT_MOUSSE) && allie.echo->pv && adverse.echo->pv && s->echo->pv < pv_max(s->echo)) {
            int x = pv_max(s->echo), h = s->echo->pv + x / 16 + 1;
            s->echo->pv = h > x ? x : h;
            redessine_combat();
            anime_pv(s);
            message(formate("La mousse apaise %s.", nom_de(s->echo)));
        }
        int air = s->souffle + 3 + porte(s->echo, IT_HARMONICA);
        if (ciel_combat.temps == NEIGE && tours_passes & 1) air--; // le froid coupe le Souffle un tour sur deux
        s->souffle = air > 10 ? 10 : air;
    }
    redessine_combat();
}

// Expérience donnée par un adversaire, à ceux qui l'ont combattu et tiennent encore debout. Qui porte un Grelot
// d'écoute en reçoit la moitié sans combattre, et qui combat avec un Cahier d'élève, moitié plus.
static void partage_xp(void) {
    if (en_tour.actif) return;
    int n = adverse.echo->niveau, xp = n * (n / 4 + 7) * (dresseur ? 3 : 2) / 2;
    if (allie.echo->pv)
        message(formate("%s gagne %d points d'exp.", nom_de(allie.echo),
                        porte(allie.echo, IT_CAHIER) ? xp * 3 / 2 : xp));
    for (int i = 0; i < partie.nb_equipe; i++)
        if (partie.equipe[i].pv && (ont_combattu[i] || porte(&partie.equipe[i], IT_GRELOT)))
            gagne_xp(&partie.equipe[i],
                     !ont_combattu[i]                         ? xp / 2
                     : porte(&partie.equipe[i], IT_CAHIER) ? xp * 3 / 2
                                                             : xp,
                     n);
    memset(ont_combattu, 0, 6);
}

static void adversaire_tombe(void) {
    tombe(&adverse);
    partage_xp();
    if (++duel_.numero >= duel_.nb_ennemis) {
        duel_.resultat = GAGNE;
        return;
    }
    entre_en_scene(&adverse, &duel_.ennemis[duel_.numero], 0);
    note_vu(adverse.echo->espece, 0);
    adverse.x = 240;
    redessine_combat();
    message(formate("%s envoie %s !", dresseur->nom, nom_de(adverse.echo)));
    for (int i = 0; i <= 22; i++) {
        adverse.x = 240 - 4 * i;
        images_combat(1);
    }
    affiche_etats();
    cri_de(adverse.echo);
    annonce_objet_adverse();
}

static void allie_tombe(void) {
    tombe(&allie);
    if (!en_tour.actif) note_defaite(allie.echo);
    if (premier_debout() < 0) {
        duel_.resultat = PERDU;
        return;
    }
    if (duel_.resultat != EN_COURS) return;
    int k;
    do k = menu_equipe(2);
    while (k < 0);
    retour_au_combat();
    envoie_allie(k);
    allie.x = 28;
    affiche_etats();
    message(formate("À toi, %s !", nom_de(allie.echo)));
}

static void joue_tour(void) {
    lecon_du_diapason();
    int fait = tour_du_joueur();
    if (duel_.resultat != EN_COURS) return;
    echange_de_coups(fait);
    fin_de_tour();
    if (passe_temps() && adverse.echo->pv && allie.echo->pv) montre_temps("Le ciel se calme.");
    if (!adverse.echo->pv) adversaire_tombe();
    if (!allie.echo->pv) allie_tombe();
    for (int i = 0; i < partie.nb_equipe; i++)
        if (allie.echo == &partie.equipe[i]) ont_combattu[i] = 1;
    if (tours_passes < 255) tours_passes++;
    if (en_tour.actif && tours_passes == 21 && duel_.resultat == EN_COURS)
        message("La Tour s'impatiente : les coups portent de plus en plus fort.");
}

// ---- après le combat

// Ce que verse un dresseur battu : deux cinquièmes de sa bourse, qui sert aussi à reconnaître les grands duels.
static int gain_du_duel(const Dresseur *t) { return t->lumens * 2 / 25 * 5 + 5; }

static void annonce_victoire(void) {
    if (!en_tour.actif) {
        partie.victoires++;
        avance_annonce(0, 0);
    }
    joue_musique(SONG_WIN);
    redessine_combat();
    pluie_d_etincelles(E_ETOILE, allie.x, allie.y + 50, 64, 12, -1);
    if (!dresseur || en_tour.actif) {
        message("Victoire !");
        return;
    }
    int gain = gain_du_duel(dresseur), tirelire = 0;
    for (int i = 0; i < partie.nb_equipe; i++) tirelire |= porte(&partie.equipe[i], IT_TIRELIRE);
    if (tirelire) gain += gain / 2; // une seule compte
    partie.lumens = partie.lumens + gain > 60000 ? 60000 : partie.lumens + gain;
    message(formate("Victoire ! Tu reçois %d lumens.", gain));
}

// Un nouvel Écho : sa description, puis sa place dans l'équipe ou au Refuge.
static void accueille_nouveau(void) {
    en_combat = 1;
    partie.captures++;
    adverse.echo->porte = 0; // ce que porte un adversaire ne nous revient jamais
    avance_annonce(1, ESPECES[adverse.echo->espece].type);
    if (fait_nuit()) partie.misc |= MISC_NUIT;
    Echo venu = *adverse.echo;
    if (est_legendaire(venu.espece)) venu.porte = 0; // l'emblème d'un Premier Mot reste chez lui
    int place = accueille(venu);
    charge_combat();
    efface_ecran();
    place_sprite(4, 88, 30, 320, 3, 0, 1);
    charge_echo(&adverse, 0, 0);
    if (adverse.echo->espece < NB_ESPECES) { // son numéro à l'Échodex, en haut
        int n = adverse.echo->espece + 1;
        rectangle(77, 4, 86, 15, ENCRE);
        rectangle(78, 5, 84, 13, ORANGE);
        ecrit_au_centre(120, 5, formate("Échodex  %d%d%d", n / 100, n / 10 % 10, n % 10), BLANC);
    }
    fondu_vers(0);
    dit(ESPECES[adverse.echo->espece].description);
    dit(place == 1   ? "Il rejoint ton équipe."
        : place == 2 ? "Équipe complète : il t'attend au Refuge, à la Halte."
                     : "Le Refuge est plein... Il repart en agitant la patte.");
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
}

static void verifie_evolutions(void) {
    if (en_tour.actif) return;
    for (int i = 0; i < partie.nb_equipe; i++) {
        Echo *m = &partie.equipe[i];
        if (!m->pv || !ESPECES[m->espece].evolue_a || m->niveau < ESPECES[m->espece].evolue_a) continue;
        fondu = 0;
        evolue(m);
        fondu = 16;
    }
}

// Un combat entier, contre un dresseur (t) ou un Écho sauvage. Rend PERDU, GAGNE, FUITE, ACCORDE ou EN_PAIX.
static int combat(const Dresseur *t, Echo *sauvage) {
    dresseur = t;
    en_combat = 1;
    memset(ont_combattu, 0, 6);
    tours_passes = 0;
    memset(&duel_, 0, sizeof duel_);
    memset(&parole, 0, sizeof parole);
    duel_.resultat = EN_COURS;
    prepare_ennemis(sauvage);
    ouvre_combat();
    lecons_du_debut();
    while (duel_.resultat == EN_COURS) {
        if (capture_forcee())
            duel_.resultat = ACCORDE;
        else
            joue_tour();
    }
    int r = duel_.resultat;
    if (r == GAGNE) annonce_victoire();
    if (r == EN_PAIX) {
        partage_xp();
        redessine_combat();
    }
    if (r == PERDU) {
        redessine_combat();
        message("Toute ton équipe est épuisée...");
    }
    if (!en_tour.actif) {
        note_combat(r);
        promesse_combat(r);
    }
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
    oublie_temps();
    if (r == ACCORDE) accueille_nouveau();
    if (r == GAGNE || r == ACCORDE || r == EN_PAIX) verifie_evolutions();
    en_combat = 0;
    if (!en_tour.actif) a_verifier = 1;
    return r;
}
