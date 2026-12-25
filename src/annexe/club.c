// Le club de duels de la Tour Miroir, et les revanches.

// Forme évoluée qu'aurait une espèce à ce niveau.
static int forme_adulte(int sp, int lv) {
    while (ESPECES[sp].evolue_a && lv >= ESPECES[sp].evolue_a) sp++;
    return sp;
}

// Compose l'adversaire numéro n du club.
static void equipe_du_club(Dresseur *t, int n) {
    static const char *const N[] = {"Margot", "Sacha", "Ilyes", "Nour",    "Basma", "Colin",
                                    "Yuna",   "Edgar", "Maïa",  "Tristan", "Awa",   "Loup"},
                             *const B[] = {"Isidore", "Vérane", "Baptiste", "Vesper"};
    static const u8 F[] = {3, 4, 5, 6};
    int boss = n % 5 == 0, top = plus_haut_niveau(), lv = top - 4 + n / 2;
    if (lv < 5) lv = 5;
    if (lv > 100) lv = 100;
    int k = hasard(4);
    t->nom = boss ? B[k] : N[hasard(12)];
    t->portrait = boss ? F[k] : 7;
    t->avant = t->apres = "";
    t->lumens = 40 + n * 15 > 600 ? 600 : 40 + n * 15;
    t->n = n < 3 ? 2 : n < 6 ? 3 : n < 11 ? 4 : n < 16 ? 5 : 6;
    for (int i = 0; i < t->n; i++) {
        int sp;
        do sp = hasard(NB_ESPECES);
        while (ESPECES[sp].facilite <= 45 || est_legendaire(sp) || (sp && ESPECES[sp - 1].evolue_a));
        int l = lv - (i < t->n - 1 ? hasard(3) : 0);
        if (l < 5) l = 5;
        t->equipe[i].espece = forme_adulte(sp, l);
        t->equipe[i].niveau = l;
    }
}

static void ev_club(void) {
    static const char *const O[] = {"J'en suis", "Comment ça marche ?", "Non merci"}, *const Q[] = {
                                                                                          "Duel suivant",
                                                                                          "Je m'arrête là"};
    dit("REFLET|Avant, on répétait ce que disait Miroir. On s'ennuyait. Maintenant on se bat, et on se dit "
        "la vérité après. C'est notre club !");
    for (;;) {
        int r = demande(formate("REFLET|Ton record : %d de suite. Tu entres ?", partie.record_club), O, 3);
        if (r == 2) return;
        if (r == 0) break;
        dit("REFLET|Des duels à la suite, réglés sur ton meilleur Écho. Chaque victoire rend le suivant un "
            "peu plus dur. On soigne ton équipe tous les trois duels.");
        dit("REFLET|Tous les cinq duels, un visage connu, et un cadeau si tu gagnes. Perdre ne coûte rien, "
            "et tu peux t'arrêter quand tu veux.");
    }
    soigne_tout();
    for (int n = 1;; n++) {
        static Dresseur t;
        equipe_du_club(&t, n);
        int r = combat(&t, 0);
        recharge_monde();
        actualise_personnages();
        joue_musique(carte->musique);
        dessine_monde();
        fondu_vers(0);
        if (!r) {
            soigne_tout();
            dit(formate("REFLET|Aïe ! %d de suite, c'est noté. Ton équipe est soignée. Franchement ? Tu as "
                        "bien joué.",
                        n - 1));
            return;
        }
        if (n > partie.record_club) partie.record_club = n;
        if (n % 5 == 0) {
            static const u8 G[] = {IT_DIAPOR, IT_SBAUME, IT_DIAPET, IT_INFUS};
            int g = n / 5 - 1;
            dit(formate("REFLET|%d de suite ! Ça mérite quelque chose.", n));
            ajoute_objet(G[g > 3 ? 3 : g], 1);
        }
        if (n % 3 == 0) {
            soigne_tout();
            joue_son(SON_SOIN);
            dit("REFLET|Pause ! Tout le monde est soigné.");
        }
        if (demande(formate("REFLET|%d de suite. On continue ?", n), Q, 2) == 1) {
            soigne_tout();
            dit("REFLET|Sage. On garde ta place au chaud.");
            return;
        }
    }
}

// ---- revanche contre un dresseur déjà battu, à la hauteur de l'équipe
static int revanche(int id) {
    if (!drapeau(FL_FIN) || !oui("Demander une revanche ?")) return 0;
    static Dresseur r;
    r = DRESSEURS[id];
    int d = plus_haut_niveau() - 2, m = 1;
    for (int i = 0; i < r.n; i++)
        if (r.equipe[i].niveau > m) m = r.equipe[i].niveau;
    d -= m;
    if (d < 0) d = 0;
    for (int i = 0; i < r.n; i++) {
        r.equipe[i].niveau += d;
        if (r.equipe[i].espece != 255)
            r.equipe[i].espece = forme_adulte(r.equipe[i].espece, r.equipe[i].niveau);
    }
    r.lumens = r.lumens / 2 + d * 4;
    if (r.lumens > 1500) r.lumens = 1500;
    if (duel_contre(&r)) dit(formate("%s|Encore perdu ! Mais de moins loin, non ?", r.nom));
    return 1;
}
