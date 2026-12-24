// Petits gestes que les scènes répètent : donner un objet, faire disparaître quelqu'un.

static void ecran_noir(void) {
    efface_ecran();
    rectangle(0, 0, 240, 160, NUIT);
}

// Remise d'une Lueur.
static void recoit_lueur(int f, const char *n) {
    leve(f);
    joue_son(SON_OBTENU);
    for (int i = 0; i < 3; i++) {
        fondu_vers(-14);
        fondu_vers(0);
    }
    dit(formate("Tu reçois la Lueur %s !", n));
}

// Donne un objet, avec l'annonce.
static void donne(int it, int q) {
    partie.objets[it] += q;
    joue_son(SON_OBTENU);
    dit(formate("Tu reçois : %s x%d !", OBJETS[it].nom, q));
}

// Fait disparaître ou apparaître les personnages après un changement d'histoire.
static void disparait(void) {
    fondu_vers(16);
    actualise_personnages();
    dessine_monde();
    fondu_vers(0);
}

static const char *const ST[] = {"Le malin (Raison)", "Le rêveur (Rêve)", "Le tendre (Coeur)",
                                 "Je réfléchis"};
