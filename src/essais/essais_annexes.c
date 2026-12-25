// Essais de tout ce que l'histoire ne traverse pas. Compilé avec -DANNEXES.

#ifdef ANNEXES
// Tout ce que l'histoire principale ne traverse pas. tstat[14] : étapes réussies (bits), tstat[15] : numéro de l'étape en cours.
u8 t_choix;          // réponse forcée à toutes les questions, plus un
u8 t_catch, t_parle; // t_parle : 1 le robot comprend les Échos, 2 il se trompe toujours

static int presse(const u16 *k) {
    t_scr = k;
    t_wait = 0;
    return 1;
}

// La médaille i est-elle méritée, à cet instant ?
static int meritee(int i) {
    return medaille_meritee(i, compte_bits(partie.accordes, NB_ESPECES), compte_bits(partie.iris, NB_ESPECES));
}

static void partie_riche(void) {
    memset(&partie, 0, sizeof partie);
    memcpy(partie.nom, "TEST", 5);
    partie.difficulte = 1;
    for (int f = 1; f < FL_LG_T; f++) leve(f);
    partie.drapeau[FL_FIN3 >> 3] &= ~(1 << (FL_FIN3 & 7));
    leve(FL_TUTO1);
    leve(FL_TUTO2);
    leve(FL_TUTO3);
    partie.chapitre = NB_CHAPITRES;
    for (int i = 0; i < 6; i++) {
        Echo m = nouvel_echo(i * 20 + 5, 100);
        m.talent = 31;
        m.pv = pv_max(&m);
        partie.equipe[i] = m;
    }
    partie.nb_equipe = 6;
    memset(partie.visitees, 255, 16);
    partie.lumens = 9000;
}

static int va_voir(void (*fn)(void), int mon) {
    for (int m = 0; m < NB_CARTES; m++)
        for (int i = 0; i < CARTES[m].nb_personnages; i++)
            if (CARTES[m].personnages[i].action == fn &&
                (mon < 0 || CARTES[m].personnages[i].apparence == 100 + mon)) {
                charge_carte(m, CARTES[m].personnages[i].x, CARTES[m].personnages[i].y + 1, 1);
                personnage_actif = i + 2;
                fondu = 0;
                return 1;
            }
    return 0;
}

// Une ascension sans les écrans de départ. Rend le nombre d'étages passés.
static int essai_ascension(int robot, int jusque) {
    static const u8 P[3] = {0, 1, 2};
    tour_robot = robot;
    tour_robot_max = jusque;
    commence_ascension(P);
    int n = monte_la_tour();
    finit_ascension();
    tour_robot = 0;
    return n;
}

// L'équipe de l'essai : correcte (trois formes adultes d'humeurs différentes), ou optimisée.
static void equipe_de_tour(int optimisee) {
    memset(partie.equipe, 0, sizeof partie.equipe);
    partie.nb_equipe = 3;
    for (int i = 0; i < 3; i++) {
        int sp;
        if (optimisee) {
            static const u8 S[3] = {SP_AXIARQUE, SP_KALLIGRAKEN, SP_MONTAGRAVE};
            sp = S[i];
        } else {
            int double_;
            do {
                sp = tire_espece(TH_EQUILIBRE, 0, 50);
                double_ = 0;
                for (int j = 0; j < i; j++) double_ |= ESPECES[partie.equipe[j].espece].type == ESPECES[sp].type;
            } while (double_);
        }
        Echo *m = &partie.equipe[i];
        *m = nouvel_echo(sp, 50);
        if (optimisee) {
            static const u8 O[3] = {IT_MOUSSE, IT_HARMONICA, IT_ECHARPE};
            m->talent = 31;
            m->porte = O[i] + 1;
        }
        m->pv = pv_max(m);
    }
}

#ifdef TOUR_EQUILIBRE
// Vingt ascensions de chaque : bilan[136..155] équipe correcte et choix au hasard, [156..175] optimisée.
static void essai_equilibre(void) {
    for (int k = 0; k < 40; k++) {
        memset(&partie, 0, sizeof partie);
        partie.difficulte = 1;
        partie.options = OPT_FAST | OPT_NOANIM;
        leve(FL_TUTO1);
        leve(FL_TUTO2);
        leve(FL_TUTO3);
        charge_carte(MAP_SANSFIN, 7, 6, 1);
        for (int i = 0; i < k * 7; i++) hasard(2);
        equipe_de_tour(k >= 20);
        bilan[136 + k] = essai_ascension(k >= 20 ? 2 : 1, 999);
        bilan[15] = bilan[2] = k + 1; // une ligne de suivi par ascension
    }
    bilan[10] = 0xF1F1F1F1;
    for (;;) image_suivante();
}
#endif

static void essais_annexes(void) {
#ifdef TOUR_EQUILIBRE
    essai_equilibre();
#endif
    u32 ok = 0;
    int n = 0;
#define STEP(k, c)              \
    do {                        \
        if (c) ok |= 1u << (k); \
        bilan[14] = ok;         \
        bilan[15] = (k) + 1;    \
    } while (0)
    int t;
    static const u16 K6[] = {T_A, T_A, T_B, 0};
#ifndef MOITIE2
    static const u8 L[] = {SP_AUBOLE, SP_TEMPTRICE, SP_RACINELLE, SP_LOGOSAURE, SP_OMBLANC, SP_MNMORIA};
    partie_riche();
    t_catch = 1;
    for (int i = 0; i < 6; i++)
        if (va_voir(ev_legend, L[i])) {
            int h = carte->personnages[personnage_actif - 2].cache_si;
            ev_legend();
            if (drapeau(h) && partie.accordes[L[i] >> 3] >> (L[i] & 7) & 1 &&
                !entites[personnage_actif].actif)
                n++;
        }
    STEP(0, n == 6 && partie.nb_refuge == 6);
    va_voir(ev_verilumine, -1);
    ev_verilumine();
    STEP(1, drapeau(FL_VERI));
    t_catch = 0;
    partie_riche();
    va_voir(ev_legend, SP_RACINELLE);
    ev_legend();
    STEP(2, !drapeau(FL_LG_R) && entites[personnage_actif].actif); // battu sans être accordé : il reste
    n = 0;
    for (int e = 1; e < 3; e++) {
        partie_riche();
        partie.sort_miroir = e;
        va_voir(ev_miroir_ami, -1);
        ev_miroir_ami();
        n += drapeau(FL_LG_M) && partie.nb_refuge == 1;
    }
    STEP(3, n == 2);
    partie_riche();
    partie.nb_refuge = PLACES_REFUGE;
    va_voir(ev_miroir_ami, -1);
    ev_miroir_ami();
    STEP(4, !drapeau(FL_LG_M) && partie.nb_refuge == PLACES_REFUGE); // Refuge plein : rien n'est perdu
    partie_riche();
    va_voir(ev_colombe, -1);
    memset(partie.accordes, 0, 32);
    n = 0;
    static const u8 N[] = {30, 60, 100, 161};
    for (int i = 0; i < 4; i++) {
        for (int k = 0; k < N[i]; k++) partie.accordes[k >> 3] |= 1 << (k & 7);
        ev_colombe();
        n += drapeau(FL_DX1 + i);
    }
    STEP(5, n == 4 && partie.objets[IT_DIAPOR] == 3 && partie.objets[IT_INFUS] == 3);
    static const u16 K1[] = {T_A, T_B, 0}, K2[] = {T_A, T_A, T_B, 0}, K3[] = {T_B, 0}, K4[] = {T_A, T_B, 0},
                     K5[] = {T_START, T_A, T_A, T_A, T_B, 0};
    partie_riche();
    partie.equipe[2].pv = 1;
    partie.objets[IT_INFUS] = 1;
    presse(K1);
    menu_sac(0, &t);
    STEP(6, partie.equipe[2].pv == pv_max(&partie.equipe[2]) && !partie.objets[IT_INFUS]);
    partie_riche();
    partie.objets[IT_ENCENS] = 2;
    presse(K1);
    menu_sac(0, &t);
    STEP(7, partie.encens == 200 && partie.objets[IT_ENCENS] == 1);
    partie_riche();
    partie.equipe[0].pv = 1;
    partie.objets[IT_SBAUME] = 1;
    presse(K2);
    menu_sac(0, &t);
    STEP(8, partie.equipe[0].pv == 201);
    partie_riche();
    partie.equipe[0].pv = 0;
    partie.objets[IT_SOUVENIR] = 1;
    presse(K2);
    menu_sac(0, &t);
    STEP(9, partie.equipe[0].pv == pv_max(&partie.equipe[0]) / 2);
    { // livre, éclat, page, thé : chacun sert une fois, et refuse quand il n'a rien à faire
        partie_riche();
        fondu = 0;
        Echo *m = &partie.equipe[0];
        *m = nouvel_echo(0, 5);
        int k = CAPACITE_LIVRE[2], a = 0;
        a += fait_grandir(m, IT_LIVRE + 2) && !fait_grandir(m, IT_LIVRE + 2);
        for (int i = 0; i < 4; i++) a += m->capacites[i] == k;
        a += !fait_grandir(m, IT_ECLAT) && m->espece == 0;
        a += fait_grandir(m, IT_PAGE) && m->niveau == 6;
        a += fait_grandir(m, IT_ECLAT) && m->espece == 1 && !fondu;
        m->talent = 30;
        a += fait_grandir(m, IT_THE) && m->talent == 31 && !fait_grandir(m, IT_THE);
        nombre_de(IT_FIL) = 1;
        a += nombre_de(IT_FIL) == 1 && partie.objets_suite[IT_FIL - 16] == 1;
        if (a != 7) bilan[60] = 0xBAD0 | a, ok = 0;
        STEP(9, a == 7 && ok);
    }
    { // Grelot d'écoute : la moitié de l'expérience sans combattre, rien pour les autres
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        fondu = 0;
        for (int i = 0; i < 3; i++) partie.equipe[i] = nouvel_echo(i * 3, i ? 20 : 60);
        nombre_de(IT_GRELOT) = 0;
        partie.equipe[1].porte = IT_GRELOT + 1;
        Echo w = nouvel_echo(9, 5);
        combat(0, &w);
        int a = partie.equipe[0].xp > 0 && partie.equipe[1].xp == partie.equipe[0].xp / 2 && !partie.equipe[2].xp;
        reprend_objet(&partie.equipe[1]);
        a += nombre_de(IT_GRELOT) == 1 && !partie.equipe[1].porte;
        if (a != 2) bilan[60] = 0xBAD10 | a, ok = 0;
    }
    { // sauvegarde 8 : les Échos nés d'un mot d'avant sont repoussés après les espèces ajoutées
        partie_riche();
        int a = 0;
        partie.nb_refuge = 1;
        partie.equipe[0] = partie.refuge[0] = nouvel_echo(9, 5);
        partie.equipe[0].espece = partie.refuge[0].espece = 163;
        memcpy(partie.equipe[0].mot, "Lune", 5);
        memcpy(partie.refuge[0].mot, "Lune", 5);
        memset(partie.accordes, 0, 32);
        partie.accordes[163 >> 3] |= 1 << (163 & 7);
        partie.record_tour = 7;
        partie.magie = VERSION(7); // une partie de version 7 : plus courte
        partie.controle = somme(&partie, TAILLE_V7);
        ecrit_sauvegarde(&partie, sizeof partie);
        memset(&partie, 0, sizeof partie);
        a |= (!charge_partie() || partie.record_tour) << 0;
        a |= (partie.equipe[0].espece != NB_ESPECES + 2 || !commence_par("Lune", partie.equipe[0].mot, 5)) << 1;
        a |= (partie.refuge[0].espece != NB_ESPECES + 2 || !commence_par("Lune", partie.refuge[0].mot, 5)) << 2;
        int b = NB_ESPECES + 2;
        a |= (partie.accordes[163 >> 3] >> (163 & 7) & 1 || !(partie.accordes[b >> 3] >> (b & 7) & 1)) << 3;
        partie.equipe[1] = nouvel_echo(163, 5); // en version 8, 163 est une vraie espèce : on n'y touche pas
        partie.nb_equipe = 2;
        partie.record_tour = 7;
        sauvegarde();
        memset(&partie, 0, sizeof partie);
        a |= (!charge_partie() || partie.equipe[1].espece != 163 || partie.equipe[0].espece != NB_ESPECES + 2 ||
              partie.record_tour != 7)
             << 4;
        if (a) bilan[12] = 0x800000 | a, ok = 0; // un bit par contrôle : l'essai s'arrête là
    }
    { // le temps qu'il fait en combat
        partie_riche();
        int a = 0;
        static const u16 OU[][3] = {{MAP_MAISON, 0, CALME},   {MAP_GROTTE, 0, CALME},   {MAP_TOUR1, 900, CALME},
                                    {MAP_SENTIER, 900, ETOILES}, {MAP_CRETE, 0, NEIGE}, {MAP_DUNES, 0, SABLE},
                                    {MAP_MARAIS, 0, BRUME},   {MAP_MARAIS, 250, PLUIE}, {MAP_BRAISES, 0, SOLEIL},
                                    {MAP_BRAISES, 900, CALME}};
        partie.sommeil = 0;
        for (int i = 0; i < (int)(sizeof OU / sizeof *OU); i++) {
            partie.temps = OU[i][1];
            charge_carte(OU[i][0], 5, 5, 0);
            a |= (temps_du_monde() != OU[i][2]) << 0;
        }
        for (int t = SOLEIL; t < NB_TEMPS; t++) { // +20 %, -15 % en face, rien ailleurs
            ciel_combat.temps = t;
            int h = TEMPS[t].aime;
            a |= (force_du_temps(h) != 120 || force_du_temps((h + 3) % 6) != 85) << 1;
            a |= (force_du_temps((h + 1) % 6) != 100 || force_du_temps(6) != 100 || temps_de(h) != t) << 2;
        }
        oublie_temps();
        a |= (force_du_temps(2) != 100 || chances_critique(16) != 16) << 3;
        Echo *m = &partie.equipe[0], w = nouvel_echo(9, 50);
        *m = nouvel_echo(0, 50); // Raison : le temps appelé sera le ciel étoilé
        dresseur = 0;
        en_combat = 1;
        partie.temps = 250;
        charge_carte(MAP_MARAIS, 5, 5, 0);
        charge_combat();
        entre_en_scene(&allie, m, 1);
        entre_en_scene(&adverse, &w, 0);
        commence_temps(); // il pleut
        nombre_de(IT_GIROUETTE) = 1;
        a |= (empechement(IT_GIROUETTE, 1) != 0 || !empechement(IT_GIROUETTE, 0)) << 4;
        static const u16 SAC_[] = {T_A, 0};
        memset(partie.objets, 0, sizeof partie.objets); // elle est seule dans le sac
        memset(partie.objets_suite, 0, sizeof partie.objets_suite);
        memset(partie.objets_plus, 0, sizeof partie.objets_plus);
        nombre_de(IT_GIROUETTE) = 1;
        presse(SAC_);
        a |= (ouvre_sac() != SAC || nombre_de(IT_GIROUETTE)) << 5;
        a |= (ciel_combat.temps != ETOILES || !empechement(IT_GIROUETTE, 1)) << 6;
        int n = 0;
        while (!passe_temps() && n < 20) n++;
        a |= (n != TOURS_APPELES || ciel_combat.temps != PLUIE) << 7; // le tour de l'appel, puis cinq
        for (n = 0; n < 20; n++) a |= passe_temps() << 8;                // celui du monde ne finit pas
        m->pv = pv_max(m);
        w.pv = pv_max(&w);
        allie.usure = adverse.usure = 1; // sous la pluie, l'usure ne ronge pas
        fin_de_tour();
        a |= (m->pv != pv_max(m) || w.pv != pv_max(&w)) << 9;
        allie.usure = adverse.usure = 0;
        ciel_combat.temps = NEIGE; // un point de Souffle en moins un tour sur deux
        allie.souffle = 2;
        tours_passes = 0;
        fin_de_tour();
        a |= (allie.souffle != 5) << 10;
        tours_passes = 1;
        fin_de_tour();
        a |= (allie.souffle != 7) << 11;
        int k = 0; // le même coup, au même hasard : plus fort sous son temps
        while (!CAPACITES[k].puissance || CAPACITES[k].type != 0 || CAPACITES[k].precision < 100) k++;
        int dm[2];
        for (int i = 0; i < 2; i++) {
            oublie_temps();
            if (i) ciel_combat.temps = ETOILES;
            entre_en_scene(&allie, m, 1);
            w.pv = pv_max(&w);
            entre_en_scene(&adverse, &w, 0);
            graine = 12345;
            attaque(&allie, &adverse, k);
            dm[i] = pv_max(&w) - w.pv;
        }
        a |= (dm[1] <= dm[0]) << 12;
        oublie_temps();
        tours_passes = 0;
        en_combat = 0;
        if (a) bilan[12] = 0x800000 | a, ok = 0;
    }
    { // l'Échodex : filtres vides, les deux bouts de la liste, la fiche, et le retour au monde
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        fondu = 0;
        memset(partie.vus, 0, 32);
        memset(partie.accordes, 0, 32);
        ex_filtre = F_TOUS;
        ex_voulu = 0;
        int a = 0;
        // rien de vu : on recule sur un filtre vide, on y appuie partout, puis on revient à « Tous »
        static const u16 VIDE_[] = {T_L, T_A, T_HAUT, T_BAS, T_DROITE, T_GAUCHE, T_L, T_A, T_R, T_R, T_B, 0};
        presse(VIDE_);
        menu_echodex();
        a |= (ex_filtre != F_TOUS || ex_voulu != 0) << 0;
        static const u16 HAUT_[] = {T_HAUT, T_B, 0}, BAS_[] = {T_BAS, T_B, 0}, GAUCHE_[] = {T_GAUCHE, T_B, 0},
                         DROITE_[] = {T_HAUT, T_DROITE, T_B, 0};
        presse(HAUT_);
        menu_echodex();
        a |= (ex_voulu != NB_ESPECES - 1) << 1;
        presse(BAS_);
        menu_echodex();
        a |= (ex_voulu != 0) << 2;
        presse(GAUCHE_);
        menu_echodex();
        a |= (ex_voulu != 0) << 3;
        presse(DROITE_);
        menu_echodex();
        a |= (ex_voulu != NB_ESPECES - 1) << 4;
        // la fiche passe d'un Écho vu au suivant, en sautant les inconnus ; toutes les pages, accordé ou non
        note_vu(0, 1);
        note_vu(5, 0);
        ex_voulu = 0;
        static const u16 FICHE_[] = {T_A,      T_A,      T_DROITE, T_A,      T_DROITE, T_DROITE, T_DROITE,
                                     T_A,      T_DROITE, T_BAS,    T_DROITE, T_DROITE, T_DROITE, T_DROITE,
                                     T_DROITE, T_B,      T_B,      0};
        presse(FICHE_);
        menu_echodex();
        a |= (ex_voulu != 5) << 5;
        for (int i = 0; i < NB_SPRITES; i++) a |= sprites[i].actif << 6;
        recharge_monde();
        dessine_monde();
        a |= (menu_ouvert != 0) << 7;
        if (a) bilan[60] = 0xECD000 | a, bilan[12] = 0xECD000 | a, ok = 0;
    }
    { // la vente au Marché, et ce que portent les adversaires : un bit par contrôle
        partie_riche();
        int a = 0;
        for (int r = -10; r <= 10; r++) // acheter puis revendre ne rapporte jamais, quelle que soit la réputation
            for (int i = 0; i < NB_OBJETS; i++) {
                partie.reputation = r;
                a |= (2 * prix_de_reprise(i) > prix_de(i) || 2 * prix_de_reprise(i) > OBJETS[i].prix) << 0;
            }
        partie.reputation = 0;
        memset(partie.objets, 0, 16);
        memset(partie.objets_suite, 0, 14);
        memset(partie.objets_plus, 0, 64);
        a |= (vend(IT_BAUME) || partie.lumens != 9000 || nombre_de(IT_BAUME)) << 1; // impossible à zéro
        int g = prix_de_reprise(IT_BAUME);
        nombre_de(IT_BAUME) = 3;
        a |= (!vend(IT_BAUME) || g != OBJETS[IT_BAUME].prix / 2 || partie.lumens != 9000 + g ||
              nombre_de(IT_BAUME) != 2)
             << 2;
        partie.lumens = 60001 - g; // le plafond : on ne vend pas ce qui le passerait
        a |= (vend(IT_BAUME) || nombre_de(IT_BAUME) != 2) << 3;
        partie.lumens = 60000 - g;
        a |= (!vend(IT_BAUME) || partie.lumens != 60000 || nombre_de(IT_BAUME) != 1) << 4;
        static const u16 VENTE[] = {T_SELECT, T_A, T_B, 0};
        partie.lumens = 100;
        nombre_de(IT_BAUME) = 3;
        presse(VENTE); // un appui, un objet
        menu_marche();
        a |= (partie.lumens != 100 + g || nombre_de(IT_BAUME) != 2) << 5;
        // un objet de valeur : « Non » d'abord, puis « Oui » ; L ne fait rien, il laisse la question s'écrire
#define ATTENTE T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L, T_L
        static const u16 NON[] = {T_SELECT, T_A, ATTENTE, T_A, ATTENTE, T_B, 0},
                         OUI[] = {T_SELECT, T_A, ATTENTE, T_HAUT, T_A, ATTENTE, T_B, 0};
        nombre_de(IT_BAUME) = 0;
        nombre_de(IT_EMBLEME) = 1;
        partie.lumens = 100;
        presse(NON);
        menu_marche();
        a |= (partie.lumens != 100 || nombre_de(IT_EMBLEME) != 1) << 6;
        presse(OUI);
        menu_marche();
        a |= (partie.lumens != 100 + OBJETS[IT_EMBLEME].prix / 2 || nombre_de(IT_EMBLEME)) << 7;
        static const u16 VIDE[] = {T_SELECT, T_A, T_HAUT, T_BAS, T_A, T_B, 0};
        partie.lumens = 100;
        presse(VIDE); // rien à vendre : rien ne se passe
        menu_marche();
        a |= (partie.lumens != 100) << 8;

        for (int d = 0; d < 4; d++) { // Balade : aucun ; Aventure : le dernier ; Défi : deux ; Tempête : tous
            partie.difficulte = d;
            dresseur = &DRESSEURS[TR_VERANE];
            memset(&duel_, 0, sizeof duel_);
            prepare_ennemis(0);
            for (int i = 0; i < dresseur->n; i++)
                a |= (!duel_.ennemis[i].porte != (i < dresseur->n - (d < 3 ? d : dresseur->n))) << 9;
            if (d) a |= (!porte(&duel_.ennemis[dresseur->n - 1], IT_BONNET)) << 10;
        }
        partie.difficulte = 3;
        for (int f = 0; f < 2; f++) { // avant et après la fin de l'acte I
            if (!f) partie.drapeau[FL_FIN >> 3] &= ~(1 << (FL_FIN & 7));
            else leve(FL_FIN);
            for (int t = 0; t < (int)(sizeof DRESSEURS / sizeof *DRESSEURS); t++) {
                dresseur = &DRESSEURS[t];
                memset(&duel_, 0, sizeof duel_);
                prepare_ennemis(0);
                for (int i = 0; i < dresseur->n; i++) {
                    Echo *e = &duel_.ennemis[i];
                    a |= (porte(e, IT_GRELOT) || porte(e, IT_CAHIER) || porte(e, IT_TIRELIRE)) << 11;
                    a |= (!f && porte(e, IT_RUBAN)) << 12;
                    if (t == TR_ISIDORE || t == TR_NOE1) a |= (e->porte != 0) << 13;
                }
                if (t == TR_CLAUDE) a |= (porte(&duel_.ennemis[dresseur->n - 1], IT_RUBAN) != f) << 14;
                if (t == TR_MIROIR) a |= (!porte(&duel_.ennemis[0], IT_ECHARPE)) << 15;
            }
        }
        dresseur = &DRESSEURS[TR_VERANE];
        Echo w = nouvel_echo(9, 5); // le bonnet arrête aussi la boîte à bruit
        w.porte = IT_BONNET + 1;
        entre_en_scene(&adverse, &w, 0);
        a |= (!empechement(IT_BRUIT, 1)) << 16;
        partie_riche(); // après un duel contre des adversaires équipés, rien de plus dans le sac ni sur l'équipe
        partie.difficulte = 3;
        charge_carte(MAP_PORT, 18, 8, 0);
        fondu = 0;
        int avant = 0, apres = 0;
        for (int i = 0; i < NB_OBJETS; i++) avant += nombre_de(i);
        a |= (combat(&DRESSEURS[TR_VERANE], 0) != GAGNE) << 17;
        for (int i = 0; i < NB_OBJETS; i++) apres += nombre_de(i);
        for (int i = 0; i < 6; i++) apres += partie.equipe[i].porte;
        a |= (apres != avant) << 18;
        dresseur = 0;
        if (a) bilan[12] = 0x80000000u | a, ok = 0;
    }
    { // la pêche : l'eau reconnue, les tables, le geste dans tous ses dénouements, le pêcheur et la médaille
        partie_riche();
        int a = 0;
        for (int m = 0; m < NB_CARTES; m++) { // de l'eau dans les quatorze coins, et nulle part ailleurs
            if (m >= MAP_SANCT0 && m <= MAP_SANCT5) continue; // celle des sanctuaires n'a pas de poisson
            charge_carte(m, 1, 1, 0);
            int bord = 0, eau = 0;
            for (int y = 0; y < carte->h; y++)
                for (int x = 0; x < carte->w; x++) {
                    if (!(type_de_case(x, y) & 8)) continue;
                    eau++;
                    for (int d = 0; d < 4; d++) bord |= !(type_de_case(x - DX[d], y - DY[d]) & 1);
                }
            a |= (coin_de(m) ? !bord : !!eau) << 0;
        }
        for (int sp = SP_EAUX; sp < SP_LEGENDE; sp++) { // chaque famille se pêche, les deux rares en deux coins
            a |= (!ou_pecher(sp)) << 1;
            if (ESPECES[sp - 1].evolue_a) continue;
            int n = 0;
            for (int i = 0; i < NB_COINS; i++)
                for (int k = 0; k < 4; k++) n += COINS[i].p[k].sp == sp && COINS[i].p[k].poids;
            a |= (sp == SP_TORTENDRE || sp == SP_BROCHAOS ? n != 2 : n < 3) << 2;
        }
        a |= (!!ou_pecher(0)) << 1;
        for (int i = 0; i < NB_COINS; i++) // à chaque heure, seulement ce qui doit mordre
            for (int h = 0; h < 1200; h += 100) {
                partie.temps = h;
                charge_carte(COINS[i].carte, 1, 1, 0);
                for (int q = 0; q < 60; q++) {
                    int sp = tire_prise(&COINS[i]), ok_ = sp < 0;
                    for (int k = 0; k < 4; k++) ok_ |= COINS[i].p[k].sp == sp && poids_prise(&COINS[i].p[k]);
                    a |= !ok_ << 3;
                }
                a |= (poids_prise(&COINS[i].p[0]) == 0) << 4;
            }
        partie.temps = 100;
        charge_carte(MAP_PORT, 20, 10, 3);
        fondu = 0;
        a |= (poids_prise(&COINS[1].p[1]) != 0 || type_de_case(21, 10) != 9 || type_de_case(19, 10) & 8) << 4;
        partie.temps = 850;
        a |= (!poids_prise(&COINS[1].p[1])) << 4;
        partie.temps = 100;
        static const u8 ISSUES[6] = {P_TOT, P_TARD, P_PRIS, P_CASSE, P_PARTI, P_ABANDON};
        static const u8 QUI[3] = {SP_CLAPOTIN, SP_SILUROT, SP_BROCHAOS};
        for (int k = 0; k < 8; k++) { // trop tôt, trop tard, ferré, casse, filé, abandon ; puis les plus coriaces
            t_peche = k < 6 ? k + 1 : 3;
            int sp = QUI[k < 6 ? 0 : k - 5], r = joue_ligne(sp);
            a |= (r != ISSUES[t_peche - 1]) << 5;
            for (int i = 1; i < 8; i++) a |= sprites[i].actif << 6;
            if (t_peche == 3) a |= (ligne.duree < 240 || ligne.duree > 540) << 7; // de 4 à 9 secondes
            bilan[62] = bilan[62] * 1000 + ligne.duree;
        }
        t_peche = 0;
        combat_des_eaux(coin_de(MAP_PORT), SP_CLAPOTIN);
        a |= (partie.peches != 1 || !(partie.vus[SP_CLAPOTIN >> 3] >> (SP_CLAPOTIN & 7) & 1)) << 8;
        for (int i = 1; i < 8; i++) a |= sprites[i].actif << 6;
        t_choix = 1;
        pecher(); // sans canne : une phrase, et c'est tout
        a |= (partie.peches != 1) << 9;
        va_voir(ev_pecheur, -1);
        ev_pecheur();
        a |= (partie.canne != 1) << 9;
        ev_pecheur(); // reparlé : un conseil
        a |= (partie.canne != 1 || !partie.prises[0]) << 9;
        t_choix = 0;
        memset(partie.accordes, 0, 32);
        a |= meritee(36) << 10;
        for (int sp = SP_EAUX; sp < SP_LEGENDE; sp++) partie.accordes[sp >> 3] |= 1 << (sp & 7);
        a |= !meritee(36) << 10;
        if (a) bilan[12] = 0x600000 | a, ok = 0; // un bit par contrôle : l'essai s'arrête là
    }
    { // la Tour sans fin : l'équipe rendue telle quelle, rien ne bouge en bas, récompenses une seule fois
        static Partie avant;
        int a = 0;
        partie_riche();
        partie.options |= OPT_FAST | OPT_NOANIM;
        partie.record_tour = 0;
        partie.promesse[P_REPOS] = PROMISE;
        partie.promesse[P_FUIR] = PROMISE;
        partie.annonce = 1;
        partie.annonce_but = 9;
        partie.equipe[0].au_repos = 1;
        partie.equipe[1].xp = 123;
        partie.equipe[2].pv = 0;
        memset(partie.vus, 0, 32);
        charge_carte(MAP_SANSFIN, 7, 6, 1);
        fondu = 0;
#define RIEN_NE_BOUGE(bit)                        \
    do {                                          \
        avant.temps = partie.temps;               \
        avant.record_tour = partie.record_tour;   \
        avant.tours_montees = partie.tours_montees; \
        const u8 *x = (const u8 *)&avant, *y = (const u8 *)&partie; \
        for (u32 i = 0; i < sizeof partie; i++)   \
            if (x[i] != y[i]) a |= 1 << (bit);    \
    } while (0)
        // au départ : trois copies au niveau 50, pleines de PV, et le Sac fermé
        static const u8 P[3] = {2, 1, 0};
        avant = partie;
        commence_ascension(P);
        for (int i = 0; i < 3; i++)
            a |= (partie.equipe[i].niveau != 50 || partie.equipe[i].pv != pv_max(&partie.equipe[i]) ||
                  partie.equipe[i].espece != avant.equipe[2 - i].espece || partie.nb_equipe != 3)
                 << 0;
        en_combat = 1;
        charge_combat();
        a |= (ouvre_sac() != RIEN) << 1;
        en_combat = 0;
        partie.magie = 1; // aucune sauvegarde automatique pendant l'ascension
        partie.lumens = 1;
        sauvegarde_auto();
        a |= (charge_partie() && partie.lumens == 1 && partie.nb_equipe == 3) << 2;
        partie = avant;
        finit_ascension();
        partie = avant;
        // victoires, puis redescente au premier palier
        partie_riche();
        partie.options |= OPT_FAST | OPT_NOANIM;
        partie.record_tour = 0;
        partie.promesse[P_REPOS] = partie.promesse[P_FUIR] = PROMISE;
        partie.annonce = 1;
        partie.annonce_but = 9;
        partie.equipe[0].au_repos = 1;
        partie.equipe[1].xp = 123;
        partie.equipe[2].pv = 0;
        memset(partie.vus, 0, 32);
        for (int i = 0; i < 3; i++) partie.equipe[i] = nouvel_echo(i ? (i > 1 ? SP_MONTAGRAVE : SP_KALLIGRAKEN) : SP_AXIARQUE, 70);
        avant = partie;
        int n = essai_ascension(1, 5);
        a |= (n != 5 || partie.record_tour != 5 || partie.tours_montees != 1) << 3;
        RIEN_NE_BOUGE(4);
        // défaite : trois débutants ; le record reste
        for (int i = 0; i < 3; i++) {
            partie.equipe[i] = nouvel_echo(i * 3, 1);
            partie.equipe[i].talent = 0;
        }
        avant = partie;
        n = essai_ascension(1, 999);
        a |= (n >= 10 || partie.record_tour < 5 || partie.tours_montees != 2) << 5;
        RIEN_NE_BOUGE(6);
        // renoncer au moment de choisir ; puis par la gardienne et le bilan, sans rien gagner de nouveau
        avant = partie;
        static const u16 RENONCE[] = {T_SELECT, T_SELECT, T_B, 0}; // les premières passent pendant le fondu
        presse(RENONCE);
        ascension();
        a |= (en_tour.actif || partie.tours_montees != 2) << 7;
        RIEN_NE_BOUGE(8);
        partie.record_tour = 60;
        avant = partie;
        tour_robot = 1;
        tour_robot_max = 5;
        ascension();
        tour_robot = 0;
        a |= (en_tour.actif || partie.record_tour != 60 || partie.tours_montees != 3) << 9;
        RIEN_NE_BOUGE(10);
        // une récompense par dizaine, la première fois seulement
        memset(partie.objets, 0, 16);
        memset(partie.objets_suite, 0, 14);
        memset(partie.objets_plus, 0, 64);
        recompense_tour(0, 9);
        a |= (nombre_de(IT_MIEL) != 0) << 11;
        recompense_tour(9, 12);
        recompense_tour(12, 19);
        a |= (nombre_de(IT_MIEL) != 1 || nombre_de(IT_PANIER)) << 12;
        recompense_tour(19, 50);
        recompense_tour(50, 90);
        a |= (nombre_de(IT_MIEL) != 1 || nombre_de(IT_PANIER) != 1 || nombre_de(IT_SOUPE) != 1 ||
              nombre_de(IT_VIF) != 1 || nombre_de(IT_THE) != 1)
             << 13;
        partie.record_tour = 29;
        a |= (!meritee(37) || meritee(38)) << 14;
        partie.magie = 1;
        sauvegarde();
        memset(&partie, 0, sizeof partie);
        a |= (!charge_partie() || partie.record_tour != 29 || partie.tours_montees != 3) << 15;
#undef RIEN_NE_BOUGE
        if (a) bilan[12] = 0x900000 | a, ok = 0; // un bit par contrôle : l'essai s'arrête là
    }
    { // les six Premiers Mots : énigmes, passages, sauvegarde, échec sans perte, capture unique
        int a = 0;
#define CHK(k, c)          \
    do {                   \
        bilan[201] = (k);        \
        if (!(c) && !a) a = (k); \
    } while (0)
        static const u16 BON[] = {T_DROITE, T_DROITE, T_A, T_GAUCHE, T_GAUCHE, T_A, T_GAUCHE, T_A,
                                  T_GAUCHE, T_A, T_GAUCHE, T_GAUCHE, T_A, 0};
        static const u16 MAUVAIS[] = {T_A, T_DROITE, T_A, T_DROITE, T_A, T_DROITE, T_A, T_DROITE, T_A, 0};
        partie_riche();
        partie.drapeau[FL_FIN2 >> 3] &= ~(1 << (FL_FIN2 & 7));
        charge_carte(MAP_BIBLI1, 17, 10, 1);
        fondu = 0;
        ev_enigme_raison(); // avant la fin de l'acte II : rien ne commence
        CHK(1, !partie.legende_etat[M_RAISON] && !mot_pret(M_CHAOS) && mot_pret(M_VERBE));
        leve(FL_FIN2);
        presse(MAUVAIS);
        CHK(2, range_les_mots() == 0);
        presse(BON);
        CHK(3, range_les_mots() == 1);
        t_scr = 0;
        for (int h = 0; h < 6; h++) { // l'arche n'est là qu'une fois l'énigme résolue
            static const u8 CARTE[6] = {MAP_BIBLI1, MAP_DUNES, MAP_MARAIS, MAP_GROTTE, MAP_SOINDRE, MAP_PORT};
            charge_carte(CARTE[h], 4, 4, 0);
            int i = 0;
            while (i < carte->nb_personnages && carte->personnages[i].action != ENIGMES[h]) i++;
            CHK(4, i < carte->nb_personnages && entites[i + 2].apparence != LK_ARCHE);
            partie.legende_etat[h] = 2;
            actualise_personnages();
            CHK(5, entites[i + 2].apparence == LK_ARCHE);
            partie.legende_etat[h] = 0;
        }
        { // la toupie : lui obéir ne donne rien, la contrarier trois tours l'arrête
            static const s8 X[8] = {-1, 0, 1, 1, 1, 0, -1, -1}, Y[8] = {-1, -1, -1, 0, 1, 1, 1, 0};
            charge_carte(MAP_DUNES, 19, 7, 1);
            fondu = 0;
            int c = 0;
#define MARCHE(s)                                  \
    do {                                           \
        c = (c + 8 + (s)) % 8;                     \
        HEROS.x = 19 + X[c];                       \
        HEROS.y = 6 + Y[c];                        \
        premiers_mots_pas();                       \
    } while (0)
            MARCHE(0);
            for (int k = 0; k < 24; k++) MARCHE(1);
            CHK(6, !partie.legende_pas[M_CHAOS]);
            for (int k = 0; k < 8; k++) MARCHE(-1);
            CHK(7, partie.legende_pas[M_CHAOS] == 1);
            MARCHE(-1); // il n'a pas changé de sens : tout est perdu
            CHK(8, !partie.legende_pas[M_CHAOS]);
            for (int t = 0; t < 3; t++)
                for (int k = 0; k < 8; k++) MARCHE(t & 1 ? 1 : -1);
            CHK(9, partie.legende_pas[M_CHAOS] == 3);
            ev_enigme_chaos();
            CHK(10, partie.legende_etat[M_CHAOS] == 2);
#undef MARCHE
        }
        partie.temps = 800;
        partie.sommeil = 0;
        charge_carte(MAP_MARAIS, 24, 16, 1);
        fondu = 0;
        t_choix = 1; // « Oui »
        t_mots = 2;
        ev_enigme_reve();
        CHK(11, partie.legende_etat[M_REVE] == 1 && !fait_nuit()); // mauvaise réponse : réveil au jour
        t_mots = 1;
        ev_enigme_reve();
        CHK(12, partie.legende_etat[M_REVE] == 2);
        t_choix = 0;
        charge_carte(MAP_GROTTE, 4, 3, 1);
        fondu = 0;
        t_mots = 2; // on remue : rien ne vient
        for (int k = 0; k < UN_FIL * 4; k++) {
            silence_attend();
            image_suivante();
        }
        CHK(13, !silence && partie.legende_etat[M_SILENCE] < 2 && !se_taire());
        t_mots = 1;
        for (int k = 0; k < UN_FIL * 3 + 4 && partie.legende_etat[M_SILENCE] < 2; k++) {
            silence_attend();
            image_suivante();
        }
        CHK(14, partie.legende_etat[M_SILENCE] == 2);
        charge_carte(MAP_SOINDRE, 20, 6, 1);
        fondu = 0;
        partie.equipe[0].souvenirs = 0;
        ev_enigme_coeur();
        CHK(15, partie.legende_etat[M_COEUR] == 1);
        partie.equipe[0].souvenirs = 1 << S_NEIGE;
        partie.equipe[0].lieu = MAP_PORT + 1;
        t_mots = 2;
        ev_enigme_coeur();
        t_mots = 1;
        ev_enigme_coeur(); // tout de suite : le foyer ne répond pas
        CHK(16, partie.legende_etat[M_COEUR] == 1);
        partie.pas += 64;
        ev_enigme_coeur();
        CHK(17, partie.legende_etat[M_COEUR] == 2);
        t_mots = 0;
        {
            static const u16 C0[] = {T_HAUT, T_BAS, T_DROITE, T_GAUCHE, 0},
                             C1[] = {T_DROITE, T_DROITE, T_GAUCHE, T_HAUT, T_BAS, 0},
                             C2[] = {T_BAS, T_GAUCHE, T_HAUT, T_HAUT, T_DROITE, T_GAUCHE, 0},
                             FAUX[] = {T_HAUT, T_HAUT, 0}, PART[] = {T_B, 0};
            presse(C0);
            CHK(18, rends_le_chant(0) == 1);
            presse(C1);
            CHK(19, rends_le_chant(1) == 1);
            presse(C2);
            CHK(20, rends_le_chant(2) == 1);
            presse(FAUX);
            CHK(21, rends_le_chant(0) == 0);
            presse(PART);
            CHK(22, rends_le_chant(0) == -1);
            t_scr = 0;
            efface_ecran();
            charge_carte(MAP_PORT, 21, 3, 1);
            fondu = 0;
            partie.legende_pas[M_VERBE] = 3; // les trois airs rendus
            ev_enigme_verbe();
            CHK(23, partie.legende_etat[M_VERBE] == 2);
        }
        partie.legende_etat[M_RAISON] = 2;
        partie.legende_pas[M_RAISON] = 0;
        sauvegarde(); // on quitte, on revient
        memset(partie.legende_etat, 0, 6);
        CHK(24, charge_partie());
        for (int h = 0; h < 6; h++) CHK(25, partie.legende_etat[h] == 2);
        for (int h = 0; h < 6; h++) { // chaque arche mène à son sanctuaire, et l'on en revient
            charge_carte(MAP_PORT, 18, 8, 0);
            fondu = 0;
            t_choix = 1;
            entre_sanctuaire(h);
            t_choix = 0;
            CHK(26, partie.carte == MAP_SANCT0 + h && entites[2].actif && entites[2].echo == SP_LEGENDE + h);
            HEROS.x = carte->passages[0].x;
            HEROS.y = carte->passages[0].y;
            franchit();
            CHK(27, partie.carte == MAP_PORT && HEROS.x == 18 && HEROS.y == 8);
        }
        // battu, ou le joueur vaincu : rien n'est perdu
        charge_carte(MAP_SANCT0, 8, 12, 1);
        fondu = 0;
        affronte(0);
        CHK(28, partie.legende_etat[0] == 2 && partie.legende_pas[0] == 1 && !entites[2].actif);
        soigne_tout();
        actualise_personnages();
        CHK(29, !partie.legende_pas[0] && entites[2].actif);
        for (int i = 0; i < 6; i++) {
            partie.equipe[i] = nouvel_echo(9, 2);
            partie.equipe[i].pv = 1;
        }
        affronte(0);
        CHK(30, partie.legende_etat[0] == 2 && !partie.legende_pas[0]);
        // plus de place nulle part : la rencontre n'a pas lieu
        partie_riche();
        for (int h = 0; h < 6; h++) partie.legende_etat[h] = 2;
        partie.nb_refuge = PLACES_REFUGE;
        charge_carte(MAP_SANCT0, 8, 12, 1);
        fondu = 0;
        t_choix = 1;
        ev_premier_mot();
        CHK(31, partie.legende_etat[0] == 2 && partie.nb_refuge == PLACES_REFUGE);
        partie.nb_refuge = 0;
        t_catch = 1;
        for (int h = 0; h < 6; h++) {
            charge_carte(MAP_SANCT0 + h, carte->passages[0].x, carte->passages[0].y - 1, 1);
            fondu = 0;
            CHK(32, !meritee(39));
            ev_premier_mot();
            const Echo *m = &partie.refuge[h];
            CHK(33, partie.legende_etat[h] == 3 && partie.nb_refuge == h + 1 && m->espece == SP_LEGENDE + h);
            CHK(34, m->niveau == 60 + 2 * h && m->talent == 31 && !m->porte);
            CHK(35, entites[2].apparence == LK_STELE && entites[2].echo < 0);
            ev_premier_mot(); // une seule fois
            CHK(36, partie.nb_refuge == h + 1);
        }
        CHK(37, meritee(39));
        t_catch = 0;
        t_choix = 0;
        { // à la main : combien de Diapasons étoilés pour un Premier Mot au quart de ses PV ?
            partie_riche();
            charge_carte(MAP_SANCT0, 8, 12, 1);
            fondu = 0;
            Echo m = premier(0);
            CHK(38, m.porte == IT_EMBLEME + 1);
            dresseur = 0;
            en_combat = 1;
            memset(&parole, 0, sizeof parole);
            entre_en_scene(&adverse, &m, 0);
            entre_en_scene(&allie, &partie.equipe[0], 1);
            charge_combat();
            int essais = 0, reussis = 0;
            m.pv = pv_max(&m) / 4;
            while (reussis < 40 && essais < 600) {
                essais++;
                reussis += capture(IT_DIAPET);
            }
            bilan[200] = essais * 10 / 40; // moyenne, en dixièmes
            CHK(39, essais >= 40 * 5 && essais <= 40 * 12);
            en_combat = 0;
            fondu_vers(16);
            cache_sprites(0, NB_SPRITES);
            efface_ecran();
        }
        partie_riche();
        partie.medailles[0] = 0;
        for (int m = MAP_SANCT0; m <= MAP_SANCT5; m++) partie.visitees[m >> 3] &= ~(1 << (m & 7));
        CHK(40, meritee(16)); // les sanctuaires ne comptent pas parmi les lieux à voir
        if (a) bilan[12] = 0x600000 | a, ok = 0;
#undef CHK
    }
    { // les conversations : chacune se place, tient à l'écran, retient la réponse et ne se répète pas
        int a = 0, vues = 0;
        partie_riche();
        for (int c = 0; c < NB_CAUSERIES; c++)
            for (int l = 0; l < 2; l++) {
                partie.options = l ? partie.options | OPT_ANGLAIS : partie.options & ~OPT_ANGLAIS;
                for (int r = 0; r < 3; r++) a |= (largeur_texte(CAUSERIES[c].reponse[r].texte) > 200) << 0;
            }
        partie.options = (partie.options & ~OPT_ANGLAIS) | OPT_FAST;
        for (int f = 1; f < 128; f++) leve(f);
        for (int m = 0; m < NB_CARTES; m++)
            for (int i = 0; i < CARTES[m].nb_personnages; i++) {
                int c = CARTES[m].personnages[i].causerie;
                if (c < 0) continue;
                vues++;
                charge_carte(m, 1, 1, 0);
                fondu = 0;
                a |= (reponse_donnee(c) != 0) << 1;
                t_choix = 1 + c % 3;
                parle_habitant(i + 2, "...");
                a |= (reponse_donnee(c) != 1 + c % 3) << 2;
                t_choix = 1 + (c + 1) % 3;
                parle_habitant(i + 2, "..."); // il ne redemande pas
                a |= (reponse_donnee(c) != 1 + c % 3) << 3;
            }
        t_choix = 0;
        a |= (vues != NB_CAUSERIES) << 4;
        sauvegarde();
        memset(partie.causeries, 0, sizeof partie.causeries);
        a |= !charge_partie() << 5;
        for (int c = 0; c < NB_CAUSERIES; c++) a |= (reponse_donnee(c) != 1 + c % 3) << 6;
        if (a) bilan[12] = 0xB00000 | a, ok = 0; // un bit par contrôle : l'essai s'arrête là
    }
    { // les objets de la version 7 : comptés à part, portés, soignants, et les Diapasons qui ont leur préférence
        partie_riche();
        int a = 0;
        Echo *m = &partie.equipe[0];
        for (int i = 0; i < NB_OBJETS; i++) nombre_de(i) = i + 1;
        for (int i = 0; i < NB_OBJETS; i++) a |= (nombre_de(i) != i + 1) << 20;
        sauvegarde();
        memset(&partie, 0, sizeof partie);
        a |= (!charge_partie() || nombre_de(IT_GLIVRE_VERBE) != IT_GLIVRE_VERBE + 1) << 0;
        partie.magie = VERSION(6); // une partie d'avant : elle s'ouvre, sans les objets nouveaux
        partie.controle = somme(&partie, TAILLE_V6);
        ecrit_sauvegarde(&partie, sizeof partie);
        a |= (!charge_partie() || nombre_de(IT_GRELOT) != IT_GRELOT + 1 || nombre_de(IT_MEDAILLON) || nombre_de(IT_GLIVRE)) << 1;
        nombre_de(IT_GANT) = nombre_de(IT_CAPE) = 1;
        confie_objet(m, IT_GANT);
        confie_objet(m, IT_CAPE);
        a |= (!porte(m, IT_CAPE) || nombre_de(IT_CAPE) || nombre_de(IT_GANT) != 1) << 2;
        m->pv = 1;
        a |= (!soigne_echo(m, IT_BISCUIT) || m->pv != 16 || !soigne_echo(m, IT_SOUPE) || m->pv != pv_max(m)) << 3;
        a |= (soigne_echo(m, IT_VIF) || soigne_echo(m, IT_MIEL)) << 4;
        m->pv = 0;
        a |= (soigne_equipe(40) || soigne_echo(m, IT_BISCUIT) || !soigne_echo(m, IT_VIF) || m->pv != pv_max(m)) << 5;
        a |= (!empechement(IT_GOURDE, 0) || !empechement(IT_GANT, 1) || empechement(IT_PANIER, 1) != 0) << 6;
        memset(partie.objets_plus, 0, 64);
        memset(partie.objets_suite, 0, 14);
        memset(partie.objets, 0, 16);
        partie.lumens = 5000;
        m->porte = 0;
        static const u16 ACHAT[] = {T_GAUCHE, T_GAUCHE, T_GAUCHE, T_A, T_B, 0}, DON[] = {T_A, T_A, T_A, T_A, T_B, 0};
        presse(ACHAT); // le premier du rayon À donner : le Bonnet chaud
        menu_marche();
        a |= (nombre_de(IT_BONNET) != 1 || partie.lumens != 5000 - prix_de(IT_BONNET)) << 12;
        presse(DON);
        menu_sac(0, &t);
        a |= (!porte(m, IT_BONNET) || nombre_de(IT_BONNET)) << 13;
        nombre_de(IT_FUMEE) = 1; // la fumée met fin à un combat sauvage, et se consomme
        Echo w = nouvel_echo(9, 5);
        dresseur = 0;
        a |= (empechement(IT_FUMEE, 1) != 0) << 14;
        entre_en_scene(&allie, m, 1);
        entre_en_scene(&adverse, &w, 0);
        tours_passes = 0;
        a |= (force_du_diapason(IT_DIAVIF) != 4 || force_du_diapason(IT_DIAVOILE) != 1) << 7;
        tours_passes = adverse.usure = 1;
        a |= (force_du_diapason(IT_DIAVIF) != 1 || force_du_diapason(IT_DIAVOILE) != 3) << 8;
        adverse.usure = 0;
        en_combat = 1;
        w.porte = IT_RUBAN + 1; // il survit une fois, à un point de vie, puis plus
        while (w.pv == pv_max(&w)) allie.souffle = 10, attaque(&allie, &adverse, CAPACITE_LIVRE[7]);
        a |= (w.pv != 1) << 9;
        while (w.pv == 1) allie.souffle = 10, attaque(&allie, &adverse, CAPACITE_LIVRE[7]);
        a |= (w.pv != 0) << 10;
        m->pv = pv_max(m) / 2; // la mousse et l'harmonica, en fin de tour
        w.pv = 5;
        m->porte = IT_MOUSSE + 1;
        w.porte = IT_HARMONICA + 1;
        allie.souffle = adverse.souffle = 2;
        int h = m->pv;
        fin_de_tour();
        a |= (m->pv != h + pv_max(m) / 16 + 1 || allie.souffle != 5 || adverse.souffle != 6) << 11;
        en_combat = 0;
        if (a) bilan[12] = 0x700000 | a, ok = 0; // un bit par contrôle : l'essai s'arrête là
    }
    partie_riche();
    presse(K4);
    menu_marche();
    STEP(10, partie.lumens == 9000 - OBJETS[0].prix && partie.objets[0] == 1);
    presse(K3);
    menu_marche();
    partie_riche();
    presse(K5);
    menu_refuge();
    STEP(11, partie.nb_equipe == 6 && partie.nb_refuge == 0); // déposer puis reprendre
    partie_riche();
    charge_carte(MAP_BRUMEVAL, 12, 10, 0);
    fondu = 0;
    t_scr = 0;
    n = menu_voyage();
    STEP(12, n == 1 && partie.carte == MAP_MOULIN); // première rive, première ville
    n = 0;
    for (int i = 0; i < NB_ESPECES; i++) {
        partie_riche();
        partie.equipe[0] = nouvel_echo(i, 40);
        int e = ESPECES[i].evolue_a;
        if (e) evolue(&partie.equipe[0]);
        n += partie.equipe[0].espece == i + (e != 0) && partie.equipe[0].pv <= pv_max(&partie.equipe[0]);
    }
    STEP(13, n == NB_ESPECES);
    partie_riche();
    en_combat = 1;
    dresseur = 0;
    charge_combat();
    Echo w = nouvel_echo(24, 60);
    n = 0;
    for (int k = 0; k < (int)(sizeof CAPACITES / sizeof *CAPACITES); k++) {
        w.pv = pv_max(&w);
        partie.equipe[0].pv = pv_max(&partie.equipe[0]) / 2;
        entre_en_scene(&adverse, &w, 0);
        entre_en_scene(&allie, &partie.equipe[0], 1);
        adverse.x = 152;
        allie.x = 28;
        fondu = 0;
        redessine_combat();
        attaque(&allie, &adverse, k);
        attaque(&adverse, &allie, k);
        n += w.pv <= pv_max(&w) && partie.equipe[0].pv <= pv_max(&partie.equipe[0]);
    }
    en_combat = 0;
    STEP(14, n == (int)(sizeof CAPACITES / sizeof *CAPACITES));
    n = 0;
    for (int m = 0; m < NB_CARTES; m++) {
        partie_riche();
        charge_carte(m, CARTES[m].nb_passages ? CARTES[m].passages[0].tx : 12, 1, 0);
        fondu = 0;
        for (int k = 0; k < 3; k++) image_monde();
        n += nb_entites <= 18;
    }
    STEP(15, n == NB_CARTES);
    n = 0;
    int nt = sizeof DRESSEURS / sizeof *DRESSEURS;
    for (int i = 0; i < nt; i++) {
        partie_riche();
        partie.difficulte = i & 1 ? 3 : 0;
        charge_carte(MAP_PORT, 18, 8, 0);
        for (int k = 0; k < 6; k++) partie.equipe[k] = nouvel_echo(k * 20 + 5, 100);
        int r = combat(&DRESSEURS[i], 0);
        n += r == 1 || r == 0;
    }
    STEP(16, n == nt);
    partie_riche();
    charge_carte(MAP_PORT, 18, 8, 0);
    note_lieu_de_soin();
    for (int k = 0; k < 6; k++) partie.equipe[k].pv = 0;
    retour_au_soin();
    STEP(17, premier_debout() == 0 && partie.carte == MAP_PORT && partie.lumens == 9000);
    n = 0;
    for (int k = 0; k < 5; k++)
        for (int r = 0; r < 100; r += r < 38 || (r > 44 && r < 92) ? 12 : 1) {
            partie_riche();
            charge_carte(MAP_PORT, 18, 8, 0);
            fondu = 0;
            if (r & 2)
                for (int i = 0; i < 6; i++)
                    partie.equipe[i] = nouvel_echo(i * 3, 15),
                    partie.equipe[i].pv = 3; // triche : jamais de perte
            int it = 0, i2 = 0, l = 0, l2 = 0, h = 0, h2 = 0, c = partie.nb_equipe + partie.nb_refuge,
                mo = partie.lumens;
            for (int i = 0; i < NB_OBJETS; i++) it += nombre_de(i);
            for (int i = 0; i < 6; i++) l += partie.equipe[i].niveau, h += partie.equipe[i].pv;
            triche_resultat(k, r);
            for (int i = 0; i < NB_OBJETS; i++) i2 += nombre_de(i);
            for (int i = 0; i < 6; i++) l2 += partie.equipe[i].niveau, h2 += partie.equipe[i].pv;
            int g = (i2 > it) + (l2 > l) + (partie.nb_equipe + partie.nb_refuge > c) + (partie.lumens > mo) +
                    (h2 > h);
            if (i2 < it || l2 < l || h2 < h || partie.nb_equipe + partie.nb_refuge < c ||
                partie.lumens < mo || ((r < 40 || r > 94) && r & 2 && !g) || en_combat)
                n++;
        }
    partie_riche();
    partie.lumens = 59999;
    for (int i = 0; i < NB_OBJETS; i++) nombre_de(i) = 99;
    partie.nb_refuge = PLACES_REFUGE;
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    for (int k = 0; k < 5; k++) {
        triche_resultat(k, 97);
        triche_resultat(k, 10);
    }
    n += partie.lumens != 60000 || partie.nb_refuge != PLACES_REFUGE || partie.objets[IT_DIAPET] != 99 ||
         partie.equipe[0].niveau != 100;
    STEP(18, !n);
#endif
    (void)t;
#ifndef MOITIE1
    { // club : six victoires puis arrêt ; un second passage avec une équipe trop faible doit perdre sans rien coûter
        partie_riche();
        va_voir(ev_club, -1);
        for (int k = 0; k < 6; k++) partie.equipe[k] = nouvel_echo((int[]){2, 5, 8, 32, 35, 38}[k], 100);
        partie.difficulte = 0;
        t_stop = 6;
        ev_club();
        partie.difficulte = 1;
        bilan[60] = partie.record_club << 16 | partie.victoires << 8 | partie.objets[IT_DIAPOR];
        int a = partie.record_club == 6 && partie.objets[IT_DIAPOR] == 1 && partie.victoires == 6;
        int mo = partie.lumens;
        partie.nb_equipe = 1;
        partie.equipe[0] = nouvel_echo(SP_CAILLOCHE, 20);
        partie.equipe[0].capacites[0] = 2;
        for (int i = 1; i < 4; i++) partie.equipe[0].capacites[i] = 255;
        ev_club();
        bilan[61] = partie.record_club << 16 | partie.victoires << 8 | (partie.lumens == mo);
        STEP(19, a && partie.lumens == mo && partie.equipe[0].pv == pv_max(&partie.equipe[0]) &&
                     partie.record_club == 6);
    }
    { // annonces : chaque sorte peut être tirée, suivie et payée
        int s = 0;
        for (int i = 0; i < 200; i++) {
            partie_riche();
            charge_carte(MAP_HALTE, 5, 5, 0);
            fondu = 0;
            nouvelle_annonce();
            int k = partie.annonce, d0 = annonce_reussie();
            if (k == 3) partie.equipe[1] = nouvel_echo(partie.annonce_objet, 50);
            if (k == 1)
                for (int q = 0; q < partie.annonce_but; q++) avance_annonce(0, 0);
            if (k == 2) {
                avance_annonce(1, (partie.annonce_objet + 1) % 6);
                int z = partie.annonce_fait;
                for (int q = 0; q < partie.annonce_but; q++) avance_annonce(1, partie.annonce_objet);
                if (z) d0 = 2;
            }
            if (k == 4)
                for (int q = 0; q < partie.annonce_but + 5; q++) avance_annonce(2, 0);
            if (annonce_reussie() && (!d0 || k == 3))
                s |= 1 << k;
            else {
                s = 0;
                break;
            }
            if (i < 4) {
                int m = partie.lumens;
                ev_annonces();
                if (partie.annonces_reussies != 1 || partie.lumens <= m) {
                    s = 0;
                    break;
                }
            }
        }
        STEP(20, s == 30);
    }
    partie_riche();
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    leve(DRAPEAU_DRESSEUR(TR_LILA));
    n = revanche(TR_LILA);
    STEP(21, n == 1 && partie.victoires == 1);
    partie_riche();
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    partie.victoires = 50;
    memset(partie.accordes, 255, 32);
    memset(partie.iris, 1, 32);
    verifie_medailles();
    {
        int a = compte_bits(partie.medailles, NB_MEDAILLES);
        verifie_medailles();
        STEP(22,
             a > 14 && a == compte_bits(partie.medailles, NB_MEDAILLES) && !(partie.medailles[2] >> 5 & 1));
    }
    { // sauvegardes : auto seulement après une première fois ; partie de version 2 relue ; suite abîmée refusée
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        partie.options = 0;
        sauvegarde();
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        partie.magie = 0;
        partie.lumens = 7;
        sauvegarde_auto();
        charge_partie();
        int a = partie.lumens == 9000;
        partie.lumens = 8;
        partie.options = OPT_NOAUTO;
        sauvegarde_auto();
        charge_partie();
        a += partie.lumens == 9000;
        partie.lumens = 8;
        sauvegarde_auto();
        charge_partie();
        a += partie.lumens == 8 && partie.x == 18;
        partie.options = 77;
        partie.pas = 99;
        // la même partie, telle que l'écrivaient les versions 2 et 3
        static PartieV3 o;
        memcpy(&o, &partie, __builtin_offsetof(PartieV3, equipe));
        for (int i = 0; i < 6; i++) memcpy(&o.equipe[i], &partie.equipe[i], sizeof(EchoV3));
        o.pas = 99;
        o.magie = VERSION(3);
        o.options = 5;
        o.controle = somme(&o, sizeof o);
        ecrit_sauvegarde(&o, sizeof o);
        a += charge_partie() && partie.pas == 99 && partie.options == 5 && partie.lumens == 8 &&
             partie.equipe[5].niveau == 100 && !partie.equipe[5].souvenirs && !partie.reputation;
        o.options = o.misc = 0;
        o.magie = VERSION(2);
        o.controle = somme(&o, TAILLE_V2);
        ecrit_sauvegarde(&o, sizeof o);
        a += charge_partie() && partie.pas == 0 && partie.options == 0 && partie.lumens == 8 &&
             partie.nb_equipe == 6 && partie.equipe[5].niveau == 100;
        o.lumens++;
        ecrit_sauvegarde(&o, sizeof o);
        a += !charge_partie();
        STEP(23, a == 6);
    }
    partie_riche();
    partie.nb_refuge = 0;
    for (int i = 0; i < 5; i++) partie.refuge[partie.nb_refuge++] = nouvel_echo(40 - i * 7, 10 + i);
    t_box = 3;
    presse(K6 + 1);
    menu_refuge();
    {
        int a = 1;
        for (int i = 1; i < 5; i++) a &= partie.refuge[i - 1].espece <= partie.refuge[i].espece;
        t_box = 4;
        presse(K6 + 1);
        menu_refuge();
        t_box = 0;
        STEP(24, a && partie.nb_refuge == 4 && partie.refuge[0].espece == 19);
    }
    { // irisé : couleurs, sauvegarde dans l'Échodex, évolution
        partie_riche();
        Echo m = nouvel_echo(0, 20);
        m.iris = 1;
        accueille(m);
        int a = partie.iris[0] & 1;
        partie.equipe[0] = m;
        evolue(&partie.equipe[0]);
        a += (partie.iris[0] >> 1 & 1) + partie.equipe[0].iris;
        for (int i = 0; i < NB_ESPECES; i++) {
            int d = 0;
            for (int k = 3; k < 16; k++) d += iris_pal[i * 16 + k] != mon_pal[i * 16 + k];
            if (d < 8) a = 0;
        }
        STEP(25, a == 3);
    }
    { // une journée complète sur chaque carte : heure, météo, fenêtres
        n = 0;
        for (int m = 0; m < NB_CARTES; m++) {
            partie_riche();
            charge_carte(m, CARTES[m].nb_passages ? CARTES[m].passages[0].tx : 12, 1, 0);
            fondu = 0;
            u16 d = palette[40];
            int nuit = 0;
            for (int h = 0; h < 1200; h += 100) {
                partie.temps = h;
                image = (image | 63) + 1;
                image_monde();
                nuit += palette[40] != d;
            }
            n += dehors() && m != MAP_GREVE ? nuit >= 4 : nuit == 0; // sur la grève, il fait toujours nuit
        }
        STEP(26, n == NB_CARTES);
    }
    { // mots : même mot, même Écho ; le sens décide de l'humeur ; tous les morceaux se dessinent
        static const char *const M[] = {"AMOUR", "Love", "Été", "ETE", "Brouette", "Zut", "X", "Anticonst"};
        int a = humeur_du_mot("AMOUR") == 4 && humeur_du_mot("Love") == 4 && humeur_du_mot("Moon") == 2 &&
                humeur_du_mot("Silence") == 3 && empreinte("Été") == empreinte("ETE");
        for (int i = 0; i < 8; i++) {
            partie_riche();
            va_voir(ev_isidore, -1);
            Echo m = echo_du_mot(M[i], 20), o = echo_du_mot(M[i], 20);
            for (int k = 0; k < 4; k++)
                a &= valeur(&m, k) == valeur(&o, k) && m.capacites[k] == o.capacites[k];
            a &= pv_max(&m) > 20 && valeur(&m, 1) > 10 && m.espece == o.espece;
            scene_naissance(&m);
            a &= partie.nb_refuge == 1 && partie.mots_nes == 1 && partie.refuge[0].mot[0] == M[i][0] &&
                 partie.refuge[0].lieu == MAP_PHARE1 + 1;
        }
        partie.nb_equipe = 1; // il se bat, il est sauvegardé, il revient
        partie.equipe[0] = echo_du_mot("Amour", 60);
        Echo w = nouvel_echo(9, 5);
        a &= combat(0, &w) == GAGNE;
        partie.magie = 1;
        sauvegarde();
        memset(&partie, 0, sizeof partie);
        a &= charge_partie() && commence_par("Amour", partie.equipe[0].mot, 5) && partie.equipe[0].souvenirs;
        fondu = 0;
        propose_mot();
        STEP(27, a);
    }
    { // parole : bien compris, il vient ou part en paix ; mal compris, il se vexe et la discussion n'aboutit pas
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        t_parle = 1;
        Echo w = nouvel_echo(9, 5);
        int a = combat(0, &w) == ACCORDE && partie.paix == 1 && partie.nb_refuge == 1 &&
                partie.refuge[0].souvenirs >> S_PAIX & 1;
        t_parle = 3;
        w = nouvel_echo(SP_OMBLANC, 5);
        a += combat(0, &w) == EN_PAIX && partie.paix == 2 && partie.nb_refuge == 1;
        t_parle = 2;
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        for (int i = 0; i < 6; i++) partie.equipe[i] = nouvel_echo(9, 4);
        w = nouvel_echo(9, 60);
        a += combat(0, &w) == PERDU && !partie.paix;
        t_parle = 0;
        STEP(28, a == 3);
    }
    { // promesses : refusée, tenue, avouée, puis mensonge découvert
        int a = 0;
        for (int p = 0; p < NB_PROMESSES; p++) {
            partie_riche();
            charge_carte(MAP_BRUMEVAL, 12, 10, 0);
            fondu = 0;
            t_choix = 2; // non
            parle_promesse(p);
            a += partie.promesse[p] == JAMAIS;
            t_choix = 1; // oui
            parle_promesse(p);
            a += partie.promesse[p] == PROMISE;
            for (int i = 0; i < PROMESSES[p].but; i++) avance_promesse(p);
            parle_promesse(p);
            a += partie.promesse[p] == TENUE && partie.reputation == 1 && partie.equipe[0].souvenirs;
            if (p == P_PARLER) { // celle-ci ne peut pas être rompue
                a += 2;
                continue;
            }
            partie.promesse[p] = ROMPUE;
            parle_promesse(p);
            a += partie.promesse[p] == JAMAIS && partie.reputation == 1;
            partie.promesse[p] = ROMPUE;
            t_choix = 2;
            parle_promesse(p);
            partie.pas += 1200;
            suit_promesses();
            a += partie.promesse[p] == DECOUVERTE && partie.reputation == -1;
        }
        t_choix = 1;
        partie_riche(); // la nuit tombe, l'Écho au repos se bat, le joueur fuit
        charge_carte(MAP_BRUMEVAL, 12, 10, 0);
        fondu = 0;
        ev_promesse_nuit();
        ev_promesse_repos();
        ev_promesse_fuir();
        partie.temps = 800;
        suit_promesses();
        t_choix = 0;
        Echo w = nouvel_echo(9, 5);
        combat(0, &w);
        promesse_combat(FUITE);
        a += partie.promesse[P_NUIT] == ROMPUE && partie.promesse[P_REPOS] == ROMPUE &&
             partie.promesse[P_FUIR] == ROMPUE;
        partie.reputation = 4;
        a += prix_de(0) == OBJETS[0].prix * 4 / 5;
        bilan[60] = a;
        STEP(29, a == NB_PROMESSES * 5 + 2);
    }
    { // souvenirs : gagnés en combat, portés un par un
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        partie.temps = 1100;
        Echo w = nouvel_echo(9, 5);
        combat(0, &w);
        Echo *m = &partie.equipe[0];
        int a = m->souvenirs == 1 << S_AUBE;
        fondu = 0;
        t_choix = 2;
        porte_souvenir(m, S_AUBE);
        a += m->capacites[1] == CAP_SOUVENIR + S_AUBE;
        porte_souvenir(m, S_PLUIE);
        int n = 0;
        for (int i = 0; i < 4; i++) n += est_souvenir(m->capacites[i]);
        a += n == 1 && m->capacites[1] == CAP_SOUVENIR + S_PLUIE;
        t_choix = 0;
        note_defaite(m);
        a += m->souvenirs == (1 << S_AUBE | 1 << S_DEFAITE);
        STEP(30, a == 4);
    }
    { // la route : veillées, brouillons, pages blanches, question de Lila
        partie_riche();
        charge_carte(MAP_SENTIER, 8, 8, 0);
        fondu = 0;
        int a = 0;
        for (int i = 0; i < NB_VEILLEES; i++) {
            t_choix = i % 3 + 1;
            partie.equipe[0].pv = 1;
            veillee(i);
            a += partie.veillee[i] == i % 3 + 1 && partie.equipe[0].pv > 1 && heure() < 60;
        }
        t_choix = 1;
        film_feux();
        a += veillees_vecues() == NB_VEILLEES && partie.equipe[5].souvenirs >> S_FEU & 1;
        octet_drapeau(FL_NOE3) &= ~(1 << (FL_NOE3 & 7));
        for (int m = 0; m < NB_CARTES; m++)
            for (int i = 0; i < CARTES[m].nb_personnages; i++) {
                void (*f)(void) = CARTES[m].personnages[i].action;
                if (f != ev_brouillon && f != ev_page_blanche) continue;
                charge_carte(m, CARTES[m].personnages[i].x, CARTES[m].personnages[i].y + 1, 1);
                fondu = 0;
                f();
                a += !entites[i + 2].actif;
            }
        rend_brouillons();
        a += partie.reputation == 1 && drapeau(FL_LN_RENDU) && drapeau(FL_PB_LU);
        ev_lila();
        for (int k = 0; k < NB_REPONSES; k++) {
            int m = REPONSES[k].carte, i = 0;
            while (CARTES[m].personnages[i].voix < 0) i++;
            charge_carte(m, CARTES[m].personnages[i].x, CARTES[m].personnages[i].y + 1, 1);
            fondu = 0;
            active_personnage(i + 2);
            a += reponses_trouvees() == k + 1;
        }
        ev_lila();
        a += partie.mots_nes == 1 && meritee(32) && meritee(33) && meritee(34) &&
             meritee(35);
        t_choix = 0;
        bilan[61] = a;
        STEP(31, a == NB_VEILLEES + 1 + 9 + 1 + NB_REPONSES + 1);
    }
#endif
    bilan[10] = 0xF1F1F1F1;
    for (;;) image_suivante();
}
#endif
