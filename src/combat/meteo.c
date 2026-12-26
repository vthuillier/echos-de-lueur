// La météo des combats. Six temps, plus le calme : chacun renforce une humeur, affaiblit celle d'en face sur la
// roue, et change une petite règle. Il vient du monde et dure tout le combat, ou de la Girouette pour cinq tours.

enum { CALME, SOLEIL, PLUIE, NEIGE, SABLE, BRUME, ETOILES, NB_TEMPS };

#define TOURS_APPELES 5        // durée d'un temps appelé, sans compter le tour où on l'appelle
#define PREMIER_SPRITE_CIEL 28 // 16 sprites, libres en combat : les mêmes que la pluie de la carte
#define TUILE_MOTIF_TEMPS 700  // juste après la dernière particule, avant les halos

// aime : l'humeur renforcée. r, v, b : la teinte du décor, sur 32.
static const struct {
    u8 aime, r, v, b;
    const char *nom, *annonce;
} TEMPS[NB_TEMPS] = {
    {6, 32, 32, 32, "", ""},
    {4, 36, 33, 27, "Soleil", "Grand soleil : Coeur plus fort, Chaos moins. Les soins portent mieux."},
    {2, 24, 26, 30, "Pluie", "Pluie : Rêve plus fort, Verbe moins. L'usure ne ronge plus."},
    {3, 31, 33, 37, "Neige", "Neige : Silence plus fort, Raison moins. Le Souffle revient mal."},
    {1, 36, 31, 23, "Sable", "Vent de sable : Chaos plus fort, Coeur moins. On vise moins bien."},
    {5, 30, 31, 32, "Brume", "Brume : Verbe plus fort, Rêve moins. Pas de coup critique."},
    {0, 30, 30, 36, "Étoiles", "Ciel étoilé : Raison plus fort, Silence moins. Plus de coups critiques."}};

static struct {
    u8 temps, fond, reste; // fond : celui du monde. reste : tours avant d'y revenir, 0 s'il ne finit pas
} ciel_combat;

// Ce qu'on voyait sur la carte juste avant. En intérieur et sous terre : calme.
static int temps_du_monde(void) {
    if (!dehors()) return CALME;
    if (carte->ambiance == MOOD_SNOW) return NEIGE;
    if (pleut()) return PLUIE;
    if (carte->ambiance == MOOD_SAND) return SABLE;
    if (carte->ambiance == MOOD_LAVA) return fait_nuit() ? CALME : SOLEIL;
    if (carte->ambiance == MOOD_MARSH) return BRUME;
    return fait_nuit() ? ETOILES : CALME;
}

// La pluie et le vent s'entendent encore, très bas, sous la musique.
static void son_du_temps(void) {
    int t = ciel_combat.temps;
    if (t == PLUIE)
        joue_ambiance(AMB_PLUIE, 22);
    else if (t == NEIGE || t == SABLE)
        joue_ambiance(AMB_VENT, 18);
    else
        joue_ambiance(-1, 0);
}

static void charge_motif_du_temps(void);

static void change_temps(int t) {
    ciel_combat.temps = t;
    charge_motif_du_temps();
    son_du_temps();
}

// Au début d'un combat.
static void commence_temps(void) {
    ciel_combat.fond = temps_du_monde();
    ciel_combat.reste = 0;
    change_temps(ciel_combat.fond);
}

// Après le combat : plus rien ne tombe, plus rien ne compte.
static void oublie_temps(void) {
    memset(&ciel_combat, 0, sizeof ciel_combat);
    joue_ambiance(-1, 0);
}

// Le temps favorable à une humeur, ou CALME s'il n'y en a pas.
static int temps_de(int humeur) {
    for (int t = SOLEIL; t < NB_TEMPS; t++)
        if (TEMPS[t].aime == humeur) return t;
    return CALME;
}

// La Girouette fait venir un temps. Celui du monde, lui, reste jusqu'au bout.
static void appelle_temps(int t) {
    ciel_combat.reste = t == ciel_combat.fond ? 0 : TOURS_APPELES + 1;
    change_temps(t);
}

// Un tour passe. Rend 1 si le temps appelé vient de finir.
static int passe_temps(void) {
    if (!ciel_combat.reste || --ciel_combat.reste) return 0;
    change_temps(ciel_combat.fond);
    return 1;
}

// Force d'une capacité de cette humeur sous ce temps, en centièmes.
static int force_du_temps(int humeur) {
    if (!ciel_combat.temps) return 100;
    int aime = TEMPS[ciel_combat.temps].aime;
    return humeur == aime ? 120 : humeur == (aime + 3) % 6 ? 85 : 100;
}

// Une chance sur combien de faire un coup critique : moins sous les étoiles.
static int chances_critique(int n) { return ciel_combat.temps == ETOILES ? n * 5 / 8 : n; }

// Teinte une couleur du décor.
static u16 teinte_meteo(u16 c) {
    int t = ciel_combat.temps;
    int r = (c & 31) * TEMPS[t].r >> 5, v = (c >> 5 & 31) * TEMPS[t].v >> 5, b = (c >> 10 & 31) * TEMPS[t].b >> 5;
    if (r > 31) r = 31;
    if (v > 31) v = 31;
    if (b > 31) b = 31;
    if (t == BRUME) r += (31 - r) >> 2, v += (31 - v) >> 2, b += (31 - b) >> 2; // tout pâlit
    return r | v << 5 | b << 10;
}

// L'étiquette en haut à droite : le nom du temps, à la couleur de l'humeur qu'il renforce.
static void affiche_temps(void) {
    rectangle(160, 1, 80, 16, 0);
    if (!ciel_combat.temps) return;
    const char *n = TEMPS[ciel_combat.temps].nom;
    int w = largeur_texte(n) + 8, x = 237 - w;
    rectangle(x - 1, 2, w + 2, 15, ENCRE);
    rectangle(x, 3, w, 13, COULEUR_HUMEUR[TEMPS[ciel_combat.temps].aime]);
    ecrit(x + 4, 3, n, ENCRE);
}

// Le dessin propre au temps qu'il fait, quand la petite particule des cartes ne se verrait pas : des flocons
// ombrés, des traits de sable bruns, des bancs de brume blancs.
static void charge_motif_du_temps(void) {
    static u32 g[32];
    int t = ciel_combat.temps;
    if (t != NEIGE && t != SABLE && t != BRUME) return; // les autres temps ne s'en servent pas
    memset(g, 0, sizeof g);
    for (int y = 0; y < 16; y++)
        for (int x = 0; x < 16; x++) {
            int c = 0;
            if (t == NEIGE) { // une petite croix blanche, avec son ombre bleue
                int d = (x - 3) * (x - 3) + (y - 3) * (y - 3), o = (x - 4) * (x - 4) + (y - 4) * (y - 4);
                c = d <= 2 ? 2 : o <= 2 ? 11 : 0;
            } else if (t == SABLE) // un trait couché
                c = y == 7 && x > 2 && x < 11 ? 5 : y == 8 && x > 5 && x < 13 ? 6 : 0;
            else if (t == BRUME && y > 4 && y < 12 && (x + y) & 1) // en trame, pour voir au travers
                c = y > 6 && y < 10 ? 2 : 1;
            g[(y >> 3) * 16 + (x >> 3) * 8 + (y & 7)] |= (u32)c << (x & 7) * 4;
        }
    charge_sprites(TUILE_MOTIF_TEMPS, g, 32);
}

// Ce qui tombe, file ou scintille, derrière les cadres. Tout se déduit du numéro d'image.
static void anime_meteo(void) {
    static const u8 COMBIEN[NB_TEMPS] = {0, 9, 16, 16, 16, 14, 9},
                    GENRE[NB_TEMPS] = {0, E_LUCIOLE, E_GOUTTE, E_FLOCON, E_SABLE, E_FUMEE, E_ETOILE};
    int t = ciel_combat.temps, n = partie.options & OPT_NOANIM ? 0 : COMBIEN[t];
    if (!t) return; // calme : ces sprites ne sont pas à nous
#ifdef __3DS__
    if (t == BRUME) n = 0; // de vraies nappes, en volume (plateforme/scene3d.c)
#endif
    for (int i = 0; i < 16; i++) {
        if (i >= n) {
            sprites[PREMIER_SPRITE_CIEL + i].actif = 0;
            continue;
        }
        int f = image + i * 977, x = i * 53 + i * i * 7, y = i * 31, tuile = TUILE_PARTICULES + GENRE[t] * 4;
        if (t == SOLEIL) // des grains de lumière qui montent
            y -= f / 3, x += (f >> 4) & 7;
        else if (t == PLUIE)
            y += f * 4, x -= f;
        else if (t == NEIGE) {
            y += f * (2 + (i & 1)) / 4, x += sinus(f * 2) / 24;
            if (i & 1) tuile = TUILE_MOTIF_TEMPS; // un flocon sur deux est plus gros
        }
        else if (t == SABLE) {
            x += f * (3 + (i & 1)), y += (f >> 3) & 3;
            if (i % 3) tuile = TUILE_MOTIF_TEMPS; // des traits, et quelques grains
        }
        else if (t == BRUME) { // deux par deux, pour de longs bancs
            x = (i / 2) * 67 + image * (1 + (i / 2 & 1)) / 3 + (i & 1) * 16;
            y = 8 + (i / 2) * 29 % 100 + sinus(image + i / 2 * 40) / 40;
            tuile = TUILE_MOTIF_TEMPS;
        } else // des étoiles fixes, en haut du ciel
            x = i * 29 + 6, y = 4 + i * 17 % 38;
        x = (x & 255) - 8;
        y = t == BRUME || t == ETOILES ? y : (y & 127) - 8;
        place_sprite(PREMIER_SPRITE_CIEL + i, x, y, tuile, 0, 14, 1);
        if (t == ETOILES && ((image >> 4) + i * 3) % 7 > 3) sprites[PREMIER_SPRITE_CIEL + i].actif = 0;
    }
}
