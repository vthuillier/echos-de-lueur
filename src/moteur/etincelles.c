// Étincelles : vingt petites images qui vivent toutes seules. On les lance, image_suivante() les fait bouger.
// Elles servent partout : poussière des pas, coups, soins, confettis, étoiles des cinématiques.

// Petites images de 8x8 : flocon, goutte, feuille, luciole, étoile, grain de sable, coeur, flèches, poussière,
// puis quatre orbes de couleur, un par Lueur, et la fumée.
#define TUILE_PARTICULES 640

enum {
    E_FLOCON,
    E_GOUTTE,
    E_FEUILLE,
    E_LUCIOLE,
    E_ETOILE,
    E_SABLE,
    E_COEUR,
    E_HAUT,
    E_BAS,
    E_POUSSIERE,
    E_ORBE,
    E_FUMEE = E_ORBE + 4
};

#define PREMIERE_ETINCELLE 44 // numéro de sprite
#define NB_ETINCELLES 20

typedef struct {
    s16 x, y, vx, vy; // en seizièmes de pixel
    s8 poids;
    u8 vie, genre;
} Etincelle;

static Etincelle etincelles[NB_ETINCELLES];
static u8 etincelles_en_vie; // évite tout calcul quand il n'y en a pas

// Coin haut gauche de l'écran dans la carte. Les étincelles du monde y restent accrochées quand on marche.
static s16 vue_x, vue_y;
static u8 monde_visible; // 1 quand la carte est à l'écran, 0 en combat, dans un menu ou au cinéma

static const s8 SINUS[64] = {0,    12,   25,   37,   49,   60,   71,   81,   90,   98,   106,  112,  117,
                             122,  125,  126,  127,  126,  125,  122,  117,  112,  106,  98,   90,   81,
                             71,   60,   49,   37,   25,   12,   0,    -12,  -25,  -37,  -49,  -60,  -71,
                             -81,  -90,  -98,  -106, -112, -117, -122, -125, -126, -127, -126, -125, -122,
                             -117, -112, -106, -98,  -90,  -81,  -71,  -60,  -49,  -37,  -25,  -12};

// Sinus d'un angle de 0 à 255 (un tour), entre -127 et 127.
static int sinus(int a) { return SINUS[(a >> 2) & 63]; }

static int cosinus(int a) { return sinus(a + 64); }

static void charge_particules(void) {
    static const u32 G[10][8] = {
        {0, 0x00020000, 0x00222000, 0x00020000},
        {0x00300000, 0x00300000, 0x00030000, 0x00030000, 0x00003000},
        {0, 0x00440000, 0x00544000, 0x00054400, 0x00005000},
        {0, 0x00600000, 0x06760000, 0x00600000},
        {0x00080000, 0x00080000, 0x00888000, 0x88828888, 0x00888000, 0x00080000, 0x00080000},
        {0, 0, 0x00009900},
        {0x0AA0AA00, 0xAAAA2A00, 0xAAAAAA00, 0x0AAAA000, 0x00AA0000},
        {0x00090000, 0x00999000, 0x09999900, 0x00999000, 0x00999000, 0x00999000},
        {0, 0x00DDD000, 0x00DDD000, 0x00DDD000, 0x0DDDDD00, 0x00DDD000, 0x000D0000},
        {0, 0x000FF000, 0x00FFFF00, 0x00FFFF00, 0x000FF000}};
    static const u16 C[16] = {0,      0x6F5A, 0x7FFF, 0x7F54, 0x1E9F, 0x0D7A, 0x3BFF, 0x7FFF,
                              0x7E9F, 0x5FBF, 0x365F, 0x7E8C, 0x2FAC, 0x7E2D, 0x5D7F, 0x4F39};
    static const u8 TEINTE[4] = {4, 11, 12, 14}; // Curiosité, Honnêteté, Soin, Courage
    static u32 dessins[E_FUMEE + 1][32]; // calculés une fois, puis gardés : on repasse ici après chaque menu
    static u8 prets;
    for (int i = 0; i <= E_FUMEE && !prets; i++) {
        u32 *t = dessins[i];
        if (i < E_ORBE)
            memcpy(t, G[i], 32);
        else
            for (int y = 0; y < 11; y++)
                for (int x = 0; x < 11; x++) {
                    int d = (x - 5) * (x - 5) + (y - 5) * (y - 5);
                    int c = i == E_FUMEE                        ? (d < 5    ? 2
                                                                   : d < 12 ? 1
                                                                            : 0)
                            : d < 6                             ? 2
                            : d < 17 || (d < 30 && (x ^ y) & 1) ? TEINTE[i - E_ORBE]
                                                                : 0;
                    t[(y >> 3) * 16 + (x >> 3) * 8 + (y & 7)] |= (u32)c << (x & 7) * 4;
                }
    }
    prets = 1;
    charge_sprites(TUILE_PARTICULES, dessins[0], sizeof dessins / 4);
    memcpy(palette + 256 + 14 * 16, C, 32);
}

// Lance une étincelle depuis un point de l'écran. Vitesse et poids en seizièmes de pixel ; vie en images.
static void etincelle(int genre, int x, int y, int vx, int vy, int poids, int vie) {
    static u8 prochaine;
    Etincelle *e = &etincelles[prochaine = (prochaine + 1) % NB_ETINCELLES];
    if (monde_visible) x += vue_x, y += vue_y;
    *e = (Etincelle){(x - 4) * 16, (y - 4) * 16, vx, vy, poids, vie, genre};
    etincelles_en_vie = 1;
}

// Une gerbe : n étincelles en cercle.
static void gerbe(int genre, int x, int y, int n, int force) {
    int a = hasard(256);
    for (int i = 0; i < n; i++) {
        int f = force * (12 + (int)hasard(9)) / 16, k = a + i * 256 / n;
        etincelle(genre, x, y, cosinus(k) * f / 127, sinus(k) * f / 127, 0, 18 + hasard(14));
    }
}

// Des étincelles qui montent (sens -1) ou qui tombent (sens 1) sur une largeur l.
static void pluie_d_etincelles(int genre, int x, int y, int l, int n, int sens) {
    for (int i = 0; i < n; i++)
        etincelle(genre, x + hasard(l), y + (int)hasard(16) - 8, 0, sens * (10 + (int)hasard(14)), 0,
                  20 + hasard(20));
}

// L'écran change du tout au tout : plus d'étincelles, plus de carte. Appelée quand on cache tous les sprites.
static void oublie_etincelles(void) {
    memset(etincelles, 0, sizeof etincelles);
    etincelles_en_vie = monde_visible = 0;
}

// Appelée à chaque image.
static void avance_etincelles(void) {
    if (!etincelles_en_vie) return;
    etincelles_en_vie = 0;
    for (int i = 0; i < NB_ETINCELLES; i++) {
        Etincelle *e = &etincelles[i];
        Sprite *s = &sprites[PREMIERE_ETINCELLE + i];
        s->actif = 0;
        if (!e->vie) continue;
        e->vie--;
        etincelles_en_vie = 1;
        e->x += e->vx;
        e->y += e->vy;
        e->vy += e->poids;
        if (e->vie < 10 && e->vie & 2) continue; // elle clignote avant de s'éteindre
        int x = e->x >> 4, y = e->y >> 4;
        if (monde_visible) x -= vue_x, y -= vue_y;
        if (x > -16 && x < 240 && y > -16 && y < 160)
            // sur la carte, ce que les pas soulèvent reste derrière celui qui marche
            *s = (Sprite){x, y, TUILE_PARTICULES + e->genre * 4, 0, 14, 0,
                          monde_visible && (e->genre == E_POUSSIERE || e->genre == E_FEUILLE) ? 2 : 1, 1};
    }
}
