// Après le combat : apprendre une capacité, gagner un niveau, évoluer.

// Apprend une capacité, en demandant laquelle oublier s'il en connaît déjà quatre.
static void apprend(Echo *m, int k) {
    for (int i = 0; i < 4; i++)
        if (m->capacites[i] == k) return;
    const char *n = nom_de(m);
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
    int avant = m->xp;
    m->xp += xp;
    if (m == allie.echo && !(partie.options & OPT_NOANIM)) { // la barre se remplit
        int r = xp_requise(m->niveau), a = 97 * avant / r, b = 97 * (m->xp > r ? r : m->xp) / r;
        for (; a <= b; a += 2) {
            rectangle(131, 105, a, 2, BLEU);
            images_combat(1);
        }
    }
    while (m->xp >= xp_requise(m->niveau) && m->niveau < 100) {
        m->xp -= xp_requise(m->niveau);
        int h = pv_max(m);
        m->niveau++;
        m->pv += pv_max(m) - h;
        joue_son(SON_NIVEAU);
        if (m == allie.echo) {
            allie.pv_affiches = m->pv;
        }
        redessine_combat();
        if (m == allie.echo) {
            pluie_d_etincelles(E_ETOILE, allie.x + 4, allie.y + 54, 56, 10, -1);
            pluie_d_etincelles(E_HAUT, allie.x + 4, allie.y + 54, 56, 6, -1);
            images_combat(20);
        }
        dit(formate("%s passe au niveau %d !", nom_de(m), m->niveau));
        for (const u8 *l = ESPECES[m->espece].apprend; l[0]; l += 2)
            if (l[0] == m->niveau) apprend(m, l[1]);
        redessine_combat();
    }
}

static void evolue(Echo *m); // la scène est dans cinema/evolution.c
