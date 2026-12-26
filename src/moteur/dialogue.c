// Dialogues et choix. Une réplique s'écrit "NOM|texte" : si NOM a un portrait, il s'affiche.

static u8 en_combat;
static const char *const NOMS_PORTRAITS[] = {
    "CLAUDE",  "COLOMBE", "NOÉ",      "ISIDORE", "VÉRANE",   "BAPTISTE", "VESPER", "REFLET",  "AMBRE",
    "PLUME",   "OCTAVE",  "SIBYLLE",  "PAPA",    "LACUNE",   "MATHURIN", "CRAIE",  "CÉLESTE", "NESTOR",
    "GARANCE", "FAUSTIN", "HONORINE", "SHÉRA",   "CORENTIN", "ÉLIAS",    "LUCIEN"};
#define NB_PORTRAITS (int)(sizeof NOMS_PORTRAITS / sizeof *NOMS_PORTRAITS)

static int commence_par(const char *a, const char *b, int n) {
    while (n--)
        if (*a++ != *b++) return 0;
    return !*b;
}

static void dessine_monde(void);

// Ferme (ou rouvre) les yeux d'un dessin de 64x64 déjà chargé à la tuile donnée. Seules les tuiles des yeux
// changent : tools/gen.py en fait la liste.
static void paupieres(int tuile, const u16 *debut, const u32 *closes, const u32 *ouvert, int i, int fermees) {
    for (int k = debut[i]; k < debut[i + 1]; k++) {
        const u32 *c = closes + k * 9;
        charge_sprites(tuile + c[0], fermees ? c + 1 : ouvert + i * 512 + c[0] * 8, 8);
    }
}

static s8 visage = -1; // numéro du portrait à l'écran

// Tout le monde cligne des yeux, deux images sur cent cinquante environ.
static void cligne(void) {
    int t = image % 150;
    if (visage >= 0 && (t == 0 || t == 7))
        paupieres(448, clin_face_debut, clin_face_tuiles, face_gfx, visage, !t);
}

static void anime_meteo(void); // dans combat/meteo.c

// Une image de dialogue : derrière la boîte, le monde continue de vivre.
static void image_dialogue(void) {
    if (monde_visible) dessine_monde();
    if (en_combat && !menu_ouvert) anime_meteo();
    cligne();
    image_suivante();
}

// Une boîte qui s'ouvre depuis son milieu.
static void ouvre_cadre(int x, int y, int w, int h) {
    for (int i = 1; i < 4; i++) {
        cadre(x + w / 2 - w * i / 8, y + h / 2 - h * i / 8, w * i / 4, h * i / 4);
        image_dialogue();
    }
    cadre(x, y, w, h);
}

// Dessin d'un objet : grand (32x32) ou petit (16x16). i : son sprite, et ses couleurs. tuile : où le charger.
static void dessine_objet(int i, int it, int tuile, int x, int y, int grand) {
    if (grand)
        charge_sprites(tuile, objet_grand + it * 128, 128);
    else
        charge_sprites(tuile, objet_petit + it * 32, 32);
    memcpy(palette + 256 + i * 16, objet_pal + it * 16, 32);
    place_sprite(i, x, y, tuile, grand ? 2 : 0, i, 0);
}

static s16 objet_montre = -1; // objet à montrer au-dessus de la prochaine réplique

// L'objet qu'on vient de recevoir, dans son cadre. Il prend la place et les couleurs du portrait.
static void presente_objet(int it) {
    cadre(98, 60, 44, 44);
    dessine_objet(15, it, 448, 104, 66, 1);
    sprites[0] = sprites[15];
    sprites[15].actif = 0;
}

static void portrait(int i, int x, int y) {
    visage = i;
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
    int voix = 0; // hauteur de la voix, 0 si personne ne parle
    if (film_passe) return;
    s = formate(s);
    const char *nm = s;
    while (nm[barre] && nm[barre] != '|') barre++;
    if (!nm[barre]) barre = 0;
    if (barre) {
        for (int i = 0; i < NB_PORTRAITS; i++)
            if (commence_par(nm, traduit(NOMS_PORTRAITS[i]), barre)) f = i;
        for (int i = 0; i < barre; i++) voix += (u8)nm[i] * 5;
        voix = f >= 0 ? VOIX_PORTRAITS[f] : 46 + voix % 18; // les autres ont une voix tirée de leur nom
        s = nm + barre + 1;
    }
    if (!en_combat) rectangle(0, 30, 240, 82, 0);
    if (f >= 0 && !en_combat) portrait(f, 10, 42);
    if (objet_montre >= 0 && !en_combat) presente_objet(objet_montre);
    objet_montre = -1;
    static u32 derniere; // image de la réplique précédente : si elle vient de finir, la boîte est déjà là
    static s8 qui = -1;
    if (image - derniere > 3 && !en_combat) ouvre_cadre(0, 112, 240, 48);
    if (f >= 0 && !en_combat && (f != qui || image - derniere > 8)) // le portrait glisse en place
        for (int i = 4; i > 0; i--) {
            sprites[0].x = 10 - i * i;
            image_dialogue();
        }
    if (f >= 0 && !en_combat) sprites[0].x = 10;
    qui = f;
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
        int x = 10, y = 117, ln = 0, lettres = 0;
        more = 0;
        touches_neuves = 0;
        while (*s) {
            const char *e = fin_du_mot(s);
            int W = 0;
            for (const char *p = s; p < e; p++) W += largeur_lettre(*p);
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
                    if (f >= 0 && !en_combat) sprites[0].y = 42 - (image >> 2 & 1); // il parle
                    if (lettres++ % 3 == 0) babille(voix, s[-1]);
                    image_dialogue();
                }
            }
            if (*s == ' ') x += lettre(x, y, *s++, ENCRE);
        }
        if (f >= 0 && !en_combat) sprites[0].y = 42;
        if (hold && !more) {
            image_dialogue();
            derniere = image;
            return;
        }
        touches_neuves = 0;
        do {
            image_dialogue();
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
        visage = -1;
    }
    derniere = image;
}

// Affiche une réplique et attend une touche.
static void dit(const char *s) { dit_et_garde(s, 0); }

// Liste de choix. Rend le numéro choisi, ou -1 si annulé.
static int choisit(int x, int y, int w, const char *const *o, int n, int d, int cancel) {
#if defined TEST && !(VITRINE >= 11) // ces vitrines montrent les vrais menus
    {
        int f = choix_force(o, n);
        if (f >= 0) return f;
    }
#endif
    int c = d;
    ouvre_cadre(x, y, w, n * 13 + 10);
    for (;;) {
        for (int i = 0; i < n; i++) {
            rectangle(x + 5, y + 5 + i * 13, 7, 12, CREME);
            ecrit(x + 13, y + 4 + i * 13, o[i], ENCRE);
            if (i == c)
                for (int k = 0; k < 4; k++) rectangle(x + 6 + k, y + 7 + i * 13 + k, 1, 7 - 2 * k, ROUGE);
        }
        bas_liste(o, n, cancel);
        do image_dialogue();
        while (!touches_neuves);
        int doigt = bas_fin();
        if (doigt >= 0) c = doigt;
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
        visage = -1;
    }
    return r;
}

static const char *const OUI_NON[] = {"Oui", "Non"};

// Question oui ou non.
static int oui(const char *q) { return demande(q, OUI_NON, 2) == 0; }
