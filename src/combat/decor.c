// Le décor de combat : ciel qui dérive, paysage, lumière. Et les formes de lumière des capacités.

enum { ANNEAUX, RAYONS, CARRES };

static struct {
    u8 motif, age, duree; // duree 0 : aucun motif, c'est la lumière du décor qu'on voit
    u16 couleur;
} motif;

static const Decor *decor;

// Une couleur, plus ou moins vive. force : 0 à 16.
static u16 attenue(u16 c, int force) {
    if (force < 0) force = 0;
    if (force > 16) force = 16;
    return ((c & 31) * force >> 4) | ((c >> 5 & 31) * force >> 4) << 5 | ((c >> 10 & 31) * force >> 4) << 10;
}

static void pose_lumiere_du_decor(void) {
    memcpy(plans[2], decor->carte + 2 * 480, 960);
    memset(plans[2] + 480, 0, 1088);
    ecart_y[2] = 0;
    plans_changes = 1;
}

// La lumière du décor : étoiles la nuit, rayons le jour, lueurs qui respirent.
static void lumiere_du_decor(void) {
    static const s16 PHASE[3] = {0, 85, 170};
    const u16 *c = decor->couleurs + 48;
    int nuit = teinte_v < 28 && dehors() ? 16 - (teinte_v > 18 ? (teinte_v - 18) * 16 / 10 : 0) : 0;
    for (int k = 1; k <= 4; k++)
        palette[48 + k] = attenue(c[k], nuit * (12 + sinus(image * 2 + k * 64) / 32) >> 4);
    for (int k = 5; k <= 8; k++) palette[48 + k] = c[k];
    for (int k = 9; k <= 12; k++)
        palette[48 + k] = attenue(c[k], (16 - nuit) * (13 + sinus(image + k * 50) / 42) >> 4);
    for (int k = 13; k <= 15; k++)
        palette[48 + k] = attenue(c[k], 11 + sinus(image * 2 + PHASE[k - 13]) / 25);
}

// Lance un motif de lumière autour d'un point de l'écran. Il vit tout seul, le combat continue.
static void lance_motif(int genre, int x, int y, u16 couleur, int duree) {
    if (partie.options & OPT_NOANIM) return;
    motif.motif = genre;
    motif.age = 0;
    motif.duree = duree;
    motif.couleur = couleur;
    const u16 *m = motif_carte + genre * 256;
    charge_decor_en(TUILE_MOTIFS, motif_tuiles + motif_debuts[genre] * 8,
                    (motif_debuts[genre + 1] - motif_debuts[genre]) * 8);
    for (int j = 0; j < 16; j++)
        for (int i = 0; i < 16; i++) {
            u16 t = m[j * 16 + i];
            if (t) t |= 4 << 12;
            plans[2][j * 32 + i] = t;
            plans[2][j * 32 + 31 - i] = t ? t | 1024 : 0;
            plans[2][(31 - j) * 32 + i] = t ? t | 2048 : 0;
            plans[2][(31 - j) * 32 + 31 - i] = t ? t | 3072 : 0;
        }
    memset(palette + 64, 0, 32);
    ecart_x[2] = 128 - x;
    ecart_y[2] = 128 - y;
#ifdef __3DS__
    scene.motif_x = x;
    scene.motif_y = y;
#endif
    plans_changes = 1;
}

static void avance_motif(void) {
    int t = motif.age++, n = motif.duree;
    if (t >= n) {
        motif.duree = 0;
        pose_lumiere_du_decor();
        return;
    }
    int reste = t * 2 < n ? 16 : (n - t) * 32 / n; // il s'éteint dans sa seconde moitié
    for (int k = 1; k <= 14; k++) {
        int f;
        if (motif.motif == RAYONS)
            f = ((k + t / 2) & 1 ? 15 : 5) - (k + t) % 5; // les rayons tournent et scintillent
        else {
            int d = t * 18 / n - k; // l'onde s'élargit, avec une traîne
            f = d < 0 ? 0 : 16 - d * 4;
        }
        palette[64 + k] = attenue(motif.couleur, f * reste >> 4);
    }
}

// À chaque image de combat.
static void anime_decor(void) {
    if (decor->derive_ciel) ecart_x[0] = image / decor->derive_ciel;
    if (motif.duree)
        avance_motif();
    else {
        ecart_x[2] = decor->derive_lumiere ? image / decor->derive_lumiere : 0;
        if (!(image & 3)) lumiere_du_decor();
    }
}

// Les couleurs du paysage : l'heure, puis le temps qu'il fait.
static void colore_decor(void) {
    for (int i = 0; i < 48; i++) palette[i] = teinte_meteo(teinte(decor->couleurs[i]));
    palette[0] = 0;
}

static void charge_decor_de_combat(void) {
    decor = &DECORS[en_tour.decor ? en_tour.decor - 1 : CARTES[partie.carte].ambiance];
    charge_decor(decor->tuiles, decor->mots);
    memset(plans, 0, sizeof plans);
    memcpy(plans[0], decor->carte, 960);
    memcpy(plans[1], decor->carte + 480, 960);
    colore_decor();
    motif.duree = 0;
    pose_lumiere_du_decor();
    lumiere_du_decor();
    decalage_x = decalage_y = 0;
    memset(ecart_x, 0, sizeof ecart_x);
    memset(ecart_y, 0, sizeof ecart_y);
    lumiere = 16;
    menu_ouvert = 0;
#ifdef __3DS__
    scene.combat_pret = 1;
#endif
}
