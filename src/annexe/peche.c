// La pêche : le pêcheur du quai, la ligne qu'on lance, le bouchon qui plonge, et les huit Échos des eaux.

#define TUILE_CANNE 856 // neuf images de 32x32 (tools/peche.py)
#define TUILE_PECHE 512 // les petites images de 16x16, puis l'icône de ce qu'on remonte
#define PALETTE_PECHE 15 // celle des portraits : on ne parle pas en pêchant, et ils rechargent la leur

// les petites images, dans l'ordre de tools/peche.py
enum { IM_BOUCHON, IM_RONDS = 4, IM_GERBE = 7, IM_OMBRE = 10, IM_ALERTE = 12, IM_PRISE, IM_ICONE = 16 };

// comment le lancer a fini
enum { P_PRIS, P_ABANDON, P_TOT, P_TARD, P_CASSE, P_PARTI };

// ce qui peut mordre, à part les Échos
enum { BOTTE = -1, ALGUE = -2, BOUTEILLE = -3, TROUVAILLE = -4 };

#if defined ANNEXES || VITRINE == 15
#define PILOTE
static u8 t_peche; // le pêcheur automatique des essais : voir pilote()
#endif

// ---- où mord quoi
enum { TOUJOURS, LE_JOUR, LA_NUIT, SOUS_LA_PLUIE };

typedef struct {
    u8 sp, poids, quand;
} Prise;

typedef struct {
    u8 carte, lo, hi; // niveaux de ce qu'on y sort
    Prise p[4];
} Coin;

static const Coin COINS[] = {
    {MAP_BRUMEVAL, 9, 12, {{SP_CLAPOTIN, 70, TOUJOURS}, {SP_MERLUTIN, 60, LA_NUIT}, {SP_SILUROT, 40, SOUS_LA_PLUIE}}},
    {MAP_PORT, 9, 12, {{SP_CLAPOTIN, 60, TOUJOURS}, {SP_MERLUTIN, 80, LA_NUIT}, {SP_SILUROT, 40, SOUS_LA_PLUIE}}},
    {MAP_FRANCHE, 15, 18, {{SP_CLAPOTIN, 50, TOUJOURS}, {SP_SILUROT, 30, TOUJOURS}, {SP_MERLUTIN, 60, LA_NUIT}}},
    {MAP_DIGUE, 17, 20,
     {{SP_CLAPOTIN, 50, TOUJOURS}, {SP_SILUROT, 36, TOUJOURS}, {SP_MERLUTIN, 40, LA_NUIT}, {SP_BROCHAOS, 10, TOUJOURS}}},
    {MAP_SOINDRE, 22, 26, {{SP_SILUROT, 70, TOUJOURS}, {SP_CLAPOTIN, 20, LE_JOUR}, {SP_MERLUTIN, 50, LA_NUIT}}},
    {MAP_CRETE, 22, 26, {{SP_SILUROT, 70, TOUJOURS}, {SP_MERLUTIN, 50, LA_NUIT}}},
    {MAP_ENCRIER, 34, 38, {{SP_SILUROT, 50, TOUJOURS}, {SP_CLAPOTIN, 40, TOUJOURS}, {SP_MERLUTIN, 80, LA_NUIT}}},
    {MAP_DUNES, 35, 39, {{SP_CLAPOTIN, 60, TOUJOURS}, {SP_SILUROT, 30, TOUJOURS}}},
    {MAP_PALIM, 36, 40, {{SP_SILUROT, 50, TOUJOURS}, {SP_CLAPOTIN, 40, TOUJOURS}, {SP_MERLUTIN, 40, LA_NUIT}}},
    {MAP_OASIS, 37, 41, {{SP_CLAPOTIN, 60, TOUJOURS}, {SP_SILUROT, 25, TOUJOURS}, {SP_TORTENDRE, 10, TOUJOURS}}},
    {MAP_MARAIS, 40, 44,
     {{SP_SILUROT, 70, TOUJOURS}, {SP_CLAPOTIN, 20, TOUJOURS}, {SP_BROCHAOS, 11, TOUJOURS}, {SP_MERLUTIN, 30, LA_NUIT}}},
    {MAP_BARQUES, 45, 49, {{SP_SILUROT, 40, TOUJOURS}, {SP_CLAPOTIN, 40, TOUJOURS}, {SP_MERLUTIN, 70, LA_NUIT}}},
    {MAP_JARDIN, 46, 52, {{SP_CLAPOTIN, 70, TOUJOURS}, {SP_TORTENDRE, 11, TOUJOURS}, {SP_MERLUTIN, 40, LA_NUIT}}},
    {MAP_GREVE, 50, 55, {{SP_MERLUTIN, 60, TOUJOURS}, {SP_CLAPOTIN, 30, TOUJOURS}, {SP_SILUROT, 20, TOUJOURS}}},
};
#define NB_COINS (int)(sizeof COINS / sizeof *COINS)

// Le coin de pêche de la carte, ou 0 s'il n'y en a pas.
static const Coin *coin_de(int m) {
    for (int i = 0; i < NB_COINS; i++)
        if (COINS[i].carte == m) return &COINS[i];
    return 0;
}

// Le poids d'une prise en ce moment : zéro si ce n'est pas son heure.
static int poids_prise(const Prise *p) {
    int oui_ = p->quand == TOUJOURS    ? 1
               : p->quand == LE_JOUR   ? !fait_nuit()
               : p->quand == LA_NUIT   ? fait_nuit()
                                       : pleut();
    return oui_ ? p->poids : 0;
}

// Ce qui va mordre : un Écho, une chose sans valeur, ou rarement une petite trouvaille.
static int tire_prise(const Coin *c) {
    int r = hasard(100);
    if (r < 3) return TROUVAILLE;
    if (r < 18) return BOTTE - (int)hasard(3);
    int t = 0;
    for (int i = 0; i < 4; i++) t += poids_prise(&c->p[i]);
    t = hasard(t);
    int i = 0;
    while (t >= poids_prise(&c->p[i])) t -= poids_prise(&c->p[i++]);
    return c->p[i].sp;
}

// Ce que la prise oppose : -1 une chose qui traîne, 0 un Écho docile, 1 un coriace, 2 un rare.
static int force_prise(int sp) {
    return sp < 0 ? -1 : sp == SP_TORTENDRE || sp == SP_BROCHAOS ? 2 : sp == SP_CLAPOTIN ? 0 : 1;
}

// Combien d'images pour ferrer après le plongeon.
static int fenetre(int sp) {
    static const u8 F[4] = {32, 28, 25, 20};
    return F[force_prise(sp) + 1];
}

// Où pêcher une espèce des eaux, en une phrase pour l'Échodex. 0 pour les autres.
static const char *ou_pecher(int sp) {
    if (!est_des_eaux(sp)) return 0;
    if (ESPECES[sp - 1].evolue_a)
        return formate("Évolution de %s, niveau %d.", ESPECES[sp - 1].nom, ESPECES[sp - 1].evolue_a);
    return sp == SP_CLAPOTIN    ? "Pêche : Port-Question, Brumeval."
           : sp == SP_MERLUTIN  ? "Pêche : Port-Question, la nuit."
           : sp == SP_SILUROT   ? "Pêche : Marais, Soindre."
           : sp == SP_TORTENDRE ? "Pêche : Jardin, Mille-Tentes. Rare."
                                : "Pêche : Marais, Digue-Haute. Rare.";
}

// ---- la lutte : une jauge de tension, et ce qu'on a déjà ramené
typedef struct {
    s16 tension, prise, besoin, mou, calme, alerte, ruee;
    s8 force;
} Lutte;

static void commence_lutte(Lutte *l, int force) {
    memset(l, 0, sizeof *l);
    l->force = force;
    l->tension = 420;
    l->besoin = force < 0 ? 100 : 140 + force * 10;
    l->calme = 50 + hasard(40);
}

// Une image de lutte, A tenu ou non. Rend 0 tant que rien n'est joué, sinon P_PRIS, P_CASSE ou P_PARTI + 1.
static int lutte(Lutte *l, int a) {
    int f = l->force;
    if (l->ruee)
        l->ruee--;
    else if (l->alerte) {
        if (!--l->alerte) l->ruee = 34 + f * 6;
    } else if (f >= 0 && !--l->calme) { // il prévient avant de tirer
        l->alerte = 20 - f * 2;
        l->calme = 70 - f * 8 + hasard(50);
    }
    if (a) {
        l->tension += l->ruee ? 22 + f * 3 : 9 + (f > 0 ? f : 0);
        l->prise += !l->ruee;
    } else {
        l->tension -= l->ruee ? 5 : 14;
        if (l->ruee && !(l->ruee & 3) && l->prise) l->prise--;
    }
    if (l->tension < 0) l->tension = 0;
    l->mou = l->tension ? 0 : l->mou + 1;
    if (l->tension >= 1000) return P_CASSE + 1;
    if (l->mou > 40) return P_PARTI + 1;
    return l->prise >= l->besoin ? P_PRIS + 1 : 0;
}

// ---- ce qu'on voit
static struct {
    s16 x, y;       // le bouchon, dans la carte
    s16 ombre_x;    // l'ombre, depuis le bouchon
    u8 vol;         // le bouchon en l'air : 0 au bout de la canne, 26 tombé à l'eau
    s16 but_x, but_y; // où il va tomber
    u8 pose;        // la canne : 0 armée, 1 tenue, 2 pliée
    s8 bouchon;     // son image, -1 : pas encore lancé
    u8 ronds, gerbe; // images restantes
    u8 ombre, alerte, fil, mou, aide;
    u8 panneau, mot; // ce qui est écrit à l'écran, pour ne l'écrire que quand ça change
    const Lutte *lutte;
    u16 duree; // images passées à lutter
} ligne;

static u16 fil_pixels[160]; // les pixels du fil à l'écran, pour les effacer
static u8 fil_n;

static void efface_fil(void) {
    while (fil_n) {
        u16 p = fil_pixels[--fil_n];
        rectangle(p & 255, p >> 8, 1, 1, 0);
    }
}

#ifndef __3DS__
// Le fil, de la pointe de la canne au bouchon : une courbe qui pend quand il a du mou. Il passe sous le panneau
// écrit à l'écran (px, py, pw, ph). Une seule division par image : la GBA n'en a pas dans son processeur.
static void dessine_fil(int x0, int y0, int x1, int y1, int px, int py, int pw, int ph) {
    int cx = (x0 + x1) / 2, cy = (y0 + y1) / 2 + ligne.mou, ex = x1 - x0, ey = y1 - y0;
    int n = (ex < 0 ? -ex : ex) + (ey < 0 ? -ey : ey) + ligne.mou, c = fait_nuit() ? GRIS : CREME;
    if (n > 150) n = 150;
    if (n < 1) n = 1;
    int pas = 65536 / n;
    for (int i = 0; i <= n; i++) {
        int t = i * pas >> 8, u = 256 - t, x = (u * u * x0 + 2 * t * u * cx + t * t * x1 + 32768) >> 16,
            y = (u * u * y0 + 2 * t * u * cy + t * t * y1 + 32768) >> 16;
        if (x < 0 || x > 239 || y < 0 || y > 159 || (x >= px && x < px + pw && y >= py && y < py + ph)) continue;
        u16 p = x | y << 8;
        if (fil_n && fil_pixels[fil_n - 1] == p) continue;
        fil_pixels[fil_n++] = p;
        rectangle(x, y, 1, 1, c);
    }
}

#endif

static void jauge_peche(int x, int y, int w, int v, int max, int c) {
    rectangle(x - 1, y - 1, w + 2, 8, ENCRE);
    rectangle(x, y, w, 6, SOMBRE);
    rectangle(x, y, v * w / max, 6, c);
    rectangle(x, y, v * w / max, 1, BLANC);
}

#ifdef __3DS__
// La même chose, décrite à la scène en volume. Les panneaux et les jauges, eux, restent à plat.
static void decrit_la_ligne(void) {
    Peche *p = &scene.peche;
    p->active = 1;
    p->dir = HEROS.dir;
    p->pose = ligne.pose;
    p->bouchon = ligne.bouchon;
    p->fil = ligne.fil;
    p->alerte = ligne.alerte;
    p->vol = ligne.vol;
    p->x = ligne.vol < 26 ? ligne.but_x : ligne.x;
    p->y = ligne.vol < 26 ? ligne.but_y : ligne.y;
    p->mou = ligne.mou;
    p->ronds = ligne.ronds;
    p->gerbe = ligne.gerbe;
    ligne.ronds -= ligne.ronds > 0;
    ligne.gerbe -= ligne.gerbe > 0;
    int ox = ligne.x + ligne.ombre_x;
    p->ombre = ligne.ombre && type_de_case(ox >> 4, ligne.y >> 4) & 8; // jamais sur la berge
    p->ombre_x = ligne.ombre_x;
}
#endif

static void petite_image(int s, int im, int x, int y) {
    place_sprite(s, x - vue_x, y - vue_y, TUILE_PECHE + im * 4, 0, PALETTE_PECHE, 2);
}

// Pose la canne, le bouchon, le fil et la jauge par-dessus le monde qu'on vient de dessiner.
static void pose_ligne(void) {
    int d = HEROS.dir;
#ifdef __3DS__
    decrit_la_ligne();
#else
    int hx = HEROS.px - vue_x, hy = HEROS.py - vue_y, k = (d == 3 ? 3 : d) * 3 + ligne.pose;
    for (int i = 0; i < 16; i++)
        palette[256 + PALETTE_PECHE * 16 + i] = i >= 13 ? peche_pal[i] : teinte(peche_pal[i]);
    cache_sprites(1, 8);
    place_sprite(6, hx + CANNES[k][0], hy + CANNES[k][1], TUILE_CANNE + (k > 8 ? k - 3 : k) * 16, 2,
                 PALETTE_PECHE, 2);
    sprites[6].miroir = d == 3;
    if (ligne.alerte) petite_image(1, IM_ALERTE, ligne.x - 6, ligne.y - 24 - (image >> 3 & 1));
    if (ligne.gerbe) {
        ligne.gerbe--;
        petite_image(2, IM_GERBE + 2 - ligne.gerbe / 6, ligne.x - 8, ligne.y - 9);
    }
    if (ligne.bouchon >= 0)
        petite_image(3, IM_BOUCHON + ligne.bouchon, ligne.x - 8,
                     ligne.y - 9 + (ligne.bouchon ? 0 : sinus(image * 3) / 100));
    if (ligne.ronds) {
        ligne.ronds--;
        petite_image(4, IM_RONDS + 2 - ligne.ronds / 8, ligne.x - 8, ligne.y - 8);
    }
    int ox = ligne.x + ligne.ombre_x;
    if (ligne.ombre && type_de_case(ox >> 4, ligne.y >> 4) & 8) { // jamais sur la berge
        petite_image(5, IM_OMBRE + (image >> 3 & 1), ox - 8, ligne.y - 4);
        sprites[5].miroir = ligne.ombre_x < 0;
    }
#endif

    // le cadre et ses phrases ne s'écrivent qu'une fois ; à chaque image, seules les jauges et l'alerte changent
    const char *const RANGER = "B : ranger la ligne";
    int panneau = ligne.lutte ? 2 : ligne.aide, neuf = panneau != ligne.panneau;
    int px = 0, py = 0, pw = 0, ph = 0;
    if (neuf) {
        ligne.panneau = panneau;
        fil_n = 0;
        efface_ecran();
    } else
        efface_fil();
    if (panneau == 2) { // la jauge va du côté où la ligne n'est pas
        const Lutte *l = ligne.lutte;
        px = 30, py = d == 0 ? 2 : 110, pw = 180, ph = 48;
        int tire = l->alerte || l->ruee, mot = tire ? (image >> 2 & 1) + 1 : 3;
        if (neuf) {
            cadre(px, py, pw, ph);
            ecrit(38, py + 17, "Prise", ENCRE);
            ecrit_au_centre(120, py + 30, "Tiens A, lâche s'il tire.", ENCRE);
        }
        if (neuf || mot != ligne.mot) {
            ligne.mot = mot;
            rectangle(38, py + 5, 58, 11, CREME);
            if (mot != 1) ecrit(38, py + 5, tire ? "Il tire !" : "Ligne", tire ? ROUGE : ENCRE);
        }
        jauge_peche(100, py + 9, 100, l->tension, 1000, l->tension < 600 ? VERT : l->tension < 800 ? ORANGE : ROUGE);
        jauge_peche(100, py + 21, 100, l->prise, l->besoin, TURQUOISE);
    } else if (panneau) {
        px = 4, py = d == 0 ? 4 : 136, pw = largeur_texte(RANGER) + 14, ph = 21;
        if (neuf) {
            cadre(px, py, pw, ph);
            ecrit(11, py + 5, RANGER, ENCRE);
        }
    }
#ifndef __3DS__
    if (ligne.fil) {
        int x = hx + CANNES[k][2], y = hy + CANNES[k][3];
        int bx = ligne.bouchon < 0 ? x : ligne.x - vue_x, by = ligne.bouchon < 0 ? y : ligne.y - vue_y - 5;
        dessine_fil(x, y, bx, by, px, py, pw, ph);
    }
#else
    (void)pw, (void)ph;
#endif
}

#ifdef PILOTE
// Les essais tiennent la ligne à la place du joueur. 0 : attente, 1 : plongeon, 2 : lutte.
static void pilote(int phase) {
    u16 t = 0;
    const Lutte *l = ligne.lutte;
    if (t_peche == 1 && phase == 0) t = T_A;                           // trop tôt
    if (t_peche >= 3 && t_peche <= 5 && phase == 1) t = T_A;           // ferré
    if (t_peche == 3 && phase == 2 && l->tension < 700 && !l->ruee) t = T_A; // bon pêcheur
    if (t_peche == 4 && phase == 2) t = T_A;                           // tire comme un sourd
    if (t_peche == 6 && phase == 0) t = T_B;                           // abandon
    touches_neuves = t & ~touches;
    touches = t;
}
#endif

// Une image de pêche.
static void image_ligne(int phase) {
    dessine_monde();
    pose_ligne();
    image_suivante();
#ifdef PILOTE
    if (t_peche) pilote(phase);
#endif
    (void)phase;
}

// Range tout : la canne, le bouchon, le fil, la jauge.
static void range_ligne(void) {
    fil_n = 0;
#ifdef __3DS__
    scene.peche.active = 0;
#endif
    efface_ecran();
    cache_sprites(1, 8);
    image_monde();
}

// Le lancer : la canne part en arrière, puis le bouchon vole et tombe.
static void lance_ligne(int tx, int ty) {
    ligne.pose = 0;
    ligne.bouchon = -1;
    ligne.fil = 0;
    joue_son(SON_RATE);
    for (int i = 0; i < 14; i++) image_ligne(3);
    ligne.pose = 1;
    ligne.fil = 1;
    ligne.bouchon = 3;
    ligne.but_x = tx;
    ligne.but_y = ty;
    int k = (HEROS.dir == 3 ? 3 : HEROS.dir) * 3 + 1, x0 = HEROS.px + CANNES[k][2], y0 = HEROS.py + CANNES[k][3];
    for (int i = 1; i <= 26; i++) {
        ligne.x = x0 + (tx - x0) * i / 26;
        ligne.y = y0 + (ty - y0) * i / 26 - 30 * i * (26 - i) / 169;
        ligne.mou = 4;
        ligne.vol = i;
        image_ligne(3);
    }
    ligne.bouchon = 0;
    ligne.gerbe = 17;
    ligne.ronds = 0;
    joue_son(SON_PLOUF);
    gerbe(E_GOUTTE, ligne.x - vue_x, ligne.y - vue_y - 4, 8, 20);
    for (int i = 0; i < 18; i++) {
        ligne.mou = i / 2;
        image_ligne(3);
    }
    ligne.ronds = 24;
}

// L'attente, les fausses touches, puis le plongeon. Rend P_PRIS si le joueur a ferré à temps.
static int attend_la_touche(int sp) {
    int attente = 100 + hasard(200), faux = hasard(3), cote = hasard(2) ? 1 : -1;
    int f1 = faux > 0 ? attente / 3 + (int)hasard(16) : -99, f2 = faux > 1 ? attente * 2 / 3 + (int)hasard(16) : -99;
    ligne.aide = 1;
    ligne.mou = 9;
    for (int t = 0; t < attente; t++) {
        int a = t - f1, b = t - f2, k = a >= -30 && a < 30 ? a : b >= -30 && b < 30 ? b : attente - t <= 40 ? t - attente : -99;
        ligne.ombre = k != -99; // l'ombre approche, touche, repart
        if (ligne.ombre) ligne.ombre_x = cote * (k < 0 ? 8 - k : 8 + k);
        ligne.bouchon = k >= 0 && k < 16 && !(k >> 2 & 1) ? 1 : 0;
        if (k == 0) {
            ligne.ronds = 16;
            joue_son(SON_BOUGE);
        }
        if (!(t % 70)) ligne.ronds = 24;
        image_ligne(0);
        if (touches_neuves & T_B) return P_ABANDON;
        if (touches_neuves & T_A) return P_TOT;
    }
    ligne.ombre = 0;
    ligne.aide = 0;
    ligne.bouchon = 2;
    ligne.alerte = 1;
    ligne.gerbe = 17;
    ligne.mou = 1;
    joue_son(SON_REPERE);
    gerbe(E_GOUTTE, ligne.x - vue_x, ligne.y - vue_y - 4, 10, 24);
    for (int i = fenetre(sp); i; i--) {
        image_ligne(1);
        if (touches_neuves & T_B) return P_ABANDON;
        if (touches_neuves & T_A) {
            ligne.alerte = 0;
            return P_PRIS;
        }
    }
    ligne.alerte = 0;
    return P_TARD;
}

// La lutte, à l'écran : le bouchon revient vers le bord à mesure qu'on ramène.
static int ramene(int sp) {
    Lutte l;
    commence_lutte(&l, force_prise(sp));
    ligne.lutte = &l;
    ligne.pose = 2;
    ligne.duree = 0;
    int tx = ligne.x, ty = ligne.y, px = HEROS.px + 8 + DX[HEROS.dir] * 18, py = HEROS.py + 9 + DY[HEROS.dir] * 16, r;
    do {
        image_ligne(2);
        if (touches_neuves & T_B) {
            ligne.lutte = 0;
            return P_ABANDON;
        }
        int a = touches & T_A;
        r = lutte(&l, a);
        ligne.duree++;
        ligne.x = tx + (px - tx) * l.prise / l.besoin;
        ligne.y = ty + (py - ty) * l.prise / l.besoin;
        ligne.mou = (1000 - l.tension) / 90;
        ligne.bouchon = l.ruee ? 2 : 1;
        if (l.ruee || l.alerte) ligne.x += sinus(image * 19) / 40;
        if (l.ruee && !(image % 12)) {
            ligne.ronds = 16;
            gerbe(E_GOUTTE, ligne.x - vue_x, ligne.y - vue_y - 4, 4, 18);
        }
        if (l.alerte == 1) joue_son(SON_PLOUF);
        if (a && !l.ruee && !(image % 9)) joue_son(SON_BOUGE); // le moulinet
    } while (!r);
    ligne.lutte = 0;
    return r - 1;
}

// La prise sort de l'eau et vole vers le héros.
static void saute_hors_de_l_eau(int sp) {
    int x0 = ligne.x, y0 = ligne.y, x1 = HEROS.px + 8 + DX[HEROS.dir] * 12, y1 = HEROS.py - 14;
    int grand = sp >= 0;
    efface_ecran();
    fil_n = 0;
    cache_sprites(1, 8);
    if (grand) {
        charge_sprites(TUILE_PECHE + IM_ICONE * 4, mon_icon + sp * 128, 128);
        memcpy(palette + 256 + PALETTE_PECHE * 16, mon_pal + sp * 16, 32);
    }
    joue_son(SON_PLOUF);
    gerbe(E_GOUTTE, x0 - vue_x, y0 - vue_y - 4, 14, 30);
    for (int i = 0; i <= 44; i++) {
        int k = i > 30 ? 30 : i, x = x0 + (x1 - x0) * k / 30, y = y0 + (y1 - y0) * k / 30 - 36 * k * (30 - k) / 225;
        dessine_monde();
#ifdef __3DS__
        scene.peche.saut = k + 1;
        scene.peche.prise = sp;
        (void)y;
        image_suivante();
        continue;
#endif
        if (grand)
            place_sprite(1, x - vue_x - 16, y - vue_y - 18, TUILE_PECHE + IM_ICONE * 4, 2, PALETTE_PECHE, 1);
        else if (sp != TROUVAILLE)
            petite_image(1, IM_PRISE + BOTTE - sp, x - 8, y - 8);
        image_suivante();
    }
#ifdef __3DS__
    scene.peche.saut = 0;
#endif
    cache_sprites(1, 8);
}

// Un lancer complet, de la canne qui s'arme à ce qu'on a au bout. L'écran est rendu propre.
static int joue_ligne(int sp) {
    int x = HEROS.x, y = HEROS.y, d = HEROS.dir, n = 0;
    while (n < 3 && type_de_case(x + DX[d] * (n + 1), y + DY[d] * (n + 1)) & 8) n++;
    if (n == 3) n = 2 + hasard(2); // ni au ras du bord, ni toujours au même endroit
    charge_sprites(TUILE_CANNE, canne_gfx, sizeof canne_gfx / 4);
    charge_sprites(TUILE_PECHE, peche_gfx, sizeof peche_gfx / 4);
    memset(&ligne, 0, sizeof ligne);
    HEROS.anim = 0;
    lance_ligne((x + DX[d] * n) * 16 + 8, (y + DY[d] * n) * 16 + 8);
    int r = attend_la_touche(sp);
    if (r == P_PRIS) r = ramene(sp);
    if (r == P_PRIS)
        saute_hors_de_l_eau(sp);
    else {
        ligne.lutte = 0;
        ligne.aide = ligne.ombre = 0;
        ligne.pose = 1;
        if (r == P_CASSE || r == P_PARTI) joue_son(SON_RATE);
        if (r == P_CASSE) ligne.fil = 0, ligne.gerbe = 17;
        ligne.bouchon = r == P_CASSE ? -1 : 0;
        ligne.mou = 12;
        for (int i = 0; i < 16; i++) image_ligne(3);
    }
    range_ligne();
    return r;
}

// Ce qu'on en dit.
static void raconte(int r, int sp) {
    static const char *const RATES[4][3] = {
        {"Trop tôt ! Tu as ferré un frémissement.", "Trop tôt. Tu as attrapé un reflet. Il va bien.",
         "Trop tôt ! Le bouchon revient, un peu vexé."},
        {"Trop tard. Il a mangé l'appât et laissé un mot de remerciement.", "Trop tard ! Il est reparti, bien nourri.",
         "Le bouchon remonte. Ce qu'il y avait dessous, non."},
        {"Clac ! La ligne a cassé. Il faut lâcher quand il tire.", "Clac ! Il garde l'hameçon en souvenir.",
         "La ligne casse net. Tu tenais vraiment à lui."},
        {"Trop de mou : il s'est décroché.", "Tu lui as laissé tant de fil qu'il est rentré chez lui.",
         "La ligne est toute molle. Plus personne au bout."}};
    static const char *const CHOSES[3] = {
        "Une botte gauche. La droite doit encore nager.", "Une algue. Elle a l'air très satisfaite d'elle.",
        "Une bouteille, avec un mot :"};
    static const char *const MOTS_EN_BOUTEILLE[4] = {
        "« Si vous lisez ceci, arrosez mes plantes. »", "« Réunion reportée à jamais. Bisous. »",
        "« Je voulais dire oui. Faites passer. »", "« Au secours, je suis coincé sur une île très agréable. »"};
    if (r == P_ABANDON) return;
    if (r != P_PRIS) {
        dit(RATES[r - P_TOT][hasard(3)]);
        return;
    }
    if (sp == TROUVAILLE) {
        nombre_de(IT_BAUME) += nombre_de(IT_BAUME) < 99;
        joue_son(SON_OBTENU);
        objet_montre = IT_BAUME;
        dit(formate("Accroché à l'hameçon : %s x%d, encore bouché !", OBJETS[IT_BAUME].nom, 1));
        return;
    }
    dit(CHOSES[BOTTE - sp]);
    if (sp == BOUTEILLE) dit(MOTS_EN_BOUTEILLE[hasard(4)]);
}

// Un Écho au bout de la ligne : le combat, comme dans les herbes.
static void combat_des_eaux(const Coin *c, int sp) {
    // le niveau du lieu, relevé quand l'histoire est loin devant
    int plancher = drapeau(FL_FIN2) ? 48 : drapeau(FL_FIN) ? 32 : drapeau(FL_L4) ? 26 : drapeau(FL_L3) ? 20 : 8;
    int lv = c->lo + hasard(c->hi - c->lo + 1);
    if (lv < plancher) lv = plancher + hasard(3);
    Echo m = nouvel_echo(sp, niveau_adverse(lv, 0));
    if (!hasard(CHANCE_IRIS)) m.iris = 1;
    partie.peches += partie.peches < 65535;
    if (!combat(0, &m)) {
        retour_au_soin();
        return;
    }
    recharge_monde();
    joue_musique(carte->musique);
    dessine_monde();
    fondu_vers(0);
}

// Bouton A devant de l'eau.
static void pecher(void) {
    const Coin *c = coin_de(partie.carte);
    if (partie.canne && !c) { // l'eau d'un sanctuaire
        dit("Rien ne mord ici. L'eau a l'air d'écouter.");
        return;
    }
    if (!partie.canne || !c || premier_debout() < 0) {
        dit("Ça clapote. Avec une canne, on saurait ce qu'il y a là-dessous.");
        return;
    }
    if (!oui("Lancer la ligne ?")) return;
    int sp = tire_prise(c), r = joue_ligne(sp);
    if (r == P_PRIS && sp >= 0)
        combat_des_eaux(c, sp);
    else
        raconte(r, sp);
    a_verifier = 1;
}

// ---- le pêcheur du quai
// Un conseil sur ce qu'on n'a pas encore accordé ; il change à chaque visite.
static void conseil_de_peche(void) {
    static const u8 BASES[5] = {SP_CLAPOTIN, SP_MERLUTIN, SP_SILUROT, SP_TORTENDRE, SP_BROCHAOS};
    static const char *const CONSEILS[5] = {
        "ALPHONSE|Le Clapotin ? Ici même, ou à Brumeval, à toute heure. Il mord à tout, même à ta patience.",
        "ALPHONSE|Reviens sur ce quai à la nuit tombée. Le Merlutin allume sa veilleuse quand les gens éteignent la leur.",
        "ALPHONSE|Le Silurot aime le Marais des Virgules, et la neige de Soindre. S'il pleut sur le port, ne rentre surtout pas.",
        "ALPHONSE|Tortendre ? Le Jardin des Lettres, ou l'eau de Mille-Tentes. Prends un coussin : elle est rare.",
        "ALPHONSE|Brochaos ne chasse que dans le marais, et derrière la rambarde de Digue-Haute. Rare. Et grossier."};
    for (int i = 0; i < 5; i++) {
        int k = partie.prises[0]++ % 5, sp = BASES[k];
        if (partie.accordes[sp >> 3] >> (sp & 7) & 1) continue;
        dit(CONSEILS[k]);
        return;
    }
    for (int sp = SP_EAUX; sp < SP_LEGENDE; sp++)
        if (!(partie.accordes[sp >> 3] >> (sp & 7) & 1)) {
            dit("ALPHONSE|Il ne te manque que les grands. Ceux-là ne mordent pas : fais grandir les petits.");
            return;
        }
    dit("ALPHONSE|Les huit. Tu les as tous. Moi, j'ai une botte. Une très belle botte.");
}

static void ev_pecheur(void) {
    if (partie.canne) {
        conseil_de_peche();
        return;
    }
    dit("ALPHONSE|Chut. Trois jours que je lui lis ma biographie pour l'endormir. Il en est au chapitre deux...");
    joue_son(SON_PLOUF);
    bulle(&entites[personnage_actif]);
    dit("ALPHONSE|Parti. Sans doute la phrase sur mon enfance. Dis, tu as deux bras et du temps devant toi, toi.");
    partie.canne = 1;
    joue_son(SON_OBTENU);
    dit("@ reçoit la canne à pêche !");
    dit("ALPHONSE|Face à l'eau, presse A. Le bouchon va frémir : ne bouge pas. Quand il plonge pour de bon, presse A.");
    dit("ALPHONSE|Ensuite, tiens A pour ramener, et lâche s'il tire. C'est comme une amitié, mais avec un moulinet.");
}
