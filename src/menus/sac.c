// Menu Sac : utiliser un objet, en combat ou non.

static int menu_sac(int battle, int *tg) {
    int c = 0;
    for (;;) {
        int id[NB_OBJETS], n = 0;
        for (int i = 0; i < NB_OBJETS; i++)
            if (partie.objets[i]) id[n++] = i;
        if (c >= n) c = n ? n - 1 : 0;
        int t0 = c > 5 ? c - 5 : 0;
        fond_menu("Sac");
        ecrit_a_droite(232, 2, formate("%d lumens", partie.lumens), BLANC);
        cadre(6, 22, 228, 92);
        cadre(6, 118, 228, 38);
        if (!n) ecrit(16, 30, "Le sac est vide.", GRIS);
        for (int j = 0; j < 6 && t0 + j < n; j++) {
            int i = t0 + j;
            if (i == c) rectangle(12, 27 + j * 14, 216, 14, ORANGE);
            ecrit(18, 27 + j * 14, OBJETS[id[i]].nom, i == c ? BLANC : ENCRE);
            ecrit_a_droite(222, 27 + j * 14, formate("x%d", partie.objets[id[i]]), i == c ? BLANC : ENCRE);
        }
        if (n) ecrit(16, 130, OBJETS[id[c]].description, ENCRE);
        annonce_au_bas(BAS_SAC, c);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        int doigt = bas_fin();
        if (doigt >= 0 && doigt != c) { // le doigt montre d'abord, et utilise la deuxième fois
            c = doigt;
            continue;
        }
        if (touches_neuves & T_B || !n) {
            efface_ecran();
            return -1;
        }
        if (touches_neuves & T_HAUT && c) c--;
        if (touches_neuves & T_BAS && c + 1 < n) c++;
        if (touches_neuves & T_A) {
            int it = id[c];
            if (IS_DIAP(it)) {
                if (battle && !dresseur) {
                    efface_ecran();
                    return it;
                }
                joue_son(SON_NON);
                rectangle(12, 124, 216, 26, CREME);
                ecrit(16, 130,
                      battle ? "Cet Écho a déjà un partenaire." : "À utiliser face à un Écho sauvage.",
                      ROUGE);
                attend(50);
                continue;
            }
            if (it == IT_BOUFFEE) {
                if (battle) {
                    efface_ecran();
                    return it;
                }
                joue_son(SON_NON);
                continue;
            }
            if (it == IT_ENCENS) {
                if (battle) {
                    joue_son(SON_NON);
                    continue;
                }
                partie.encens = 200;
                partie.objets[it]--;
                joue_son(SON_SOIN);
                continue;
            }
            if (it == IT_INFUS) {
                int q = 0;
                for (int i = 0; i < partie.nb_equipe; i++)
                    q |= partie.equipe[i].pv < pv_max(&partie.equipe[i]);
                if (battle || !q) {
                    joue_son(SON_NON);
                    continue;
                }
                soigne_tout();
                partie.objets[it]--;
                joue_son(SON_SOIN);
                continue;
            }
            int k = menu_equipe(3);
            if (k < 0) continue;
            Echo *m = &partie.equipe[k];
            int mx = pv_max(m);
            if ((it == IT_SOUVENIR) == (m->pv != 0) || m->pv == mx) {
                joue_son(SON_NON);
                continue;
            }
            int h = it == IT_SOUVENIR ? mx / 2 : m->pv + (it == IT_BAUME ? 30 : it == IT_GBAUME ? 90 : 200);
            m->pv = h > mx ? mx : h;
            joue_son(SON_SOIN);
            *tg = k;
            if (battle) {
                efface_ecran();
                return it;
            }
            partie.objets[it]--;
        }
    }
}
