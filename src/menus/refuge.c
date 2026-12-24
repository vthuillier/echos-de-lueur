// Le Refuge : les Échos qui ne sont pas dans l'équipe.

static void retire_du_refuge(int c) {
    for (int i = c; i < partie.nb_refuge - 1; i++) partie.refuge[i] = partie.refuge[i + 1];
    partie.nb_refuge--;
}

static void menu_refuge(void) {
    int c = 0;
    for (;;) {
        if (c >= partie.nb_refuge) c = partie.nb_refuge ? partie.nb_refuge - 1 : 0;
        fond_menu("Refuge");
        ecrit_a_droite(232, 2, formate("%d/%d", partie.nb_refuge, PLACES_REFUGE), BLANC);
        cadre(6, 22, 152, 116);
        if (!partie.nb_refuge) ecrit_lignes(16, 30, 130, "Personne ne t'attend ici.", GRIS, 13);
        int t = c > 7 ? c - 7 : 0;
        for (int i = 0; i < 8 && t + i < partie.nb_refuge; i++) {
            Echo *m = &partie.refuge[t + i];
            if (t + i == c) rectangle(12, 26 + i * 13, 140, 13, ORANGE);
            ecrit(18, 26 + i * 13, ESPECES[m->espece].nom, t + i == c ? BLANC : ENCRE);
            if (m->iris) etoile(104, 30 + i * 13);
            ecrit_a_droite(146, 26 + i * 13, formate("N.%d", m->niveau), t + i == c ? BLANC : ENCRE);
        }
        if (partie.nb_refuge) {
            Echo *m = &partie.refuge[c];
            int ty = ESPECES[m->espece].type;
            rectangle(164, 24, 68, 68, ENCRE);
            rectangle(165, 25, 66, 66, NUIT);
            charge_sprites(448, mon_front + m->espece * 512, 512);
            memcpy(palette + 256 + 15 * 16, couleurs_de(m->espece, m->iris), 32);
            place_sprite(0, 166, 26, 448, 3, 15, 0);
            rectangle(164, 98, 68, 14, COULEUR_HUMEUR[ty]);
            ecrit_au_centre(198, 98, HUMEURS[ty], ENCRE);
        }
        ecrit(8, 143, "A : choisir   START : déposer   B : retour", CLAIR);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        sprites[0].actif = 0;
        if (touches_neuves & T_B) {
            efface_ecran();
            return;
        }
        if (touches_neuves & T_HAUT && c) c--;
        if (touches_neuves & T_BAS && c + 1 < partie.nb_refuge) c++;
        if (touches_neuves & T_GAUCHE) c = c > 8 ? c - 8 : 0;
        if (touches_neuves & T_DROITE && partie.nb_refuge)
            c = c + 8 < partie.nb_refuge ? c + 8 : partie.nb_refuge - 1;
        if (touches_neuves & T_START) {
            if (partie.nb_equipe > 1 && partie.nb_refuge < PLACES_REFUGE) {
                int k = menu_equipe(3);
                if (k >= 0) {
                    partie.equipe[k].pv = pv_max(&partie.equipe[k]);
                    partie.refuge[partie.nb_refuge++] = partie.equipe[k];
                    for (int i = k; i < partie.nb_equipe - 1; i++) partie.equipe[i] = partie.equipe[i + 1];
                    partie.nb_equipe--;
                }
            } else
                joue_son(SON_NON);
        } else if (touches_neuves & T_A && partie.nb_refuge) {
            static const char *const O[] = {"Prendre", "Résumé", "Trier", "Relâcher"}, *const S[] = {
                                                                                           "Le garder",
                                                                                           "Le relâcher"};
            int r = choisit(150, 76, 84, O, 4, 0, 1);
            if (r == 0) {
                if (partie.nb_equipe < 6) {
                    partie.equipe[partie.nb_equipe++] = partie.refuge[c];
                    retire_du_refuge(c);
                } else {
                    int k = menu_equipe(3);
                    if (k >= 0) {
                        Echo a = partie.equipe[k];
                        a.pv = pv_max(&a);
                        partie.equipe[k] = partie.refuge[c];
                        partie.refuge[c] = a;
                    }
                }
            }
            if (r == 1) resume(&partie.refuge[c]);
            if (r == 2)
                for (int i = 1; i < partie.nb_refuge; i++) {
                    Echo m = partie.refuge[i];
                    int k = i;
                    while (k && (partie.refuge[k - 1].espece > m.espece ||
                                 (partie.refuge[k - 1].espece == m.espece &&
                                  partie.refuge[k - 1].niveau < m.niveau))) {
                        partie.refuge[k] = partie.refuge[k - 1];
                        k--;
                    }
                    partie.refuge[k] = m;
                }
            if (r == 3) {
                cadre(6, 118, 140, 38);
                ecrit(14, 123, formate("%s partira", ESPECES[partie.refuge[c].espece].nom), ENCRE);
                ecrit(14, 136, "pour toujours.", ROUGE);
                if (choisit(150, 100, 84, S, 2, 0, 1) == 1) {
                    retire_du_refuge(c);
                    joue_son(SON_BAISSE);
                }
            }
        }
    }
}
