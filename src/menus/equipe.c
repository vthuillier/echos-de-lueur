// Menu Équipe.

static void menu_souvenirs(Echo *m);

// Reprend l'objet que porte un Écho, et le range dans le sac.
static void reprend_objet(Echo *m) {
    if (!m->porte) return;
    int it = m->porte - 1;
    if (nombre_de(it) < 99) nombre_de(it)++;
    m->porte = 0;
}

static void dessine_equipe(int c, int sel) {
    fond_menu("Équipe");
    for (int i = 0; i < partie.nb_equipe; i++) {
        Echo *m = &partie.equipe[i];
        int x = 4 + (i & 1) * 118, y = 21 + (i >> 1) * 40;
        rectangle(x, y, 114, 38, ENCRE);
        rectangle(x + 1, y + 1, 112, 36, i == c ? ORANGE : i == sel ? TURQUOISE : CREME);
        if (i == c) rectangle(x + 3, y + 3, 108, 32, CREME);
        icone(i, m, x + 2, y + 3);
        if (m->porte) { // son objet, devant lui
            dessine_objet(6 + i, m->porte - 1, 608 + i * 4, x + 2, y + 20, 0);
            sprites[6 + i].priorite = 0;
        }
        ecrit(x + 37, y + 4, nom_de(m), ENCRE);
        ecrit(x + 37, y + 15, formate("N.%d", m->niveau), GRIS);
        ecrit_a_droite(x + 109, y + 15, formate("%d/%d", m->pv, pv_max(m)), m->pv ? ENCRE : ROUGE);
        barre(x + 38, y + 29, 68, m->pv, pv_max(m));
    }
}

// mode 0 consultation, 1 changer en combat, 2 remplacement forcé, 3 choisir une cible
static int menu_equipe(int mode) {
    int c = 0, sel = -1;
    for (;;) {
        dessine_equipe(c, sel);
        ecrit(8, 145,
              mode == 3  ? "Sur qui ?"
              : sel >= 0 ? "Échanger avec qui ?"
                         : "A : choisir   B : retour",
              CLAIR);
        annonce_au_bas(BAS_EQUIPE, c);
        do image_suivante();
        while (!touches_neuves);
        int doigt = bas_fin();
        if (doigt >= 0) c = doigt;
        joue_son(SON_BOUGE);
        if (touches_neuves & T_GAUCHE && c) c--;
        if (touches_neuves & T_DROITE && c + 1 < partie.nb_equipe) c++;
        if (touches_neuves & T_HAUT && c > 1) c -= 2;
        if (touches_neuves & T_BAS && c + 2 < partie.nb_equipe) c += 2;
        if (touches_neuves & T_B) {
            if (sel >= 0) {
                sel = -1;
                continue;
            }
            if (mode == 2) {
                joue_son(SON_NON);
                continue;
            }
            cache_sprites(0, NB_SPRITES);
            efface_ecran();
            return -1;
        }
        if (touches_neuves & T_A) {
            Echo *m = &partie.equipe[c];
            if (mode == 3) {
                cache_sprites(0, NB_SPRITES);
                efface_ecran();
                return c;
            }
            if (sel >= 0) {
                Echo t = *m;
                *m = partie.equipe[sel];
                partie.equipe[sel] = t;
                sel = -1;
                continue;
            }
            const char *O[5] = {"Résumé", "Souvenirs", "Déplacer", m->porte ? "Reprendre" : "Retour", "Retour"};
            static const char *const F[3] = {
                                                                                               "Au combat !",
                                                                                               "Résumé",
                                                                                               "Retour"};
            int r = choisit(150, 85, 86, mode ? F : O, mode ? 3 : 4 + !!m->porte, 0, 1);
            if (mode) {
                if (r == 0) {
                    if (m->pv && m != allie.echo) {
                        cache_sprites(0, NB_SPRITES);
                        efface_ecran();
                        return c;
                    }
                    joue_son(SON_NON);
                }
                if (r == 1) resume(m);
            } else {
                if (r == 0) resume(m);
                if (r == 1) {
                    cache_sprites(0, NB_SPRITES);
                    menu_souvenirs(m);
                }
                if (r == 2) sel = c;
                if (r == 3) reprend_objet(m); // sans objet, c'est « Retour »
            }
        }
    }
}
