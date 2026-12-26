// Fait défiler les écrans pour en prendre des images. Compilé avec -DVITRINE.

#ifdef VITRINE
#ifndef POSE
#define POSE 120 // images passées sur chaque vue
#endif
static volatile int bilan_film;

static void vitrine(void) { // montre chaque menu ; les touches viennent du script
    memset(&partie, 0, sizeof partie);
    memcpy(partie.nom, "ALEX", 5);
    memset(partie.vus, 255, 32);
    memset(partie.accordes, 255, 32);
    partie.lumens = 54321;
    partie.chapitre = NB_CHAPITRES;
    partie.difficulte = 1;
    for (int f = 1; f < 82; f++) leve(f);
    for (int i = 0; i < NB_OBJETS; i++) nombre_de(i) = i + 3;
    memset(partie.visitees, 255, 16);
    for (int i = 0; i < 6; i++) accueille(nouvel_echo(30 + i * 21, 60 + i * 7));
    for (int i = 0; i < 40; i++) accueille(nouvel_echo(i * 4, 20 + i));
    partie.equipe[1].pv = 9;
    fondu = 0;
    int t;
    charge_carte(MAP_ENCRIER, 12, 12, 0);
#if VITRINE == 18 // une conversation : -DCARTE_VUE=MAP_PORT -DQUI=numéro du personnage, puis on revient lui parler
#ifdef VITRINE_ANGLAIS
    partie.options |= OPT_ANGLAIS;
#endif
    leve(FL_PARLE);
    for (;;) {
        charge_carte(CARTE_VUE, CARTES[CARTE_VUE].personnages[QUI].x, CARTES[CARTE_VUE].personnages[QUI].y + 1, 1);
        fondu = 0;
        active_personnage(QUI + 2);
        for (int k = 0; k < 30; k++) image_monde();
    }
#endif
#if VITRINE == 15 // la pêche : le don, puis des lancers de jour, de nuit, sous la pluie et face aux quatre côtés
#ifdef VITRINE_ANGLAIS
    partie.options |= OPT_ANGLAIS;
#endif
    leve(FL_PARLE);
    partie.canne = 0;
    memset(partie.accordes, 0, 32);
    partie.temps = 100;
    charge_carte(MAP_PORT, 18, 6, 3);
    fondu = 0;
    dessine_monde();
    interagit(); // le don
    interagit(); // puis un conseil
    {
        static const struct {
            u8 carte, x, y, dir;
            u16 heure;
            u8 mode;
            s16 sp;
        } V[] = {{MAP_PORT, 20, 10, 3, 100, 3, SP_CLAPOTIN},  {MAP_BRUMEVAL, 17, 15, 0, 850, 3, SP_MERLUTIN},
                 {MAP_DIGUE, 13, 4, 1, 100, 3, SP_BROCHAOS},  {MAP_MARAIS, 18, 6, 2, 250, 3, BOTTE},
                 {MAP_PORT, 20, 10, 3, 100, 1, SP_CLAPOTIN},  {MAP_PORT, 20, 10, 3, 100, 2, ALGUE},
                 {MAP_PORT, 20, 10, 3, 100, 4, SP_SILUROT},   {MAP_PORT, 20, 10, 3, 100, 5, BOUTEILLE},
                 {MAP_PORT, 20, 10, 3, 100, 3, TROUVAILLE},   {MAP_PORT, 20, 10, 3, 100, 6, ALGUE}};

        for (int i = 0; i < 10; i++) {
            partie.temps = V[i].heure;
            charge_carte(V[i].carte, V[i].x, V[i].y, V[i].dir);
            fondu = 0;
            for (int k = 0; k < 20; k++) image_monde();
            t_peche = V[i].mode;
            int sp = V[i].sp, r = joue_ligne(sp);
            t_peche = 0;
            if (r == P_PRIS && sp >= 0 && !i) // un seul combat : les autres se ressemblent
                combat_des_eaux(coin_de(partie.carte), sp);
            else if (r != P_PRIS || sp < 0)
                raconte(r, sp);
            for (int k = 0; k < 20; k++) image_monde();
        }
        for (;;) image_monde();
    }
#endif
#if VITRINE == 16 // la Tour sans fin, écran par écran
    leve(FL_PARLE);
    partie.temps = 100;
#ifdef ANGLAIS
    partie.options |= OPT_ANGLAIS;
#endif
    charge_carte(MAP_SANSFIN, 7, 6, 1);
    fondu = 0;
    for (int i = 0; i < 100; i++) image_monde();
    partie.record_tour = 24;
    partie.tours_montees = 3;
    ev_tour_stele();
    ev_tour_gardienne(); // bas, bas, A : « Non merci »
    static const u8 EQ[6] = {2, 5, 8, 11, 61, 70};
    for (int i = 0; i < 6; i++) partie.equipe[i] = nouvel_echo(EQ[i], 62 + i);
    u8 pris[3];
    fondu_vers(16);
    choisit_trois(pris);
    fondu_vers(16);
    commence_ascension(pris);
    partie.equipe[1].pv /= 3;
    partie.equipe[2].pv = 0;
    en_tour.plus = 2;
    en_tour.moins = 1;
    monte.faveurs[FV_COUP] = 2;
    monte.faveurs[FV_CARAPACE] = 1;
    monte.faveurs[FV_SOUPE] = 3;
    static Dresseur d;
    monte.etage = 7;
    montee(7);
    prepare_etage(7, &d);
    annonce_combat(7, &d);
    fondu_vers(16);
    choisit_faveur(1);
    choisit_faveur(2);
    longue_vue();
    fondu_vers(16);
    palier();
    montee(24);
    monte.etage = 30;
    prepare_etage(30, &d);
    annonce_combat(30, &d);
    fondu_vers(16);
    salut_du_gardien(30);
    partie.record_tour = 30;
    bilan_ascension(30);
    finit_ascension();
    retour_au_monde();
    partie.medailles[4] = 0x3F;
    menu_medailles(); // haut : la dernière médaille
    commence_ascension(pris);
    prepare_etage(12, &d);
    en_tour.actif = 1;
    combat(&d, 0);
    finit_ascension();
    retour_au_monde();
    for (;;) image_suivante();
#endif
#if VITRINE == 8 // chaque musique pendant huit secondes, sur la vraie console
    joue_ambiance(-1, 0);
    for (int i = 0; i < NB_MORCEAUX; i++) {
        joue_musique(i);
        attend(480);
    }
    for (;;) image_suivante();
#endif
#if VITRINE == 9 // des lieux de jour, au couchant et la nuit : -DLIEUX_VUS='{carte,x,y,heure},...'
    leve(FL_PARLE);
    static const u16 LV[][4] = {LIEUX_VUS};
    for (;;)
        for (int i = 0; i < (int)(sizeof LV / 8); i++) {
            partie.temps = LV[i][3];
            charge_carte(LV[i][0], LV[i][1], LV[i][2], 0);
            LANTERNE.px += 20;
            for (int k = 0; k < POSE; k++) image_monde();
        }
#endif
#if VITRINE == 23 // la promenade, avec de vraies touches ; -DCOMBAT=espèce commence par un combat, -DDEPART=carte,x,y,direction
#ifndef DEPART
#define DEPART MAP_BRUMEVAL, 14, 11, 0
#endif
    charge_carte(DEPART);
#ifdef COMBAT
    Echo sauvage = nouvel_echo(COMBAT, 20);
    combat(0, &sauvage);
#endif
    boucle_monde();
#endif
#if VITRINE == 22 // les Échos en volume hors des combats ; les touches viennent du script
    for (int i = 0;; i++) {
        static const char *const M[] = {"ORAGE", "MER", "CHAT", "ENCRE", "LUNE"};
        Echo m = nouvel_echo(NB_ESPECES + i % 6, 30);
        memcpy(m.mot, M[i % 5], 6);
        resume(&m);
        m = nouvel_echo(i * 3 % 9, 30);
        evolue(&m);
        menu_echodex();
    }
#endif
#if VITRINE == 21 // des combats, brefs : -DLIEUX_VUS='{carte,heure,adverse,allié},...'
    static const u16 LC[][4] = {LIEUX_VUS};
    fondu = 0;
    en_combat = 1;
    for (;;)
        for (int i = 0; i < (int)(sizeof LC / 8); i++) {
            partie.temps = LC[i][1];
            charge_carte(LC[i][0], 5, 5, 0);
            efface_ecran();
            charge_combat();
            Echo a = nouvel_echo(LC[i][2], 50), b = nouvel_echo(LC[i][3], 50);
            a.iris = i & 1;
            static const char *const M[] = {"ORAGE", "MER", "CHAT", "ENCRE", "LUNE"}; // né d'un mot si l'espèce le dit
            if (a.espece >= NB_ESPECES) memcpy(a.mot, M[i % 5], 6);
            if (b.espece >= NB_ESPECES) memcpy(b.mot, M[(i + 2) % 5], 6);
            entre_en_scene(&adverse, &a, 0);
            entre_en_scene(&allie, &b, 1);
            adverse.x = 152;
            allie.x = 28;
            affiche_etats();
            cadre(0, 112, 240, 48);
            images_combat(POSE / 2);
            elan(&allie, i % 7);
            impact(&adverse, i % 7, i & 1);
            images_combat(POSE - POSE / 2);
        }
#endif
#if VITRINE == 13 // un combat sous chaque temps avec le choix des capacités (B : le suivant), puis la Girouette
    {
        static const u16 L[][2] = {{MAP_BRAISES, 0}, {MAP_MARAIS, 250}, {MAP_CRETE, 0},
                                   {MAP_DUNES, 0},   {MAP_MARAIS, 0},   {MAP_SENTIER, 900}};
        fondu = 0;
        for (int i = 0; i < 7; i++) { // le septième : en intérieur, pour la Girouette
            partie.temps = i < 6 ? L[i][1] : 0;
            partie.sommeil = 0;
            charge_carte(i < 6 ? L[i][0] : MAP_MAISON, 5, 5, 0);
            fondu = 0;
            en_combat = 1;
            efface_ecran();
            charge_combat();
            Echo w = nouvel_echo(9, 40), *m = &partie.equipe[0];
            *m = nouvel_echo(i < 6 ? 0 : 3, 40);
            entre_en_scene(&adverse, &w, 0);
            entre_en_scene(&allie, m, 1);
            adverse.x = 152;
            allie.x = 28;
            commence_temps();
            colore_decor();
            int aime = i < 6 ? TEMPS[ciel_combat.temps].aime : 0, n = 0;
            for (int k = 0; k < (int)(sizeof CAPACITES / sizeof *CAPACITES) && n < 3; k++)
                if (CAPACITES[k].puissance && CAPACITES[k].type == (n == 0 ? aime : n == 1 ? (aime + 3) % 6 : (aime + 1) % 6))
                    m->capacites[n++] = k, k = -1;
            adverse.trouble = allie.usure = i & 1;
            allie.trouble = adverse.usure = !(i & 1);
            affiche_etats();
            annonce_temps();
            if (i == 6) {
                memset(partie.objets, 0, sizeof partie.objets);
                memset(partie.objets_suite, 0, sizeof partie.objets_suite);
                memset(partie.objets_plus, 0, sizeof partie.objets_plus);
                nombre_de(IT_GIROUETTE) = 2;
                ouvre_sac();
                images_combat(60);
                choisit_capacite();
                for (int t = 0; t < 6; t++) passe_temps() ? montre_temps("Le ciel se calme.") : (void)0;
                images_combat(60);
            } else
                choisit_capacite();
            oublie_temps();
            en_combat = 0;
        }
        for (;;) image_suivante();
    }
#endif
#if VITRINE == 12 // l'Échodex : des vus, des accordés, des inconnus, un irisé ; puis l'écran d'une capture
    memset(partie.vus, 0, 32);
    memset(partie.accordes, 0, 32);
    memset(partie.iris, 0, 32);
    for (int i = 0; i < NB_ESPECES; i++)
        if (i % 7 != 3 && i < 140) note_vu(i, i % 3 != 2);
    partie.iris[0] |= 1;
#ifdef VIDE // rien de vu : les filtres sans résultat
    memset(partie.vus, 0, 32);
    memset(partie.accordes, 0, 32);
#endif
    partie.temps = 100;
    charge_carte(MAP_SENTIER, 8, 8, 0);
    menu_echodex();
    static Echo pris;
    pris = nouvel_echo(41, 12);
    adverse.echo = &pris;
    charge_combat();
    accueille_nouveau();
    for (;;) image_suivante();
#endif
#if VITRINE == 14 // un duel de gardien avec objet, l'Équipe, puis le Marché en vente
    leve(FL_PARLE);
    partie.temps = 100;
    partie.difficulte = 3; // Tempête : tous les adversaires sont équipés
    partie.nb_equipe = 3;
    for (int i = 0; i < 3; i++) partie.equipe[i] = nouvel_echo(i * 3 + 2, 45);
    partie.equipe[0].porte = IT_HARMONICA + 1;
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    combat(&DRESSEURS[TR_VERANE], 0);
    fondu = 0;
    menu_equipe(0);
    partie.lumens = 800;
    menu_marche();
    for (int i = 0; i < NB_OBJETS; i++) nombre_de(i) = 0;
    menu_marche();
    for (;;) image_suivante();
#endif
#if VITRINE == 17 // les Premiers Mots (-DLEGENDE=0 à 5) : énigme, arche, sanctuaire, rencontre, combat, accord
#ifndef LEGENDE
#define LEGENDE 0
#endif
    {
        static const u8 OU[6][3] = {{MAP_BIBLI1, 17, 10}, {MAP_DUNES, 19, 7},   {MAP_MARAIS, 24, 16},
                                    {MAP_GROTTE, 4, 3},   {MAP_SOINDRE, 20, 6}, {MAP_PORT, 21, 3}};
        int h = LEGENDE;
        memset(partie.legende_etat, h == 5 ? 3 : 0, 6);
        memset(partie.legende_pas, 0, 6);
        partie.legende_etat[h] = 0;
        leve(FL_FIN);
        leve(FL_FIN2);
        leve(FL_PARLE);
        partie.misc |= 2; // Claude a déjà expliqué comment parler
        partie.nb_refuge = 0;
        for (int i = 0; i < 6; i++) {
            partie.equipe[i] = nouvel_echo(i ? i * 20 + 5 : SP_LEGENDE + (h + 3) % 6, 100); // de taille à gagner
            partie.equipe[i].pv = pv_max(&partie.equipe[i]);
            for (int k = 0; k < 4; k++) partie.equipe[i].capacites[k] = 0; // le script n'appuie que sur A
        }
        partie.equipe[0].lieu = MAP_PORT + 1;
        partie.equipe[0].niveau_origine = 12;
        partie.equipe[0].souvenirs = 1 << S_NEIGE;
        partie.temps = h == M_REVE ? 800 : 200;
        charge_carte(OU[h][0], OU[h][1], OU[h][2], 1);
        dessine_monde();
        attend(100);
        if (h == 0) {
            static const u8 ORDRE[2] = {N_CHUT, N_ECOUTE};
            dessine_table(ORDRE, 2, 4);
            attend(100);
        } else if (h == 1) {
            for (int k = 0; k < 90; k++) {
                premiers_mots_vivent();
                image_monde();
            }
            ev_enigme_chaos();
        } else if (h == 2) {
            dors_et_reve();
        } else if (h == 3) {
            for (int k = 0; k < UN_FIL * 2 + 200; k++) {
                premiers_mots_vivent();
                image_monde();
            }
            se_taire();
        } else if (h == 4) {
            question_niveau(&partie.equipe[0]);
            question_souvenir(&partie.equipe[0]);
        } else
            conque_chante(1);
        efface_ecran();
        partie.legende_etat[h] = 0;
        resolu(h);
        attend(60);
        entre_sanctuaire(h);
        attend(120);
        ev_premier_mot();
        partie.legende_pas[h] = 0;
        actualise_personnages();
        recharge_monde();
        dessine_monde();
        fondu_vers(0);
        attend(60);
        scene_accord(h);
        if (h == 0) ev_stele_mots();
        for (;;) {
            premiers_mots_vivent();
            image_monde();
        }
    }
#endif
#if VITRINE == 11 // apprendre une capacité, la fiche, le Marché, le Sac, puis une marche dans les herbes
    leve(FL_PARLE);
    partie.temps = 100;
    Echo *neuf = &partie.equipe[0];
    *neuf = nouvel_echo(0, 13);
    neuf->capacites[3] = 8;
    fondu = 0;
    charge_carte(MAP_SENTIER, 8, 8, 0);
    apprend(neuf, 12);
    for (int i = 0; i < 6; i++) partie.equipe[i].porte = (i ? IT_GANT + i * 2 : IT_GRELOT) + 1;
    menu_equipe(0);
    resume(neuf);
    menu_marche();
    menu_sac(0, &t);
    recharge_monde();
    dessine_monde();
    donne(IT_TREFLE, 1);
    recharge_monde();
    dessine_monde();
    lance_rencontre(); // comme après un Appât : on y ouvre le Sac
    static const u8 HERBES[][4] = {{MAP_SENTIER, 4, 4, 3}, {MAP_SENTIER, 5, 3, 0}, {MAP_CRETE, 5, 14, 3}};
    for (int i = 0; i < 3; i++) {
        charge_carte(HERBES[i][0], HERBES[i][1], HERBES[i][2], HERBES[i][3]);
        for (int k = 0; k < 20; k++) image_monde();
        for (int k = 0; k < 2; k++) fait_un_pas(&HEROS, HERBES[i][3], 2);
        for (int k = 0; k < 20; k++) image_monde();
    }
    boucle_monde();
#endif
#if VITRINE == 10 // les veillées, puis ce qu'on trouve en route
    fondu = 16;
    leve(FL_MOULIN);
    leve(FL_L1);
    leve(FL_DIGUE);
    charge_carte(MAP_SENTIER, 8, 8, 0);
    veillee(0);
    veillee(2);
    veillee(4);
    veillee(9);
    menu_histoire();
    film_pages();
    leve(FL_LILA);
    partie.reponses = 0x3FF;
    charge_carte(MAP_BRUMEVAL, 18, 10, 1);
    ev_lila();
    boucle_monde();
#endif
#if VITRINE == 7 // la fin : la grève, puis tout ce qui suit
    partie.temps = 52000;
    partie.pas = 21480;
    partie.victoires = 214;
    partie.paix = 6;
    partie.mots_nes = 3;
    partie.sort_miroir = 1;
    for (int i = 0; i < 6; i++) partie.equipe[i].lieu = 3 + i * 7, partie.promesse[i] = TENUE;
    partie.equipe[2] = echo_du_mot("Brouette", 40);
    for (int i = 0; i < NB_VEILLEES; i++) partie.veillee[i] = i % 3 + 1;
    leve(FL_LILA2);
    leve(FL_PB_LU);
    leve(FL_PARLE);
    leve(FL_FETE);
    fondu = 16;
    partie.chapitre = NB_CHAPITRES - 1;
    voyage_vers(MAP_GREVE);
#ifdef DIRECT
    fondu_vers(16);
    grande_fin("Lumière");
#endif
    boucle_monde();
#endif
#if VITRINE == 6 // les villes : cinématiques, chant, et une vue de chaque carte
    fondu = 16;
    film_moulin();
    film_digue();
    film_hiver();
    film_choeur();
    film_caravane();
    film_quarante_lampes();
    static const u8 V[][3] = {{MAP_MOULIN, 10, 10}, {MAP_DIGUE, 12, 9},  {MAP_FILON, 10, 9},
                              {MAP_CHOEUR, 10, 10}, {MAP_OASIS, 10, 10}, {MAP_BARQUES, 10, 9},
                              {MAP_MEMOIRE, 10, 8}, {MAP_SALLE, 8, 6}};
    for (int i = 0; i < 8; i++) {
        charge_carte(V[i][0], V[i][1], V[i][2], 0);
        fondu = 0;
        for (int k = 0; k < 40; k++) image_monde();
    }
    static const char *const QUI[] = {"MATHURIN", "CRAIE", "NESTOR",   "GARANCE", "FAUSTIN", "HONORINE",
                                      "CÉLESTE",  "SHÉRA", "CORENTIN", "LUCIEN",  "ÉLIAS",   "PAPA"};
    for (int i = 0; i < 12; i++)
        dit(formate("%s|Bonjour, @ ! Belle journée pour poser une question.", QUI[i]));
    menu_voyage();
    for (;;) dit(chant(3) ? "CÉLESTE|Juste !" : "CÉLESTE|Raté.");
    bilan_film = 2;
    for (;;) image_suivante();
#endif
#if VITRINE == 5 // toutes les cinématiques, sans les passer
    en_combat = 0;
    fondu = 16;
    bilan_film = 1;
#ifdef OUVERTURE
    ecran_titre(0);
#endif
    for (int i = 0; i < NB_CHAPITRES; i++) carton_chapitre(i);
    for (int i = 2; i < 4; i++) film_lueur(i, "de la Curiosité");
    film_tour_miroir();
    film_quatre_lueurs();
    film_rallumage();
    film_traversee(CARTES[MAP_ENCRIER].nom);
    film_quarante_barques();
    film_voile();
    film_arene();
    film_champion();
    film_avant_claude();
    Echo n = echo_du_mot("Amour", 20);
    en_combat = 1;
    scene_naissance(&n);
    partie.equipe[0] = nouvel_echo(0, 20);
    evolue(&partie.equipe[0]);
    generique();
    bilan_film = 2;
    for (;;) image_suivante();
#endif
#if VITRINE == 4 // mots, parole, promesses, souvenirs
    static const char *const M[] = {"Amour",   "Lune",  "Brouette", "Orage",  "Silence",
                                    "Bonjour", "Idée",  "Chocolat", "Zut",    "Papa",
                                    "Cascade", "Neige", "Dragon",   "Patate", "Courage"};
    charge_carte(MAP_PORT, 18, 8, 0);
    for (int p = 0; p < 2; p++) {
        en_combat = 1;
        charge_combat();
        efface_ecran();
        rectangle(0, 0, 240, 160, p ? CLAIR : NUIT);
        for (int i = 0; i < 6; i++) {
            Echo m = echo_du_mot(M[p * 6 + i], 20);
            int x = 8 + (i % 3) * 78, y = 2 + (i / 3) * 78;
            charge_dessin(i * 64, &m, VUE_FACE);
            memcpy(palette + 256 + i * 16, couleurs_de(&m), 32);
            place_sprite(i, x, y, i * 64, 3, i, 0);
            ecrit(x + 8, y + 64, m.mot, p ? ENCRE : BLANC);
        }
        attend(60);
    }
    en_combat = 0;
    partie.equipe[0] = echo_du_mot("Amour", 30);
    partie.equipe[1] = echo_du_mot("Lune", 30);
    partie.equipe[0].lieu = MAP_PHARE1 + 1;
    partie.equipe[0].niveau_origine = 12;
    partie.equipe[0].souvenirs = 0x7FF;
    for (int p = 0; p < 6; p++) partie.promesse[p] = p;
    partie.promesse[0] = 1;
    menu_promesses();
    menu_souvenirs(&partie.equipe[0]);
    menu_equipe(0);
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    recharge_monde();
    dessine_monde();
    menu_start();
    Echo w = nouvel_echo(9, 25);
    partie.misc |= MISC_PARLER;
    leve(FL_TUTO1);
    combat(0, &w);
    char mot[10];
    saisie("Quel mot ?", mot, 9);
#endif
#if VITRINE == 3
    memset(partie.iris, 85, 32);
    partie.equipe[2].iris = 1;
    partie.refuge[3].iris = 1;
    partie.pas = 6000;
    partie.victoires = 77;
    verifie_medailles();
    menu_medailles();
    menu_options();
    menu_echodex();
    menu_refuge();
    resume(&partie.equipe[2]);
    efface_ecran();
    partie.annonce = 0;
    recharge_monde();
    dessine_monde();
    charge_carte(MAP_HALTE, 9, 4, 1);
    fondu = 0;
    dessine_monde();
    ev_annonces();
    charge_carte(MAP_TOUR1, 12, 8, 1);
    fondu = 0;
    dessine_monde();
    ev_club();
#endif
#if VITRINE == 2
    { // une vue toutes les 60 images : heures, météo, combats

        static const struct {
            u8 echo, x, y;
            u16 h;
        } V[] = {{MAP_PORT, 18, 10, 0},       {MAP_PORT, 18, 10, 640},  {MAP_PORT, 18, 10, 800},
                 {MAP_BRUMEVAL, 12, 10, 800}, {MAP_SOINDRE, 10, 10, 0}, {MAP_MARAIS, 10, 10, 250},
                 {MAP_BOIS, 10, 10, 0},       {MAP_JARDIN, 10, 10, 0},  {MAP_BRAISES, 10, 10, 0},
                 {MAP_DUNES, 12, 10, 0}};

        for (int i = 0; i < 10; i++) {
            partie.temps = V[i].h;
            charge_carte(V[i].echo, V[i].x, V[i].y, 0);
            fondu = 0;
            for (int k = 0; k < 60; k++) image_monde();
        }
        en_combat = 1;
        static const u16 D[][2] = {{MAP_SENTIER, 0}, {MAP_SENTIER, 900}, {MAP_BOIS, 0},    {MAP_CRETE, 0},
                                   {MAP_CRETE, 900}, {MAP_FRANCHE, 0},   {MAP_ENCRIER, 0}, {MAP_DUNES, 0},
                                   {MAP_MARAIS, 0},  {MAP_BRAISES, 0},   {MAP_GROTTE, 0},  {MAP_TOUR1, 0},
                                   {MAP_PHARE1, 0},  {MAP_ENGLOUTI1, 0}, {MAP_BIBLI1, 0},  {MAP_BLANC, 0},
                                   {MAP_MAISON, 0}};
        for (int i = 0; i < 17; i++) { // chaque décor : cent vingt images, dont un coup reçu
            partie.temps = D[i][1];
            charge_carte(D[i][0], 5, 5, 0);
            efface_ecran();
            charge_combat();
            Echo w = nouvel_echo(i * 9 + 2, 50);
            w.iris = i & 1;
            entre_en_scene(&adverse, &w, 0);
            entre_en_scene(&allie, &partie.equipe[i % 6], 1);
            adverse.x = 152;
            allie.x = 28;
            affiche_etats();
            cadre(0, 112, 240, 48);
            images_combat(20);
            elan(&allie, i % 7);
            images_combat(20);
            impact(&adverse, i % 7, i & 1);
            images_combat(120 - image % 120);
        }
        en_combat = 0;
        for (;;) image_suivante();
    }
#endif
    dessine_monde();
    menu_claude();
    triche_resultat(4, 41);
    triche_resultat(1, 41);
    menu_marche();
    menu_sac(0, &t);
    menu_echodex();
    menu_refuge();
    menu_histoire();
    menu_medailles();
    menu_options();
    recharge_monde();
    dessine_monde();
    choix_difficulte();
    resume(&partie.equipe[2]);
    efface_ecran();
    for (;;) {
        int d = 0;
        (void)d;
        voyage_vers(MAP_ARENE);
        attend(60);
        voyage_vers(MAP_PALIM);
        attend(60);
    }
}
#endif
