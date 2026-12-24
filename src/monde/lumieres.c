// Lampes, fenêtres et lanterne éclairent la nuit et les souterrains. Le jour, des nuages passent.

#define TUILE_HALO 704  // grand halo, puis petit halo, puis ombre de nuage
#define PREMIER_HALO 64 // numéro de sprite. Derrière les personnages : ils ne sont jamais effacés
#define NB_HALOS 16
#define PALETTE_HALO 12 // la flamme ; la suivante est celle des cristaux

static void charge_halos(void) {
    charge_sprites(TUILE_HALO, halo_gfx, sizeof halo_gfx / 4);
    memcpy(palette + 256 + PALETTE_HALO * 16, halo_pal, sizeof halo_pal);
}

// Vrai dans les lieux que seule la lanterne éclaire.
static int lieu_sombre(void) {
    int a = carte->ambiance;
    return a == MOOD_CAVE || a == MOOD_TOWER || a == MOOD_ENGLOUTI;
}

static int pose_halo(int n, int x, int y, int sorte) {
    int grand = sorte == 1, r = grand ? 32 : 16;
    x -= r;
    y -= r;
    if (n >= NB_HALOS || x <= -2 * r || x >= 240 || y <= -2 * r || y >= 160) return n;
    sprites[PREMIER_HALO + n] =
        (Sprite){x, y, TUILE_HALO + (grand ? 0 : 64), grand ? 3 : 2, PALETTE_HALO + (sorte == 3), 0, 2, 2};
    return n + 1;
}

// Ombres des nuages : trois nuages qui dérivent au-dessus de la carte.
static int pose_nuages(int cx, int cy) {
    for (int i = 0; i < 6; i++) {
        int k = i >> 1, x = ((k * 190 + (image >> 2) - cx) & 511) - 128 + (i & 1) * 64,
            y = ((k * 113 + (image >> 4) - cy) & 255) - 64;
        sprites[PREMIER_HALO + i] = (Sprite){x, y, TUILE_HALO + 80, 3, PALETTE_HALO, i & 1, 2, 2};
    }
    return 6;
}

RAPIDE static void eclaire_le_monde(int cx, int cy) {
    static s8 nuages; // force des ombres : elles arrivent et partent en douceur
    int nuit = lieu_sombre() ? 10 : dehors() && teinte_v < 28 ? (28 - teinte_v) * 13 / 10 : 0, n = 0;
    int beau = dehors() && carte->ambiance != MOOD_LAVA && teinte_v > 29 && !pleut();
    if (!(image & 15)) nuages += beau ? nuages < 4 : -(nuages > 0);
    if (nuit) {
        nuages = 0;
        voile = nuit;
        if (LANTERNE.actif) n = pose_halo(n, LANTERNE.px + 8 - cx, LANTERNE.py - 2 - cy, 1);
        const Lueur *l = LUEURS_DE[partie.carte].l;
        for (int i = LUEURS_DE[partie.carte].n; i--; l++)
            if (l->sorte != 2) n = pose_halo(n, l->x - cx, l->y - cy, l->sorte);
    } else if (nuages) {
        voile = -nuages;
        n = pose_nuages(cx, cy);
    }
    cache_sprites(PREMIER_HALO + n, PREMIER_HALO + NB_HALOS);
    if (!(image % 26)) // les cheminées fument
        for (int i = LUEURS_DE[partie.carte].n; i--;) {
            const Lueur *l = &LUEURS_DE[partie.carte].l[i];
            int x = l->x - cx, y = l->y - cy;
            if (l->sorte == 2 && x > 0 && x < 240 && y > 8 && y < 160)
                etincelle(E_FUMEE, x, y, 2 + (int)hasard(4), -6, 0, 70);
        }
}
