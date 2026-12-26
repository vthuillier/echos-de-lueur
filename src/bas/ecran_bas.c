// L'écran tactile de la 3DS : le plan du lieu, l'équipe, et de grands boutons pour tout ce qui se choisit.
//
// Chaque menu annonce ce qu'il propose avec bas_liste(), bas_actions()... juste avant d'attendre une touche, puis
// demande à bas_fin() si le doigt a choisi. Sans annonce, l'écran montre ce qui convient au moment : le plan en
// promenade, les deux camps au combat, une manette dans les autres menus. On ne redessine que si quelque chose a changé.

#ifdef __3DS__

enum { A_CHOIX = 0x1000, A_TOUCHE = 0x2000, A_PAGE = 0x4000 }; // ce que fait une zone : choisir, appuyer, ouvrir

#define MAX_ZONES 40
#define PLAN_L 204
#define PLAN_H 156

static struct {
    s16 x, y, w, h;
    u16 action;
} zones[MAX_ZONES];

static int nb_zones, zone_tenue = -1, page_vue;
static u16 plan[PLAN_L * PLAN_H];
static int plan_carte = -1, plan_l, plan_h;

static u16 c565(u16 c) { return (c & 31) << 11 | (c >> 5 & 31) << 6 | (c >> 10 & 31); }

static u16 teinte_ui(int c) { return c565(COULEURS_UI[c]); }

// ---- de quoi dessiner

static void bas_plein(int x, int y, int w, int h, u16 c) {
    if (x < 0) w += x, x = 0;
    if (y < 0) h += y, y = 0;
    if (x + w > 320) w = 320 - x;
    if (y + h > 240) h = 240 - y;
    for (int j = y; j < y + h; j++)
        for (int i = x; i < x + w; i++) bas_pixels[j * 320 + i] = c;
}

static int bas_ecrit(int x, int y, const char *s, u16 c, int k) { // k : agrandissement
    for (s = traduit(s); *s; s++) {
        const u16 *g = font_rows + (u8)*s * 12;
        int w = g[0];
        for (int j = 0; w && j < 11; j++)
            for (int i = 0; i < w; i++)
                if (g[j + 1] >> (w - 1 - i) & 1) bas_plein(x + i * k, y + j * k, k, k, c);
        x += largeur_lettre(*s) * k;
    }
    return x;
}

static void bas_centre(int x, int y, const char *s, u16 c, int k) { bas_ecrit(x - largeur_texte(s) * k / 2, y, s, c, k); }

static void bas_a_droite(int x, int y, const char *s, u16 c, int k) { bas_ecrit(x - largeur_texte(s) * k, y, s, c, k); }

// Le plus grand agrandissement, jusqu'à max, qui tient dans w pixels.
static int tient(const char *s, int w, int max) {
    int k = max;
    while (k > 1 && largeur_texte(s) * k > w) k--;
    return k;
}

static void bas_icone(const Echo *m, int x, int y, int k) {
    const u32 *t = tuiles_de(m, VUE_ICONE);
    const u16 *c = couleurs_de(m);
    for (int j = 0; j < 32; j++)
        for (int i = 0; i < 32; i++) {
            int p = t[((j >> 3) * 4 + (i >> 3)) * 8 + (j & 7)] >> (i & 7) * 4 & 15;
            if (p) bas_plein(x + i * k, y + j * k, k, k, c565(c[p]));
        }
}

static void bas_objet(int it, int x, int y) { // son petit dessin, 16 pixels de côté
    const u32 *t = objet_petit + it * 32;
    for (int j = 0; j < 16; j++)
        for (int i = 0; i < 16; i++) {
            int p = t[((j >> 3) * 2 + (i >> 3)) * 8 + (j & 7)] >> (i & 7) * 4 & 15;
            if (p) bas_plein(x + i, y + j, 1, 1, c565(objet_pal[it * 16 + p]));
        }
}

static void bas_barre(int x, int y, int w, int v, int m) {
    int f = m ? v * w / m : 0;
    if (v && !f) f = 1;
    bas_plein(x - 1, y - 1, w + 2, 7, teinte_ui(ENCRE));
    bas_plein(x, y, w, 5, teinte_ui(GRIS));
    bas_plein(x, y, f, 5, teinte_ui(v * 2 > m ? VERT : v * 4 > m ? JAUNE : ROUGE));
}

static void zone(int x, int y, int w, int h, int action) {
    if (nb_zones == MAX_ZONES) return;
    zones[nb_zones].x = x, zones[nb_zones].y = y, zones[nb_zones].w = w, zones[nb_zones].h = h;
    zones[nb_zones++].action = action;
}

// Un cadre aux coins coupés, éclairé d'en haut. Enfoncé, il descend de deux pixels.
static void plaque(int x, int y, int w, int h, u16 bord, u16 fond) {
    bas_plein(x + 2, y, w - 4, h, teinte_ui(ENCRE));
    bas_plein(x, y + 2, w, h - 4, teinte_ui(ENCRE));
    bas_plein(x + 2, y + 1, w - 4, h - 3, bord);
    bas_plein(x + 1, y + 2, w - 2, h - 5, bord);
    bas_plein(x + 4, y + 4, w - 8, h - 9, fond);
    bas_plein(x + 3, y + 5, w - 6, h - 11, fond);
}

// Rend l'enfoncement, pour ce qu'on écrit dessus.
static int bouton(int x, int y, int w, int h, int bord, int fond, int action) {
    int e = nb_zones == zone_tenue ? 2 : 0;
    zone(x, y, w, h, action);
    if (!e) bas_plein(x + 3, y + h, w - 4, 3, teinte_ui(ENCRE)); // son épaisseur
    plaque(x, y + e, w, h, teinte_ui(bord), teinte_ui(fond));
    if (!e) bas_plein(x + 4, y + 4, w - 8, 2, teinte_ui(BLANC));
    return e;
}

static void bouton_texte(int x, int y, int w, int h, int bord, int fond, const char *s, int max, int action) {
    int e = bouton(x, y, w, h, bord, fond, action), k = tient(s, w - 14, max);
    bas_centre(x + w / 2, y + e + (h - 12 * k) / 2 - 1, s, teinte_ui(fond == CREME || fond == JAUNE ? ENCRE : BLANC), k);
}

static void bouton_retour(void) { bouton_texte(96, 204, 128, 30, ROSE, ORANGE, "Retour", 2, A_TOUCHE | T_B); }

static void ciel_de_nuit(void) { // du bleu nuit au violet, quelques étoiles
    for (int j = 0; j < 240; j++) {
        int r = 2 + j / 40, v = 3 + j / 60, b = 8 + j / 34;
        bas_plein(0, j, 320, 1, r << 11 | v << 6 | b);
    }
    u32 g = 77;
    for (int i = 0; i < 60; i++) {
        g = g * 1103515245 + 12345;
        int x = g >> 8 & 511, y = g >> 17 & 255;
        if (x < 320 && y < 240) bas_plein(x, y, 1 + (i % 9 == 0), 1 + (i % 9 == 0), teinte_ui(i % 4 ? VIOLET : JAUNE));
    }
}

// ---- les pages

static void page_plan(void) {
    ciel_de_nuit();
    plaque(4, 4, PLAN_L + 8, PLAN_H + 9, teinte_ui(ORANGE), teinte_ui(NUIT));
    if (plan_carte != partie.carte) {
        plan_carte = partie.carte;
        if (!lit_plan(plan_carte, plan, PLAN_L * PLAN_H, &plan_l, &plan_h)) plan_l = plan_h = 0;
    }
    static const char *const B[4] = {"Équipe", "Sac", "Échodex", "Menu"};
    static const u8 C[4] = {TURQUOISE, BLEU, VIOLET, ORANGE};
    for (int i = 0; i < 4; i++) bouton_texte(222, 4 + i * 42, 94, 36, CLAIR, C[i], B[i], 2, A_PAGE | i);
    for (int i = 0; i < 6; i++) {
        int x = 5 + i * 52;
        plaque(x, 176, 50, 60, teinte_ui(i < partie.nb_equipe ? CLAIR : GRIS), teinte_ui(i < partie.nb_equipe ? CREME : NUIT));
        if (i >= partie.nb_equipe) continue;
        const Echo *m = &partie.equipe[i];
        bas_icone(m, x + 9, 181, 1);
        bas_barre(x + 7, 220, 36, m->pv, pv_max(m));
    }
}

// Le plan lui-même, et la place du héros qui bat. Redessiné bien plus souvent que le reste.
static void dessine_plan(void) {
    int x0 = 8 + (PLAN_L - plan_l) / 2, y0 = 8 + (PLAN_H - plan_h) / 2;
    for (int j = 0; j < plan_h; j++) memcpy(bas_pixels + (y0 + j) * 320 + x0, plan + j * plan_l, plan_l * 2);
    if (!plan_l || !carte) return;
    int x = x0 + (HEROS.x * 2 + 1) * plan_l / (carte->w * 2), y = y0 + (HEROS.y * 2 + 1) * plan_h / (carte->h * 2),
        r = image >> 4 & 1 ? 3 : 2;
    bas_plein(x - r - 1, y - r, r * 2 + 3, r * 2 + 1, teinte_ui(ENCRE));
    bas_plein(x - r, y - r - 1, r * 2 + 1, r * 2 + 3, teinte_ui(ENCRE));
    bas_plein(x - r, y - r, r * 2 + 1, r * 2 + 1, teinte_ui(BLANC));
    bas_plein(x - r + 1, y - r + 1, r * 2 - 1, r * 2 - 1, teinte_ui(ROUGE));
}

static void carte_de_camp(const Camp *c, int y) {
    const Echo *m = c->echo;
    int t = ESPECES[m->espece].type;
    plaque(8, y, 304, 104, teinte_ui(COULEUR_HUMEUR[t]), teinte_ui(CREME));
    bas_plein(18, y + 14, 76, 76, teinte_ui(NUIT));
    bas_icone(m, 24, y + 20, 2);
    bas_ecrit(106, y + 12, nom_de(m), teinte_ui(ENCRE), tient(nom_de(m), 140, 2));
    bas_a_droite(302, y + 18, formate("N.%d", m->niveau), teinte_ui(GRIS), 1);
    bas_barre(106, y + 46, 194, c->pv_affiches, pv_max(m));
    bas_ecrit(106, y + 56, formate("%d/%d", c->pv_affiches, pv_max(m)), teinte_ui(ENCRE), 1);
    bas_a_droite(302, y + 56, HUMEURS[t], teinte_ui(ENCRE), 1);
    for (int i = 0; i < 10; i++) bas_plein(106 + i * 15, y + 76, 12, 10, teinte_ui(i < c->souffle ? TURQUOISE : CLAIR));
}

static void page_duel(void) {
    ciel_de_nuit();
    if (adverse.echo) carte_de_camp(&adverse, 8);
    if (allie.echo) carte_de_camp(&allie, 124);
    zone(0, 0, 320, 240, A_TOUCHE | T_A);
}

static void page_actions(void) {
    static const char *const B[5] = {"Attaque", "Sac", "Parler", "Équipe", "Fuir"};
    static const u8 C[5] = {ROUGE, BLEU, VIOLET, TURQUOISE, GRIS};
    ciel_de_nuit();
    bouton_texte(8, 8, 304, 92, JAUNE, C[0], B[0], 4, A_CHOIX);
    for (int i = 1; i < 5; i++)
        bouton_texte(8 + (i - 1 & 1) * 156, 108 + (i - 1 >> 1) * 65, 148, 57, CLAIR, C[i], B[i], 2, A_CHOIX | i);
}

static void page_capacites(void) {
    ciel_de_nuit();
    for (int i = 0; i < 4; i++) {
        int k = allie.echo->capacites[i], x = 6 + (i & 1) * 156, y = 6 + (i >> 1) * 98;
        if (k == 255) {
            plaque(x, y, 152, 90, teinte_ui(GRIS), teinte_ui(NUIT));
            continue;
        }
        const Capacite *v = &CAPACITES[k];
        int t = humeur_capacite(k, allie.echo), possible = v->cout <= allie.souffle,
            e = bouton(x, y, 152, 90, COULEUR_HUMEUR[t], CREME, A_CHOIX | i);
        u16 c = teinte_ui(possible ? ENCRE : GRIS);
        bas_ecrit(x + 10, y + e + 10, v->nom, c, tient(v->nom, 134, 2));
        bas_plein(x + 10, y + e + 40, 62, 15, teinte_ui(COULEUR_HUMEUR[t]));
        bas_centre(x + 41, y + e + 41, HUMEURS[t], teinte_ui(ENCRE), 1);
        if (v->puissance) {
            int f = efficacite(t, ESPECES[adverse.echo->espece].type);
            bas_a_droite(x + 142, y + e + 41, formate("P. %d", v->puissance), c, 1);
            if (f != 2) bas_a_droite(x + 142, y + e + 66, f == 3 ? "Fort" : "Faible", teinte_ui(f == 3 ? TURQUOISE : ROUGE), 1);
        } else
            bas_a_droite(x + 142, y + e + 41, "Soutien", c, 1);
        for (int j = 0; j < v->cout; j++) bas_plein(x + 10 + j * 9, y + e + 68, 7, 8, teinte_ui(possible ? TURQUOISE : ROUGE));
    }
    bouton_retour();
}

static void page_liste(void) {
    ciel_de_nuit();
    // une liste qui finit déjà par « Retour » n'a pas besoin d'un second bouton
    int n = bas.n, annule = bas.annule && !commence_par(bas.options[n - 1], "Retour", 6);
    int deux = n > 5, rangs = deux ? (n + 1) / 2 : n, fin = annule ? 200 : 236;
    int h = (fin - 6) / (rangs ? rangs : 1), w = deux ? 152 : 288;
    if (h > 56) h = 56;
    int y0 = 4 + (fin - 6 - h * rangs) / 2;
    for (int i = 0; i < n; i++)
        bouton_texte(deux ? 5 + (i & 1) * 158 : 16, y0 + (deux ? i >> 1 : i) * h, w, h - 7, CLAIR, i & 1 && !deux ? BLEU : TURQUOISE,
                     bas.options[i], 2, A_CHOIX | i);
    if (annule) bouton_retour();
}

static void page_equipe(void) {
    ciel_de_nuit();
    for (int i = 0; i < partie.nb_equipe; i++) {
        const Echo *m = &partie.equipe[i];
        int x = 5 + (i & 1) * 158, y = 4 + (i >> 1) * 66,
            e = bouton(x, y, 152, 59, i == bas.curseur ? ORANGE : COULEUR_HUMEUR[ESPECES[m->espece].type], CREME, A_CHOIX | i);
        bas_icone(m, x + 7, y + e + 11, 1);
        bas_ecrit(x + 44, y + e + 9, nom_de(m), teinte_ui(ENCRE), 1);
        bas_ecrit(x + 44, y + e + 23, formate("N.%d", m->niveau), teinte_ui(GRIS), 1);
        bas_a_droite(x + 143, y + e + 23, formate("%d/%d", m->pv, pv_max(m)), teinte_ui(m->pv ? ENCRE : ROUGE), 1);
        bas_barre(x + 45, y + e + 41, 96, m->pv, pv_max(m));
    }
    bouton_retour();
}

static void triangle(int x, int y, int dx, int dy, int e) {
    for (int i = 0; i < 11; i++) {
        int a = 10 - i, X = x + dx * i, Y = y + e + dy * i;
        bas_plein(X - (dy ? a : 0), Y - (dx ? a : 0), dy ? a * 2 + 1 : 1, dx ? a * 2 + 1 : 1, teinte_ui(ENCRE));
    }
}

// Le Sac et le Marché. En haut, le rayon et ses deux flèches ; puis huit objets par page.
static void page_etagere(void) {
    ciel_de_nuit();
    for (int i = 0; i < 2; i++) {
        int x = i ? 268 : 8, e = bouton(x, 4, 44, 30, CLAIR, CREME, A_TOUCHE | (i ? T_DROITE : T_GAUCHE));
        triangle(x + 22 + (i ? -5 : 5), 17, i ? 1 : -1, 0, e);
    }
    bas_centre(160, 8, NOMS_RAYONS[bas.rayon], teinte_ui(BLANC), 2);
    int p = bas.curseur / 8;
    for (int k = 0; k < 8 && p * 8 + k < bas.n; k++) {
        int i = p * 8 + k, it = bas.objets[i], c = i == bas.curseur, x = 5 + (k & 1) * 158, y = 42 + (k >> 1) * 40,
            e = bouton(x, y, 152, 35, c ? JAUNE : CLAIR, c ? ORANGE : CREME, A_CHOIX | i);
        bas_objet(it, x + 6, y + e + 9);
        bas_ecrit(x + 25, y + e + 5, OBJETS[it].nom, teinte_ui(c ? BLANC : ENCRE), 1);
        bas_ecrit(x + 25, y + e + 18, formate("x%d", nombre_de(it)), teinte_ui(c ? BLANC : VIOLET), 1);
        if (bas.prix) {
            int v = bas.prix == 2 ? prix_de_reprise(it) : prix_de(it);
            bas_a_droite(x + 143, y + e + 18, formate("%d", v),
                         teinte_ui(bas.prix == 1 && v > partie.lumens ? ROUGE : c ? BLANC : ENCRE), 1);
        }
    }
    if (p) bouton_texte(8, 204, 40, 30, CLAIR, BLEU, "-", 2, A_CHOIX | (p * 8 - 8));
    if ((p + 1) * 8 < bas.n) bouton_texte(272, 204, 40, 30, CLAIR, BLEU, "+", 2, A_CHOIX | (p * 8 + 8));
    if (!bas.prix) {
        bouton_retour();
        return;
    }
    bouton_texte(56, 204, 100, 30, ROSE, ORANGE, "Retour", 2, A_TOUCHE | T_B);
    bouton_texte(164, 204, 100, 30, CLAIR, TURQUOISE, bas.prix == 2 ? "Acheter" : "Vendre", 2, A_TOUCHE | T_SELECT);
}

static void page_clavier(void) {
    ciel_de_nuit();
    for (int i = 0; i < 32; i++) {
        char t[2] = {bas.lettres[i], 0};
        bouton_texte(4 + (i % 8) * 39, 6 + (i / 8) * 46, 36, 40, CLAIR, CREME, t, 2, A_CHOIX | i);
    }
    bouton_texte(8, 196, 146, 36, CLAIR, ROUGE, "Effacer", 2, A_CHOIX | 32);
    bouton_texte(166, 196, 146, 36, CLAIR, TURQUOISE, "Valider", 2, A_CHOIX | 33);
}

static void page_manette(void) {
    static const struct {
        u8 x, y;
        s8 dx, dy;
        u16 t;
    } F[4] = {{64, 28, 0, -1, T_HAUT}, {64, 140, 0, 1, T_BAS}, {8, 84, -1, 0, T_GAUCHE}, {120, 84, 1, 0, T_DROITE}};
    ciel_de_nuit();
    for (int i = 0; i < 4; i++) {
        int e = bouton(F[i].x, F[i].y, 54, 54, CLAIR, CREME, A_TOUCHE | F[i].t);
        triangle(F[i].x + 27 - F[i].dx * 5, F[i].y + 25 - F[i].dy * 5, F[i].dx, F[i].dy, e);
    }
    bouton_texte(232, 28, 76, 76, JAUNE, TURQUOISE, "A", 4, A_TOUCHE | T_A);
    bouton_texte(204, 122, 76, 76, ROSE, ORANGE, "B", 4, A_TOUCHE | T_B);
    bouton_texte(8, 204, 112, 30, CLAIR, BLEU, "START", 2, A_TOUCHE | T_START);
    bouton_texte(128, 204, 112, 30, CLAIR, VIOLET, "SELECT", 2, A_TOUCHE | T_SELECT);
}

static void page_titre(void) { // le titre, et pendant une scène, de quoi la passer
    ciel_de_nuit();
    plaque(24, 34, 272, 64, teinte_ui(ORANGE), teinte_ui(CREME));
    bas_centre(160, 46, "ÉCHOS DE LUEUR", teinte_ui(ENCRE), 2);
    bas_centre(160, 74, "3D", teinte_ui(ROUGE), 1);
    for (int i = 0; i < 3; i++) {
        Echo m = {.espece = i * 3};
        bas_icone(&m, 32 + i * 96, 118, 2);
    }
    if (film) bouton_texte(96, 200, 128, 34, ROSE, ORANGE, "Passer", 2, A_TOUCHE | T_START);
    zone(0, 0, 320, 240, A_TOUCHE | T_A);
}

// ---- ce que les menus appellent

static void annonce_au_bas(int page, int curseur) {
    bas.page = page;
    bas.curseur = curseur;
    bas.touche = -1;
}

static void bas_liste(const char *const *o, int n, int annule) {
    annonce_au_bas(BAS_LISTE, 0);
    bas.options = o;
    bas.n = n;
    bas.annule = annule;
}

static void bas_etagere(const u8 *id, int n, int curseur, int rayon, int prix) {
    annonce_au_bas(BAS_SAC, curseur);
    bas.objets = id;
    bas.n = n;
    bas.rayon = rayon;
    bas.prix = prix;
}

static void bas_lettres(const char *l) {
    annonce_au_bas(BAS_CLAVIER, 0);
    bas.lettres = l;
}

// Fin de l'attente : ce que le doigt a choisi, -1 si c'est une touche.
static int bas_fin(void) {
    int t = bas.touche;
    bas.page = BAS_AUTO;
    bas.touche = -1;
    return t;
}

// ---- à chaque image

static u32 melange_bas(u32 h, const void *p, int n) {
    for (const u8 *o = p; n--; o++) h = (h ^ *o) * 16777619u;
    return h;
}

static void bas_image(void) { // avant d'afficher
    static void (*const PAGES[])(void) = {
        [BAS_LISTE] = page_liste,     [BAS_ACTIONS] = page_actions, [BAS_CAPACITES] = page_capacites, [BAS_EQUIPE] = page_equipe,
        [BAS_SAC] = page_etagere,     [BAS_CLAVIER] = page_clavier, [BAS_PLAN] = page_plan,           [BAS_DUEL] = page_duel,
        [BAS_MANETTE] = page_manette, [BAS_TITRE] = page_titre};
    static u32 avant, plan_avant;
    int p = bas.page;
    if (p == BAS_AUTO)
        p = film                                          ? BAS_TITRE
            : menu_ouvert || (en_tour.actif && !en_combat) || scene.peche.active ? BAS_MANETTE
            : en_combat && scene.combat_pret && allie.echo ? BAS_DUEL
            : monde_visible && !en_combat                 ? BAS_PLAN
                                                          : BAS_TITRE;
    page_vue = p;
    // tout ce qui se voit sur la page, réduit à un nombre
    int v[] = {p, zone_tenue, bas.curseur, bas.n, bas.annule, film, partie.carte, partie.options & OPT_ANGLAIS, avis_console != 0};
    u32 h = melange_bas(2166136261u, v, sizeof v);
    if (p == BAS_LISTE)
        for (int i = 0; i < bas.n; i++) h = melange_bas(h, bas.options[i], __builtin_strlen(bas.options[i]));
    if (p == BAS_PLAN || p == BAS_EQUIPE) h = melange_bas(h, partie.equipe, sizeof partie.equipe);
    if (p == BAS_SAC) {
        int w[] = {bas.rayon, bas.prix, partie.lumens};
        h = melange_bas(melange_bas(h, w, sizeof w), bas.objets, bas.n);
        for (int i = 0; i < bas.n; i++) h = melange_bas(h, &nombre_de(bas.objets[i]), 1);
    }
    if (p == BAS_DUEL || p == BAS_CAPACITES) {
        h = melange_bas(h, &allie, sizeof allie - sizeof(int) - 2 * sizeof(s16)); // sans sa place à l'écran
        h = melange_bas(h, &adverse, sizeof adverse - sizeof(int) - 2 * sizeof(s16));
        h = melange_bas(h, &allie.pv_affiches, sizeof(int));
        h = melange_bas(h, &adverse.pv_affiches, sizeof(int));
    }
#ifdef TEST // les mesures changent sans que la page change
    if (avis_console) h = melange_bas(h, avis_console, __builtin_strlen(avis_console));
#endif
    bool tout = h != avant;
    if (tout) {
        avant = h;
        nb_zones = 0;
        // un message peut être en train de s'écrire lettre à lettre : les textes de travail doivent rester intacts
        static char garde[sizeof tampons], mots[sizeof mots_affiches];
        memcpy(garde, tampons, sizeof garde);
        memcpy(mots, mots_affiches, sizeof mots);
        PAGES[p]();
        memcpy(tampons, garde, sizeof garde);
        memcpy(mots_affiches, mots, sizeof mots);
        if (avis_console && (p == BAS_TITRE || p == BAS_PLAN)) { // ailleurs, il cacherait des boutons
            bas_plein(0, 224, 320, 16, teinte_ui(ROUGE));
            bas_centre(160, 226, avis_console, teinte_ui(BLANC), 1);
        }
        if (p != BAS_PLAN) bas_montre(0, 0, 320, 240);
    }
    if (p != BAS_PLAN) return;
    u32 ou = HEROS.x | HEROS.y << 8 | (image >> 4 & 1) << 16;
    if (!tout && ou == plan_avant) return;
    plan_avant = ou;
    dessine_plan();
    if (tout)
        bas_montre(0, 0, 320, 240);
    else
        bas_montre(8, 8, PLAN_L, PLAN_H);
}

// Le doigt, après la lecture des touches : une zone « touche » compte comme le vrai bouton, tant qu'on la tient.
static void bas_doigt(void) {
    static bool pose;
    static int page_touchee;
    int z = -1;
    if (doigt_x >= 0)
        for (int i = 0; i < nb_zones && z < 0; i++)
            if (doigt_x >= zones[i].x && doigt_x < zones[i].x + zones[i].w && doigt_y >= zones[i].y && doigt_y < zones[i].y + zones[i].h)
                z = i;
    bool nouveau = doigt_x >= 0 && !pose;
    pose = doigt_x >= 0;
    if (nouveau) page_touchee = page_vue;
    if (!pose || page_touchee != page_vue) zone_tenue = -1; // la page a changé sous le doigt : il faut le relever
    if (z < 0 || page_touchee != page_vue) return;
    int a = zones[z].action;
    if (nouveau) {
        zone_tenue = z;
        if (a & A_CHOIX) bas.touche = a & 0xFFF, touches |= T_A;
        if (a & A_PAGE) bas.demande = (a & 0xFFF) + 1;
    } else if (a & A_TOUCHE && zone_tenue >= 0)
        zone_tenue = z; // on peut glisser d'une flèche à l'autre
    if (a & A_TOUCHE && zone_tenue == z) touches |= a & 0x3FF;
}

// Les boutons de la page du plan, quand le héros est libre. Rend 1 si un menu s'est ouvert.
static int bas_ouvre_menu(void) {
    int d = bas.demande;
    bas.demande = 0;
    if (!d || image - bas.promenade > 2) d = 0; // demandé pendant une scène : trop tard
    bas.promenade = image;
    if (!d || (d == 1 && !partie.nb_equipe)) return 0;
    joue_son(SON_OK);
    if (d == 4) {
        menu_start();
        return 1;
    }
    if (d == 1) menu_equipe(0);
    if (d == 2) {
        ouvre_le_sac();
        return 1;
    }
    if (d == 3) menu_echodex();
    recharge_monde();
    return 1;
}
#endif
