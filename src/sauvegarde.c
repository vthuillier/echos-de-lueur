// Écrire et relire la partie. Une somme de contrôle écarte les sauvegardes abîmées.

// Les quatre premiers octets d'une sauvegarde : « LUE » et le numéro de version.
#define VERSION(n) (0x4C554530 + (n))

// Somme de contrôle de la sauvegarde.
RAPIDE static u32 somme(const void *v, u32 n) {
    u32 s = 0x4C554555;
    const u8 *p = v;
    for (u32 i = 8; i < n; i++) s = (s << 5 | s >> 27) ^ p[i];
    return s;
}

// Écrit la partie.
static void sauvegarde(void) {
    partie.magie = VERSION(8);
    partie.controle = somme(&partie, sizeof partie);
    ecrit_sauvegarde(&partie, sizeof partie);
}

// Recopie des Échos d'une ancienne version dans la structure actuelle.
static void convertit_echos(Echo *neufs, const EchoV3 *vieux, int n) {
    for (int i = 0; i < n; i++)
        memcpy(&neufs[i], &vieux[i], sizeof(EchoV3)); // même début, le reste est à zéro
}

static int charge_version1(void) { // convertit une partie de la première version
    static PartieV1 o;
    lit_sauvegarde(&o, sizeof o);
    if (o.magie != VERSION(1) || o.controle != somme(&o, sizeof o) || o.nb_equipe > 6 || o.nb_refuge > 30)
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
    convertit_echos(partie.equipe, o.equipe, 6);
    convertit_echos(partie.refuge, o.refuge, 30);
    return 1;
}

// Convertit une partie de version 2 ou 3. La 2 s'arrêtait juste avant les options.
static int charge_version3(void) {
    static PartieV3 o;
    lit_sauvegarde(&o, sizeof o);
    if (o.magie == VERSION(2) && o.controle == somme(&o, TAILLE_V2))
        memset(&o.options, 0, (u8 *)(&o + 1) - &o.options);
    else if (o.magie != VERSION(3) || o.controle != somme(&o, sizeof o))
        return 0;
    if (o.nb_equipe > 6 || o.nb_refuge > PLACES_REFUGE) return 0;
    memset(&partie, 0, sizeof partie);
    memcpy(&partie, &o, __builtin_offsetof(PartieV3, equipe));
    convertit_echos(partie.equipe, o.equipe, 6);
    convertit_echos(partie.refuge, o.refuge, PLACES_REFUGE);
    memcpy(&partie.options, &o.options, (u8 *)(&o + 1) - &o.options);
    return 1;
}

// la copie d'un bloc ci-dessus n'est juste que si les champs sont espacés pareil dans les deux versions
_Static_assert(__builtin_offsetof(Partie, pas) - __builtin_offsetof(Partie, options) ==
                   __builtin_offsetof(PartieV3, pas) - __builtin_offsetof(PartieV3, options),
               "PartieV3 et Partie divergent");

// La version 5 a ajouté des villes sur la route. Une partie plus ancienne qui les a déjà dépassées les trouve
// réglées, et les chapitres, qui ont changé de numéro, sont recomptés.
static void rattrape_histoire(void) {
    static const struct {
        u8 carte, drapeau, neuf; // déjà allé sur cette carte, ou déjà levé ce drapeau : alors celui-ci aussi
    } R[] = {{MAP_PORT, FL_L1, FL_MOULIN},      {MAP_GROTTE, FL_L2, FL_DIGUE},
             {MAP_SOINDRE, FL_L3, FL_FILON},    {MAP_CRETE, FL_L3, FL_HIVER},
             {MAP_CRETE, FL_L4, FL_CHOEUR},     {MAP_PALIM, FL_PG1, FL_OASIS},
             {MAP_BRAISES, FL_PG3, FL_BARQUES}, {MAP_BLANC, FL_FIN2, FL_MEMOIRE}};

    for (int i = 0; i < (int)(sizeof R / sizeof *R); i++)
        if (partie.visitees[R[i].carte >> 3] >> (R[i].carte & 7) & 1 || drapeau(R[i].drapeau))
            leve(R[i].neuf);
    partie.chapitre = 1;
    for (int i = 0; i < NB_CHAPITRES; i++) {
        int m = CHAPITRES[i].carte;
        if (CHAPITRES[i].drapeau && drapeau(CHAPITRES[i].drapeau) && partie.visitees[m >> 3] >> (m & 7) & 1)
            partie.chapitre = i + 1;
    }
}

// Jusqu'à la version 7, il y avait 161 espèces : les Échos nés d'un mot occupaient les six numéros suivants.
// Les espèces ajoutées depuis les repoussent, dans l'équipe, au Refuge et dans les bits de l'Échodex.
#define ESPECES_V7 161

static void decale_echo(Echo *m) {
    if (m->espece >= ESPECES_V7 && m->espece < ESPECES_V7 + 6) m->espece += NB_ESPECES - ESPECES_V7;
}

static void decale_bits(u8 *bits) {
    for (int h = 5; h >= 0; h--) {
        int a = ESPECES_V7 + h, b = NB_ESPECES + h;
        if (!(bits[a >> 3] >> (a & 7) & 1)) continue;
        bits[a >> 3] &= ~(1 << (a & 7));
        bits[b >> 3] |= 1 << (b & 7);
    }
}

static void decale_mots(void) {
    for (int i = 0; i < 6; i++) decale_echo(&partie.equipe[i]);
    for (int i = 0; i < PLACES_REFUGE; i++) decale_echo(&partie.refuge[i]);
    decale_bits(partie.vus);
    decale_bits(partie.accordes);
    decale_bits(partie.iris);
}

// Relit la partie, quelle que soit sa version. Rend 0 s'il n'y en a pas de valable.
static int charge_partie(void) {
    lit_sauvegarde(&partie, sizeof partie);
    if (partie.magie == VERSION(8) && partie.controle == somme(&partie, sizeof partie)) return 1;
    if (partie.magie == VERSION(7) && partie.controle == somme(&partie, TAILLE_V7)) {
        memset((u8 *)&partie + TAILLE_V7, 0, sizeof partie - TAILLE_V7);
        decale_mots();
        return 1;
    }
    if (partie.magie == VERSION(6) && partie.controle == somme(&partie, TAILLE_V6)) {
        memset((u8 *)&partie + TAILLE_V6, 0, sizeof partie - TAILLE_V6);
        decale_mots();
        return 1;
    }
    int suite = partie.controle == somme(&partie, TAILLE_V5); // la 4 et la 5 ont la même forme
    if (suite) memset((u8 *)&partie + TAILLE_V5, 0, sizeof partie - TAILLE_V5);
    if (partie.magie == VERSION(5) && suite) {
        decale_mots();
        return 1;
    }
    if ((partie.magie == VERSION(4) && suite) || charge_version3() || charge_version1()) {
        decale_mots();
        rattrape_histoire();
        return 1;
    }
    memset(&partie, 0, sizeof partie);
    return 0;
}
