// Filmer dans la carte : la caméra quitte le héros, des bandes noires se ferment, quelqu'un entre en scène.

// Ferme ou ouvre les bandes noires, en n images. h = 80 ferme complètement les yeux.
static void bandes_vers(int h, int n) {
    int h0 = bande_haut;
    for (int i = 1; i <= n; i++) {
        bande_haut = bande_bas = h0 + (h - h0) * i / n;
        efface_ecran();
        if (monde_visible) dessine_monde();
        image_suivante();
    }
}

// La caméra glisse à (dx, dy) pixels du héros, en n images. (0, 0) la ramène. Une touche abrège.
static void regarde(int dx, int dy, int n) {
    int x0 = regard_x, y0 = regard_y;
    for (int i = 1; i <= n; i++) {
        if (touches_neuves & (T_A | T_B | T_START)) i = n;
        int f = adouci(i, n);
        regard_x = x0 + (dx - x0) * f / 256;
        regard_y = y0 + (dy - y0) * f / 256;
        image_monde();
    }
}

// Milieu d'un personnage à l'écran.
static int ecran_x(const Entite *e) { return e->px + 8 - vue_x; }

static int ecran_y(const Entite *e) { return e->py - vue_y; }

// Petit saut de joie ou de surprise.
static void saute(Entite *e) {
    int y = e->py;
    for (int i = 0; i < 16; i++) {
        e->py = y - (i < 8 ? i : 15 - i);
        image_monde();
    }
    e->py = y;
}

// Ajoute un personnage le temps d'une scène. Il disparaît au prochain changement de carte ou avec sort_de_scene.
static Entite *entre_personnage(int apparence, int x, int y, int d) {
    Entite *e = &entites[nb_entites++];
    place_entite(e, x, y, d, apparence);
    monde_a_recharger = 1;
    ciel(1);
    return e;
}

static void sort_de_scene(void) { entites[--nb_entites].actif = 0; }

// Remet la carte à l'écran après un tableau ou un combat.
static void retour_au_monde(void) {
    recharge_monde();
    joue_musique(carte->musique);
    dessine_monde();
    fondu_vers(0);
}

// Toute l'équipe est soignée : des coeurs et des étincelles vertes montent autour du héros.
static void soigne_en_scene(void) {
    soigne_tout();
    joue_son(SON_SOIN);
    for (int i = 0; i < 60; i++) {
        if (i % 4 == 0 && i < 44)
            etincelle(i % 12 ? E_HAUT : E_COEUR, ecran_x(&HEROS) - 14 + (int)hasard(28), ecran_y(&HEROS) + 10,
                      0, -14 - (int)hasard(8), 0, 24);
        fondu = i < 6 ? -i : i < 12 ? i - 12 : 0;
        avance_lanterne();
        image_monde();
    }
}
