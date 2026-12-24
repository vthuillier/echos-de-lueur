// Fait défiler les écrans pour en prendre des images. Compilé avec -DVITRINE.

#ifdef VITRINE
static void vitrine(void) { // montre chaque menu ; les touches viennent du script
    memset(&partie, 0, sizeof partie);
    memcpy(partie.nom, "ALEX", 5);
    memset(partie.vus, 255, 32);
    memset(partie.accordes, 255, 32);
    partie.lumens = 54321;
    partie.chapitre = NB_CHAPITRES;
    partie.difficulte = 1;
    for (int f = 1; f < 82; f++) leve(f);
    for (int i = 0; i < NB_OBJETS; i++) partie.objets[i] = i + 3;
    memset(partie.visitees, 255, 16);
    for (int i = 0; i < 6; i++) accueille(nouvel_echo(30 + i * 21, 60 + i * 7));
    for (int i = 0; i < 40; i++) accueille(nouvel_echo(i * 4, 20 + i));
    partie.equipe[1].pv = 9;
    fondu = 0;
    int t;
    charge_carte(MAP_ENCRIER, 12, 12, 0);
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
    menu_carnet();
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
        for (int i = 0; i < 10; i++) {
            partie.temps = i == 9 ? 800 : 0;
            charge_carte(i == 9 ? MAP_PORT : i & 1 ? MAP_CRETE : MAP_SENTIER, 5, 5, 0);
            efface_ecran();
            charge_combat();
            Echo w = nouvel_echo(i * 13 + 2, 50);
            w.iris = i & 1;
            entre_en_scene(&adverse, &w, 0);
            entre_en_scene(&allie, &partie.equipe[i % 6], 1);
            adverse.x = 152;
            allie.x = 28;
            affiche_etats();
            cadre(0, 112, 240, 48);
            if (i == 8) {
                eclat(&adverse);
                images_combat(12);
            } else {
                particules(i & 1 ? &adverse : &allie, i & 1 ? &allie : &adverse, i % 7, i > 5);
            }
            while (image % 60) images_combat(1);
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
    menu_carnet();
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
