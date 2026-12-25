// Le Marché : acheter des objets.

// Un objet est-il déjà arrivé au Marché ?
static int en_vente(int it) {
    static const u8 LUEURS[6] = {0, FL_L1, FL_L2, FL_L3, FL_L4, FL_FIN};
    int l = OBJETS[it].lueur;
    return !l || drapeau(LUEURS[l]);
}

// Écran d'achat.
static void menu_marche(void) {
    int c = 0, rayon = R_TOUT;
    for (;;) {
        u8 id[NB_OBJETS];
        int N = 0;
        for (int i = 0; i < NB_OBJETS; i++) {
            int it = ORDRE_OBJETS[i];
            if (en_vente(it) && (!rayon || OBJETS[it].rayon == rayon)) id[N++] = it;
        }
        if (c >= N) c = 0;
        dessine_etagere("Marché", rayon, id, N, c, 1);
        ecrit(50, 137, "A : acheter   B : partir", GRIS);
        ecrit_a_droite(226, 137, formate("%d/%d", c + 1, N), GRIS);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_B) {
            cache_sprites(0, NB_SPRITES);
            efface_ecran();
            return;
        }
        change_rayon(&rayon, &c);
        if (touches_neuves & T_HAUT) c = (c + N - 1) % N;
        if (touches_neuves & T_BAS) c = (c + 1) % N;
        if (touches_neuves & T_A) {
            int it = id[c];
            if (partie.lumens >= prix_de(it) && nombre_de(it) < 99) {
                partie.lumens -= prix_de(it);
                nombre_de(it)++;
                joue_son(SON_PIECE);
            } else
                joue_son(SON_NON);
        }
    }
}
