// Petits gestes que les scènes répètent : donner un objet, faire disparaître quelqu'un.

// Remise d'une Lueur.
static void recoit_lueur(int f, const char *n) {
    int rang = drapeau(FL_L1) + drapeau(FL_L2) + drapeau(FL_L3) + drapeau(FL_L4);
    leve(f);
    film_lueur(rang, n);
    retour_au_monde();
}

// Donne un objet, avec l'annonce.
static void donne(int it, int q) {
    nombre_de(it) = nombre_de(it) + q > 99 ? 99 : nombre_de(it) + q;
    joue_son(SON_OBTENU);
    objet_montre = it;
    dit(formate("Tu reçois : %s x%d !", OBJETS[it].nom, q));
}

// Fait disparaître ou apparaître les personnages après un changement d'histoire.
static void disparait(void) {
    static u8 avant[18];
    for (int i = 2; i < 2 + carte->nb_personnages; i++) avant[i] = entites[i].actif;
    fondu_vers(16);
    actualise_personnages();
    dessine_monde();
    for (int i = 2; i < 2 + carte->nb_personnages; i++)
        if (entites[i].actif != avant[i]) gerbe(E_ETOILE, ecran_x(&entites[i]), ecran_y(&entites[i]), 6, 16);
    fondu_vers(0);
}

static const char *const ST[] = {"Le malin (Raison)", "Le rêveur (Rêve)", "Le tendre (Coeur)",
                                 "Je réfléchis"};
