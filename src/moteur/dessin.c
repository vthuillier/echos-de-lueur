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
#ifdef PETITE_CONSOLE
    // les colonnes pleines d'une même rangée de tuiles se suivent en mémoire : d'un seul trait
    int c0 = (x + 7) >> 3, c1 = x1 >> 3;
    if (c1 - c0 > 1) {
        u32 *r = &ecran_ui[((y >> 3) * 30 + c0) * 8];
        for (int j = y & 7, n = h; n > 0; j = 0, r += 240) {
            int k = 8 - j < n ? 8 - j : n;
            n -= k;
            if (k == 8)
                remplit_mots(r, f, (c1 - c0) * 8);
            else
                for (u32 *p = r + j, *q = r + (c1 - c0) * 8; p < q; p += 8)
                    for (int m = 0; m < k; m++) p[m] = f;
        }
        if (x & 7) rectangle(x, y, c0 * 8 - x, h, c);
        if (x1 & 7) rectangle(c1 * 8, y, x1 - c1 * 8, h, c);
        return;
    }
#endif
    for (int cx = x >> 3; cx <= (x1 - 1) >> 3; cx++) {
        int a = x - cx * 8, b = x1 - cx * 8;
        u32 m = 0xFFFFFFFFu;
        if (a > 0) m &= 0xFFFFFFFFu << (a * 4);
        if (b < 8) m &= 0xFFFFFFFFu >> ((8 - b) * 4);
        u32 *p = &ecran_ui[((y >> 3) * 30 + cx) * 8 + (y & 7)], g = f & m;
        int reste = 8 - (y & 7); // lignes avant la tuile du dessous, qui est 30 tuiles plus loin
        for (int n = h; n > 0; n -= reste, reste = 8, p += 29 * 8) {
            int k = reste < n ? reste : n;
            if (!~m)
                do *p++ = f;
                while (--k);
            else
                do {
                    *p = (*p & ~m) | g;
                    p++;
                } while (--k);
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

// Comme rectangle, sans remplir le milieu, que le fond de la boîte recouvrira : quatre bandes de quatre pixels.
static void pourtour(int x, int y, int w, int h, u32 c) {
    if (w < 8 || h < 8) {
        rectangle(x, y, w, h, c);
        return;
    }
    rectangle(x, y, w, 4, c);
    rectangle(x, y + h - 4, w, 4, c);
    rectangle(x, y + 4, 4, h - 8, c);
    rectangle(x + w - 4, y + 4, 4, h - 8, c);
}

// Quatre pixels de large, h de haut : la même ligne répétée. motif : un chiffre par pixel, le plus à gauche en dernier ;
// 0 laisse voir le fond.
RAPIDE static void bande(int x, int y, int h, u32 motif) {
    u32 *p = &ecran_ui[((y >> 3) * 30 + (x >> 3)) * 8 + (y & 7)];
    int s = (x & 7) * 4;
    u32 plein = ((motif | motif >> 1 | motif >> 2 | motif >> 3) & 0x1111) * 15;
    u32 m = plein << s, a = motif << s, m2 = s > 16 ? plein >> (32 - s) : 0, b = m2 ? motif >> (32 - s) : 0;
    while (h--) {
        *p = (*p & ~m) | a;
        if (m2) p[8] = (p[8] & ~m2) | b;
        p++;
        if (!(++y & 7)) p += 29 * 8;
    }
}

// Boîte à bord corail et fond crème, éclairée d'en haut. Les grandes ont un clou doré à chaque coin.
static void cadre(int x, int y, int w, int h) {
    if (w >= 16 && h >= 16 && x >= 0 && y >= 0 && x + w <= 240 && y + h <= 160) { // chaque pixel une seule fois
        static const u16 COINS[16] = {0x1100, 0xEE10, 0x44E1, 0x44E1, 0x0011, 0x01EE, 0x1444, 0x1444, 0x44E1, 0x4441, 0x4410, 0x1100, 0x1444, 0x1444, 0x0144, 0x0011};
        rectangle(x + 4, y + 0, w - 8, 1, ENCRE);
        rectangle(x + 4, y + 1, w - 8, 1, ROSE);
        rectangle(x + 4, y + 2, w - 8, 1, ORANGE);
        rectangle(x + 4, y + 3, w - 8, 1, ENCRE);
        rectangle(x + 4, y + h - 4, w - 8, 1, ENCRE);
        rectangle(x + 4, y + h - 3, w - 8, 1, ORANGE);
        rectangle(x + 4, y + h - 2, w - 8, 1, ORANGE);
        rectangle(x + 4, y + h - 1, w - 8, 1, ENCRE);
        bande(x, y + 4, h - 8, 0x14E1);
        bande(x + w - 4, y + 4, h - 8, 0x1441);
        for (int i = 0; i < 16; i++) bande(i & 4 ? x + w - 4 : x, i & 8 ? y + h - 4 + (i & 3) : y + (i & 3), 1, COINS[i]);
    } else { // petite, ou coupée par le bord : une couche après l'autre
        pourtour(x + 2, y, w - 4, h, ENCRE);
        pourtour(x, y + 2, w, h - 4, ENCRE);
        pourtour(x + 1, y + 1, w - 2, h - 2, ENCRE);
        pourtour(x + 2, y + 1, w - 4, h - 2, ORANGE);
        pourtour(x + 1, y + 2, w - 2, h - 4, ORANGE);
        rectangle(x + 2, y + 1, w - 4, 1, ROSE);
        rectangle(x + 1, y + 2, 1, h - 5, ROSE);
        pourtour(x + 4, y + 3, w - 8, h - 6, ENCRE);
        pourtour(x + 3, y + 4, w - 6, h - 8, ENCRE);
    }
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

// Dessine une lettre qui dépasse de l'écran, ou très large : un pixel à la fois.
static int lettre_coupee(int x, int y, u8 c, u32 col) {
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

// Dessine une lettre, rend sa largeur.
RAPIDE static int lettre(int x, int y, u8 c, u32 col) {
    // quatre points d'une ligne, le premier à gauche, deviennent quatre pixels
    static const u16 QUATRE[16] = {0,      0xF000, 0x0F00, 0xFF00, 0x00F0, 0xF0F0, 0x0FF0, 0xFFF0,
                                   0x000F, 0xF00F, 0x0F0F, 0xFF0F, 0x00FF, 0xF0FF, 0x0FFF, 0xFFFF};
    const u16 *g = font_rows + c * 12;
    int w = *g++;
    if (!w) return 0;
    if (x < 0 || y < 0 || x + w > 240 || y > 149 || w > 8) return lettre_coupee(x, y, c, col);
    u32 *p = &ecran_ui[((y >> 3) * 30 + (x >> 3)) * 8 + (y & 7)], f = col * 0x11111111u;
    int s = (x & 7) * 4, deborde = s + w * 4 > 32;
    for (int j = 0; j < 11; j++) {
        u32 r = *g++;
        if (r) {
            r <<= 8 - w;
            u32 m = QUATRE[r >> 4 & 15] | QUATRE[r & 15] << 16, a = m << s;
            *p = (*p & ~a) | (f & a);
            if (deborde) {
                a = m >> (32 - s);
                p[8] = (p[8] & ~a) | (f & a);
            }
        }
        p++;
        if (!(++y & 7)) p += 29 * 8;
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
