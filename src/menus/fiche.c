// Fiche détaillée d'un Écho, et éléments communs à tous les menus.

static int compte_bits(const u8 *p, int n);

// Fond commun des menus, avec leur titre. Il remplace le décor : le monde et le combat se rechargent après.
static void fond_menu(const char *t) {
    cache_sprites(0, NB_SPRITES);
    palette_ui();
    if (!menu_ouvert) {
        charge_decor(decor_tuiles_menu, sizeof decor_tuiles_menu / 4);
        memcpy(plans, decor_carte_menu, sizeof plans);
        memcpy(palette, decor_pal_menu, 128);
        decalage_x = decalage_y = 0;
        memset(ecart_x, 0, sizeof ecart_x);
        memset(ecart_y, 0, sizeof ecart_y);
        lumiere = 16;
        plans_changes = menu_ouvert = 1;
    }
    rectangle(0, 0, 240, 160, 0);
    rectangle(0, 0, 240, 17, ORANGE);
    rectangle(0, 0, 240, 1, ROSE);
    rectangle(0, 16, 240, 1, ROUGE);
    rectangle(0, 17, 240, 1, ENCRE);
    ecrit(8, 2, t, BLANC);
}

// Petite image d'un Écho.
static void icone(int i, const Echo *m, int x, int y) {
    charge_dessin(512 + i * 16, m, VUE_ICONE);
    memcpy(palette + 256 + i * 16, couleurs_de(m), 32);
    place_sprite(i, x, y, 512 + i * 16, 2, i, 0);
}

// Dessine la fiche. choix : la capacité montrée en détail, ou -1.
static void dessine_fiche(Echo *m, int choix) {
    fond_menu(nom_de(m));
    ecrit_a_droite(232, 2, formate("Niveau %d", m->niveau), BLANC);
    vignette(8, 24);
    charge_dessin(448, m, VUE_FACE);
    memcpy(palette + 256 + 15 * 16, couleurs_de(m), 32);
    place_sprite(0, 10, 26, 448, 3, 15, 0);
    if (m->iris) etoile(68, 28);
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
    if (choix >= 0) { // une capacité en détail, à la place des valeurs
        int k = m->capacites[choix];
        const Capacite *v = &CAPACITES[k];
        cadre(82, 22, 154, 56);
        etiquette_humeur(89, 27, k, m);
        ecrit(148, 27, v->puissance ? formate("Puissance %d", v->puissance) : "Soutien", ENCRE);
        ecrit(89, 41, formate("Souffle %d", v->cout), ENCRE);
        ecrit(148, 41, formate("Précision %d", v->precision), ENCRE);
        ecrit_lignes(89, 53, 142, effet_de(k), GRIS, 11);
        rectangle(86, 85 + choix * 17, 146, 14, ORANGE);
    }
    for (int i = 0; i < 4; i++)
        if (m->capacites[i] != 255) {
            const Capacite *v = &CAPACITES[m->capacites[i]];
            rectangle(89, 87 + i * 17, 5, 9, COULEUR_HUMEUR[humeur_capacite(m->capacites[i], m)]);
            ecrit(98, 85 + i * 17, v->nom, i == choix ? BLANC : ENCRE);
            ecrit_a_droite(
                230, 85 + i * 17,
                v->puissance ? formate("%d / S%d", v->puissance, v->cout) : formate("S%d", v->cout),
                i == choix ? BLANC : GRIS);
        }
    ecrit_lignes(8, 114, 70,
                 m->porte  ? formate("Porte : %s", OBJETS[m->porte - 1].nom)
                 : m->iris ? "Irisé ! Très rare."
                 : m->pv ? "S : coût en Souffle"
                         : "Il a besoin de repos.",
                 CLAIR, 12);
    if (m->porte) dessine_objet(1, m->porte - 1, 608, 8, 142, 0);
}

// Fiche complète d'un Écho. Haut et bas passent ses capacités en revue.
static void resume(Echo *m) {
    int c = -1, n = 0;
    while (n < 4 && m->capacites[n] != 255) n++;
    cri_de(m);
    for (;;) {
        dessine_fiche(m, c);
        do image_suivante();
        while (!(touches_neuves & (T_A | T_B | T_HAUT | T_BAS)));
        if (touches_neuves & (T_A | T_B)) break;
        joue_son(SON_BOUGE);
        c = touches_neuves & T_BAS ? (c + 1 < n ? c + 1 : -1) : c < 0 ? n - 1 : c - 1;
    }
    cache_sprites(0, 2);
}
