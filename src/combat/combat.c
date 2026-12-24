// Déroulement d'un combat, tour par tour.

static int combat(const Dresseur *t, Echo *wild) {
    static Echo foe[6];
    int nf = 1, fi_ = 0, res = -1, runs = 0;
    dresseur = t;
    en_combat = 1;
    memset(ont_combattu, 0, 6);
    if (t) {
        nf = t->n;
        for (int i = 0; i < nf; i++) {
            int sp = t->equipe[i].espece, l0 = t->equipe[i].niveau,
                lv = niveau_adverse(l0, t->lumens >= 1600);
            if (sp == 255) sp = ((partie.depart + 1) % 3) * 3 + (lv >= 28 ? 2 : lv >= 14 ? 1 : 0);
            foe[i] = nouvel_echo(sp, lv);
            if (l0 < 15)
                foe[i].talent = l0 < 10 || partie.difficulte < 2 ? 0 : 12;
            else if (partie.difficulte == 3)
                foe[i].talent = 31;
            foe[i].pv = pv_max(&foe[i]);
        }
    } else
        foe[0] = *wild;
    int tonic = t && partie.difficulte >= 2 && t->portrait >= 0 && t->equipe[0].niveau > 9
                    ? partie.difficulte - 1
                    : 0; // les grands dresseurs soignent leur Écho
    joue_musique(
        t && (t == &DRESSEURS[TR_CLAUDE] || (t >= &DRESSEURS[TR_AR1] && t <= &DRESSEURS[TR_AR5])) ? SONG_CHAMP
        : t && (t->lumens >= 1600 || t == &DRESSEURS[TR_OMBLANC] || t == &DRESSEURS[TR_VESPER] ||
                t == &DRESSEURS[TR_MIROIR] || t == &DRESSEURS[TR_VERANE] || t == &DRESSEURS[TR_ISIDORE] ||
                t == &DRESSEURS[TR_BAPTISTE] || t == &DRESSEURS[TR_NOE3])
            ? SONG_BOSS
            : SONG_BATTLE);
    for (int i = 0; i < 3; i++) {
        fondu_vers(-14);
        fondu_vers(0);
    }
    fondu_vers(16);
    int pi = premier_debout();
    charge_combat();
    efface_ecran();
    entre_en_scene(&adverse, &foe[0], 0);
    entre_en_scene(&allie, &partie.equipe[pi], 1);
    ont_combattu[pi] = 1;
    note_vu(foe[0].espece, 0);
    adverse.x = 240;
    allie.x = -64;
    cadre(0, 112, 240, 48);
    if (t && t->portrait >= 0) {
        charge_sprites(448, face_gfx + t->portrait * 512, 512);
        memcpy(palette + 256 + 2 * 16, face_pal + t->portrait * 16, 32);
        place_sprite(4, 152, 10, 448, 3, 2, 1);
        fondu_vers(0);
        en_combat = 2;
        static const char *nm;
        nm = t->nom;
        const char *s = formate("%s veut se battre !", nm);
        ecrit(10, 118, s, ENCRE);
        for (int i = 0; i < 60 && !(i > 10 && touches_neuves & T_A); i++) image_suivante();
        for (int i = 0; i < 24; i++) {
            sprites[4].x += 4;
            image_suivante();
        }
    } else
        fondu = 0;
    for (int i = 0; i < 26; i++) {
        adverse.x = 240 - (88 * i / 25);
        allie.x = -64 + 92 * i / 25;
        images_combat(1);
    }
    affiche_etats();
    cri(adverse.echo->espece);
    message(t ? formate("%s envoie %s !", t->nom, ESPECES[adverse.echo->espece].nom)
              : formate("Un %s sauvage apparaît !", ESPECES[adverse.echo->espece].nom));
    if (adverse.echo->iris) {
        eclat(&adverse);
        message("Il est irisé ! C'est très, très rare.");
    }
    static const char *const carte[4] = {"Attaque", "Sac", "Équipe", "Fuir"};
    int mc = 0, vc = 0;
    if (!t && !drapeau(FL_TUTO1)) {
        leve(FL_TUTO1);
        redessine_combat();
        dit("Claude : ton premier Écho sauvage ! Choisis Attaque. Chaque capacité coûte du Souffle, la barre "
            "bleue. Il en revient trois points par tour.");
        dit("Claude : à droite de la capacité, je t'écris Fort ou Faible. Fort, c'est moitié plus de "
            "dégâts.");
    }
    if (t && !drapeau(FL_TUTO2)) {
        leve(FL_TUTO2);
        redessine_combat();
        dit("Claude : un duel ! On ne peut ni fuir, ni accorder l'Écho de quelqu'un d'autre. Vide sa barre "
            "de PV, et surveille la tienne.");
    }
    while (res < 0) {
        if (capture_forcee()) {
            res = 3;
            break;
        }
        if (!t && !drapeau(FL_TUTO3) && partie.objets[IT_DIAP] &&
            adverse.echo->pv * 2 < pv_max(adverse.echo)) {
            leve(FL_TUTO3);
            redessine_combat();
            dit("Claude : il fatigue. C'est le bon moment ! Ouvre le Sac et choisis Diapason pour lui "
                "proposer de venir. Si tu continues d'attaquer, il partira.");
        }
        int act = -1, mv = 0; // choix du joueur
        while (act < 0) {
            redessine_combat();
            ecrit(10, 118, formate("Que doit faire"), GRIS);
            ecrit(10, 131, formate("%s ?", ESPECES[allie.echo->espece].nom), ENCRE);
            cadre(120, 112, 120, 48);
            for (;;) {
                for (int i = 0; i < 4; i++) {
                    int x = 128 + (i & 1) * 56, y = 119 + (i >> 1) * 17;
                    rectangle(x, y, 54, 14, i == mc ? ORANGE : CREME);
                    ecrit(x + 4, y, carte[i], i == mc ? BLANC : ENCRE);
                }
                do images_combat(1);
                while (!touches_neuves);
                if (touches_neuves & (T_GAUCHE | T_DROITE)) mc ^= 1;
                if (touches_neuves & (T_HAUT | T_BAS)) mc ^= 2;
                joue_son(SON_BOUGE);
                if (touches_neuves & T_A) break;
            }
            if (mc == 0) {
                for (;;) {
                    cadre(0, 112, 240, 48);
                    for (int i = 0; i < 4; i++) {
                        int k = allie.echo->capacites[i];
                        int x = 7 + (i & 1) * 77, y = 118 + (i >> 1) * 18;
                        if (i == vc) rectangle(x - 1, y - 1, 76, 16, ORANGE);
                        if (k != 255)
                            ecrit(x + 2, y, CAPACITES[k].nom,
                                  CAPACITES[k].cout > allie.souffle ? GRIS
                                  : i == vc                         ? BLANC
                                                                    : ENCRE);
                        else
                            ecrit(x + 2, y, "-", GRIS);
                    }
                    int k = allie.echo->capacites[vc];
                    rectangle(163, 116, 1, 40, ORANGE);
                    if (k != 255) {
                        rectangle(168, 117, 66, 13, COULEUR_HUMEUR[CAPACITES[k].type]);
                        ecrit_au_centre(201, 117, HUMEURS[CAPACITES[k].type], ENCRE);
                        ecrit(168, 131, formate("Souffle %d", CAPACITES[k].cout),
                              CAPACITES[k].cout > allie.souffle ? ROUGE : ENCRE);
                        int e = efficacite(CAPACITES[k].type, ESPECES[adverse.echo->espece].type);
                        if (!CAPACITES[k].puissance)
                            ecrit(168, 143, "Soutien", ENCRE);
                        else {
                            ecrit(168, 143, formate("P. %d", CAPACITES[k].puissance), ENCRE);
                            if (e != 2)
                                ecrit_a_droite(234, 143, e == 3 ? "Fort" : "Faible",
                                               e == 3 ? TURQUOISE : ROUGE);
                        }
                    }
                    do images_combat(1);
                    while (!touches_neuves);
                    if (touches_neuves & (T_GAUCHE | T_DROITE)) vc ^= 1;
                    if (touches_neuves & (T_HAUT | T_BAS)) vc ^= 2;
                    joue_son(SON_BOUGE);
                    if (touches_neuves & T_B) break;
                    if (touches_neuves & T_A && k != 255) {
                        if (CAPACITES[k].cout > allie.souffle && k != allie.echo->capacites[0]) {
                            joue_son(SON_NON);
                            continue;
                        }
                        act = 0;
                        mv = k;
                        break;
                    }
                }
            } else if (mc == 1 && t && partie.difficulte == 3) {
                joue_son(SON_NON);
                redessine_combat();
                message("Mode Tempête : pas de sac pendant un duel !");
            } else if (mc == 1) {
                int tg = -1, it = menu_sac(1, &tg);
                retour_au_combat();
                if (it >= 0) {
                    act = 1;
                    partie.objets[it]--;
                    if (IS_DIAP(it)) {
                        if (capture(it)) res = 3;
                    } else if (it == IT_BOUFFEE) {
                        allie.souffle = 10;
                        affiche_etats();
                        joue_son(SON_SOIN);
                        message("Le Souffle est revenu !");
                    } else {
                        allie.pv_affiches = allie.echo->pv;
                        affiche_etats();
                        joue_son(SON_SOIN);
                        message(formate("%s : c'est fait.", OBJETS[it].nom));
                    }
                }
            } else if (mc == 2) {
                int k = menu_equipe(1);
                retour_au_combat();
                if (k >= 0) {
                    act = 2;
                    redessine_combat();
                    message(formate("%s, repose-toi !", ESPECES[allie.echo->espece].nom));
                    for (int i = 0; i < 12; i++) {
                        allie.x -= 8;
                        images_combat(1);
                    }
                    entre_en_scene(&allie, &partie.equipe[k], 1);
                    ont_combattu[k] = 1;
                    for (int i = 0; i <= 12; i++) {
                        allie.x = -68 + 8 * i;
                        images_combat(1);
                    }
                    affiche_etats();
                    message(formate("À toi, %s !", ESPECES[allie.echo->espece].nom));
                }
            } else {
                if (t) {
                    message("On ne fuit pas un duel !");
                    continue;
                }
                act = 3;
                runs++;
                if (valeur(allie.echo, 3) >= valeur(adverse.echo, 3) || hasard(100) < (u32)(45 + runs * 25)) {
                    joue_son(SON_PORTE);
                    redessine_combat();
                    message("Fuite réussie !");
                    res = 2;
                } else {
                    redessine_combat();
                    message("Impossible de fuir !");
                }
            }
        }
        if (res >= 0) break;
        int em = meilleure_capacite(&adverse, &allie,
                                    t ? 1 + (partie.difficulte >= 2 && adverse.echo->niveau > 9) : 0),
            first = act == 0 && (valeur(allie.echo, 3) > valeur(adverse.echo, 3) ||
                                 (valeur(allie.echo, 3) == valeur(adverse.echo, 3) && hasard(2)));
        if (first) attaque(&allie, &adverse, mv);
        if (allie.echo->pv && adverse.echo->pv) {
            if (tonic && adverse.echo->pv * 4 < pv_max(adverse.echo)) {
                tonic--;
                adverse.echo->pv = pv_max(adverse.echo) * 3 / 4;
                redessine_combat();
                joue_son(SON_SOIN);
                anime_pv(&adverse);
                message(formate("%s soigne %s !", t->nom, ESPECES[adverse.echo->espece].nom));
            } else
                attaque(&adverse, &allie, em);
        }
        if (act == 0 && !first && allie.echo->pv && adverse.echo->pv) attaque(&allie, &adverse, mv);
        for (int i = 0; i < 2; i++) {
            Camp *s = i ? &adverse : &allie;
            if (s->echo->pv && s->usure && allie.echo->pv && adverse.echo->pv) {
                int d = pv_max(s->echo) / 12 + 1;
                s->echo->pv = s->echo->pv > d ? s->echo->pv - d : 0;
                redessine_combat();
                anime_pv(s);
                message(formate("%s s'use un peu...", ESPECES[s->echo->espece].nom));
            }
            s->souffle = s->souffle > 7 ? 10 : s->souffle + 3;
        }
        redessine_combat();
        if (!adverse.echo->pv) {
            tombe(&adverse);
            int xp = (adverse.echo->niveau * (adverse.echo->niveau / 4 + 7) * (t ? 3 : 2) / 2);
            if (allie.echo->pv) {
                message(formate("%s gagne %d points d'exp.", ESPECES[allie.echo->espece].nom, xp));
            }
            for (int i = 0; i < partie.nb_equipe; i++)
                if (partie.equipe[i].pv)
                    gagne_xp(&partie.equipe[i], ont_combattu[i] ? xp : xp / 2, adverse.echo->niveau);
            memset(ont_combattu, 0, 6);
            if (++fi_ >= nf)
                res = 1;
            else {
                entre_en_scene(&adverse, &foe[fi_], 0);
                note_vu(foe[fi_].espece, 0);
                adverse.x = 240;
                redessine_combat();
                message(formate("%s envoie %s !", t->nom, ESPECES[adverse.echo->espece].nom));
                for (int i = 0; i <= 22; i++) {
                    adverse.x = 240 - 4 * i;
                    images_combat(1);
                }
                affiche_etats();
                cri(adverse.echo->espece);
            }
        }
        if (!allie.echo->pv) {
            tombe(&allie);
            if (premier_debout() < 0)
                res = 0;
            else if (res < 0) {
                int k;
                do k = menu_equipe(2);
                while (k < 0);
                retour_au_combat();
                entre_en_scene(&allie, &partie.equipe[k], 1);
                allie.x = 28;
                affiche_etats();
                message(formate("À toi, %s !", ESPECES[allie.echo->espece].nom));
            }
        }
        for (int i = 0; i < partie.nb_equipe; i++)
            if (allie.echo == &partie.equipe[i]) ont_combattu[i] = 1;
    }
    if (res == 1) {
        partie.victoires++;
        avance_annonce(0, 0);
        joue_musique(SONG_WIN);
        redessine_combat();
        if (t) {
            partie.lumens += t->lumens;
            if (partie.lumens > 60000) partie.lumens = 60000;
            message(formate("Victoire ! Tu reçois %d lumens.", t->lumens));
        } else
            message("Victoire !");
    }
    if (res == 0) {
        redessine_combat();
        message("Toute ton équipe est épuisée...");
    }
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
    if (res == 3) {
        en_combat = 1;
        partie.captures++;
        avance_annonce(1, ESPECES[adverse.echo->espece].type);
        if (fait_nuit()) partie.misc |= MISC_NUIT;
        int k = accueille(*adverse.echo);
        charge_combat();
        efface_ecran();
        place_sprite(4, 88, 30, 320, 3, 0, 1);
        charge_echo(&adverse, 0, 0);
        fondu_vers(0);
        dit(ESPECES[adverse.echo->espece].description);
        dit(k == 1   ? "Il rejoint ton équipe."
            : k == 2 ? "Équipe complète : il t'attend au Refuge, à la Halte."
                     : "Le Refuge est plein... Il repart en agitant la patte.");
        fondu_vers(16);
        cache_sprites(0, NB_SPRITES);
        efface_ecran();
    }
    if (res == 1 || res == 3)
        for (int i = 0; i < partie.nb_equipe; i++) {
            Echo *m = &partie.equipe[i];
            if (m->pv && ESPECES[m->espece].evolue_a && m->niveau >= ESPECES[m->espece].evolue_a) {
                fondu = 0;
                evolue(m);
                fondu = 16;
            }
        }
    en_combat = 0;
    musique_en_cours = 255;
    a_verifier = 1;
    return res;
}
