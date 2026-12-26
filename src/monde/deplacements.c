// Marcher, suivre, et revenir au dernier lieu de soin après une défaite.

// Numéro du personnage sur une case, ou 0.
static int entite_en(int x, int y) {
    for (int i = 2; i < nb_entites; i++)
        if (entites[i].actif && entites[i].x == x && entites[i].y == y) return i;
    return 0;
}

static void suit(int px, int py) {
    LANTERNE.px += (px - LANTERNE.px) / 6 + ((px > LANTERNE.px) - (px < LANTERNE.px));
    LANTERNE.py += (py - LANTERNE.py) / 6 + ((py > LANTERNE.py) - (py < LANTERNE.py));
}

static void avance_lanterne(void) {
    static const s8 ox[4] = {11, -11, 13, -13}, oy[4] = {-3, 3, 1, 1};
    suit(HEROS.px + ox[HEROS.dir], HEROS.py + oy[HEROS.dir]);
}

// Ce qu'un pas soulève : des feuilles dans les herbes, de la poussière quand on court.
static void traces_de_pas(const Entite *e, int sp) {
    int x = e->px + 8 - vue_x, y = e->py + 12 - vue_y;
    if (type_de_case(e->x, e->y) & 2)
        for (int i = 0; i < 3; i++) etincelle(E_FEUILLE, x, y, i * 10 - 10, -16 - (int)hasard(8), 2, 16);
    else if (sp > 1 && e == &HEROS)
        etincelle(E_POUSSIERE, x - DX[e->dir] * 6, y + 2, -DX[e->dir] * 4, -4, 0, 12);
}

// Avance d'une case. sp : pixels par image (1 marche, 2 course).
static void fait_un_pas(Entite *e, int d, int sp) {
    e->dir = d;
    for (int i = 0; i < 16; i += sp) {
        e->px += DX[d] * sp;
        e->py += DY[d] * sp;
        e->anim += sp;
        if (!e->anim) e->anim = 32;
        avance_lanterne();
        image_monde();
    }
    e->x += DX[d];
    e->y += DY[d];
    if (e == &HEROS) bruit_de_pas(type_de_case(e->x, e->y) & 2, carte->ambiance, sp > 1);
    traces_de_pas(e, sp);
}

static void marche(Entite *e, int d, int n) {
    while (n--) fait_un_pas(e, d, 1);
    e->anim = 0;
    image_monde();
}

// Point d'exclamation au-dessus d'un personnage.
static void bulle(Entite *e) {
    joue_son(SON_REPERE);
#ifdef __3DS__
    // en volume, elle flotte au-dessus de la tête
    scene.bulle = e - entites + 1;
    for (int k = 0; k < 34; k++) image_monde();
    scene.bulle = 0;
    return;
#endif
    dessine_monde();
    int bx = e->px + decalage_x * 0, i;
    (void)bx;
    for (i = 8; i < 28; i++)
        if (sprites[i].actif && sprites[i].tuile == (e - entites) * 16) break;
    int x = sprites[i].x, y = sprites[i].y - 6;
    static const s8 H[] = {6, 2, -2, -4, -3, 0}; // elle surgit et rebondit
    for (int k = 0; k < 34; k++) {
        if (k < 12 && !(k & 1)) {
            rectangle(x, y - 5, 16, 28, 0);
            int Y = y + H[k / 2];
            cadre(x, Y, 16, 16);
            rectangle(x + 7, Y + 4, 2, 5, ROUGE);
            rectangle(x + 7, Y + 10, 2, 2, ROUGE);
        }
        image_monde();
    }
    rectangle(x, y - 5, 16, 28, 0);
}

// Point de retour après une défaite, avec la ville où mène sa porte.
static void note_lieu_de_soin(void) {
    partie.soin_carte = partie.carte;
    partie.soin_x = HEROS.x;
    partie.soin_y = HEROS.y;
    memcpy(partie.soin_retour, &partie.retour_carte, 3);
}

// Le Fil du retour : on rentre au dernier lieu de soin, sans rien soigner.
static void suit_le_fil(void) {
    joue_son(SON_PORTE);
    fondu_vers(16);
    memcpy(&partie.retour_carte, partie.soin_retour, 3);
    charge_carte(partie.soin_carte, partie.soin_x, partie.soin_y, 1);
    efface_ecran();
    dessine_monde();
    fondu_vers(0);
}

// Après une défaite : retour au dernier lieu de soin.
static void retour_au_soin(void) {
    memcpy(&partie.retour_carte, partie.soin_retour, 3);
    charge_carte(partie.soin_carte, partie.soin_x, partie.soin_y, 1);
    soigne_tout();
    efface_ecran();
    fondu_vers(0);
    image_monde();
    dit("CLAUDE|Tout le monde est soigné, respire. Perdre n'efface rien de ce que vous avez appris. On "
        "repart quand tu veux.");
}
