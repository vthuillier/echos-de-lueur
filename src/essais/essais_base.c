// Essais rapides : sauvegarde, capture, évolution.

static void essais_de_base(void) { // sauvegarde, accord, Refuge et évolution ; tstat[13] = 31 si tout va bien
    u32 ok = 0;
    memset(&partie, 0, sizeof partie);
    memcpy(partie.nom, "TEST", 5);
    partie.lumens = 1234;
    partie.equipe[0] = nouvel_echo(0, 14);
    partie.nb_equipe = 1;
    sauvegarde();
    memset(&partie, 0, sizeof partie);
    if (charge_partie() && partie.lumens == 1234 && partie.equipe[0].niveau == 14) ok |= 1;
    partie.lumens = 1;
    partie.magie = VERSION(5);
    ecrit_sauvegarde(&partie, sizeof partie);
    if (!charge_partie()) ok |= 2; // sauvegarde abîmée : refusée
    static PartieV1 o;
    memset(&o, 0, sizeof o);
    o.magie = VERSION(1);
    o.nb_equipe = 2;
    o.nb_refuge = 1;
    o.lumens = 77;
    Echo ancien = nouvel_echo(5, 30), autre = nouvel_echo(9, 7);
    memcpy(&o.equipe[1], &ancien, sizeof(EchoV3));
    memcpy(&o.refuge[0], &autre, sizeof(EchoV3));
    o.drapeau[FL_L4 >> 3] |= 1 << (FL_L4 & 7);
    o.drapeau[8 + (TR_ISIDORE >> 3)] |= 1 << (TR_ISIDORE & 7);
    o.accordes[1] = 4;
    o.controle = somme(&o, sizeof o);
    ecrit_sauvegarde(&o, sizeof o);
    if (charge_partie() && partie.lumens == 77 && partie.equipe[1].niveau == 30 &&
        partie.refuge[0].espece == 9 && drapeau(FL_L4) && !drapeau(FL_L3) &&
        drapeau(DRAPEAU_DRESSEUR(TR_ISIDORE)) && partie.accordes[1] == 4 && drapeau(FL_CHOEUR) &&
        !drapeau(FL_OASIS) && partie.chapitre == 1 && partie.difficulte == 1)
        ok |= 16; // ancienne partie convertie
    memset(&partie, 0, sizeof partie);
    partie.lumens = 55;
    partie.magie = VERSION(5);
    partie.controle = somme(&partie, TAILLE_V5);
    memset(partie.veillee, 7, 16); // ce qui suivait une vieille partie dans la mémoire ne compte pas
    ecrit_sauvegarde(&partie, sizeof partie);
    if (!charge_partie() || partie.lumens != 55 || partie.veillee[0]) ok &= ~16;
    leve(FL_LILA2);
    if (!drapeau(FL_LILA2) || drapeau(DRAPEAU_DRESSEUR(0))) ok &= ~16;
    memset(&partie, 0, sizeof partie);
    partie.difficulte = 1;
    partie.equipe[0] = nouvel_echo(0, 14);
    partie.nb_equipe = 1;
    en_combat = 1;
    charge_combat();
    Echo w = nouvel_echo(9, 5);
    w.pv = 1;
    entre_en_scene(&adverse, &w, 0);
    entre_en_scene(&allie, &partie.equipe[0], 1);
    adverse.x = 152;
    allie.x = 28;
    fondu = 0;
    int n = 0;
    while (!capture(IT_DIAPOR) && n < 40) n++;
    for (int i = 0; i < 7; i++) accueille(w);
    if (n < 40 && partie.nb_equipe == 6 && partie.nb_refuge == 2 && partie.accordes[1] & 2) ok |= 4;
    evolue(&partie.equipe[0]);
    if (partie.equipe[0].espece == 1) ok |= 8;
    bilan[13] = ok;
    en_combat = 0;
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
    memset(&partie, 0, sizeof partie);
}
