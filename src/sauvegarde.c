// Écrire et relire la partie. Une somme de contrôle écarte les sauvegardes abîmées.

// Somme de contrôle de la sauvegarde.
static u32 somme(const void *v, u32 n) {
    u32 s = 0x4C554555;
    const u8 *p = v;
    for (u32 i = 8; i < n; i++) s = (s << 5 | s >> 27) ^ p[i];
    return s;
}

// Écrit la partie.
static void sauvegarde(void) {
    partie.magie = 0x4C554533;
    partie.controle = somme(&partie, sizeof partie);
    ecrit_sauvegarde(&partie, sizeof partie);
}

static int charge_version1(void) { // convertit une partie de la première version
    static PartieV1 o;
    lit_sauvegarde(&o, sizeof o);
    if (o.magie != 0x4C554531 || o.controle != somme(&o, sizeof o) || o.nb_equipe > 6 || o.nb_refuge > 30)
        return 0;
    memset(&partie, 0, sizeof partie);
    partie.temps = o.temps;
    memcpy(partie.nom, o.nom, 10);
    partie.carte = o.carte;
    partie.x = o.x;
    partie.y = o.y;
    partie.dir = o.dir;
    partie.retour_carte = o.retour_carte;
    partie.retour_x = o.retour_x;
    partie.retour_y = o.retour_y;
    partie.soin_carte = o.soin_carte;
    partie.soin_x = o.soin_x;
    partie.soin_y = o.soin_y;
    memcpy(partie.soin_retour, o.soin_retour, 3);
    partie.depart = o.depart;
    partie.nb_equipe = o.nb_equipe;
    partie.nb_refuge = o.nb_refuge;
    memcpy(partie.objets, o.objets, 6);
    partie.lumens = o.lumens;
    partie.sort_miroir = o.sort_miroir;
    partie.difficulte = 1;
    memcpy(partie.drapeau, o.drapeau, 8);
    memcpy(partie.drapeau + 16, o.drapeau + 8, 8);
    memcpy(partie.vus, o.vus, 4);
    memcpy(partie.accordes, o.accordes, 4);
    memcpy(partie.equipe, o.equipe, sizeof o.equipe);
    memcpy(partie.refuge, o.refuge, sizeof o.refuge);
    for (int i = 0; i < NB_CHAPITRES; i++)
        if (CHAPITRES[i].drapeau && drapeau(CHAPITRES[i].drapeau)) partie.chapitre = i;
    return 1;
}

// Relit la partie, quelle que soit sa version. Rend 0 s'il n'y en a pas de valable.
static int charge_partie(void) {
    lit_sauvegarde(&partie, sizeof partie);
    if (partie.magie == 0x4C554533 && partie.controle == somme(&partie, sizeof partie)) return 1;
    if (partie.magie == 0x4C554532 && partie.controle == somme(&partie, TAILLE_V2)) {
        memset(&partie.options, 0, (u8 *)(&partie + 1) - &partie.options);
        return 1;
    } // version 2 : la suite n'existait pas
    if (charge_version1()) return 1;
    memset(&partie, 0, sizeof partie);
    return 0;
}
