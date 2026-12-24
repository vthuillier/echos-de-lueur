// Fiche détaillée d'un Écho, et éléments communs à tous les menus.

static int compte_bits(const u8 *p, int n);

// Fond commun des menus, avec leur titre.
static void fond_menu(const char *t) {
    cache_sprites(0, NB_SPRITES);
    palette_ui();
    rectangle(0, 0, 240, 160, SOMBRE);
    rectangle(0, 0, 240, 17, ORANGE);
    rectangle(0, 17, 240, 1, ENCRE);
    ecrit(8, 2, t, BLANC);
}

// Petite image d'un Écho.
static void icone(int i, const Echo *m, int x, int y) {
    charge_sprites(512 + i * 16, mon_icon + m->espece * 128, 128);
    memcpy(palette + 256 + i * 16, couleurs_de(m->espece, m->iris), 32);
    place_sprite(i, x, y, 512 + i * 16, 2, i, 0);
}

// Fiche complète d'un Écho.
static void resume(Echo *m) {
    fond_menu(ESPECES[m->espece].nom);
    ecrit_a_droite(232, 2, formate("Niveau %d", m->niveau), BLANC);
    rectangle(8, 24, 68, 68, ENCRE);
    rectangle(9, 25, 66, 66, NUIT);
    charge_sprites(448, mon_front + m->espece * 512, 512);
    memcpy(palette + 256 + 15 * 16, couleurs_de(m->espece, m->iris), 32);
    place_sprite(0, 10, 26, 448, 3, 15, 0);
    if (m->iris) etoile(68, 28);
    cri(m->espece);
    int t = ESPECES[m->espece].type;
    rectangle(8, 96, 68, 13, COULEUR_HUMEUR[t]);
    ecrit_au_centre(42, 96, HUMEURS[t], ENCRE);
    cadre(82, 22, 154, 56);
    ecrit(90, 26, "PV", ROUGE);
    barre(110, 31, 70, m->pv, pv_max(m));
    ecrit_a_droite(230, 26, formate("%d/%d", m->pv, pv_max(m)), ENCRE);
    ecrit(90, 38, formate("Attaque %d", valeur(m, 1)), ENCRE);
    ecrit(164, 38, formate("Défense %d", valeur(m, 2)), ENCRE);
    ecrit(90, 50, formate("Vitesse %d", valeur(m, 3)), ENCRE);
    ecrit(90, 62, formate("Exp. %d/%d", m->xp, xp_requise(m->niveau)), GRIS);
    cadre(82, 80, 154, 78);
    for (int i = 0; i < 4; i++)
        if (m->capacites[i] != 255) {
            const Capacite *v = &CAPACITES[m->capacites[i]];
            rectangle(89, 87 + i * 17, 5, 9, COULEUR_HUMEUR[v->type]);
            ecrit(98, 85 + i * 17, v->nom, ENCRE);
            ecrit_a_droite(
                230, 85 + i * 17,
                v->puissance ? formate("%d / S%d", v->puissance, v->cout) : formate("S%d", v->cout), GRIS);
        }
    ecrit_lignes(8, 114, 70,
                 m->iris ? "Irisé ! Très rare."
                 : m->pv ? "S : coût en Souffle"
                         : "Il a besoin de repos.",
                 CLAIR, 12);
    do image_suivante();
    while (!(touches_neuves & (T_A | T_B)));
    sprites[0].actif = 0;
}
