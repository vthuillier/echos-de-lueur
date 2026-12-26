// Une attaque, du choix de l'adversaire jusqu'aux dégâts et aux effets.

static u8 tours_passes; // voir combat/capture.c

// Capacité choisie par l'adversaire. smart : 0 distrait, 1 sensé, 2 malin.
static int meilleure_capacite(Camp *a, Camp *d, int smart) {
    int b = -1, bs = -1;
    for (int i = 0; i < 4; i++) {
        int k = a->echo->capacites[i];
        if (k == 255 || CAPACITES[k].cout > a->souffle) continue;
        const Capacite *v = &CAPACITES[k];
        int t = humeur_capacite(k, a->echo);
        int s =
            v->puissance
                ? v->puissance * efficacite(t, ESPECES[d->echo->espece].type) / 2 *
                      (t == ESPECES[a->echo->espece].type ? 5 : 4) / 4
                : (v->effet == EF_HEAL ? (a->echo->pv * 3 < pv_max(a->echo) ? 120 : 0)
                   : (a->attaque || a->defense || d->trouble || d->usure || d->attaque || d->defense) ? 8
                                                                                                      : 42);
        if (v->puissance) s = s * force_du_temps(t) / 100;
        s += hasard(smart > 1 ? 8 : smart ? 22 : 70);
        if (s > bs) bs = s, b = k;
    }
    return b < 0 ? a->echo->capacites[0] : b;
}

// Trop à bout de Souffle pour agir : le tour sert à en reprendre.
static void reprend_haleine(Camp *a) {
    a->souffle = a->souffle > 7 ? 10 : a->souffle + 3;
    redessine_combat();
    joue_son(SON_BAISSE);
    if (!(partie.options & OPT_NOANIM)) pluie_d_etincelles(E_GOUTTE, a->x + 14, a->y + 10, 36, 6, 1);
    message(formate("%s n'a plus assez de Souffle, et reprend haleine.", nom_de(a->echo)));
}

// Joue une capacité de a contre d : animation, dégâts, effet.
static void attaque(Camp *a, Camp *d, int k) {
    const Capacite *v = &CAPACITES[k];
    int humeur = humeur_capacite(k, a->echo);
    const char *n = nom_de(a->echo), *dn = nom_de(d->echo);
    if (a->trouble) {
        a->trouble--;
        affiche_etats();
        if (hasard(100) < 40) {
            message(formate("%s est troublé et perd le fil...", n));
            return;
        }
    }
    if (v->cout > a->souffle) { // pas de Souffle, pas d'attaque : la règle vaut pour les deux camps
        reprend_haleine(a);
        return;
    }
    a->souffle -= v->cout;
    redessine_combat();
    message(formate("%s utilise %s !", n, v->nom));
    int o = a->x;
    elan(a, humeur);
    if (!(partie.options & OPT_NOANIM))
        for (int i = 0; i < 8; i++) {
            a->x = o + (a->de_dos ? 1 : -1) * (i < 4 ? i * 3 : (8 - i) * 3);
            images_combat(1);
        }
    a->x = o;
    if ((int)hasard(100) >=
        v->precision + (porte(a->echo, IT_LOUPE) ? 10 : 0) - (ciel_combat.temps == SABLE ? 5 : 0)) {
        joue_son(SON_RATE);
        message("Raté !");
        return;
    }
    joue_son(SONS_HUMEUR[humeur]);
    if (v->puissance || v->effet >= EF_ATKDN)
        if (v->effet != EF_HEAL) particules(a, d, humeur, v->puissance >= 95);
    if (v->puissance) {
        static const u8 st[9] = {2, 2, 3, 3, 4, 5, 6, 7, 8};
        int e = efficacite(humeur, ESPECES[d->echo->espece].type);
        int at = valeur(a->echo, 1) * st[a->attaque + 4] / 4,
            df = valeur(d->echo, 2) * st[d->defense + 4] / 4;
        if (df < 1) df = 1;
        int dm = ((2 * a->echo->niveau / 5 + 2) * v->puissance * at / df) / 42 + 2;
        dm = dm * (e == 3 ? 3 : e == 1 ? 1 : 2) / 2;
        if (e == 1) dm += dm / 5;
        if (humeur == ESPECES[a->echo->espece].type) dm = dm * 5 / 4;
        dm = dm * force_du_temps(humeur) / 100;
        dm = dm * (85 + hasard(16)) / 100;
        if (d->de_dos && !partie.difficulte) dm = dm * 3 / 4;
        if (porte(a->echo, IT_EMBLEME + humeur)) dm = dm * 6 / 5; // six objets, dans l'ordre des humeurs
        if (porte(a->echo, IT_GANT)) dm = dm * 11 / 10;
        if (porte(d->echo, IT_ECHARPE)) dm = dm * 7 / 8;
        if (en_tour.actif) dm = dm * (10 + (a->de_dos ? en_tour.plus : -en_tour.moins)) / 10; // les faveurs
        // dans la Tour, un duel qui s'éternise finit toujours : deux soigneurs ne se répondront pas sans fin
        if (en_tour.actif && tours_passes > 20) dm = dm * (tours_passes - 10) / 10;
        int cr = !hasard(chances_critique(porte(a->echo, IT_TREFLE) ? 8 : 16));
        if (ciel_combat.temps == BRUME) cr = 0;
        if (cr) dm = dm * 3 / 2;
        if (dm < 1) dm = 1;
        int h0 = d->echo->pv, tient = porte(d->echo, IT_RUBAN) && h0 > 1 && h0 == pv_max(d->echo) && dm >= h0;
        if (tient) dm = h0 - 1;
        d->echo->pv = h0 > dm ? h0 - dm : 0;
        h0 -= d->echo->pv;
        joue_son(cr || e == 3 ? SON_FRACAS : SON_COUP);
        impact(d, humeur, cr || e == 3 || v->puissance >= 95);
        secoue = d->de_dos ? 2 : 1;
        fondu = cr ? -12 : -6;
        images_combat(2);
        fondu = 0;
        int recul = d->x;
        for (int i = 0; i < 16; i++) { // il recule sous le choc, puis revient
            d->x = recul + (d->de_dos ? -1 : 1) * (i < 4 ? i * 2 : (16 - i) / 2);
            images_combat(1);
        }
        d->x = recul;
        secoue = 0;
        if (cr) secousse(14);
        anime_pv(d);
        if (cr) message("Coup critique !");
        if (e == 3) message("C'est très efficace !");
        if (e == 1) message("Ce n'est pas très efficace...");
        if (tient) message(formate("%s tient bon, grâce à son ruban !", dn));
        if (v->effet == EF_DRAIN && a->echo->pv < pv_max(a->echo)) {
            int x = pv_max(a->echo), // le soleil soigne un peu mieux
                h = a->echo->pv + (ciel_combat.temps == SOLEIL ? h0 * 5 / 8 : h0 / 2) + 1;
            a->echo->pv = h > x ? x : h;
            joue_son(SON_SOIN);
            anime_pv(a);
            message(formate("%s puise des forces.", n));
        }
        if (!d->echo->pv) return;
    }
    switch (v->effet) {
        case EF_DEFUP:
            if (a->defense < 4) a->defense++;
            joue_son(SON_MONTE);
            fleches(a, 1);
            message(formate("La Défense de %s monte !", n));
            break;
        case EF_ATKUP:
            if (a->attaque < 4) a->attaque++;
            joue_son(SON_MONTE);
            fleches(a, 1);
            message(formate("L'Attaque de %s monte !", n));
            break;
        case EF_ATKDN:
            if (d->attaque > -4) d->attaque--;
            joue_son(SON_BAISSE);
            fleches(d, 0);
            message(formate("L'Attaque de %s baisse !", dn));
            break;
        case EF_DEFDN2:
            if (hasard(3)) break; /* fallthrough */
        case EF_DEFDN:
            if (d->defense > -4) d->defense--;
            joue_son(SON_BAISSE);
            fleches(d, 0);
            message(formate("La Défense de %s baisse !", dn));
            break;
        case EF_TROUBLE:
            if (porte(d->echo, IT_BONNET))
                message(formate("Son bonnet protège %s.", dn));
            else if (!d->trouble) {
                d->trouble = 2 + hasard(3);
                joue_son(SON_BAISSE);
                affiche_etats();
                message(formate("%s est troublé !", dn));
            } else
                message("Sans effet.");
            break;
        case EF_USURE:
            if (porte(d->echo, IT_CAPE))
                message(formate("Sa cape protège %s.", dn));
            else if (!d->usure) {
                d->usure = 1;
                joue_son(SON_BAISSE);
                affiche_etats();
                message(formate("La rumeur use %s !", dn));
            } else
                message("Sans effet.");
            break;
        case EF_SOUFFLE:
            d->souffle = d->souffle > 4 ? d->souffle - 4 : 0;
            affiche_etats();
            message(formate("%s perd du Souffle !", dn));
            break;
        case EF_HEAL: {
            int x = pv_max(a->echo), h = a->echo->pv + (ciel_combat.temps == SOLEIL ? x / 2 : x * 2 / 5);
            a->echo->pv = h > x ? x : h;
            joue_son(SON_SOIN);
            fleches(a, 1);
            anime_pv(a);
            message(formate("%s reprend des forces.", n));
        } break;
    }
}

// Un Écho n'a plus de forces.
static void tombe(Camp *s) {
#ifdef __3DS__
    scene.camps[s->tuile].tombe = 1;
#endif
    joue_son(SON_BAISSE);
    for (int i = 0; i < 20; i++) { // il vacille, puis s'enfonce derrière la boîte de texte
        if (i < 6)
            s->x += i & 1 ? 3 : -3;
        else
            s->y += i - 4;
        images_combat(1);
    }
    if (!(partie.options & OPT_NOANIM)) gerbe(E_POUSSIERE, milieu_x(s), s->de_dos ? 104 : 74, 8, 18);
    s->y = 200;
    message(formate("%s n'a plus de forces !", nom_de(s->echo)));
}
