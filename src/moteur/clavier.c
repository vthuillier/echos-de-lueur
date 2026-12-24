// Clavier à l'écran, pour écrire un nom ou un mot.

// Majuscule en minuscule, accents compris.
static char minuscule(char c) { return (c >= 'A' && c <= 'Z') || (u8)c >= 0xC0 ? c + 32 : c; }

// Fait écrire jusqu'à max lettres dans sortie (10 caractères). Rend 0 si le joueur n'écrit rien.
static int saisie(const char *titre, char *sortie, int max) {
    static const char L[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZÉÈÇ'-.";
    int c = 0, n = 0;
    char b[10] = {0};
    for (;;) {
        efface_ecran();
        rectangle(0, 0, 240, 160, SOMBRE);
        cadre(20, 10, 200, 34);
        ecrit(30, 14, titre, GRIS);
        ecrit(30, 27, b, ENCRE);
        rectangle(30 + largeur_texte(b), 36, 6, 1, ROUGE);
        cadre(20, 50, 200, 100);
        for (int i = 0; i < 32; i++) {
            int x = 34 + (i % 8) * 23, y = 56 + (i / 8) * 17;
            if (i == c) {
                rectangle(x - 4, y - 1, 15, 14, ORANGE);
            }
            char t[2] = {L[i], 0};
            ecrit(x, y, t, i == c ? BLANC : ENCRE);
        }
        if (c == 32) rectangle(30, 126, 80, 16, ORANGE);
        if (c == 33) rectangle(130, 126, 80, 16, ORANGE);
        ecrit(44, 128, "Effacer", c == 32 ? BLANC : ENCRE);
        ecrit(150, 128, "Valider", c == 33 ? BLANC : ENCRE);
        bas_lettres(L);
        do image_suivante();
        while (!touches_neuves);
        int doigt = bas_fin();
        if (doigt >= 0) c = doigt;
        joue_son(SON_BOUGE);
        if (c < 32) {
            if (touches_neuves & T_GAUCHE) c = c % 8 ? c - 1 : c + 7;
            if (touches_neuves & T_DROITE) c = c % 8 == 7 ? c - 7 : c + 1;
            if (touches_neuves & T_HAUT)
                c = c < 8 ? 32 + (c > 3) : c - 8;
            else if (touches_neuves & T_BAS)
                c = c > 23 ? 32 + (c % 8 > 3) : c + 8;
        } else {
            if (touches_neuves & (T_GAUCHE | T_DROITE)) c ^= 1;
            if (touches_neuves & T_HAUT) c = c == 32 ? 25 : 30;
            if (touches_neuves & T_BAS) c = c == 32 ? 1 : 6;
        }
        if (touches_neuves & T_START) c = 33;
        if ((touches_neuves & T_B || (touches_neuves & T_A && c == 32)) && n)
            b[--n] = 0;
        else if (touches_neuves & T_A && c < 32 && n < max) {
            b[n] = max > 8 && n ? minuscule(L[c]) : L[c];
            n++;
            b[n] = 0;
        } else if (touches_neuves & T_A && c == 33) {
            memcpy(sortie, b, 10);
            efface_ecran();
            return n;
        }
    }
}
