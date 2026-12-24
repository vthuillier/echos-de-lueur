// Écran titre et début d'une nouvelle partie.

// Le premier matin : on ouvre les yeux, et Papa arrive.
static void reveil(void) {
    dessine_monde();
    bande_haut = bande_bas = 80;
    efface_ecran();
    fondu = 0;
    en_combat = 1; // pas de portrait : on a encore les yeux fermés
    dit("PAPA|@ ? @, réveille-toi !");
    en_combat = 0;
    bandes_vers(58, 14);
    bandes_vers(80, 8);
    attend(16);
    bandes_vers(14, 24);
    Entite *papa = &entites[2];
    bulle(papa);
    marche(papa, 2, 4);
    marche(papa, 1, 1);
    papa->dir = 2;
    HEROS.dir = 3;
    dit("PAPA|Tu as vu, cette nuit ? Non, bien sûr, tu dormais. Le Grand Phare s'est éteint.");
    dit("PAPA|Soixante ans que je le vois briller par cette fenêtre. Je n'avais jamais remarqué comme la mer "
        "est "
        "noire, sans lui.");
    saute(&HEROS);
    dit("PAPA|Et puis il y a eu cette étincelle, qui est tombée au sud du village. Colombe a couru dehors en "
        "chaussons pour la ramasser.");
    dit("PAPA|Elle a demandé à te voir, dès ton réveil. Son atelier est tout en bas du village. File ! Je "
        "garde "
        "ton petit déjeuner au chaud.");
    marche(papa, 0, 1);
    marche(papa, 3, 4);
    papa->dir = 0;
    bandes_vers(0, 7);
    dit("Croix pour marcher, A pour parler, START pour le menu.");
}

// Début d'une nouvelle partie.
static void introduction(void) {
    partie.difficulte = 1;
    film_ouverture();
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
    reveil();
}

// Écran titre.
static void ecran_titre(int saved) {
    fondu = 16;
    joue_musique(SONG_TITLE);
    efface_ecran();
    pose_tableau(TAB_PHARE, 0); // la caméra descend des étoiles jusqu'au phare
    vue.force = 0;
    vue.but = 16;
    travelling(0, 96, 200);
    fondu_vers(0);
    for (int i = 0; i < 200 && !(touches_neuves & (T_A | T_START)); i++) image_suivante();
    vue.n = 0;
    vue.x = 8;
    vue.y = 96;
    acteur_espece(0, 3, 14, 100, 0);
    acteur_espece(1, 6, 162, 100, 1);
    for (int i = 9; i >= 0; i--) { // le titre tombe et rebondit, les deux Échos sautent sur la falaise
        rectangle(0, 0, 240, 44, 0);
        cadre(28, 8 - i * i / 2, 184, 30);
        ecrit_au_centre(120, 16 - i * i / 2, "É C H O S   D E   L U E U R", ENCRE);
        sprites[4].y = sprites[5].y = 84 + i * 8;
        image_suivante();
    }
    gerbe(E_ETOILE, 120, 24, 20, 50);
    int calme = 0;
    do {
        image_suivante();
        rectangle(76, 143, 90, 16, 0);
        if (image & 32) {
            ecrit_au_centre(121, 146, "Appuie sur A", ENCRE);
            ecrit_au_centre(120, 145, "Appuie sur A", BLANC);
        }
        sprites[4].y = 84 - (image % 128 < 8 ? image % 8 : 0);
        sprites[5].y = 84 - ((image + 60) % 160 < 8 ? (image + 60) % 8 : 0);
        if (image % 50 == 0) etincelle(E_LUCIOLE, hasard(240), 120, (int)hasard(7) - 3, -6, 0, 90);
        if (++calme == 1500) { // personne ne joue : on raconte l'histoire, puis on revient
            film_ouverture();
            ecran_titre(saved);
            return;
        }
    } while (!(touches_neuves & (T_A | T_START)));
    joue_son(SON_OK);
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
    retire_tableau();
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
