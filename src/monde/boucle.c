// La boucle principale : lit les touches et fait avancer le héros.

// Bouton A : parler ou lire ce qu'il y a devant.
static void interagit(void) {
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
}

// Boucle sans fin de l'exploration.
static void boucle_monde(void) {
    for (;;) {
        if (a_verifier) {
            a_verifier = 0;
            if (!en_combat) {
                verifie_medailles();
                sauvegarde_auto();
                touches_neuves = 0;
            }
        }
        if (touches_neuves & T_START) {
            menu_start();
            continue;
        }
        if (touches_neuves & T_A) {
            interagit();
            image_monde();
            continue;
        }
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
        if (++partie.pas % 10 == 0) avance_annonce(2, 0);
        suit_promesses();
        if (c & 4) {
            franchit();
            continue;
        }
        if (reperage()) continue;
        rencontre();
    }
}
