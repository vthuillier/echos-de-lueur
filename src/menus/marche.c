// Le Marché : acheter des objets.

// Un objet est-il déjà arrivé au Marché ?
static int en_vente(int it) {
    static const u8 LUEURS[6] = {0, FL_L1, FL_L2, FL_L3, FL_L4, FL_FIN};
    int l = OBJETS[it].lueur;
    return !l || drapeau(LUEURS[l]);
}

// Ce que le Marché rend pour un objet : la moitié de son prix, et jamais plus que la moitié de ce qu'il en demande
// aujourd'hui. Acheter puis revendre ne rapporte donc jamais.
static int prix_de_reprise(int it) {
    int a = OBJETS[it].prix / 2, b = prix_de(it) / 2;
    return a < b ? a : b;
}

// Vend un exemplaire. Rend 0 s'il n'y en a plus, ou si la bourse passait les 60000 lumens.
static int vend(int it) {
    int gain = prix_de_reprise(it);
    if (!nombre_de(it) || !gain || partie.lumens + gain > 60000) return 0;
    partie.lumens += gain;
    nombre_de(it)--;
    return 1;
}

// Les objets de valeur ne partent pas sur un seul appui : « Non » est proposé en premier.
static int confirme_vente(int it) {
    if (OBJETS[it].prix < 1000) return 1;
    sprites[5].actif = 0; // le grand dessin passerait devant la question
    en_combat = 1;        // le menu occupe tout l'écran : pas de portrait, et on n'efface rien
    dit_et_garde(formate("Vendre %s pour %d lumens ?", OBJETS[it].nom, prix_de_reprise(it)), 1);
    int r = choisit(180, 74, 56, OUI_NON, 2, 1, 1);
    en_combat = 0;
    return r == 0;
}

// Écran du Marché : SELECT passe des achats à la vente, et retour.
static void menu_marche(void) {
    int c = 0, rayon = R_TOUT, vente = 0;
    for (;;) {
        u8 id[NB_OBJETS];
        int N = 0;
        for (int i = 0; i < NB_OBJETS; i++) {
            int it = ORDRE_OBJETS[i];
            if ((vente ? nombre_de(it) : en_vente(it)) && (!rayon || OBJETS[it].rayon == rayon)) id[N++] = it;
        }
        if (c >= N) c = N ? N - 1 : 0;
        dessine_etagere(vente ? "Vente" : "Marché", rayon, id, N, c, 1 + vente);
        if (!N) {
            ecrit(16, 28, rayon ? "Rien à vendre dans ce rayon." : "Tu n'as rien à vendre.", GRIS);
            cache_sprites(0, 6);
        }
        ecrit(50, 137, vente ? "A vendre  B partir  SELECT acheter" : "A acheter  B partir  SELECT vendre", GRIS);
        if (N) ecrit_a_droite(229, 137, formate("%d/%d", c + 1, N), GRIS);
        bas_etagere(id, N, c, rayon, 1 + vente);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        int doigt = bas_fin();
        if (doigt >= 0 && doigt != c) { // le doigt montre d'abord, et achète ou vend la deuxième fois
            c = doigt;
            continue;
        }
        if (touches_neuves & T_B) {
            cache_sprites(0, NB_SPRITES);
            efface_ecran();
            return;
        }
        if (touches_neuves & T_SELECT) {
            vente = !vente;
            c = 0;
        }
        change_rayon(&rayon, &c);
        if (!N) continue;
        if (touches_neuves & T_HAUT) c = (c + N - 1) % N;
        if (touches_neuves & T_BAS) c = (c + 1) % N;
        if (touches_neuves & T_A) { // un appui, un objet : A ne se répète pas
            int it = id[c];
            if (vente) {
                if (confirme_vente(it)) joue_son(vend(it) ? SON_PIECE : SON_NON);
            } else if (partie.lumens >= prix_de(it) && nombre_de(it) < 99) {
                partie.lumens -= prix_de(it);
                nombre_de(it)++;
                joue_son(SON_PIECE);
            } else
                joue_son(SON_NON);
        }
    }
}
