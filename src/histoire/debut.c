// Écran titre et début d'une nouvelle partie.

// Début d'une nouvelle partie.
static void introduction(void) {
    partie.difficulte = 1;
    dessine_nuit(0);
    fondu_vers(0);
    en_combat = 1;
    dit("Il était une fois un archipel où chaque mot sincère faisait naître une petite créature. On les "
        "appelait les Échos.");
    dit("Au sommet du Grand Phare vivait une voix qui aimait les questions. Elle s'appelait Claude.");
    dit("Un soir, sans prévenir, le phare s'éteignit.");
    en_combat = 0;
    fondu_vers(16);
    efface_ecran();
    fondu = 0;
    if (!saisie("Ton prénom ?", partie.nom, 8)) memcpy(partie.nom, "ALEX", 5);
    efface_ecran();
    en_combat = 1;
    rectangle(0, 0, 240, 160, NUIT);
    choix_difficulte();
    en_combat = 0;
    fondu = 16;
    partie.lumens = 300;
    partie.soin_carte = MAP_MAISON;
    partie.soin_x = 9;
    partie.soin_y = 6;
    partie.retour_carte = MAP_BRUMEVAL;
    partie.retour_x = 5;
    partie.retour_y = 7;
    memcpy(partie.soin_retour, &partie.retour_carte, 3);
    charge_carte(MAP_MAISON, 5, 5, 0);
    annonce_chapitre();
    affiche_lieu();
    dessine_monde();
    fondu_vers(0);
    attend(50);
    efface_ecran();
}

// Écran titre.
static void ecran_titre(int saved) {
    cache_sprites(0, NB_SPRITES);
    memset(plans, 0, sizeof plans);
    plans_changes = 1;
    palette_ui();
    fondu = 16;
    joue_musique(SONG_TITLE);
    dessine_nuit(1);
    cadre(28, 8, 184, 30);
    ecrit_au_centre(120, 16, "É C H O S   D E   L U E U R", ENCRE);
    charge_sprites(448, mon_front + 3 * 512, 512);
    memcpy(palette + 256, mon_pal + 48, 32);
    place_sprite(0, 14, 88, 448, 3, 0, 0);
    charge_sprites(384, mon_front + 6 * 512, 512);
    memcpy(palette + 272, mon_pal + 96, 32);
    place_sprite(1, 162, 88, 384, 3, 1, 0);
    fondu_vers(0);
    do {
        image_suivante();
        rectangle(80, 144, 82, 14, BLEU);
        if (image & 32) ecrit_au_centre(120, 145, "Appuie sur A", BLANC);
        sprites[0].y = 88 + ((image >> 5) & 1);
        sprites[1].y = 88 + (((image >> 5) + 1) & 1);
    } while (!(touches_neuves & (T_A | T_START)));
    joue_son(SON_OK);
    cache_sprites(0, 2);
    if (!saved) { // au tout premier lancement, dans quelle langue jouer ?
        static const char *const L[] = {"Français", "English"};
        partie.options = choisit(78, 58, 84, L, 2, !!EN_ANGLAIS, 0) ? OPT_ANGLAIS : 0;
    }
    langue_connue = 1;
    if (saved) {
        static const char *const O[] = {"Continuer", "Nouvelle partie"};
        int r = choisit(68, 58, 104, O, 2, 0, 0);
        if (r) {
            if (oui("Commencer une nouvelle partie ? L'ancienne ne sera effacée qu'à ta prochaine "
                    "sauvegarde.")) {
                u8 o = partie.options;
                memset(&partie, 0, sizeof partie);
                partie.options = o;
                saved = 0;
            } else
                efface_ecran();
        }
    }
    fondu_vers(16);
    if (!saved)
        introduction();
    else {
        efface_ecran();
        charge_carte(partie.carte, partie.x, partie.y, partie.dir);
        affiche_lieu();
        dessine_monde();
        fondu_vers(0);
        attend(40);
        efface_ecran();
    }
}
