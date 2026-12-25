// Le ciel : heure, couleurs du jour et de la nuit, pluie, neige, lucioles.

#define PALETTE_TOUFFE 13 // celle des halos de cristal : il n'y en a pas dehors, les herbes de devant la prennent

static u8 teinte_r = 32, teinte_v = 32, teinte_b = 32;

// L'heure du monde, en secondes. Une journée en dure 1200.
static u32 horloge(void) { return partie.temps + partie.sommeil; }

static int jour(void) { return horloge() / 1200; }

// Sur la grève des lanternes, il fait toujours nuit.
static int heure(void) { return partie.carte == MAP_GREVE ? 900 : horloge() % 1200; }

// Dort jusqu'au petit jour.
static void dort(void) { partie.sommeil += 1200 - horloge() % 1200; }

// Vrai la nuit.
static int fait_nuit(void) {
    int t = heure();
    return t >= 700 && t < 1100;
}

// Vrai si la carte est à l'extérieur.
static int dehors(void) { return carte && carte->ambiance <= MOOD_LAVA; }

// Colore une couleur selon l'heure.
RAPIDE static u16 teinte(u16 c) {
    int r = (c & 31) * teinte_r >> 5, g = (c >> 5 & 31) * teinte_v >> 5, b = (c >> 10 & 31) * teinte_b >> 5;
    return (r > 31 ? 31 : r) | (g > 31 ? 31 : g) << 5 | (b > 31 ? 31 : b) << 10;
}

static int pleut(void) {
    return (carte->ambiance == MOOD_MARSH && horloge() / 200 % 3) ||
           (carte->ambiance == MOOD_DAY && (horloge() / 240 + partie.carte * 3) % 6 == 5);
}

static void ciel(int force) {
    static const struct {
        u16 t;
        u8 r, g, b;
    } K[] = {{0, 32, 32, 32},    {560, 32, 32, 32},  {640, 34, 26, 25}, {740, 15, 18, 27},
             {1060, 15, 18, 27}, {1140, 34, 28, 27}, {1200, 32, 32, 32}};

    int r = 32, g = 32, b = 32;
    if (dehors()) {
        int t = heure(), i = 0;
        while (t >= K[i + 1].t) i++;
        int n = t - K[i].t, d = K[i + 1].t - K[i].t;
        r = K[i].r + (K[i + 1].r - K[i].r) * n / d;
        g = K[i].g + (K[i + 1].g - K[i].g) * n / d;
        b = K[i].b + (K[i + 1].b - K[i].b) * n / d;
    } else if (carte->ambiance == MOOD_CAVE || carte->ambiance == MOOD_TOWER ||
               carte->ambiance == MOOD_ENGLOUTI)
        r = 20, g = 21, b = 26; // sous terre, la lanterne fait le reste
    if (dehors() && pleut()) r = r * 13 >> 4, g = g * 14 >> 4, b = b * 15 >> 4;
    if (!force && r == teinte_r && g == teinte_v && b == teinte_b) return;
    if (force)
        teinte_r = r, teinte_v = g, teinte_b = b;
    else { // en douceur
        teinte_r += (r > teinte_r) - (r < teinte_r);
        teinte_v += (g > teinte_v) - (g < teinte_v);
        teinte_b += (b > teinte_b) - (b < teinte_b);
    }
    for (int i = 0; i < 128; i++) palette[i] = teinte(mood_pal[carte->ambiance * 128 + i]);
    palette[0] = 0;
    if (dehors() && teinte_v < 25)
        for (int p = 2; p < 8; p++) palette[p * 16 + 15] = 0x2F7F; // la nuit, les fenêtres s'allument
    if (dehors()) memcpy(palette + 256 + PALETTE_TOUFFE * 16, palette + 16, 32); // les herbes de devant
    for (int i = 0; i < nb_entites; i++)
        if (i != 1) {
            const u16 *s =
                entites[i].echo >= 0 ? mon_pal + entites[i].echo * 16 : look_pal + entites[i].apparence * 16;
            for (int k = 0; k < 16; k++) palette[256 + i * 16 + k] = teinte(s[k]);
        } // la lanterne, elle, éclaire
}

// Ce qu'on entend autour de soi, sous la musique.
static void nature_du_lieu(void) {
    static const u8 AU_BORD_DE_L_EAU[] = {MAP_BRUMEVAL, MAP_PORT,  MAP_ENCRIER, MAP_DIGUE,
                                          MAP_BARQUES,  MAP_GREVE, MAP_JARDIN};
    int a = carte->ambiance, n = -1, v = 40;
    nuit_du_son = dehors() && fait_nuit();
    if (dehors() && pleut())
        n = AMB_PLUIE, v = 66;
    else if (a == MOOD_SNOW || a == MOOD_SAND)
        n = AMB_VENT, v = 54;
    else if (a == MOOD_LAVA)
        n = AMB_FEU, v = 60;
    else if (a == MOOD_CAVE || a == MOOD_ENGLOUTI)
        n = AMB_GROTTE, v = 60;
    else if (a == MOOD_TOWER)
        n = AMB_TOUR, v = 44;
    else if (dehors()) {
        n = nuit_du_son || a == MOOD_MARSH ? AMB_NUIT : AMB_OISEAUX;
        v = 34;
        for (int i = 0; i < (int)sizeof AU_BORD_DE_L_EAU; i++)
            if (partie.carte == AU_BORD_DE_L_EAU[i]) n = AMB_MER, v = 52;
    }
    joue_ambiance(n, v);
}

RAPIDE static void meteo(int cx, int cy) {
    int k = !dehors()                                                      ? -1
            : carte->ambiance == MOOD_SNOW                                 ? 0
            : pleut()                                                      ? 1
            : fait_nuit() && carte->ambiance != MOOD_LAVA                  ? 3
            : carte->ambiance == MOOD_FOREST || partie.carte == MAP_JARDIN ? 2
            : carte->ambiance == MOOD_LAVA                                 ? 4
            : carte->ambiance == MOOD_SAND                                 ? 5
                                                                           : -1;
    if (k < 0) {
        cache_sprites(28, 44);
        return;
    }
    int n = k == 3 ? 8 : k == 2 ? 7 : k == 4 || k == 5 ? 10 : 16;
    for (int i = 0; i < 16; i++) {
        if (i >= n) {
            sprites[28 + i].actif = 0;
            continue;
        }
        int f = image + i * 977, x = i * 53 + (i * i * 7), y = i * 31;
        if (k == 0) {
            y += f * (2 + (i & 1)) / 4;
            x += ((f >> 4) & 15) - ((f >> 4) & 16 ? ((f >> 4) & 15) * 2 : 0);
        } else if (k == 1) {
            y += f * 4;
            x -= f;
        } else if (k == 2) {
            y += f / 3;
            x -= f / 2 + ((f >> 5) & 3);
        } else if (k == 3) {
            x += (f >> 3 & 31) - ((f >> 3 & 32) ? (f >> 3 & 31) * 2 : 0);
            y += (f >> 4 & 15) - ((f >> 4 & 16) ? (f >> 4 & 15) * 2 : 0);
        } else if (k == 4) {
            y -= f / 2;
            x += (f >> 4) & 7;
        } else {
            x += f * 2;
            y += (f >> 4) & 3;
        }
        x = ((x - cx) & 255) - 8;
        y = ((y - cy) & 255) - 8;
        place_sprite(28 + i, x, y, TUILE_PARTICULES + (k == 4 ? 3 : k) * 4, 0, 14, 1);
        if (k == 3 && (f >> 4) % 5 > 2) sprites[28 + i].actif = 0;
    }
}
