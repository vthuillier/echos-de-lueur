// Le phare la nuit, et les cartons de fin d'acte.

// Dessine le phare la nuit. lit : allumé ou non.
static void dessine_nuit(int lit) { // phare la nuit, dessiné sur le calque d'interface
    efface_ecran();
    rectangle(0, 0, 240, 160, NUIT);
    for (int i = 0; i < 40; i++) {
        int x = (i * 97 + 13) % 240, y = (i * 53 + 7) % 92;
        rectangle(x, y, 1, 1, i % 3 ? CLAIR : BLANC);
    }
    if (lit)
        for (int k = 0; k < 100; k++) {
            int w = 2 + k / 4;
            rectangle(130 + k, 50 - w / 2, 1, w, k < 60 ? CREME : JAUNE);
            rectangle(108 - k, 50 - w / 2, 1, w, k < 60 ? CREME : JAUNE);
        }
    rectangle(0, 118, 240, 42, BLEU);
    for (int i = 0; i < 18; i++) rectangle((i * 61) % 230, 122 + (i * 7) % 36, 10, 1, TURQUOISE);
    for (int y = 0; y < 9; y++) rectangle(80 - y * 3, 109 + y, 80 + y * 6, 1, SOMBRE);
    for (int y = 60; y < 112; y++) {
        int w = 18 + (y - 60) / 6;
        rectangle(120 - w / 2, y, w, 1, ((y - 60) / 10) & 1 ? ROUGE : BLANC);
        rectangle(120 + w / 6, y, w / 3, 1, ((y - 60) / 10) & 1 ? ROSE : CLAIR);
    }
    rectangle(108, 56, 24, 4, ENCRE);
    rectangle(112, 44, 16, 12, lit ? JAUNE : GRIS);
    rectangle(117, 46, 6, 8, lit ? BLANC : SOMBRE);
    for (int i = 0; i < 6; i++) rectangle(114 - i, 38 + i, 12 + i * 2, 1, ROUGE);
    rectangle(116, 102, 8, 10, ENCRE);
}

// Fait défiler les textes de fin.
static void cartons(const char *const *L, int n, int lit) { // cartons de fin sur la mer
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    memset(plans, 0, sizeof plans);
    plans_changes = 1;
    joue_musique(SONG_TITLE);
    dessine_nuit(lit);
    fondu_vers(0);
    if (!lit) {
        attend(70);
        joue_son(SON_OBTENU);
        fondu_vers(-16);
        dessine_nuit(1);
        fondu_vers(0);
        attend(120);
    }
    for (int i = 0; i < n; i++) {
        rectangle(0, 120, 240, 40, NUIT);
        ecrit_lignes(12, 122, 216, formate(L[i]), BLANC, 12);
        touches_neuves = 0;
        for (int k = 0; k < 300 && !(k > 30 && touches_neuves & T_A); k++) image_suivante();
    }
    fondu_vers(16);
    efface_ecran();
}

// Fin de l'acte I.
static void generique(void) {
    const char *L[] = {"Cette nuit-là, on vit la lumière jusqu'à Brumeval.",
                       "À Port-Question, on refit la queue pour demander pourquoi.",
                       partie.sort_miroir == 1
                           ? "Miroir apprend à dire non. Il s'entraîne sur les mouettes."
                           : "Le socle de Miroir est vide. Les enfants y posent des fleurs.",
                       "Noé tient un carnet de ses erreurs. Il en est fier.",
                       "Baptiste et Vesper se sont disputés tout l'hiver. Puis ils ont pris le thé.",
                       "Et tout au bout du faisceau, à l'est, là où les cartes ne montrent que de l'eau...",
                       "... quelqu'un, sur une plage, leva les yeux.   FIN DE L'ACTE I"};
    cartons(L, 7, 0);
    charge_carte(MAP_BRUMEVAL, 12, 10, 0);
    soigne_tout();
    partie.x = 12;
    partie.y = 10;
    partie.dir = 0;
    sauvegarde();
    dessine_monde();
    fondu_vers(0);
    dit("CLAUDE|@, le phare a éclairé une côte, à l'est. Une ville entière. Je connais chaque île de "
        "l'archipel, et celle-là... rien. Un trou dans ma mémoire, avec des bords bien nets.");
    dit("CLAUDE|On ne m'a pas seulement partagé en quatre. On m'a aussi retiré une page. Un marin vient "
        "d'accoster à Port-Question. Il saura peut-être.");
}
