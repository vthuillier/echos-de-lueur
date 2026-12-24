// Menu Options. Chaque réglage est un bit, 0 au réglage d'origine.

// Écran des réglages.
static void menu_options(void) {
    static const char *const N[] = {"Texte", "Animations de combat", "Sauvegarde auto", "Marche", "Musique"},
                             *const V[] = {"normal", "rapide", "oui",        "non", "oui",
                                           "non",    "à pied", "en courant", "oui", "non"};
    static const char *const H[] = {
        "Vitesse des dialogues et des combats.", "Sans elles, les combats vont plus vite.",
        "À chaque porte, duel gagné ou capture. Active après ta première sauvegarde.",
        "En courant, B fait marcher.", "Les bruitages restent."};
    int c = 0;
    for (;;) {
        fond_menu("Options");
        cadre(6, 22, 228, 84);
        for (int i = 0; i < 5; i++) {
            int y = 29 + i * 14;
            if (i == c) rectangle(12, y, 216, 14, ORANGE);
            ecrit(18, y, N[i], i == c ? BLANC : ENCRE);
            ecrit_a_droite(222, y, V[i * 2 + (partie.options >> i & 1)], i == c ? BLANC : TURQUOISE);
        }
        ecrit_lignes(10, 112, 220, H[c], CLAIR, 12);
        ecrit(10, 143, "A : changer   B : retour", CLAIR);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_HAUT) c = (c + 4) % 5;
        if (touches_neuves & T_BAS) c = (c + 1) % 5;
        if (touches_neuves & T_B) {
            efface_ecran();
            return;
        }
        if (touches_neuves & (T_A | T_GAUCHE | T_DROITE)) {
            partie.options ^= 1 << c;
            if (c == 4)
                for (int i = 0; i < 4; i++) joue_note(i, 0, 0, 0);
        }
    }
}
