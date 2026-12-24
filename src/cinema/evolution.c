// Un Écho qui évolue.

// Fait évoluer un Écho, avec l'animation.
static void evolue(Echo *m) {
    int a = m->espece, b = a + 1;
    en_combat = 1;
    fondu = 16;
    joue_musique(SONG_EVEIL);
    pose_tableau(TAB_MOTS, 0);
    efface_ecran();
    vue.force = vue.but = 6;
    vue.couleur = melange(couleurs_de(m)[5], 0x7FFF, 5);
    Echo t = *m;
    t.espece = b;
    const u16 *ca = couleurs_de(m), *cb = couleurs_de(&t);
    acteur(1, &t, 88, 34, 1);
    sprites[5].actif = 0;
    acteur(0, m, 88, 34, 1);
    fondu_vers(0);
    dit(formate("Oh ? %s résonne très fort !", ESPECES[a].nom));
    vue.but = 16;
    for (int i = 0; i < 150; i++) {
        int s = i < 40 ? i * 16 / 40 : 16, f = i < 40 ? 0 : (i * i / 700) & 1;
        silhouette(0, ca, 0x7FFF, s);
        silhouette(1, cb, 0x7FFF, 16);
        sprites[4].actif = !f;
        sprites[5].actif = f;
        if (i % 4 == 0) { // des étoiles tombent vers lui
            int k = hasard(256);
            etincelle(E_ETOILE, 120 + cosinus(k) / 2, 66 + sinus(k) / 2, -cosinus(k) / 3, -sinus(k) / 3, 0,
                      20);
        }
        image_suivante();
    }
    fondu_vers(-16);
    sprites[4].actif = 0;
    sprites[5].actif = 1;
    joue_son(SON_OBTENU);
    gerbe(E_ETOILE, 120, 66, 20, 44);
    fondu_vers(0);
    revele(1, cb, 40);
    sautille(1, 2);
    int h = pv_max(m);
    m->espece = b;
    m->pv += pv_max(m) - h;
    note_vu(b, 1);
    if (m->iris) partie.iris[b >> 3] |= 1 << (b & 7);
    partie.evolutions++;
    cri_de(m);
    dit(formate("%s est devenu %s !", ESPECES[a].nom, ESPECES[b].nom));
    retire_tableau();
    en_combat = 0;
}
