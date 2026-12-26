// Le projecteur : montre un tableau peint (tools/tableaux.py), le fait vivre, et raconte par-dessus.
//
// Une cinématique s'écrit comme une suite de gestes, dans l'ordre où on les voit :
//
//     commence_film();
//     montre_tableau(TAB_PHARE, 0, 0);     le tableau apparaît
//     travelling(0, 96, 240);              la caméra glisse pendant que la suite se joue
//     recit("Il était une fois...");       le texte s'écrit en bas ; A avance
//     joue(60);                            on laisse vivre l'image une seconde
//     finit_film();
//
// START passe tout le film : chaque geste rend alors la main aussitôt.

#define HAUT_RECIT 38 // bande noire du bas, où s'écrit le récit

static struct {
    u8 tableau;
    u32 t;                          // images depuis l'apparition du tableau
    s16 x, y, x0, y0, x1, y1, i, n; // travelling en cours : i images faites sur n
    // Réglages que les scènes changent en direct ; chaque tableau en utilise quelques-uns.
    s16 force, but;       // éclat de la lumière, 0 à 16, et celui vers lequel elle va
    u16 couleur;          // couleur de la lumière
    u16 allumees;         // un bit par groupe de fenêtres ou de barques
    u8 niveau[14];        // éclat de chaque groupe, 0 à 16
    u8 orage;             // images restantes d'un éclair
    s16 leve;             // hauteur de la vague, ouverture du voile, ou chemin parcouru
    s16 nuit;             // obscurité de l'aube, 0 à 16
    s16 bouge_x, bouge_y; // secousse
} vue;

// ---- couleurs

// Mélange deux couleurs. f : 0 donne a, 16 donne b.
static u16 melange(u16 a, u16 b, int f) {
    if (f <= 0) return a;
    if (f >= 16) return b;
    int r = ((a & 31) * (16 - f) + (b & 31) * f) >> 4,
        v = ((a >> 5 & 31) * (16 - f) + (b >> 5 & 31) * f) >> 4,
        l = ((a >> 10 & 31) * (16 - f) + (b >> 10 & 31) * f) >> 4;
    return r | v << 5 | l << 10;
}

#define RVB(r, v, b) ((r) >> 3 | ((v) >> 3) << 5 | ((b) >> 3) << 10)
#define OR_CLAIR RVB(255, 214, 120)

static const u16 COULEUR_LUEUR[4] = {RVB(255, 190, 90), RVB(110, 170, 255), RVB(120, 235, 130),
                                     RVB(255, 120, 170)};

// Couleur n du plan de lumière.
static void eclaire(int n, u16 c, int f) { palette[32 + n] = melange(0, c, f); }

static const u16 *couleurs_tableau(void) { return tab_pal + vue.tableau * 48; }

// ---- la vie de chaque tableau

static void vit_phare(void) {
    int a = vue.t % 448; // un tour en 7 secondes, deux faisceaux opposés
    for (int k = 0; k < 14; k++) {
        int d = (k * 32 - a + 448) % 224; // 224 : un demi-tour
        if (d > 112) d = 224 - d;
        int f = 16 - d * 16 / 44;
        eclaire(k + 1, vue.couleur, f > 0 ? f * vue.force >> 4 : 0);
    }
    const u16 *p = couleurs_tableau() + 16;
    palette[16 + 14] = melange(p[14], RVB(255, 246, 200), vue.force);
    palette[16 + 15] = melange(p[15], RVB(255, 214, 120), vue.force);
}

static void vit_lampe(void) {
    int souffle = vue.force ? sinus(vue.t * 2) / 40 : 0;
    for (int k = 0; k < 14; k++) eclaire(k + 1, vue.couleur, (vue.force + souffle) * (14 - k) / 14);
    palette[16 + 14] = melange(couleurs_tableau()[16 + 14], RVB(255, 250, 220), vue.force);
}

static void vit_mots(void) {
    for (int k = 0; k < 14; k++) {
        int f = sinus(vue.t * 3 - k * 34) * 13 >> 7;
        eclaire(k + 1, vue.couleur, f > 0 ? f * vue.force * (18 - k) >> 8 : 0);
    }
}

// Groupes de fenêtres ou de lampes, chacun avec son niveau qui monte ou descend doucement.
static void vit_groupes(int n) {
    for (int k = 0; k < n; k++) {
        int but = vue.allumees >> k & 1 ? 16 : 0;
        if (!(vue.t & 1) && vue.niveau[k] != but) vue.niveau[k] += but ? 1 : -1;
    }
}

static void vit_village(void) {
    vit_groupes(6);
    for (int k = 0; k < 6; k++) {
        eclaire(k + 1, RVB(150, 96, 40), vue.niveau[k] - (sinus(vue.t * 5 + k * 40) > 90));
        palette[16 + 10 + k] = melange(couleurs_tableau()[16 + 10 + k], RVB(255, 220, 130), vue.niveau[k]);
    }
}

static void eclair(void) {
    vue.orage = 14;
    joue_son(SON_TONNERRE);
}

static void vit_miroir(void) {
    if (vue.force && vue.t % 170 == 120) eclair();
    int k = vue.t / 170 % 3, f = vue.orage > 10 ? 16 : vue.orage > 7 ? 2 : vue.orage;
    for (int i = 0; i < 3; i++) eclaire(1 + i, 0x7FFF, i == k ? f : 0);
    if (vue.orage) vue.orage--;
    for (int i = 0; i < 6; i++)
        eclaire(4 + i, vue.couleur,
                vue.force * (i < 3 ? 3 : 6 - i) / 6 + (vue.force ? sinus(vue.t * 3) / 50 : 0));
    ecart_x[0] = vue.t / 6; // les nuages filent
}

static void vit_vague(void) {
    vit_groupes(14);
    for (int k = 0; k < 14; k++)
        eclaire(k + 1, vue.couleur, vue.niveau[k] - (sinus(vue.t * 4 + k * 70) > 60) * 3);
    ecart_x[1] = vue.t / 2;
    ecart_y[1] = vue.leve + sinus(vue.t * 2) / 42;
}

static void vit_blanc(void) {
    static const u16 C[4] = {RVB(255, 190, 90), RVB(110, 170, 255), RVB(120, 235, 130), RVB(255, 120, 170)};
    for (int k = 0; k < 14; k++) {
        int f = 9 + (sinus(vue.t * 3 + k * 18) * 7 >> 7);
        eclaire(k + 1, C[k & 3], f * vue.force >> 4);
    }
    ecart_x[1] = vue.t / 3;
    ecart_y[1] = -vue.leve;
    ecart_y[2] = vue.t * vue.force / 20;
    ecart_y[0] = vue.t / 5;
}

static void vit_arene(void) {
    static const u16 C[5] = {RVB(110, 120, 255), RVB(255, 120, 130), RVB(255, 220, 130), RVB(120, 235, 180),
                             RVB(220, 130, 255)};
    for (int k = 0; k < 5; k++)
        for (int j = 0; j < 2; j++) {
            int f = sinus(vue.t * 3 + k * 51 + j * 128) >> 4;
            eclaire(1 + k * 2 + j, C[k], f > 0 ? (f + 4) * vue.force >> 4 : 0);
        }
    ecart_y[0] = sinus(vue.t * 6) > 70 && vue.force > 8; // le public saute
}

static void vit_rive(void) {
    for (int k = 0; k < 14; k++) {
        int f = sinus(vue.t + k * 73) * 8 >> 7;
        eclaire(k + 1, vue.couleur, f > 0 ? f * vue.force >> 4 : 0);
    }
}

static void vit_bateau(void) {
    ecart_x[0] = vue.t / 2;
    ecart_y[1] = ecart_y[2] = sinus(vue.t * 3) / 45;
    ecart_x[1] = ecart_x[2] = sinus(vue.t) / 20;
    eclaire(1, OR_CLAIR, 7 + sinus(vue.t * 4) / 40);
    for (int k = 0; k < 6; k++) eclaire(2 + k, 0x7FFF, sinus(vue.t * 5 + k * 43) >> 4);
    if (vue.t % 9 == 0) etincelle(E_GOUTTE, 74 + hasard(20), 130 - vue.y, -12 - (int)hasard(10), -20, 3, 16);
}

// Les ailes : la couleur k est leur k-ième position sur un quart de tour. vue.leve donne la vitesse.
static void vit_moulin(void) {
    static u16 angle;
    angle += vue.leve;
    for (int k = 0; k < 14; k++) {
        int d = (k * 16 - angle / 2 % 224 + 448) % 224;
        if (d > 112) d = 224 - d;
        eclaire(k + 1, RVB(150, 140, 120), d < 24 ? vue.force * (28 - d) / 28 : 0);
    }
    ecart_x[0] = vue.t / 8;
}

static void vit_hiver(void) {
    int souffle = vue.force ? sinus(vue.t * 3) / 50 : 0;
    for (int k = 0; k < 14; k++) eclaire(k + 1, OR_CLAIR, (vue.force + souffle) * (13 - k) / 18);
    palette[16 + 14] = melange(RVB(40, 40, 80), couleurs_tableau()[16 + 14], vue.force * 2);
    if (vue.t % 7 == 0) etincelle(E_FLOCON, hasard(256) - 8, 12, (int)hasard(7) - 3, 5 + hasard(5), 0, 120);
}

static void vit_desert(void) {
    vit_groupes(14);
    for (int k = 0; k < 14; k++)
        eclaire(k + 1, OR_CLAIR, vue.niveau[k] - (sinus(vue.t * 5 + k * 47) > 70) * 4);
    palette[16 + 7] = melange(couleurs_tableau()[16 + 7], RVB(90, 40, 90), 5 + sinus(vue.t * 3) / 26);
}

static void vit_mine(void) {
    for (int k = 0; k < 12; k++) {
        int f = sinus(vue.t * 2 + k * 61) * 13 >> 7;
        eclaire(k + 1, RVB(90, 220, 220), f > 0 ? f * vue.force >> 4 : 0);
    }
    if (vue.t % 40 == 0) etincelle(E_POUSSIERE, hasard(240), 34, 0, 6, 1, 60);
}

static void vit_lanternes(void) {
    vit_groupes(14);
    for (int k = 0; k < 14; k++)
        eclaire(k + 1, k % 5 == 3 ? RVB(255, 150, 120) : RVB(255, 184, 88),
                vue.niveau[k] - (sinus(vue.t * 3 + k * 53) > 60) * 3);
    ecart_y[2] = vue.t / 6; // elles montent, sans fin
}

// Le petit jour : vue.nuit descend de 14 à 0, les couleurs et les rayons arrivent. vue.leve fait défiler le chemin.
static void vit_aube(void) {
    const u16 *p = couleurs_tableau();
    for (int k = 1; k < 32; k++) {
        u16 c = k == 9 ? melange(p[9], p[5], vue.nuit) : p[k]; // la nuit, pas encore de soleil
        palette[k] = melange(c, RVB(10, 14, 52), vue.nuit * 7 / 8);
    }
    for (int k = 0; k < 14; k++) {
        int f = 7 + (sinus(vue.t + k * 73) * 4 >> 7);
        eclaire(k + 1, RVB(200, 130, 70), k & 1 ? f * (14 - vue.nuit) / 14 : 0);
    }
    ecart_x[1] = vue.leve;
}

// Un feu de camp : deux flammes se relaient, une petite entre les deux. vue.leve : s'il neige.
static void vit_feu(void) {
    const u16 *p = couleurs_tableau() + 16;
    int phase = vue.t / 7 % 4, souffle = sinus(vue.t * 5) / 60 + sinus(vue.t * 13) / 90;
    for (int k = 0; k < 14; k++) {
        int f = (vue.force + souffle) * (14 - k) / 22;
        eclaire(k + 1, RVB(255, 150, 60), f > 0 ? f : 0);
    }
    palette[16 + 10] = p[phase == 0 ? 13 : 2]; // une flamme éteinte a la couleur de la colline, derrière
    palette[16 + 11] = p[phase == 2 ? 13 : 2];
    if (vue.t % 11 == 0 && vue.force > 5)
        etincelle(E_LUCIOLE, 144 + hasard(14), 84, (int)hasard(7) - 3, -9 - (int)hasard(8), 0, 70);
    if (vue.leve && vue.t % 9 == 0)
        etincelle(E_FLOCON, hasard(256) - 8, 12, (int)hasard(7) - 3, 5 + hasard(5), 0, 120);
}

// Les six Premiers Mots : la couronne de lumière derrière eux bat du centre vers le bord, à leur couleur.
static void vit_premier(void) {
    static const u16 C[6] = {RVB(120, 200, 255), RVB(255, 150, 190), RVB(190, 150, 255),
                             RVB(90, 190, 190),  RVB(255, 160, 60),  RVB(110, 210, 255)};
    int h = vue.tableau - TAB_AXIARQUE;
    for (int k = 0; k < 14; k++) {
        int f = sinus(vue.t * 4 - k * 36) * 12 >> 7;
        eclaire(k + 1, C[h], f > 0 ? f * vue.force >> 4 : vue.force >> 3);
    }
    if (vue.t % 6 == 0 && vue.force > 4)
        etincelle(h == 4 ? E_LUCIOLE : E_ETOILE, hasard(240), 24 + hasard(96), (int)hasard(5) - 2,
                  -3 - (int)hasard(6), 0, 50);
}

static void (*const VIES[])(void) = {vit_phare,  vit_lampe, vit_mots,      vit_village, vit_miroir, vit_vague,
                                     vit_blanc,  vit_arene, vit_rive,      vit_bateau,  vit_moulin, vit_hiver,
                                     vit_desert, vit_mine,  vit_lanternes, vit_aube,    vit_feu,
                                     vit_premier, vit_premier, vit_premier,   vit_premier, vit_premier, vit_premier};

// Adoucit un mouvement : lent au départ et à l'arrivée. Rend de 0 à 256.
static int adouci(int i, int n) {
    int p = i * 256 / n;
    return p * p / 256 * (768 - 2 * p) / 256;
}

// Appelée à chaque image tant qu'un tableau est à l'écran, même pendant un dialogue.
static void vit_tableau(void) {
    vue.t++;
    if (vue.i < vue.n) {
        int f = adouci(++vue.i, vue.n);
        vue.x = vue.x0 + (vue.x1 - vue.x0) * f / 256;
        vue.y = vue.y0 + (vue.y1 - vue.y0) * f / 256;
    }
    if (vue.t % 3 == 0 && vue.force != vue.but) vue.force += vue.force < vue.but ? 1 : -1;
    if (vue.bouge_x) vue.bouge_x = -(vue.bouge_x - (vue.bouge_x > 0 ? 1 : -1) * !(vue.t & 3));
    decalage_x = vue.x + vue.bouge_x;
    decalage_y = vue.y;
    // les étoiles scintillent et l'eau miroite
    const u16 *p = couleurs_tableau();
    if (p[8] && vue.tableau != TAB_VAGUE && vue.tableau != TAB_BATEAU)
        palette[8] = melange(p[8], p[7], 8 + sinus(vue.t * 3) / 16);
    if (vue.tableau != TAB_ARENE && vue.tableau != TAB_BLANC && vue.tableau != TAB_LAMPE &&
        vue.tableau < TAB_MOULIN)
        palette[14] = melange(p[14], p[12], 6 + sinus(vue.t * 4) / 21);
    VIES[vue.tableau]();
}

// ---- les gestes

// Installe un tableau, écran noir, la caméra en (0, y). Ne fait pas le fondu.
static void pose_tableau(int tableau, int y) {
    cache_sprites(0, NB_SPRITES);
    memset(&vue, 0, sizeof vue);
    memset(ecart_x, 0, sizeof ecart_x);
    memset(ecart_y, 0, sizeof ecart_y);
    vue.tableau = tableau;
    vue.couleur = OR_CLAIR;
    vue.x = 8; // le tableau fait 256 pixels de large, l'écran 240
    vue.y = y;
    const Tableau *t = &TABLEAUX[tableau];
    charge_decor(t->tuiles, t->mots);
    memset(plans, 0, sizeof plans);
    for (int k = 0; k < 3; k++) memcpy(plans[k], t->carte + k * t->rangees * 32, t->rangees * 64);
    plans_changes = 1;
    memcpy(palette, couleurs_tableau(), 96);
    palette_ui();
    charge_particules();
    lumiere = 16;
    menu_ouvert = 0;
    scene_vivante = vit_tableau;
    vit_tableau();
}

// Fait apparaître un tableau en fondu.
static void montre_tableau(int tableau, int y, int force) {
    if (film_passe) return;
    fondu_vers(16);
    efface_ecran();
    if (film == 1) ecrit_a_droite(234, 1, "START : passer", GRIS); // au premier tableau seulement
    if (film) film = 2;
    pose_tableau(tableau, y);
    vue.force = vue.but = force;
    fondu_vers(0);
}

// Retire le tableau, écran noir. Au jeu de réinstaller le sien derrière.
static void retire_tableau(void) {
    fondu_vers(16);
    scene_vivante = 0;
    lumiere = 0;
    memset(ecart_x, 0, sizeof ecart_x);
    memset(ecart_y, 0, sizeof ecart_y);
    decalage_x = decalage_y = 0;
    cache_sprites(0, NB_SPRITES);
    memset(plans, 0, sizeof plans);
    plans_changes = 1;
    bande_haut = bande_bas = 0;
    efface_ecran();
}

static void commence_film(void) {
    fondu_vers(16);
    film = 1;
    film_passe = 0;
    bande_haut = 14;
    bande_bas = HAUT_RECIT;
    efface_ecran();
}

static void finit_film(void) {
    film = 0;
    retire_tableau();
    film_passe = 0;
    touches_neuves = 0;
}

// Laisse vivre l'image n fois.
static void joue(int n) {
    while (n-- > 0 && !film_passe) image_suivante();
}

// Lance un mouvement de caméra, qui se poursuit pendant les gestes suivants.
static void travelling(int x, int y, int n) {
    vue.x0 = vue.x;
    vue.y0 = vue.y;
    vue.x1 = x + 8;
    vue.y1 = y;
    vue.i = 0;
    vue.n = n;
}

static void lumiere_vers(int f) { vue.but = f; }

// Éclair blanc, puis retour à l'image.
static void flash(int force) {
    if (film_passe) return;
    fondu = -force;
    while (fondu < 0) {
        fondu++;
        image_suivante();
    }
}

// Écrit une phrase dans la bande du bas, sur deux lignes au plus, centrées. A avance ; sinon elle passe seule.
static void recit(const char *texte) {
    if (film_passe) return;
    const char *s = formate(texte), *debut = s;
    int longueur = 0;
    rectangle(0, 160 - HAUT_RECIT, 240, HAUT_RECIT, NUIT);
    touches_neuves = 0;
    for (int y = 126; *s; y += 14) {
        const char *fin = s, *e = s;
        int w = 0, largeur = 0;
        while (*e) { // jusqu'où va la ligne ?
            while (*e == ' ') w += largeur_lettre(*e++);
            for (const char *mot = fin_du_mot(e); e < mot;) w += largeur_lettre(*e++);
            if (w > 226) break;
            fin = e;
            largeur = w;
        }
        if (fin == s) fin = e;
        int x = 120 - largeur / 2;
        while (s < fin) {
            x += lettre(x, y, *s++, BLANC);
            if (!(touches & (T_A | T_B)) && !film_passe && (!(partie.options & OPT_FAST) || !((fin - s) & 3)))
                image_suivante();
        }
        while (*s == ' ') s++;
    }
    while (debut[longueur]) longueur++;
    touches_neuves = 0;
    for (int i = 70 + longueur * 3; i > 0 && !film_passe; i--) {
        image_suivante();
        if (touches_neuves & (T_A | T_B)) break;
    }
}

static void efface_recit(void) { rectangle(0, 160 - HAUT_RECIT, 240, HAUT_RECIT, NUIT); }

// Un mot s'écrit en grand espacement au milieu de l'image, lettre par lettre.
static void ecrit_mot(const char *mot, int y, int couleur) {
    if (film_passe) return;
    mot = traduit(mot);
    int w = -4;
    for (const char *s = mot; *s; s++) w += largeur_lettre(*s) + 4;
    int x = 120 - w / 2;
    for (; *mot && !film_passe; mot++) {
        lettre(x + 1, y + 1, *mot, ENCRE);
        joue_son(SON_BOUGE);
        etincelle(E_ETOILE, x + 4, y + 6, (int)hasard(9) - 4, -8, 0, 20);
        x += lettre(x, y, *mot, couleur) + 4;
        joue(6);
    }
}

static void efface_milieu(void) { rectangle(0, 14, 240, 160 - HAUT_RECIT - 14, 0); }

// ---- les acteurs : des Échos en grand, jusqu'à cinq à la fois

static void acteur(int i, const Echo *m, int x, int y, int miroir) {
    charge_dessin(320 + i * 64, m, VUE_FACE);
    memcpy(palette + 256 + i * 16, couleurs_de(m), 32);
    place_sprite(4 + i, x, y, 320 + i * 64, 3, i, 1);
    sprites[4 + i].miroir = miroir;
}

static void acteur_espece(int i, int espece, int x, int y, int miroir) {
    Echo m = {.espece = espece};
    if (!film_passe) acteur(i, &m, x, y, miroir);
}

// Peint un acteur d'une seule couleur. f : 0 ses vraies couleurs, 16 la silhouette.
static void silhouette(int i, const u16 *couleurs, u16 c, int f) {
    for (int k = 1; k < 16; k++) palette[256 + i * 16 + k] = melange(couleurs[k], c, f);
#ifdef __3DS__
    scene.dessins[5 + i].blanc = f;
    scene.dessins[5 + i].lumiere = c;
#endif
}

// Une silhouette de lumière prend ses couleurs.
static void revele(int i, const u16 *couleurs, int n) {
    for (int k = 0; k <= n && !film_passe; k++) {
        silhouette(i, couleurs, 0x7FFF, 16 - 16 * k / n);
        image_suivante();
    }
}

// Fait sauter un acteur sur place.
static void sautille(int i, int n) {
    int y = sprites[4 + i].y;
    while (n-- && !film_passe)
        for (int k = 0; k < 16 && !film_passe; k++) {
            sprites[4 + i].y = y - (k < 8 ? k : 15 - k);
            image_suivante();
        }
    sprites[4 + i].y = y;
}
