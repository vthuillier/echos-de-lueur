// Après le combat : apprendre une capacité, gagner un niveau, évoluer.

// Apprend une capacité, en demandant laquelle oublier s'il en connaît déjà quatre.
static void apprend(Echo *m, int k) {
    for (int i = 0; i < 4; i++)
        if (m->capacites[i] == k) return;
    const char *n = ESPECES[m->espece].nom;
    for (int i = 0; i < 4; i++)
        if (m->capacites[i] == 255) {
            m->capacites[i] = k;
            joue_son(SON_OBTENU);
            dit(formate("%s apprend %s !", n, CAPACITES[k].nom));
            return;
        }
    const char *o[5];
    for (int i = 0; i < 4; i++) o[i] = CAPACITES[m->capacites[i]].nom;
    o[4] = "Ne pas apprendre";
    int r = demande(formate("%s peut apprendre %s (puissance %d, Souffle %d). Remplacer quelle capacité ?", n,
                            CAPACITES[k].nom, CAPACITES[k].puissance, CAPACITES[k].cout),
                    o, 5);
    if (r < 4) {
        m->capacites[r] = k;
        joue_son(SON_OBTENU);
        dit(formate("%s apprend %s !", n, CAPACITES[k].nom));
    }
}

static void gagne_xp(Echo *m, int xp, int flv) { // un Écho en retard sur son adversaire apprend plus vite
    if (m->niveau >= 100) return;
    int g = flv - m->niveau;
    g = g < 0 ? 0 : g > 12 ? 12 : g;
    xp += xp * g / 8;
    if (!partie.difficulte) xp += xp / 2;
    m->xp += xp;
    while (m->xp >= xp_requise(m->niveau) && m->niveau < 100) {
        m->xp -= xp_requise(m->niveau);
        int h = pv_max(m);
        m->niveau++;
        m->pv += pv_max(m) - h;
        joue_son(SON_MONTE);
        if (m == allie.echo) {
            allie.pv_affiches = m->pv;
        }
        redessine_combat();
        dit(formate("%s passe au niveau %d !", ESPECES[m->espece].nom, m->niveau));
        for (const u8 *l = ESPECES[m->espece].apprend; l[0]; l += 2)
            if (l[0] == m->niveau) apprend(m, l[1]);
        redessine_combat();
    }
}

// Fait évoluer un Écho, avec l'animation.
static void evolue(Echo *m) {
    int a = m->espece, b = a + 1;
    en_combat = 1;
    charge_combat();
    efface_ecran();
    joue_musique(SONG_PHARE);
    Camp s = {0};
    s.echo = m;
    charge_echo(&s, 0, 0);
    Echo t = *m;
    t.espece = b;
    Camp z = {0};
    z.echo = &t;
    charge_echo(&z, 0, 1);
    place_sprite(4, 88, 34, 320, 3, 0, 1);
    dit(formate("Oh ? %s résonne très fort !", ESPECES[a].nom));
    for (int i = 0; i < 90; i++) {
        int f = (i * i / 500) & 1;
        place_sprite(4, 88, 34, 320 + f * 64, 3, f, 1);
        fondu = i > 74 ? -(i - 74) : 0;
        image_suivante();
    }
    place_sprite(4, 88, 34, 384, 3, 1, 1);
    joue_son(SON_OBTENU);
    while (fondu < 0) {
        fondu++;
        attend(2);
    }
    int h = pv_max(m);
    m->espece = b;
    m->pv += pv_max(m) - h;
    note_vu(b, 1);
    if (m->iris) partie.iris[b >> 3] |= 1 << (b & 7);
    partie.evolutions++;
    cri(b);
    dit(formate("%s est devenu %s !", ESPECES[a].nom, ESPECES[b].nom));
    sprites[4].actif = 0;
    efface_ecran();
    en_combat = 0;
}
