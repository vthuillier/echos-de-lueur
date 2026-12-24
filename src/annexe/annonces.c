// Petites annonces, sur le cahier de chaque Halte.

static void avance_annonce(int k, int a) {
    if (partie.annonce_fait < partie.annonce_but &&
        ((k == 0 && partie.annonce == 1) || (k == 1 && partie.annonce == 2 && a == partie.annonce_objet) ||
         (k == 2 && partie.annonce == 4)))
        partie.annonce_fait++;
}

// L'annonce en cours est-elle remplie ?
static int annonce_reussie(void) {
    if (partie.annonce == 3) {
        for (int i = 0; i < partie.nb_equipe; i++)
            if (partie.equipe[i].espece == partie.annonce_objet) return 1;
        return 0;
    }
    return partie.annonce_fait >= partie.annonce_but;
}

// L'annonce en cours, en une phrase.
static const char *texte_annonce(void) {
    switch (partie.annonce) {
        case 1:
            return formate("Gagner %d combats (%d/%d).", partie.annonce_but, partie.annonce_fait,
                           partie.annonce_but);
        case 2:
            return formate("Accorder %d Échos d'humeur %s (%d/%d).", partie.annonce_but,
                           HUMEURS[partie.annonce_objet], partie.annonce_fait, partie.annonce_but);
        case 3: return formate("Amener %s dans ton équipe.", ESPECES[partie.annonce_objet].nom);
        default:
            return formate("Marcher %d pas (%d/%d).", partie.annonce_but * 10, partie.annonce_fait * 10,
                           partie.annonce_but * 10);
    }
}

// Tire une annonce au sort.
static void nouvelle_annonce(void) {
    partie.annonce_fait = 0;
    partie.annonce = 1 + hasard(4);
    partie.annonce_objet = 0;
    partie.annonce_but = partie.annonce == 1   ? 6 + hasard(5)
                         : partie.annonce == 2 ? 2
                         : partie.annonce == 4 ? 40 + hasard(41)
                                               : 1;
    if (partie.annonce >= 2 && partie.annonce <= 3) { // seulement ce qu'on trouve dans une zone déjà visitée
        int n = 0;
        for (int m = 0; m < NB_CARTES; m++)
            if (partie.visitees[m >> 3] >> (m & 7) & 1)
                for (const Sauvage *w = CARTES[m].sauvages; w->w; w++)
                    if (!hasard(++n)) partie.annonce_objet = w->espece;
        if (!n) {
            partie.annonce = 1;
            partie.annonce_but = 5;
        } else if (partie.annonce == 2)
            partie.annonce_objet = ESPECES[partie.annonce_objet].type;
    }
}

static void ev_annonces(void) {
    if (!partie.nb_equipe) {
        dit("Un cahier de petites annonces. Il faudrait déjà un partenaire.");
        return;
    }
    if (partie.annonce) {
        if (annonce_reussie()) {
            int l = plus_haut_niveau(), q = 200 + l * 25;
            static const u8 allie[] = {IT_DIAPOR, IT_GBAUME, IT_BOUFFEE, IT_SOUVENIR, IT_ENCENS};
            joue_son(SON_OBTENU);
            dit(formate("Annonce réussie : %s", texte_annonce()));
            partie.annonce = 0;
            partie.annonces_reussies++;
            ajoute_lumens(q);
            int r = l > 40 && !hasard(3) ? IT_DIAPET : allie[hasard(5)];
            ajoute_objet(r, 2);
            a_verifier = 1;
            dit("Au dos, quelqu'un a écrit : merci, vraiment.");
        } else {
            static const char *const O[] = {"Je continue", "Changer d'annonce"};
            if (demande(formate("Ton annonce : %s", texte_annonce()), O, 2) != 1) return;
        }
    } else
        dit("Le cahier des petites annonces. Chacun y écrit ce dont il a besoin.");
    static const char *const O[] = {"J'accepte", "Une autre", "Pas maintenant"};
    for (;;) {
        nouvelle_annonce();
        int r = demande(texte_annonce(), O, 3);
        if (r == 1) continue;
        if (r == 2)
            partie.annonce = 0;
        else
            dit("CLAUDE|Je note. Demande-moi « Où aller ? » pour savoir où tu en es.");
        return;
    }
}
