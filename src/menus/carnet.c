// Menu Carnet : toutes les espèces, et où les trouver.

static const char *ou_trouver(int sp) {
    static char b[200];
    char *o = b;
    const char *last = "";
    int n = 0;
    for (int m = 0; m < NB_CARTES && n < 4; m++)
        for (const Sauvage *w = CARTES[m].sauvages; w->w; w++)
            if (w->espece == sp) {
                const char *s = CARTES[m].nom;
                int c = 0;
                while (s[c] && s[c] != ',') c++;
                int same_ = 1;
                for (int q = 0; q < c; q++)
                    if (s[q] != last[q]) {
                        same_ = 0;
                        break;
                    }
                if (same_ && c) break;
                if (n++) {
                    *o++ = ',';
                    *o++ = ' ';
                }
                for (int q = 0; q < c; q++) *o++ = s[q];
                last = s;
                break;
            }
    *o = 0;
    if (n) return b;
    if (sp && ESPECES[sp - 1].evolue_a)
        return formate("Évolution de %s, niveau %d.", ESPECES[sp - 1].nom, ESPECES[sp - 1].evolue_a);
    return "Rencontre unique. Claude a peut-être une piste.";
}

static void menu_carnet(void) {
    int c = 0, pg = 0;
    for (;;) {
        fond_menu("Carnet");
        ecrit_a_droite(232, 2,
                       formate("Vus %d   Accordés %d", compte_bits(partie.vus, NB_ESPECES),
                               compte_bits(partie.accordes, NB_ESPECES)),
                       BLANC);
        cadre(4, 21, 92, 136);
        int t = c - 4;
        if (t > NB_ESPECES - 9) t = NB_ESPECES - 9;
        if (t < 0) t = 0;
        for (int i = 0; i < 9; i++) {
            int k = t + i, v = partie.vus[k >> 3] >> (k & 7) & 1;
            if (k == c) rectangle(9, 26 + i * 14, 82, 14, ORANGE);
            ecrit(13, 26 + i * 14, v ? ESPECES[k].nom : "- - -", k == c ? BLANC : v ? ENCRE : GRIS);
            if (partie.accordes[k >> 3] >> (k & 7) & 1) rectangle(84, 31 + i * 14, 4, 4, VERT);
        }
        int ir = partie.iris[c >> 3] >> (c & 7) & 1;
        if (pg == 2 && !ir) pg = 0;
        sprites[0].actif = 0;
        if (partie.vus[c >> 3] >> (c & 7) & 1) {
            rectangle(134, 22, 68, 68, ENCRE);
            rectangle(135, 23, 66, 66, NUIT);
            charge_sprites(448, mon_front + c * 512, 512);
            memcpy(palette + 256 + 15 * 16, (pg == 2 ? iris_pal : mon_pal) + c * 16, 32);
            place_sprite(0, 136, 24, 448, 3, 15, 0);
            int ty = ESPECES[c].type;
            rectangle(204, 24, 34, 13, COULEUR_HUMEUR[ty]);
            ecrit_au_centre(221, 24, HUMEURS[ty], ENCRE);
            if (ir) etoile(218, 42);
            ecrit(206, 64, "A :", CLAIR);
            ecrit(206, 76, pg == 0 ? "lieux" : pg == 1 && ir ? "irisé" : "notes", CLAIR);
            if (pg == 1)
                ecrit_lignes(102, 94, 134, ou_trouver(c), JAUNE, 12);
            else if (partie.accordes[c >> 3] >> (c & 7) & 1)
                ecrit_lignes(102, 94, 134, ESPECES[c].description, BLANC, 12);
            else
                ecrit(102, 96, "Accorde-le pour en savoir plus.", CLAIR);
        }
        do image_suivante();
        while (!touches_neuves);
        if (touches_neuves & T_A && partie.vus[c >> 3] >> (c & 7) & 1) {
            pg = (pg + 1) % (ir ? 3 : 2);
            cri(c, ESPECES[c].base[0]);
            continue;
        }
        joue_son(SON_BOUGE);
        if (touches_neuves & T_HAUT) c = (c + NB_ESPECES - 1) % NB_ESPECES;
        if (touches_neuves & T_BAS) c = (c + 1) % NB_ESPECES;
        if (touches_neuves & T_GAUCHE) c = c > 9 ? c - 9 : 0;
        if (touches_neuves & T_DROITE) c = c + 9 < NB_ESPECES ? c + 9 : NB_ESPECES - 1;
        if (touches_neuves & T_B) {
            sprites[0].actif = 0;
            efface_ecran();
            return;
        }
    }
}
