// Le menu START.

// Le Sac, en promenade : deux objets n'agissent qu'une fois le menu fermé.
static void ouvre_le_sac(void) {
    int t;
    switch (menu_sac(0, &t)) {
        case IT_FIL: suit_le_fil(); break;
        case IT_APPAT:
            recharge_monde();
            dessine_monde(); // le combat s'ouvre sur la carte
            lance_rencontre();
            break;
        default: recharge_monde();
    }
}

// Menu ouvert par START.
static void menu_start(void) {
    static u8 last;
    const char *o[9];
    int id[9], n = 0;
    if (partie.nb_equipe) {
        o[n] = "Équipe";
        id[n++] = 0;
    }
    o[n] = "Sac";
    id[n++] = 1;
    o[n] = "Échodex";
    id[n++] = 2;
    if (drapeau(FL_PARLE)) {
        o[n] = "Claude";
        id[n++] = 3;
    }
    if (partie.nb_equipe) {
        o[n] = "Médailles";
        id[n++] = 6;
    }
    if (promesses_connues()) {
        o[n] = "Promesses";
        id[n++] = 8;
    }
    o[n] = "Options";
    id[n++] = 7;
    o[n] = "Sauver";
    id[n++] = 4;
    o[n] = "Fermer";
    id[n++] = 5;
    if (last >= n) last = 0;
    cadre(4, 132, 118, 24);
    ecrit(11, 137,
          formate("%d lumens  %d h %d", partie.lumens, (int)(partie.temps / 3600),
                  (int)(partie.temps / 60 % 60)),
          ENCRE);
    int r = choisit(160, 4, 76, o, n, last, 1);
    efface_ecran();
    if (r < 0) return;
    last = r;
    switch (id[r]) {
        case 0:
            menu_equipe(0);
            recharge_monde();
            break;
        case 1:
            ouvre_le_sac();
            break;
        case 2:
            menu_echodex();
            recharge_monde();
            break;
        case 3: menu_claude(); break;
        case 4:
            partie.x = HEROS.x;
            partie.y = HEROS.y;
            partie.dir = HEROS.dir;
            sauvegarde();
            joue_son(SON_OBTENU);
            dit("Partie sauvegardée.");
            break;
        case 6:
            menu_medailles();
            recharge_monde();
            break;
        case 8:
            menu_promesses();
            recharge_monde();
            break;
        case 7:
            menu_options();
            recharge_monde();
            break;
    }
}
