// Dialogues et choix. Une réplique s'écrit "NOM|texte" : si NOM a un portrait, il s'affiche.

static u8 en_combat;
static const char *const NOMS_PORTRAITS[] = {"CLAUDE",   "COLOMBE", "NOÉ",    "ISIDORE", "VÉRANE",
                                             "BAPTISTE", "VESPER",  "REFLET", "AMBRE",   "PLUME",
                                             "OCTAVE",   "SIBYLLE", "PAPA",   "LACUNE"};

static int commence_par(const char *a, const char *b, int n) {
    while (n--)
        if (*a++ != *b++) return 0;
    return !*b;
}

static void portrait(int i, int x, int y) {
    charge_sprites(448, face_gfx + i * 512, 512);
    memcpy(palette + 256 + 15 * 16, face_pal + i * 16, 32);
    rectangle(x - 3, y - 3, 70, 70, ENCRE);
    rectangle(x - 2, y - 2, 68, 68, ORANGE);
    rectangle(x, y, 64, 64, NUIT);
    place_sprite(0, x, y, 448, 3, 15, 0);
}

// Affiche une réplique lettre à lettre. hold : laisse la boîte à l'écran, pour poser un choix ensuite.
static void dit_et_garde(const char *s, int hold) {
    int f = -1, barre = 0;
    static u8 x_;
    s = formate(s);
    const char *nm = s;
    while (nm[barre] && nm[barre] != '|') barre++;
    if (!nm[barre]) barre = 0;
    if (barre) {
        for (int i = 0; i < 14; i++)
            if (commence_par(nm, traduit(NOMS_PORTRAITS[i]), barre)) f = i;
        s = nm + barre + 1;
    }
    if (!en_combat) rectangle(0, 30, 240, 82, 0);
    if (f >= 0 && !en_combat) portrait(f, 10, 42);
    int more = 1;
    while (more) {
        cadre(0, 112, 240, 48);
        if (barre && !en_combat) {
            int w = 8, x = f >= 0 ? 82 : 6;
            for (int i = 0; i < barre; i++) w += largeur_lettre(nm[i]);
            rectangle(x - 1, 98, w + 2, 15, ENCRE);
            rectangle(x, 99, w, 13, ORANGE);
            int X = x + 4;
            for (int i = 0; i < barre; i++) X += lettre(X, 99, nm[i], BLANC);
        }
        int x = 10, y = 117, ln = 0;
        more = 0;
        touches_neuves = 0;
        while (*s) {
            const char *e = s;
            int W = 0;
            while (*e && *e != ' ') W += largeur_lettre(*e++);
            if (x + W > 231) {
                if (++ln == 3) {
                    more = 1;
                    break;
                }
                x = 10;
                y += 13;
            }
            while (s < e) {
                x += lettre(x, y, *s++, ENCRE);
                if (!(touches_neuves & (T_A | T_B)) && !(touches & T_B) &&
                    (!(partie.options & OPT_FAST) || !(++x_ & 3))) {
                    image_suivante();
                }
            }
            if (*s == ' ') x += lettre(x, y, *s++, ENCRE);
        }
        if (hold && !more) {
            image_suivante();
            return;
        }
        touches_neuves = 0;
        do {
            image_suivante();
            rectangle(224, 147, 9, 6, CREME);
            if (image & 16) {
                rectangle(225, 148, 7, 1, ROUGE);
                rectangle(226, 149, 5, 1, ROUGE);
                rectangle(227, 150, 3, 1, ROUGE);
                rectangle(228, 151, 1, 1, ROUGE);
            }
        } while (!(touches_neuves & (T_A | T_B)));
        joue_son(SON_BOUGE);
    }
    if (!en_combat) {
        efface_ecran();
        sprites[0].actif = 0;
    }
}

// Affiche une réplique et attend une touche.
static void dit(const char *s) { dit_et_garde(s, 0); }

// Liste de choix. Rend le numéro choisi, ou -1 si annulé.
static int choisit(int x, int y, int w, const char *const *o, int n, int d, int cancel) {
#ifdef TEST
    {
        int f = choix_force(o, n);
        if (f >= 0) return f;
    }
#endif
    int c = d;
    cadre(x, y, w, n * 13 + 10);
    for (;;) {
        for (int i = 0; i < n; i++) {
            rectangle(x + 5, y + 5 + i * 13, 7, 12, CREME);
            ecrit(x + 13, y + 4 + i * 13, o[i], ENCRE);
            if (i == c)
                for (int k = 0; k < 4; k++) rectangle(x + 6 + k, y + 7 + i * 13 + k, 1, 7 - 2 * k, ROUGE);
        }
        do image_suivante();
        while (!touches_neuves);
        if (touches_neuves & T_HAUT) {
            c = (c + n - 1) % n;
            joue_son(SON_BOUGE);
        }
        if (touches_neuves & T_BAS) {
            c = (c + 1) % n;
            joue_son(SON_BOUGE);
        }
        if (touches_neuves & T_A) {
            joue_son(SON_OK);
            return c;
        }
        if (touches_neuves & T_B && cancel) {
            joue_son(SON_NON);
            return -1;
        }
    }
}

// Une question et ses réponses.
static int demande(const char *q, const char *const *o, int n) {
    dit_et_garde(q, 1);
    int w = 0;
    for (int i = 0; i < n; i++)
        if (largeur_texte(o[i]) > w) w = largeur_texte(o[i]);
    w += 24;
    int r = choisit(238 - w, n > 7 ? -2 : 110 - n * 13 - 10, w, o, n, 0, 0);
    if (!en_combat) {
        efface_ecran();
        sprites[0].actif = 0;
    }
    return r;
}

static const char *const OUI_NON[] = {"Oui", "Non"};

// Question oui ou non.
static int oui(const char *q) { return demande(q, OUI_NON, 2) == 0; }
