// Affichage de la carte et arrivée dans un lieu.

// Où la caméra regarde, en pixels depuis le héros (cinéma)
static s16 regard_x, regard_y;

static const Jeu *tuiles; // les tuiles du lieu

// Les brins d'herbe de devant, posés sur les pieds de ceux qui traversent.
#define TUILE_TOUFFE 848

// Pose les touffes devant un personnage, à partir du sprite s. Rend le premier sprite libre.
static int pose_touffes(int s, const Entite *e, int cx, int cy) {
    int y = (e->py + 13) >> 4, x = e->px >> 4, x2 = (e->px + 15) >> 4;
    for (; x <= x2; x++)
        if (type_de_case(x, y) & 2)
            place_sprite(s++, x * 16 - cx, y * 16 - cy, TUILE_TOUFFE + (e->anim >> 3 & 1) * 4, 0, PALETTE_TOUFFE, 2);
    return s;
}

// Place la caméra, le décor et les personnages.
static void recharge_monde(void);

RAPIDE static void dessine_monde(void) {
    if (menu_ouvert) recharge_monde();
    int cx = HEROS.px + 8 - 120 + regard_x, cy = HEROS.py + 8 - 80 + regard_y, mx = carte->w * 16 - 240,
        my = carte->h * 16 - 160;
    if (mx < 0)
        cx = mx / 2;
    else
        cx = cx < 0 ? 0 : cx > mx ? mx : cx;
    if (my < 0)
        cy = my / 2;
    else
        cy = cy < 0 ? 0 : cy > my ? my : cy;
    vue_x = cx;
    vue_y = cy;
    monde_visible = 1;
    int tx = cx >> 4, ty = cy >> 4;
    if (tx != camera_x || ty != camera_y) {
        camera_x = tx;
        camera_y = ty;
        plans_changes = 1;
        const u16(*metatuiles)[12] = tuiles->metatuiles;
        for (int j = 0; j < 11; j++)
            for (int i = 0; i < 16; i++) {
                int x = tx + i, y = ty + j;
                int hors = x < 0 || y < 0 || x >= carte->w || y >= carte->h;
                x = x < 0 ? 0 : x >= carte->w ? carte->w - 1 : x;
                y = y < 0 ? 0 : y >= carte->h ? carte->h - 1 : y;
                // autour d'une pièce, le vide : répéter son bord dessinerait le mur en double
                const u16 *m =
                    metatuiles[hors && !dehors() ? 0 : carte->carte[y * carte->w + x] & 4095];
                for (int l = 0; l < 3; l++) {
                    u16 *o = &plans[l][j * 64 + i * 2];
                    o[0] = m[l * 4];
                    o[1] = m[l * 4 + 1];
                    o[32] = m[l * 4 + 2];
                    o[33] = m[l * 4 + 3];
                }
            }
    }
    decalage_x = cx & 15;
    decalage_y = cy & 15;
    if (tuiles->mots_vifs && !(image % 14)) // l'eau, les herbes et les fleurs bougent
        charge_decor_en(1, tuiles->vives + image / 14 % 4 * tuiles->mots_vifs, tuiles->mots_vifs);
    if (!(image & 63)) {
        ciel(0);
        nature_du_lieu();
    }
    meteo(cx, cy);
    eclaire_le_monde(cx, cy);
    cache_sprites(8, 28);
    int n = 0, s = 8; // s : prochain sprite. Le premier passe devant les suivants
    u8 ord[18];
    for (int i = 0; i < nb_entites; i++)
        if (entites[i].actif) {
            int k = n++;
            while (k && (entites[ord[k - 1]].py < entites[i].py ||
                         (entites[ord[k - 1]].py == entites[i].py && i == 0))) {
                ord[k] = ord[k - 1];
                k--;
            }
            ord[k] = i;
        }
    for (int k = 0; k < n; k++) {
        Entite *e = &entites[ord[k]];
        int i = ord[k];
        if (i != 1 && s + 2 + n - k <= 28) s = pose_touffes(s, e, cx, cy);
        if (e->echo >= 0) {
            place_sprite(s++, e->px - cx - 8, e->py - cy - 16 + ((image >> 4) & 1), i * 16, 2, i, 2);
            continue;
        }
        int f = e->dir == 0 ? 0 : e->dir == 1 ? 3 : 6;
        if (e->anim) f += (e->anim >> 3 & 1) ? 1 + (e->anim >> 4 & 1) : 0;
        static u8 fr[18];
        static u16 lk[18];
        if (fr[i] != f + 1 || lk[i] != e->apparence + carte->w * 64 + partie.carte * 7 || monde_a_recharger) {
            fr[i] = f + 1;
            lk[i] = e->apparence + carte->w * 64 + partie.carte * 7;
            charge_sprites_avec(i * 16, look_gfx + (e->apparence * 9 + f) * 64, 64);
        }
        int by = i == 1 ? ((image >> 4) & 3) : 0;
        if (by == 3) by = 1;
        place_sprite(s, e->px - cx, e->py - cy - 18 - by * (i == 1), i * 16, 1, i, 2);
        sprites[s++].miroir = e->dir == 3 && e->apparence < LK_ITEM;
    }
    monde_a_recharger = 0;
}

// Dessine le monde et attend l'image suivante.
static void image_monde(void) {
    dessine_monde();
    image_suivante();
}

// Un personnage peut apparaître ou disparaître selon un drapeau de l'histoire.
static int est_visible(const Personnage *n) {
    return !(n->cache_si && drapeau(n->cache_si)) && !(n->visible_si && !drapeau(n->visible_si));
}

static void premiers_mots_actualise(void); // histoire/legendes.c

static void actualise_personnages(void) {
    for (int i = 0; i < carte->nb_personnages; i++)
        entites[i + 2].actif = est_visible(&carte->personnages[i]);
    premiers_mots_actualise();
}

// Recharge les dessins du monde, après un combat ou un menu.
static void recharge_monde(void) {
    tuiles = &JEUX[partie.carte];
    charge_decor(tuiles->tuiles, tuiles->mots);
    lumiere = menu_ouvert = 0;
    memset(ecart_x, 0, sizeof ecart_x);
    memset(ecart_y, 0, sizeof ecart_y);
    palette_ui();
    charge_particules();
    charge_halos();
    charge_sprites(TUILE_TOUFFE, touffe_gfx, sizeof touffe_gfx / 4);
    cache_sprites(0, NB_SPRITES);
    camera_x = camera_y = -99;
    monde_a_recharger = 1;
    for (int i = 0; i < nb_entites; i++) {
        if (entites[i].echo >= 0) {
            charge_sprites(i * 16, mon_icon + entites[i].echo * 128, 128);
        }
    }
    memcpy(palette + 256 + 16, look_pal + entites[1].apparence * 16, 32);
    ciel(1);
    nature_du_lieu();
}

static void place_entite(Entite *e, int x, int y, int d, int look) {
    e->x = x;
    e->y = y;
    e->px = x * 16;
    e->py = y * 16;
    e->dir = d;
    e->anim = 0;
    e->actif = 1;
    e->echo = look >= 100 ? look - 100 : -1;
    e->apparence = look >= 100 ? 0 : look;
}

// Installe une carte et place le héros.
static u8 nouveau_lieu; // 1 si l'on arrive ici pour la première fois
static u32 salues;      // les personnages déjà salués depuis l'arrivée ici : voir histoire/causeries.c

static void charge_carte(int m, int x, int y, int d) {
    nouveau_lieu = !(partie.visitees[m >> 3] >> (m & 7) & 1);
    regard_x = regard_y = 0;
    salues = 0;
    partie.carte = m;
    carte = &CARTES[m];
    place_entite(&HEROS, x, y, d, LK_HERO);
    place_entite(&LANTERNE, x, y, 0, LK_CLAUDE);
    LANTERNE.actif = drapeau(FL_PARLE);
    nb_entites = 2 + carte->nb_personnages;
    for (int i = 0; i < carte->nb_personnages; i++)
        place_entite(&entites[i + 2], carte->personnages[i].x, carte->personnages[i].y,
                     carte->personnages[i].dir, carte->personnages[i].apparence);
    partie.visitees[m >> 3] |= 1 << (m & 7);
    actualise_personnages();
    recharge_monde();
    joue_musique(carte->musique);
    en_marche = 0;
}

// Petit panneau avec le nom du lieu.
static void affiche_lieu(void) {
    cadre(4, 4, largeur_texte(carte->nom) + 20, 22);
    ecrit(14, 9, carte->nom, ENCRE);
}

// Le panneau remonte et disparaît.
static void range_lieu(void) {
    int w = largeur_texte(carte->nom) + 20;
    for (int y = 0; y >= -24; y -= 4) {
        rectangle(0, 0, 240, 30, 0);
        cadre(4, y, w, 22);
        ecrit(14, y + 5, carte->nom, ENCRE);
        dessine_monde();
        image_suivante();
    }
    rectangle(0, 0, 240, 30, 0);
}

// Carton de titre : le chapitre commence quand on atteint sa carte, sa condition remplie. Appelée écran noir.
static void carton_chapitre(int i);

static void annonce_chapitre(void) {
    int i = NB_CHAPITRES - 1;
    while (i >= partie.chapitre &&
           !(CHAPITRES[i].carte == partie.carte && (!CHAPITRES[i].drapeau || drapeau(CHAPITRES[i].drapeau))))
        i--;
    if (i < partie.chapitre) return;
    partie.chapitre = i + 1;
    carton_chapitre(i);
    recharge_monde();
    joue_musique(carte->musique);
}
