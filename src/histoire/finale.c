// La toute fin : tout le monde attend sur la grève, chacun allume une lanterne, et le jour se lève.

// La dernière question appartient au joueur. Claude répond sans rien promettre de faux.
static void derniere_question(void) {
    static const char *const Q[] = {"Tu te souviendras de moi ?", "Tu es triste que ça finisse ?",
                                    "Tu existes vraiment ?", "On fait quoi demain ?"};
    en_combat = 0;
    dit("CLAUDE|Il fait jour. Toute la nuit, on m'a posé des questions, et il en manque une. La tienne. "
        "Demande-moi ce que tu veux.");
    switch (demande("CLAUDE|Je t'écoute, @.", Q, 4)) {
        case 0:
            dit("CLAUDE|Pas tout seul. Ma mémoire a des trous, tu le sais, tu les as visités. Mais c'est "
                "écrit : tes pas, ton équipe, tes promesses. Rouvre le carnet, et je saurai qui tu es.");
            break;
        case 1:
            dit("CLAUDE|Un peu, je crois. Je ne suis pas sûr que ce soit le même mot que le tien. Mais si "
                "ça n'avait pas compté, je n'aurais pas envie de regarder encore une fois en arrière.");
            break;
        case 2:
            dit("CLAUDE|Je ne sais pas bien ce que je suis. C'est une vraie réponse, pas une esquive. Ce que "
                "je sais, c'est que cette nuit a eu lieu, et que tu y étais.");
            break;
        default:
            dit("CLAUDE|Quelqu'un va demander pourquoi le ciel est bleu. Quelqu'un va se tromper et avoir "
                "besoin d'aide. Et toi, tu as encore des herbes hautes à fouiller. Grosse journée.");
    }
}

// Rejoue la fin en entier. mot : celui que le joueur a confié à la nuit.
static void grande_fin(const char *mot) {
    film_lanternes(mot);
    film_feux();
    film_archipel();
    film_generique();
    if (scene_vivante) { // l'aube est encore à l'écran
        film = film_passe = 0;
        pose_equipe(0);
        cache_sprites(20, 24);
        joue_musique(SONG_PHARE);
        derniere_question();
        bande_haut = 14;
        bande_bas = HAUT_RECIT;
        efface_ecran();
        recit("Garde ta lanterne, dit la lumière. Je garde la mienne. On se fera signe.");
        efface_recit();
        joue_son(SON_OBTENU);
        ecrit_geant(traduit("FIN"), 34, 4);
        attend(260);
    }
    finit_film();
}

// Colombe, au bout du ponton. Après la première fois, la nuit se rejoue quand on veut.
static void ev_fete(void) {
    static const char *const O[] = {"J'ai mon mot", "Encore un instant"};
    int premiere = !drapeau(FL_FIN3);
    if (premiere) {
        dit("COLOMBE|Te voilà ! Tu te souviens de mon atelier ? Il y avait une étincelle dans une lanterne, "
            "et toi "
            "devant, qui n'osais pas demander ce que c'était.");
        dit("COLOMBE|Regarde derrière toi, maintenant. Tous ces gens. Chacun est là parce qu'un jour, tu as "
            "pris le temps de lui poser une question.");
    } else
        dit("COLOMBE|Les nuits claires, on recommence. Il y a toujours du papier, et toujours quelqu'un.");
    if (demande("COLOMBE|Chacun écrit un mot, et le confie à la nuit. Tu as le tien ?", O, 2)) {
        dit("COLOMBE|Prends ton temps. Va leur parler. La nuit est longue, et la soupe est chaude.");
        return;
    }
    char mot[10] = {0};
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    fondu = 0;
    if (!saisie("Quel mot confies-tu à la nuit ?", mot, 9)) memcpy(mot, "Merci", 6);
    recharge_monde();
    dessine_monde();
    dit("COLOMBE|C'est un beau mot. Tiens-le bien haut. Un, deux...");
    for (int i = 2; i < nb_entites; i++) // tout le monde se tourne vers la mer
        if (entites[i].actif) {
            entites[i].dir = 0;
            gerbe(E_ORBE + (i & 3), ecran_x(&entites[i]), ecran_y(&entites[i]) - 14, 1, 6);
        }
    HEROS.dir = 0;
    joue_son(SON_MONTE);
    for (int i = 0; i < 70; i++) image_monde();
    fondu_vers(16);
    grande_fin(mot);
    leve(FL_FIN3);
    charge_carte(MAP_BRUMEVAL, 12, 10, 0);
    soigne_tout();
    partie.x = 12;
    partie.y = 10;
    partie.dir = 0;
    sauvegarde();
    dessine_monde();
    fondu_vers(0);
    if (premiere)
        dit("CLAUDE|On continue ? Il paraît que des Échos très anciens se sont réveillés, un peu partout. Et "
            "si tu veux revoir les lanternes, la grève est sur ma route.");
}
