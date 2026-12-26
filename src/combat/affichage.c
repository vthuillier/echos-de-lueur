// Écran de combat : les deux camps, leurs barres, les messages.

typedef struct {
    Echo *echo;
    s8 attaque, defense;
    u8 souffle, trouble, usure, tuile, pal, de_dos;
    s16 x, y;
    int pv_affiches;
} Camp;

static Camp allie, adverse;
static const Dresseur *dresseur;
static void affiche_confiance(void);
static void icones_portees(void);
static u8 secoue, ont_combattu[6]; // secoue : 1 l'adversaire est touché, 2 l'allié

// Charge le dessin et les couleurs d'un camp.
static void charge_echo(Camp *s, int back, int slot) {
    s->de_dos = back;
    s->tuile = slot;
#ifdef __3DS__
    scene.camps[slot] = volume_de(s->echo);
#endif
    charge_dessin(320 + slot * 64, s->echo, back ? VUE_DOS : VUE_FACE);
    memcpy(palette + 256 + slot * 16, couleurs_de(s->echo), 32);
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
    icones_portees();
    Echo *m = adverse.echo;
    cadre(4, 6, 112, 32);
    ecrit(11, 9, nom_de(m), ENCRE);
    ecrit_a_droite(110, 9, formate("N.%d", m->niveau), ENCRE);
    barre(34, 24, 74, adverse.pv_affiches, pv_max(m));
    ecrit(11, 20, "PV", ROUGE);
    rectangle(12, 31, 97, 2, CLAIR);
    rectangle(12, 31, 97 * adverse.souffle / 10, 2, TURQUOISE);
    if (partie.accordes[m->espece >> 3] >> (m->espece & 7) & 1 && !dresseur) rectangle(118, 8, 4, 4, ORANGE);
    if (m->iris) etoile(118, 16);
    m = allie.echo;
    cadre(124, 74, 114, 37);
    ecrit(131, 77, nom_de(m), ENCRE);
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
    affiche_confiance();
    affiche_temps();
}

// Place les deux Échos à l'écran.
static void dessine_camps(void) {
    int j = secoue ? ((image & 2) ? 3 : -3) : 0;
    place_sprite(4, adverse.x + (secoue == 1 ? j : 0), adverse.y + ((image >> 5) & 1),
                 320 + adverse.tuile * 64, 3, adverse.tuile, 2);
    place_sprite(5, allie.x + (secoue == 2 ? j : 0), allie.y + ((image >> 5) & 1 ? 0 : 1),
                 320 + allie.tuile * 64, 3, allie.tuile, 2);
    if (secoue && image & 4) sprites[secoue == 1 ? 4 : 5].actif = 0; // celui qui est touché clignote
}

// L'adversaire cligne des yeux de temps en temps.
static void cligne_echo(void) {
    int t = (image + 70) % 190;
    if ((t == 0 || t == 7) && adverse.echo && !adverse.de_dos && !NE_D_UN_MOT(adverse.echo))
        paupieres(320 + adverse.tuile * 64, clin_echo_debut, clin_echo_tuiles, mon_front,
                  adverse.echo->espece, !t);
}

// Laisse passer n images de combat.
static void images_combat(int n) {
    while (n--) {
        dessine_camps();
        cligne_echo();
        anime_decor();
        anime_meteo();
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
    if (menu_ouvert) charge_decor_de_combat();
    efface_ecran();
    affiche_etats();
    cadre(0, 112, 240, 48);
}

// Prépare l'écran de combat : décor, couleurs, particules.
static void charge_combat(void) {
    charge_decor_de_combat();
    cache_sprites(0, NB_SPRITES);
    palette_ui();
    charge_sprites(512, type_gfx, sizeof type_gfx / 4);
    for (int i = 0; i < 7; i++) memcpy(palette + 256 + (3 + i) * 16, type_pal + i * 16, 32);
    charge_particules();
    charge_motif_du_temps();
}

// Place un Écho dans un camp et remet ses états à zéro.
static void entre_en_scene(Camp *s, Echo *m, int back) {
    s->echo = m;
    s->attaque = s->defense = 0;
    s->souffle = 10;
    s->trouble = s->usure = 0;
    if (en_tour.actif && !back) s->souffle -= en_tour.souffle;
    s->pv_affiches = m->pv;
    charge_echo(s, back, back ? 1 : 0);
    s->y = back ? 48 : 10;
}
