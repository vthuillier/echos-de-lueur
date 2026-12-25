// Les conversations avec les habitants. Les textes sont dans tools/causeries.py ; ici, leur déroulement.

// salues (monde/affichage.c) : un bit par personnage déjà salué depuis l'arrivée sur la carte

// Ta réponse à une conversation : 1 à 3, ou 0 si elle n'a pas encore eu lieu.
static int reponse_donnee(int c) { return partie.causeries[c >> 2] >> (c & 3) * 2 & 3; }

static void retient_reponse(int c, int r) {
    partie.causeries[c >> 2] &= ~(3 << (c & 3) * 2);
    partie.causeries[c >> 2] |= r << (c & 3) * 2;
}

// La question, ta réponse, ce que cela lui inspire.
static void converse(int c, Entite *e) {
    const Causerie *k = &CAUSERIES[c];
    const char *o[3] = {k->reponse[0].texte, k->reponse[1].texte, k->reponse[2].texte};
    int r = demande(k->question, o, 3);
    if (r < 0) return;
    for (int i = 0; i < 2 && k->reponse[r].suite[i]; i++) {
        if (k->reponse[r].saute >> i & 1) saute(e);
        dit(k->reponse[r].suite[i]);
    }
    retient_reponse(c, r + 1);
}

// Un habitant parle. S'il te connaît, il commence par ce dont vous aviez parlé ; sinon, il finit par sa question.
static void parle_habitant(int i, const char *parole) {
    const Personnage *n = &carte->personnages[i - 2];
    int c = n->causerie, r = c < 0 ? 0 : reponse_donnee(c);
    if (r && !(salues >> i & 1)) dit(CAUSERIES[c].reponse[r - 1].souvenir);
    salues |= 1u << i;
    dit(parole);
    if (c >= 0 && !r && (!CAUSERIES[c].drapeau || drapeau(CAUSERIES[c].drapeau))) converse(c, &entites[i]);
}
