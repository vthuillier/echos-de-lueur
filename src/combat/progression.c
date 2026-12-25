// Après le combat : apprendre une capacité, gagner un niveau, évoluer.

static void fond_menu(const char *t);
static void retour_au_combat(void);

// Ce que fait une capacité, en une phrase.
static const char *effet_de(int k) {
    switch (CAPACITES[k].effet) {
        case EF_DEFUP: return "Monte sa Défense.";
        case EF_ATKUP: return "Monte son Attaque.";
        case EF_ATKDN: return "Baisse l'Attaque adverse.";
        case EF_DEFDN: return "Baisse la Défense adverse.";
        case EF_DEFDN2: return "Baisse parfois la Défense adverse.";
        case EF_TROUBLE: return "Trouble : il rate parfois son tour.";
        case EF_SOUFFLE: return "Vide le Souffle adverse.";
        case EF_HEAL: return "Rend deux cinquièmes des PV.";
        case EF_USURE: return "Use : des PV perdus à chaque tour.";
        case EF_DRAIN: return "Rend la moitié des dégâts en PV.";
    }
    return "Des dégâts, tout simplement.";
}

// L'humeur d'une capacité, sur son étiquette de couleur.
static void etiquette_humeur(int x, int y, int k, const Echo *m) {
    int t = humeur_capacite(k, m);
    rectangle(x, y, 54, 13, COULEUR_HUMEUR[t]);
    ecrit_au_centre(x + 27, y, HUMEURS[t], ENCRE);
}

static void ecrit_ecart(int y, int v, int mieux) {
    if (v) ecrit_a_droite(229, y, formate(v > 0 ? "+%d" : "%d", v), mieux ? TURQUOISE : ROUGE);
}

// L'écran où l'on compare une nouvelle capacité aux quatre connues. Rend celle à oublier, ou 4 pour n'en oublier aucune.
static int choisit_oubli(const Echo *m, int k) {
    const char *o[5];
    for (int i = 0; i < 4; i++) o[i] = CAPACITES[m->capacites[i]].nom;
    o[4] = "Ne rien changer";
#if defined TEST && !defined VITRINE
    int force = choix_force(o, 5);
    if (force >= 0) return force;
#endif
    const Capacite *neuve = &CAPACITES[k];
    for (int c = 0;;) {
        fond_menu("Nouvelle capacité");
        ecrit_a_droite(232, 2, nom_de(m), BLANC);
        cadre(4, 20, 232, 46);
        etiquette_humeur(13, 25, k, m);
        ecrit(74, 25, neuve->nom, ENCRE);
        ecrit(13, 38, neuve->puissance ? formate("Puissance %d", neuve->puissance) : "Soutien", ENCRE);
        ecrit(92, 38, formate("Souffle %d", neuve->cout), ENCRE);
        ecrit(160, 38, formate("Précision %d", neuve->precision), ENCRE);
        ecrit(13, 50, effet_de(k), GRIS);
        ecrit(8, 68, "À la place de laquelle ?", CLAIR);
        cadre(4, 82, 102, 76);
        cadre(108, 82, 128, 76);
        for (int i = 0; i < 5; i++) {
            if (i == c) rectangle(10, 87 + i * 13, 90, 13, ORANGE);
            ecrit(14, 87 + i * 13, o[i], i == c ? BLANC : i == 4 ? GRIS : ENCRE);
        }
        if (c < 4) {
            const Capacite *v = &CAPACITES[m->capacites[c]];
            etiquette_humeur(117, 87, m->capacites[c], m);
            ecrit(117, 101, v->puissance ? formate("Puissance %d", v->puissance) : "Soutien", ENCRE);
            if (v->puissance && neuve->puissance)
                ecrit_ecart(101, neuve->puissance - v->puissance, neuve->puissance > v->puissance);
            ecrit(117, 113, formate("Souffle %d", v->cout), ENCRE);
            ecrit_ecart(113, neuve->cout - v->cout, neuve->cout < v->cout);
            ecrit_lignes(117, 127, 113, effet_de(m->capacites[c]), GRIS, 12);
        } else
            ecrit_lignes(117, 90, 113, formate("%s garde ses quatre capacités.", nom_de(m)), ENCRE, 13);
        do image_suivante();
        while (!(touches_neuves & (T_HAUT | T_BAS | T_A | T_B)));
        joue_son(touches_neuves & T_A ? SON_OK : SON_BOUGE);
        if (touches_neuves & T_A) return c;
        if (touches_neuves & T_B) c = 4; // B ne décide de rien : il amène sur le refus
        if (touches_neuves & T_HAUT) c = (c + 4) % 5;
        if (touches_neuves & T_BAS) c = (c + 1) % 5;
    }
}

// Apprend une capacité, en demandant laquelle oublier s'il en connaît déjà quatre. Rend 1 si elle est apprise.
static int apprend(Echo *m, int k) {
    int place = -1;
    for (int i = 3; i >= 0; i--) {
        if (m->capacites[i] == k) return 0;
        if (m->capacites[i] == 255) place = i;
    }
    if (place < 0) {
        dit(formate("%s peut apprendre %s, mais connaît déjà quatre capacités.", nom_de(m), CAPACITES[k].nom));
        place = choisit_oubli(m, k);
        if (place == 4) return 0;
    }
    m->capacites[place] = k;
    joue_son(SON_OBTENU);
    dit(formate("%s apprend %s !", nom_de(m), CAPACITES[k].nom));
    return 1;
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
        if (menu_ouvert) retour_au_combat(); // l'écran de choix a tout remplacé
        redessine_combat();
    }
}

static void evolue(Echo *m); // la scène est dans cinema/evolution.c
