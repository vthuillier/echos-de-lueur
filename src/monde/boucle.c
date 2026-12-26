// La boucle principale : lit les touches et fait avancer le héros.

// Bouton A : parler ou lire ce qu'il y a devant, ou pêcher.
static void interagit(void) {
    vise();
    int x = HEROS.x + DX[HEROS.dir], y = HEROS.y + DY[HEROS.dir], i = entite_en(x, y);
    if (!i && type_de_case(x, y) & 1) i = entite_en(x + DX[HEROS.dir], y + DY[HEROS.dir]);
    if (i) {
        active_personnage(i);
        return;
    }
    for (int k = 0; k < carte->nb_panneaux; k++)
        if (carte->panneaux[k].x == x && carte->panneaux[k].y == y) {
            dit(carte->panneaux[k].texte);
            return;
        }
    if (type_de_case(x, y) & 8) {
        recentre();
        pecher();
    } // de l'eau : la ligne (annexe/peche.c)
}

static void premiers_mots_vivent(void); // histoire/legendes.c
static void premiers_mots_pas(void);

// Pendant qu'on se promène : les passants regardent autour d'eux, les objets brillent.
static void vie_du_monde(void) {
    premiers_mots_vivent();
    if (partie.carte == MAP_GREVE && image % 14 == 0) // des lumières montent de partout
        etincelle(E_ORBE + hasard(4), hasard(240), 60 + hasard(110), (int)hasard(5) - 2, -7 - (int)hasard(5),
                  0, 90);
    if (image % 40) return;
    int i = 2 + hasard(nb_entites);
    if (i >= nb_entites || !entites[i].actif) return;
    Entite *e = &entites[i];
    const Personnage *n = &carte->personnages[i - 2];
    int x = e->px + 8 - vue_x, y = e->py + 6 - vue_y;
    if (n->objets >= 0)
        etincelle(E_ETOILE, x + (int)hasard(9) - 4, y, 0, -5, 0, 26);
    else if (!n->vue && e->echo < 0 && e->apparence < LK_ITEM)
        e->dir = hasard(3) ? n->dir : hasard(4);
}

// Tout ce qu'une nouvelle case peut déclencher.
static void arrive_sur_case(int c) {
    if (++partie.pas % 10 == 0) avance_annonce(2, 0);
    suit_promesses();
    premiers_mots_pas();
    if (c & 4) {
        recentre();
        franchit();
        return;
    }
    if (reperage() || propose_veillee()) return;
    rencontre();
}

// Boucle sans fin de l'exploration.
static void boucle_monde(void) {
    for (;;) {
        vie_du_monde();
        if (a_verifier) {
            a_verifier = 0;
            if (!en_combat) {
                verifie_medailles();
                sauvegarde_auto();
                touches_neuves = 0;
            }
        }
        if (bas_ouvre_menu()) continue;
        if (touches_neuves & T_START) {
            menu_start();
            continue;
        }
        if (touches_neuves & T_A) {
            interagit();
            image_monde();
            continue;
        }
#ifdef __3DS__
        if (stick_pousse()) {
            if (marche_au_stick()) arrive_sur_case(type_de_case(HEROS.x, HEROS.y));
            continue;
        }
#endif
        int d = touches & T_BAS      ? 0
                : touches & T_HAUT   ? 1
                : touches & T_GAUCHE ? 2
                : touches & T_DROITE ? 3
                                     : -1;
        if (d < 0) {
            HEROS.anim = 0;
            avance_lanterne();
            image_monde();
            continue;
        }
        recentre();
        if (HEROS.dir != d && !HEROS.anim) {
            HEROS.dir = d;
            for (int i = 0; i < 4; i++) image_monde();
            if (!(touches & 0xF0)) continue;
        }
        int nx = HEROS.x + DX[d], ny = HEROS.y + DY[d], c = type_de_case(nx, ny);
        if (c & 1 || entite_en(nx, ny)) {
            HEROS.dir = d;
            HEROS.anim = 0;
            avance_lanterne();
            image_monde();
            continue;
        }
        fait_un_pas(&HEROS, d, !(touches & T_B) == !(partie.options & OPT_RUN) ? 1 : 2);
        arrive_sur_case(c);
    }
}
