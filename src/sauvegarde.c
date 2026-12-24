// Écrire et relire la partie. Une somme de contrôle écarte les sauvegardes abîmées.

// Les quatre premiers octets d'une sauvegarde : « LUE » et le numéro de version.
#define VERSION(n) (0x4C554530 + (n))

// Somme de contrôle de la sauvegarde.
static u32 somme(const void *v, u32 n) {
    u32 s = 0x4C554555;
    const u8 *p = v;
    for (u32 i = 8; i < n; i++) s = (s << 5 | s >> 27) ^ p[i];
    return s;
}

// Écrit la partie.
static void sauvegarde(void) {
    partie.magie = VERSION(4);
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
    for (int i = 0; i < NB_CHAPITRES; i++)
        if (CHAPITRES[i].drapeau && drapeau(CHAPITRES[i].drapeau)) partie.chapitre = i;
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

// Relit la partie, quelle que soit sa version. Rend 0 s'il n'y en a pas de valable.
static int charge_partie(void) {
    lit_sauvegarde(&partie, sizeof partie);
    if (partie.magie == VERSION(4) && partie.controle == somme(&partie, sizeof partie)) return 1;
    if (charge_version3() || charge_version1()) return 1;
    memset(&partie, 0, sizeof partie);
    return 0;
}
