// Le Marché : acheter des objets.

static int prix_de(int it);

// Écran d'achat.
static void menu_marche(void) {
    int c = 0, N = drapeau(FL_FIN) ? NB_OBJETS : IT_DIAPET;
    for (;;) {
        int t = c > 5 ? c - 5 : 0;
        fond_menu("Marché");
        ecrit_a_droite(232, 2, formate("%d lumens", partie.lumens), BLANC);
        cadre(6, 22, 228, 92);
        cadre(6, 118, 228, 38);
        for (int j = 0; j < 6 && t + j < N; j++) {
            int i = t + j;
            if (i == c) rectangle(12, 27 + j * 14, 216, 14, ORANGE);
            ecrit(18, 27 + j * 14, formate("%s  (x%d)", OBJETS[i].nom, partie.objets[i]),
                  i == c ? BLANC : ENCRE);
            ecrit_a_droite(222, 27 + j * 14, formate("%d", prix_de(i)), i == c ? BLANC : ENCRE);
        }
        ecrit(16, 123, OBJETS[c].description, ENCRE);
        ecrit(16, 137, "A : acheter   B : partir", GRIS);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_B) {
            efface_ecran();
            return;
        }
        if (touches_neuves & T_HAUT) c = (c + N - 1) % N;
        if (touches_neuves & T_BAS) c = (c + 1) % N;
        if (touches_neuves & T_A) {
            if (partie.lumens >= prix_de(c) && partie.objets[c] < 99) {
                partie.lumens -= prix_de(c);
                partie.objets[c]++;
                joue_son(SON_OBTENU);
            } else
                joue_son(SON_NON);
        }
    }
}
