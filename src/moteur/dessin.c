// Dessin de l'interface : couleurs, rectangles, cadres, texte. Tout s'écrit dans ecran_ui, posé au-dessus du décor.

enum {
    ENCRE = 1,
    BLANC,
    CREME,
    ORANGE,
    GRIS,
    VERT,
    JAUNE,
    ROUGE,
    BLEU,
    SOMBRE,
    CLAIR,
    TURQUOISE,
    VIOLET,
    ROSE,
    NUIT
};

static const u16 COULEURS_UI[16] = {0,      0x1846, 0x7FFF, 0x6BBF, 0x297B, 0x4A31, 0x2EA9, 0x1F3E,
                                    0x295D, 0x6E09, 0x28C5, 0x56F8, 0x52C5, 0x7E34, 0x4DFD, 0x1C63};
static const u8 COULEUR_HUMEUR[7] = {TURQUOISE, JAUNE, VIOLET, GRIS, ROUGE, BLEU, CLAIR};

static void palette_ui(void) { memcpy(palette + 240, COULEURS_UI, 32); }

// Remplit un rectangle, huit pixels à la fois.
RAPIDE static void rectangle(int x, int y, int w, int h, u32 c) {
    if (x < 0) {
        w += x;
        x = 0;
    }
    if (y < 0) {
        h += y;
        y = 0;
    }
    if (x + w > 240) w = 240 - x;
    if (y + h > 160) h = 160 - y;
    if (w <= 0 || h <= 0) return;
    ui_change = 1;
    u32 f = c * 0x11111111u;
    int x1 = x + w;
    for (int cx = x >> 3; cx <= (x1 - 1) >> 3; cx++) {
        int a = x - cx * 8, b = x1 - cx * 8;
        u32 m = 0xFFFFFFFFu;
        if (a > 0) m &= 0xFFFFFFFFu << (a * 4);
        if (b < 8) m &= 0xFFFFFFFFu >> ((8 - b) * 4);
        for (int j = y; j < y + h; j++) {
            u32 *p = &ecran_ui[((j >> 3) * 30 + cx) * 8 + (j & 7)];
            *p = (*p & ~m) | (f & m);
        }
    }
}

// Efface l'interface, pas le décor.
static u8 bande_haut, bande_bas; // hauteur des bandes noires de cinéma ; elles survivent à efface_ecran()

static void efface_ecran(void) {
    memset(ecran_ui, 0, sizeof ecran_ui);
    ui_change = 1;
    rectangle(0, 0, 240, bande_haut, NUIT);
    rectangle(0, 160 - bande_bas, 240, bande_bas, NUIT);
}

// Boîte à bord corail et fond crème, éclairée d'en haut. Les grandes ont un clou doré à chaque coin.
static void cadre(int x, int y, int w, int h) {
    rectangle(x + 2, y, w - 4, h, ENCRE);
    rectangle(x, y + 2, w, h - 4, ENCRE);
    rectangle(x + 1, y + 1, w - 2, h - 2, ENCRE);
    rectangle(x + 2, y + 1, w - 4, h - 2, ORANGE);
    rectangle(x + 1, y + 2, w - 2, h - 4, ORANGE);
    rectangle(x + 2, y + 1, w - 4, 1, ROSE);
    rectangle(x + 1, y + 2, 1, h - 5, ROSE);
    rectangle(x + 4, y + 3, w - 8, h - 6, ENCRE);
    rectangle(x + 3, y + 4, w - 6, h - 8, ENCRE);
    rectangle(x + 4, y + 4, w - 8, h - 8, CREME);
    rectangle(x + 4, y + 4, w - 8, 1, CLAIR);
    rectangle(x + 4, y + 4, 1, h - 8, CLAIR);
    if (w < 60 || h < 40) return;
    for (int i = 0; i < 4; i++) {
        int X = i & 1 ? x + w - 5 : x + 2, Y = i & 2 ? y + h - 5 : y + 2;
        rectangle(X, Y, 3, 3, ENCRE);
        rectangle(X + 1, Y, 1, 3, JAUNE);
        rectangle(X, Y + 1, 3, 1, JAUNE);
        rectangle(X + 1, Y + 1, 1, 1, BLANC);
    }
}

// Cadre sombre de 68x68 pour le portrait d'un Écho : un cône de lumière et une petite scène.
static void vignette(int x, int y) {
    rectangle(x, y, 68, 68, ENCRE);
    rectangle(x + 1, y + 1, 66, 66, ORANGE);
    rectangle(x + 1, y + 1, 66, 1, ROSE);
    rectangle(x + 2, y + 2, 64, 64, NUIT);
    for (int j = 0; j < 54; j++) rectangle(x + 24 - j / 3, y + 2 + j, 20 + j / 3 * 2, 1, SOMBRE);
    for (int j = 0; j < 12; j++) {
        static const u8 L[12] = {10, 16, 20, 23, 25, 26, 26, 25, 23, 20, 16, 10};
        rectangle(x + 34 - L[j], y + 52 + j, 2 * L[j], 1, j < 2 ? GRIS : BLEU);
    }
}

static int largeur_lettre(u8 c) { return font_rows[c * 12] + (font_rows[c * 12] ? 1 : 0); }

static int largeur_texte(const char *s) {
    int w = 0;
    s = traduit(s);
    while (*s) w += largeur_lettre(*s++);
    return w;
}

// Dessine une lettre, rend sa largeur.
RAPIDE static int lettre(int x, int y, u8 c, u32 col) {
    const u16 *g = font_rows + c * 12;
    int w = g[0];
    if (!w) return 0;
    for (int j = 0; j < 11; j++) {
        u32 r = g[j + 1];
        if (!r || y + j < 0 || y + j > 159) continue;
        for (int i = 0; i < w; i++)
            if ((r >> (w - 1 - i)) & 1) {
                int X = x + i, Y = y + j;
                if (X < 0 || X > 239) continue;
                u32 *p = &ecran_ui[((Y >> 3) * 30 + (X >> 3)) * 8 + (Y & 7)];
                int s = (X & 7) * 4;
                *p = (*p & ~(15u << s)) | (col << s);
            }
    }
    ui_change = 1;
    return w + 1;
}

static int ecrit(int x, int y, const char *s, u32 c) {
    s = traduit(s);
    while (*s) x += lettre(x, y, *s++, c);
    return x;
}

static void ecrit_a_droite(int x, int y, const char *s, u32 c) { ecrit(x - largeur_texte(s), y, s, c); }

static void ecrit_au_centre(int x, int y, const char *s, u32 c) { ecrit(x - largeur_texte(s) / 2, y, s, c); }

static char *ajoute_nombre(char *o, int n) {
    char b[12];
    int i = 0;
    if (n < 0) {
        *o++ = '-';
        n = -n;
    }
    do {
        b[i++] = '0' + n % 10;
        n /= 10;
    } while (n);
    while (i) *o++ = b[--i];
    *o = 0;
    return o;
}

static u8 tampon;

// Remplace %s, %d et @ (nom du joueur). Le résultat vit jusqu'au quatrième appel suivant.
static const char *formate(const char *f, ...) { // %s, %d, et @ pour le nom du joueur
    char *o = tampons[tampon = (tampon + 1) & 3], *b = o;
    __builtin_va_list a;
    __builtin_va_start(a, f);
    f = traduit(f);
    for (; *f; f++) {
        if (*f == '%') {
            f++;
            if (*f == 's') {
                const char *s = traduit(__builtin_va_arg(a, const char *));
                while (*s) *o++ = *s++;
            } else if (*f == 'd')
                o = ajoute_nombre(o, __builtin_va_arg(a, int));
            else
                *o++ = *f;
        } else if (*f == '@') {
            for (const char *s = partie.nom; *s;) *o++ = *s++;
        } else
            *o++ = *f;
    }
    *o = 0;
    __builtin_va_end(a);
    return b;
}

// Avance jusqu'à la fin du mot. En français, « reste collé à ce qui suit, et » ? ! : ; à ce qui précède.
static const char *fin_du_mot(const char *s) {
    for (;; s++) {
        while (*s && *s != ' ') s++;
        u8 suivant = *s ? s[1] : 0;
        if (!*s || ((u8)s[-1] != 0xAB && suivant != 0xBB && suivant != '?' && suivant != '!' &&
                    suivant != ':' && suivant != ';'))
            return s;
    }
}

// Écrit un texte en passant à la ligne tout seul. lh : hauteur d'une ligne.
static void ecrit_lignes(int x, int y, int w, const char *s, u32 c, int lh) {
    s = traduit(s);
    int X = x;
    while (*s) {
        const char *e = fin_du_mot(s);
        int W = 0;
        for (const char *p = s; p < e; p++) W += largeur_lettre(*p);
        if (X + W > x + w) {
            X = x;
            y += lh;
        }
        while (s < e) X += lettre(X, y, *s++, c);
        if (*s == ' ') X += lettre(X, y, *s++, c);
    }
}

static void oublie_etincelles(void);

static void cache_sprites(int a, int b) {
    if (!a && b == NB_SPRITES) oublie_etincelles();
    for (; a < b; a++) sprites[a].actif = 0;
}

static void place_sprite(int i, int x, int y, int tile, int size, int p, int prio) {
    sprites[i] = (Sprite){x, y, tile, size, p, 0, prio, 1};
}
