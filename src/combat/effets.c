// Effets visuels des capacités.

// Fait trembler le décor.
static void secousse(int n) {
    if (partie.options & OPT_NOANIM) return;
    for (int i = 0; i < n; i++) {
        decalage_x = (i & 2 ? 3 : -3) * (n - i) / n;
        decalage_y = (i & 1 ? 2 : -2) * (n - i) / n;
        images_combat(1);
    }
    decalage_x = decalage_y = 0;
}

static int zigzag(int p, int n) {
    p %= 2 * n;
    return p < n ? p - n / 2 : n + n / 2 - p;
}

static void particules(Camp *a, Camp *d, int t,
                       int big) { // particules de l'attaquant vers la cible ; chaque humeur a sa trajectoire
    if (partie.options & OPT_NOANIM) return;
    int x0 = a->x + 24, y0 = a->y + 24, x1 = d->x + 24, y1 = d->y + 22, N = big ? 10 : 6;
    static const s8 CX[8] = {0, 3, 4, 3, 0, -3, -4, -3}, CY[8] = {-4, -3, 0, 3, 4, 3, 0, -3};
    for (int f = 0; f < 34 + N; f++) {
        for (int i = 0; i < N; i++) {
            int p = f * 2 - i * (big ? 4 : 6);
            if (p < 0 || p > 40) {
                sprites[8 + i].actif = 0;
                continue;
            }
            int s = 0, u = 0, c = p < 20 ? p : 40 - p, X = x0 + (x1 - x0) * p / 40,
                Y = y0 + (y1 - y0) * p / 40;
            switch (t) {
                case 0: s = (i % 3 - 1) * 8; break; // Raison : lignes bien rangées
                case 1:
                    s = (int)hasard(21) - 10;
                    u = (int)hasard(15) - 7;
                    break;                                    // Chaos : n'importe où
                case 2: s = zigzag(p + i * 4, 12) * 2; break; // Rêve : une vague
                case 3:
                    X = x1 + CX[i & 7] * (40 - p) / 4;
                    Y = y1 + CY[i & 7] * (40 - p) / 4;
                    break;                               // Silence : un cercle qui se referme
                case 4: s = -c * 2 + (i & 1) * 6; break; // Coeur : une grande arche
                case 5: s = (i - N / 2) * p / 8; break;  // Verbe : un cône de mots
                default: s = (i & 1 ? 1 : -1) * c * (i + 1) / 4;
            }
            place_sprite(8 + i, X + u, Y + s, 512 + t * 4, 0, 3 + t, 0);
        }
        images_combat(1);
    }
    cache_sprites(8, 8 + N);
    if (big) {
        joue_son(SON_FRACAS);
        secousse(16);
    }
}

// Où viser le milieu d'un Écho.
static int milieu_x(const Camp *s) { return s->x + 32; }

static int milieu_y(const Camp *s) { return s->y + 34; }

#define COULEUR(r, v, b) ((r) >> 3 | (v) >> 3 << 5 | (b) >> 3 << 10)

// La lumière propre à chaque humeur.
static const struct {
    u16 couleur;
    u8 motif;
} ECLATS[7] = {{COULEUR(40, 200, 180), CARRES},   {COULEUR(255, 190, 60), RAYONS},
               {COULEUR(170, 130, 255), ANNEAUX}, {COULEUR(150, 165, 210), ANNEAUX},
               {COULEUR(255, 110, 120), ANNEAUX}, {COULEUR(90, 160, 255), RAYONS},
               {COULEUR(230, 220, 190), ANNEAUX}};

// Ce qui jaillit d'un coup reçu, selon l'humeur de la capacité.
static void impact(const Camp *d, int humeur, int fort) {
    static const u8 G[7] = {E_ETOILE, E_LUCIOLE, E_ORBE + 3, E_FLOCON, E_COEUR, E_GOUTTE, E_POUSSIERE};
    if (partie.options & OPT_NOANIM) return;
#ifdef __3DS__
    scene.camps[d->tuile].choc = 24;
    scene.regard = d->tuile + 1;
    scene.regard_duree = 44;
    scene.lumiere_choc = ECLATS[humeur].couleur;
#endif
    gerbe(G[humeur], milieu_x(d), milieu_y(d), fort ? 16 : 9, fort ? 44 : 28);
    lance_motif(ECLATS[humeur].motif, milieu_x(d), milieu_y(d), ECLATS[humeur].couleur, fort ? 40 : 24);
}

// L'attaquant rassemble sa lumière avant de frapper.
static void elan(const Camp *a, int humeur) {
#ifdef __3DS__
    scene.camps[a->tuile].elan = 24;
    scene.regard = a->tuile + 1; // la caméra s'approche de lui, puis de sa cible
    scene.regard_duree = 26;
    scene.lumiere_choc = ECLATS[humeur].couleur;
#endif
    lance_motif(ANNEAUX, milieu_x(a), milieu_y(a), attenue(ECLATS[humeur].couleur, 10), 18);
}

// Flèches qui montent ou descendent : une valeur change.
static void fleches(const Camp *s, int monte) {
    if (partie.options & OPT_NOANIM) return;
    pluie_d_etincelles(monte ? E_HAUT : E_BAS, s->x + 10, monte ? s->y + 52 : s->y + 8, 44, 9,
                       monte ? -1 : 1);
    lance_motif(ANNEAUX, milieu_x(s), milieu_y(s), monte ? COULEUR(90, 200, 120) : COULEUR(120, 90, 190), 26);
    images_combat(16);
}

// Du monde au combat. genre : 0 Écho sauvage, 1 dresseur, 2 grand dresseur.
static void transition(int genre) {
    for (int i = 0; i < 2; i++) {
        fondu_vers(-12);
        fondu_vers(0);
    }
    if (genre == 0)
        for (int i = 1; i <= 15; i++) { // les herbes se referment, une rangée sur deux
            for (int j = 0; j < 10; j++) rectangle(j & 1 ? 240 - i * 16 : 0, j * 16, i * 16, 16, NUIT);
            image_suivante();
        }
    else if (genre == 1)
        for (int i = 0; i < 25; i++) { // un damier en diagonale
            for (int j = 0; j < 10; j++) rectangle((i - j) * 16, j * 16, 16, 16, j & 1 ? NUIT : ENCRE);
            image_suivante();
        }
    else
        for (int i = 1; i <= 20; i++) { // deux mâchoires, puis un trait de lumière
            rectangle(0, 0, 240, i * 4, NUIT);
            rectangle(0, 160 - i * 4, 240, i * 4, NUIT);
            if (i > 16) rectangle(0, 78, 240, 4, ORANGE);
            attend(1 + (i > 16));
        }
    fondu = 16;
    image_suivante();
}

// Étincelles d'un Écho irisé.
static void eclat(Camp *s) {
    static const s8 X[6] = {6, 40, 22, 2, 44, 24}, Y[6] = {8, 4, 26, 38, 34, -4};
    joue_son(SON_OBTENU);
    for (int f = 0; f < 48; f++) {
        for (int i = 0; i < 6; i++)
            if ((f + i * 5) % 16 < 8)
                place_sprite(8 + i, s->x + X[i], s->y + Y[i] + 4 - (f >> 4), TUILE_PARTICULES + 4 * 4, 0, 14,
                             0);
            else
                sprites[8 + i].actif = 0;
        images_combat(1);
    }
    cache_sprites(8, 14);
}
