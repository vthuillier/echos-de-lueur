// Écran de combat : les deux camps, leurs barres, les messages.

typedef struct {
    Echo *echo;
    s8 attaque, defense;
    u8 souffle, trouble, usure, tuile, pal, de_dos;
    s16 x, y;
    int pv_affiches;
} Camp;

static u16 teinte(u16 c);
static Camp allie, adverse;
static const Dresseur *dresseur;
static u8 secoue, ont_combattu[6];

// Charge le dessin et les couleurs d'un camp.
static void charge_echo(Camp *s, int back, int slot) {
    s->de_dos = back;
    s->tuile = slot;
    charge_sprites(320 + slot * 64, (back ? mon_back : mon_front) + s->echo->espece * 512, 512);
    memcpy(palette + 256 + slot * 16, couleurs_de(s->echo->espece, s->echo->iris), 32);
}

// Barre de PV, verte, jaune puis rouge.
static void barre(int x, int y, int w, int v, int m) {
    int f = v * w / m;
    if (v && !f) f = 1;
    rectangle(x - 1, y - 1, w + 2, 5, ENCRE);
    rectangle(x, y, w, 3, GRIS);
    rectangle(x, y, f, 3, v * 2 > m ? VERT : v * 4 > m ? JAUNE : ROUGE);
}

static void etoile(int x, int y) {
    rectangle(x + 2, y, 1, 5, VIOLET);
    rectangle(x, y + 2, 5, 1, VIOLET);
    rectangle(x + 1, y + 1, 3, 3, ROSE);
}

// Dessine les deux cadres : nom, niveau, PV, Souffle.
static void affiche_etats(void) {
    Echo *m = adverse.echo;
    cadre(4, 6, 112, 32);
    ecrit(11, 9, ESPECES[m->espece].nom, ENCRE);
    ecrit_a_droite(110, 9, formate("N.%d", m->niveau), ENCRE);
    barre(34, 24, 74, adverse.pv_affiches, pv_max(m));
    ecrit(11, 20, "PV", ROUGE);
    rectangle(12, 31, 97, 2, CLAIR);
    rectangle(12, 31, 97 * adverse.souffle / 10, 2, TURQUOISE);
    if (partie.accordes[m->espece >> 3] >> (m->espece & 7) & 1 && !dresseur) rectangle(118, 8, 4, 4, ORANGE);
    if (m->iris) etoile(118, 16);
    m = allie.echo;
    cadre(124, 74, 114, 37);
    ecrit(131, 77, ESPECES[m->espece].nom, ENCRE);
    if (m->iris) etoile(196, 81);
    ecrit_a_droite(232, 77, formate("N.%d", m->niveau), ENCRE);
    barre(154, 90, 74, allie.pv_affiches, pv_max(m));
    ecrit(131, 86, "PV", ROUGE);
    ecrit_a_droite(229, 94, formate("%d/%d", allie.pv_affiches, pv_max(m)), ENCRE);
    for (int i = 0; i < 10; i++) rectangle(131 + i * 5, 98, 4, 4, i < allie.souffle ? TURQUOISE : CLAIR);
    rectangle(131, 105, 97, 2, CLAIR);
    rectangle(131, 105, 97 * m->xp / xp_requise(m->niveau), 2, BLEU);
    if (adverse.trouble)
        ecrit(100, 40, "troublé", VIOLET);
    else if (adverse.usure)
        ecrit(100, 40, "usé", ROUGE);
    if (allie.trouble)
        ecrit(126, 63, "troublé", VIOLET);
    else if (allie.usure)
        ecrit(126, 63, "usé", ROUGE);
}

// Place les deux Échos à l'écran.
static void dessine_camps(void) {
    int j = secoue ? ((image & 2) ? 3 : -3) : 0;
    place_sprite(4, adverse.x + (secoue == 1 ? j : 0), adverse.y + ((image >> 5) & 1),
                 320 + adverse.tuile * 64, 3, adverse.tuile, 1);
    place_sprite(5, allie.x + (secoue == 2 ? j : 0), allie.y, 320 + allie.tuile * 64, 3, allie.tuile, 1);
}

// Laisse passer n images de combat.
static void images_combat(int n) {
    while (n--) {
        dessine_camps();
        image_suivante();
    }
}

// Message de combat, qui avance tout seul.
static void message(const char *s) {
    s = formate(s);
    cadre(0, 112, 240, 48);
    int x = 10, y = 118;
    while (*s) {
        const char *e = s;
        int W = 0;
        while (*e && *e != ' ') W += largeur_lettre(*e++);
        if (x + W > 230) {
            x = 10;
            y += 15;
        }
        while (s < e) {
            x += lettre(x, y, *s++, ENCRE);
            if ((!(touches & (T_A | T_B)) || (image & 1)) && (!(partie.options & OPT_FAST) || !((e - s) & 3)))
                images_combat(1);
        }
        if (*s == ' ') x += lettre(x, y, *s++, ENCRE);
    }
    for (int i = partie.options & OPT_FAST ? 14 : 0; i < 34 && !(i > 5 && touches_neuves & (T_A | T_B)); i++)
        images_combat(1);
}

// Fait glisser la barre de PV jusqu'à sa vraie valeur.
static void anime_pv(Camp *s) {
    while (s->pv_affiches != s->echo->pv) {
        int d = s->echo->pv - s->pv_affiches;
        s->pv_affiches += d > 0 ? (d > 20 ? 2 : 1) : (d < -20 ? -2 : -1);
        int m = pv_max(s->echo);
        if (s->de_dos) {
            barre(154, 90, 74, s->pv_affiches, m);
            rectangle(182, 94, 50, 11, CREME);
            ecrit_a_droite(229, 94, formate("%d/%d", s->pv_affiches, m), ENCRE);
        } else
            barre(34, 24, 74, s->pv_affiches, m);
        images_combat(1);
    }
}

static void redessine_combat(void) {
    efface_ecran();
    affiche_etats();
    cadre(0, 112, 240, 48);
}

// Petites images de 8x8 : flocon, goutte, feuille, luciole, étoile, grain de sable
#define TUILE_PARTICULES 640

static void charge_particules(void) {
    static const u32 G[6][8] = {
        {0, 0x00020000, 0x00222000, 0x00020000},
        {0x00300000, 0x00300000, 0x00030000, 0x00030000, 0x00003000},
        {0, 0x00440000, 0x00544000, 0x00054400, 0x00005000},
        {0, 0x00600000, 0x06760000, 0x00600000},
        {0x00080000, 0x00080000, 0x00888000, 0x88828888, 0x00888000, 0x00080000, 0x00080000},
        {0, 0, 0x00009900}};
    static const u16 C[16] = {0, 0, 0x7FFF, 0x7F54, 0x1E9F, 0x0D7A, 0x3BFF, 0x7FFF, 0x7E9F, 0x5FBF};
    static u32 t[32];
    for (int i = 0; i < 6; i++) {
        memset(t, 0, sizeof t);
        memcpy(t, G[i], 32);
        charge_sprites(TUILE_PARTICULES + i * 4, t, 32);
    }
    memcpy(palette + 256 + 14 * 16, C, 32);
}

// Prépare l'écran de combat : décor, couleurs, particules.
static void charge_combat(void) {
    charge_decor(bbg_tiles, sizeof bbg_tiles / 4);
    memset(plans, 0, sizeof plans);
    for (int y = 0; y < 32; y++)
        for (int x = 0; x < 32; x++)
            plans[0][y * 32 + x] = bbg_map[(y < 20   ? y
                                            : y < 26 ? 19
                                                     : 0) *
                                               30 +
                                           (x < 30    ? x
                                            : x == 30 ? 29
                                                      : 0)]; // bords répétés : le décor peut trembler
    for (int i = 0; i < 16; i++) palette[i] = teinte(bbg_pal[CARTES[partie.carte].ambiance * 16 + i]);
    decalage_x = decalage_y = 0;
    plans_changes = 1;
    cache_sprites(0, NB_SPRITES);
    palette_ui();
    charge_sprites(512, type_gfx, sizeof type_gfx / 4);
    for (int i = 0; i < 7; i++) memcpy(palette + 256 + (3 + i) * 16, type_pal + i * 16, 32);
    charge_particules();
}

// Place un Écho dans un camp et remet ses états à zéro.
static void entre_en_scene(Camp *s, Echo *m, int back) {
    s->echo = m;
    s->attaque = s->defense = 0;
    s->souffle = 10;
    s->trouble = s->usure = 0;
    s->pv_affiches = m->pv;
    charge_echo(s, back, back ? 1 : 0);
    s->y = back ? 48 : 10;
}
