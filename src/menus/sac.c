// Menu Sac : utiliser un objet, en combat ou non.

static void monte_de_niveau(Echo *m); // dans claude/triche.c
static int prix_de(int it);             // dans annexe/promesses.c
static int prix_de_reprise(int it);     // dans menus/marche.c

// L'objet ne sert à rien ici : on dit pourquoi dans le cadre du bas.
static void refuse(const char *pourquoi) {
    joue_son(SON_NON);
    rectangle(48, 123, 180, 28, CREME);
    ecrit_lignes(50, 123, 178, pourquoi, ROUGE, 13);
    attend(50);
}

// Livres, éclat, page et thé : ce qui change un Écho pour de bon. Rend 1 si l'objet a servi.
static int fait_grandir(Echo *m, int it) {
    int fait = 0, but = ESPECES[m->espece].evolue_a;
    en_combat = 1; // le menu occupe tout l'écran : pas de portrait par-dessus
    if (it == IT_ECLAT) {
        if (!but)
            dit(formate("%s n'a plus rien à devenir. Il est déjà tout ce qu'il voulait être.", nom_de(m)));
        else if (m->niveau + 8 < but)
            dit(formate("L'éclat reste froid. %s est trop jeune : au niveau %d, ça marchera.", nom_de(m), but - 8));
        else {
            evolue(m);
            fait = 1;
        }
    } else if (it == IT_PAGE) {
        if (m->niveau < 100) {
            monte_de_niveau(m);
            fait = 1;
        } else
            dit(formate("%s n'a plus rien à apprendre d'une page.", nom_de(m)));
    } else if (it == IT_THE) {
        if (m->talent < 31) {
            int h = pv_max(m);
            m->talent = m->talent > 26 ? 31 : m->talent + 5;
            if (m->pv) m->pv += pv_max(m) - h;
            joue_son(SON_NIVEAU);
            dit(formate("%s regarde plus loin qu'avant. Ses valeurs montent un peu.", nom_de(m)));
            fait = 1;
        } else
            dit(formate("%s est déjà au sommet.", nom_de(m)));
    } else {
        int k = it >= IT_GLIVRE ? CAPACITE_GRAND_LIVRE[it - IT_GLIVRE] : CAPACITE_LIVRE[it - IT_LIVRE], connue = 0;
        for (int i = 0; i < 4; i++) connue |= m->capacites[i] == k;
        if (connue)
            dit(formate("%s connaît déjà %s.", nom_de(m), CAPACITES[k].nom));
        else
            fait = apprend(m, k);
    }
    en_combat = 0;
    if (!menu_ouvert) { // il a évolué : le menu reprend l'écran
        joue_musique(carte->musique);
        fondu = 0;
    }
    return fait;
}

// L'écran commun au Sac et au Marché : cinq objets avec leur dessin, et celui du curseur en grand.
// prix : 0 le Sac, 1 le Marché quand on achète, 2 quand on vend.
static void dessine_etagere(const char *titre, int rayon, const u8 *id, int n, int c, int prix) {
    int t = c > 4 ? c - 4 : 0;
    fond_menu(titre);
    ecrit_au_centre(112, 2, NOMS_RAYONS[rayon], BLANC);
    for (int k = 0; k < 4; k++) { // deux flèches : gauche et droite changent de rayon
        rectangle(76 + k, 9 - k, 1, 1 + 2 * k, BLANC);
        rectangle(148 - k, 9 - k, 1, 1 + 2 * k, BLANC);
    }
    ecrit_a_droite(232, 2, formate("%d lumens", partie.lumens), BLANC);
    cadre(6, 20, 228, 95);
    cadre(6, 117, 228, 40);
    for (int j = 0; j < 5 && t + j < n; j++) {
        int i = t + j, it = id[i], y = 25 + j * 17;
        if (i == c) rectangle(11, y, 218, 17, ORANGE);
        dessine_objet(j, it, 512 + j * 4, 14, y, 0);
        ecrit(36, y + 2, prix ? formate("%s  (x%d)", OBJETS[it].nom, nombre_de(it)) : OBJETS[it].nom,
              i == c ? BLANC : ENCRE);
        if (prix == 2)
            ecrit_a_droite(224, y + 2, formate("%d", prix_de_reprise(it)), i == c ? BLANC : ENCRE);
        else if (prix)
            ecrit_a_droite(224, y + 2, formate("%d", prix_de(it)),
                           prix_de(it) > partie.lumens ? ROUGE
                           : i == c                    ? BLANC
                                                       : ENCRE);
        else
            ecrit_a_droite(224, y + 2, formate("x%d", nombre_de(it)), i == c ? BLANC : ENCRE);
    }
    if (!n) return;
    dessine_objet(5, id[c], 544, 13, 121, 1);
    ecrit(50, 123, OBJETS[id[c]].description, ENCRE);
}

static void change_rayon(int *rayon, int *c) {
    if (!(touches_neuves & (T_GAUCHE | T_DROITE))) return;
    *rayon = (*rayon + (touches_neuves & T_DROITE ? 1 : NB_RAYONS - 1)) % NB_RAYONS;
    *c = 0;
}

// Pourquoi un objet ne peut pas servir maintenant, avant même de choisir un Écho. 0 : il peut.
static const char *empechement(int it, int battle) {
    int r = OBJETS[it].rayon;
    if (r == R_DIAPASONS)
        return !battle ? "À utiliser face à un Écho sauvage." : dresseur ? "Cet Écho a déjà un partenaire." : 0;
    if (r == R_COMBAT && !battle) return "À utiliser pendant un combat.";
    if ((r == R_DONNER || r == R_PROGRES || r == R_DIVERS || it == IT_INFUS) && battle)
        return "Pas pendant un combat.";
    if (it == IT_TISANE && !allie.trouble && !allie.usure) return "Il n'est ni troublé, ni usé.";
    if (it == IT_GIROUETTE) {
        int t = temps_de(ESPECES[allie.echo->espece].type);
        if (!t) return "La girouette reste immobile.";
        if (t == ciel_combat.temps) return "Ce temps est déjà là.";
    }
    if (it == IT_FUMEE && dresseur) return "On ne fuit pas un duel !";
    if (it == IT_BRUIT && adverse.trouble) return "Il est déjà troublé.";
    if (it == IT_BRUIT && porte(adverse.echo, IT_BONNET)) return "Son bonnet le protège.";
    if (it == IT_POIVRE && adverse.attaque == -4) return "Son Attaque ne peut plus baisser.";
    if (it == IT_SAVON && adverse.defense == -4) return "Sa Défense ne peut plus baisser.";
    if (it == IT_FIL && partie.carte == MAP_GREVE) return "Le fil ne mène nulle part, d'ici.";
    if (it == IT_APPAT && (!carte->sauvages[0].w || premier_debout() < 0)) return "Personne ne viendra ici.";
    return 0;
}

// Soigne toute l'équipe d'un coup. Rend 0 si personne n'en avait besoin.
static int soigne_equipe(int pv) {
    int utile = 0;
    for (int i = 0; i < partie.nb_equipe; i++) {
        Echo *m = &partie.equipe[i];
        int mx = pv_max(m);
        if (m->pv >= mx || (!m->pv && pv < 999)) continue; // seule l'Infusion ranime
        m->pv = m->pv + pv > mx ? mx : m->pv + pv;
        utile = 1;
    }
    return utile;
}

// Donne un objet à garder. S'il en portait un autre, celui-là revient dans le sac.
static void confie_objet(Echo *m, int it) {
    en_combat = 1; // le menu occupe tout l'écran : pas de portrait par-dessus
    if (porte(m, it))
        dit(formate("%s en porte déjà un.", nom_de(m)));
    else {
        reprend_objet(m);
        m->porte = it + 1;
        nombre_de(it)--;
        joue_son(SON_OBTENU);
        dit(it == IT_GRELOT
                ? formate("%s porte le grelot. Même au repos, il écoutera les combats. Pour le reprendre : "
                          "Équipe.",
                          nom_de(m))
                : formate("%s porte : %s. Pour le reprendre : Équipe.", nom_de(m), OBJETS[it].nom));
    }
    en_combat = 0;
}

// Soigne ou ranime un Écho. Rend 0 si l'objet ne lui sert à rien.
static int soigne_echo(Echo *m, int it) {
    int mx = pv_max(m), ranime = it == IT_SOUVENIR || it == IT_VIF, h = m->pv;
    if (ranime == (m->pv != 0) || m->pv == mx) return 0;
    switch (it) {
        case IT_BISCUIT: h += 15; break;
        case IT_BAUME: h += 30; break;
        case IT_GBAUME: h += 90; break;
        case IT_SBAUME: h += 200; break;
        case IT_SOUVENIR:
        case IT_MIEL: h += mx / 2; break;
        default: h = mx;
    }
    m->pv = h > mx ? mx : h;
    return 1;
}

// Le Sac. Rend l'objet à utiliser quand c'est au combat ou au monde de le faire, -1 sinon.
static int menu_sac(int battle, int *tg) {
    int c = 0, rayon = R_TOUT;
    for (;;) {
        u8 id[NB_OBJETS];
        int n = 0;
        for (int i = 0; i < NB_OBJETS; i++) {
            int it = ORDRE_OBJETS[i];
            if (nombre_de(it) && (!rayon || OBJETS[it].rayon == rayon)) id[n++] = it;
        }
        if (c >= n) c = n ? n - 1 : 0;
        dessine_etagere("Sac", rayon, id, n, c, 0);
        if (!n) ecrit(16, 28, rayon ? "Rien dans ce rayon." : "Le sac est vide.", GRIS);
        bas_etagere(id, n, c, rayon, 0);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        int doigt = bas_fin();
        if (doigt >= 0 && doigt != c) { // le doigt montre d'abord, et utilise la deuxième fois
            c = doigt;
            continue;
        }
        int rendu = -2; // -1 et plus : on ferme le sac
        change_rayon(&rayon, &c);
        if (touches_neuves & T_HAUT && c) c--;
        if (touches_neuves & T_BAS && c + 1 < n) c++;
        if (touches_neuves & T_B) rendu = -1;
        if (touches_neuves & T_A && n) {
            int it = id[c], r = OBJETS[it].rayon;
            const char *non = empechement(it, battle);
            if (non)
                refuse(non);
            else if (r == R_DIAPASONS || r == R_COMBAT) // le combat s'en sert, et le compte
                rendu = it;
            else if (it == IT_FIL || it == IT_APPAT) { // le menu START s'en occupe
                nombre_de(it)--;
                rendu = it;
            } else if (it == IT_ENCENS || it == IT_BOUGIE) {
                int pas = it == IT_ENCENS ? 200 : 80;
                if (partie.encens >= pas)
                    refuse("L'air sent déjà assez bon.");
                else {
                    partie.encens = pas;
                    nombre_de(it)--;
                    joue_son(SON_SOIN);
                }
            } else if (it == IT_INFUS || it == IT_PANIER) {
                if (!soigne_equipe(it == IT_INFUS ? 999 : 40))
                    refuse("Personne n'en a besoin.");
                else {
                    joue_son(SON_SOIN);
                    if (battle)
                        rendu = it;
                    else
                        nombre_de(it)--;
                }
            } else {
                int k = menu_equipe(3);
                if (k < 0) continue;
                Echo *m = &partie.equipe[k];
                if (r == R_DONNER)
                    confie_objet(m, it);
                else if (r == R_PROGRES)
                    nombre_de(it) -= fait_grandir(m, it);
                else if (!soigne_echo(m, it))
                    joue_son(SON_NON);
                else {
                    joue_son(SON_SOIN);
                    *tg = k;
                    if (battle)
                        rendu = it;
                    else
                        nombre_de(it)--;
                }
            }
        }
        if (rendu > -2) {
            cache_sprites(0, NB_SPRITES);
            efface_ecran();
            return rendu;
        }
    }
}
