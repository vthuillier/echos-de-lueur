// Les souvenirs. Un Écho retient les moments qui ont compté. Chaque souvenir peut devenir une capacité, qui prend
// son humeur à lui ; il ne peut en porter qu'une à la fois.

// Même ordre que les capacités à partir de CAP_SOUVENIR (tools/contenu2.py). Ajouter à la fin seulement.
enum {
    S_JUSTESSE,
    S_NEIGE,
    S_DEFAITE,
    S_PLUIE,
    S_GEANT,
    S_PAIX,
    S_AUBE,
    S_LEGENDE,
    S_CHAMPION,
    S_MOT,
    S_PROMESSE,
    S_FEU,
    NB_SOUVENIRS
};

static const char *const SOUVENIRS[NB_SOUVENIRS] = {"Une victoire à bout de forces.",
                                                    "Une nuit de neige.",
                                                    "Sa première défaite.",
                                                    "Un combat sous la pluie.",
                                                    "Un adversaire bien plus grand que lui.",
                                                    "Une rencontre sans un seul coup.",
                                                    "Une victoire au lever du jour.",
                                                    "Une voix très ancienne.",
                                                    "Le jour des grands champions.",
                                                    "Le mot qui l'a fait naître.",
                                                    "Une promesse que tu as tenue.",
                                                    "Un feu, et vous tous autour."};

static int est_souvenir(int k) { return k >= CAP_SOUVENIR && k < CAP_SOUVENIR + NB_SOUVENIRS; }

// Vrai pour les six Échos rares.
static int est_rare(int sp) {
    static const u8 L[] = {SP_AUBOLE, SP_TEMPTRICE, SP_RACINELLE, SP_LOGOSAURE, SP_OMBLANC, SP_MNMORIA};
    for (int i = 0; i < 6; i++)
        if (L[i] == sp) return 1;
    return 0;
}

// Note un souvenir. Rend 1 s'il est nouveau.
static int note_souvenir(Echo *m, int s) {
    if (m->souvenirs >> s & 1) return 0;
    m->souvenirs |= 1 << s;
    return 1;
}

static void note_en_combat(Echo *m, int s) {
    if (!note_souvenir(m, s)) return;
    joue_son(SON_OBTENU);
    message(formate("%s n'oubliera pas ce moment.", nom_de(m)));
}

static void note_defaite(Echo *m) { note_en_combat(m, S_DEFAITE); }

// Après un combat : au plus un souvenir, le plus marquant qu'il n'a pas encore.
static void note_combat(int resultat) {
    Echo *m = allie.echo, *a = adverse.echo;
    if (!dresseur && resultat >= ACCORDE && parole.confiance >= confiance_requise(a)) {
        partie.paix++;
        note_souvenir(a, S_PAIX);
        note_en_combat(m, S_PAIX);
        return;
    }
    if (resultat != GAGNE || !m->pv) return;
    int h = heure(), champion = dresseur == &DRESSEURS[TR_AR5] || dresseur == &DRESSEURS[TR_CLAUDE];
    u32 vecu = champion << S_CHAMPION | (!dresseur && est_rare(a->espece)) << S_LEGENDE |
               (m->pv * 10 <= pv_max(m)) << S_JUSTESSE | (a->niveau >= m->niveau + 5) << S_GEANT;
    if (dehors())
        vecu |= (carte->ambiance == MOOD_SNOW && fait_nuit()) << S_NEIGE | (h >= 1080 || h < 60) << S_AUBE |
                (pleut() != 0) << S_PLUIE;
    static const u8 ORDRE[] = {S_CHAMPION, S_LEGENDE, S_JUSTESSE, S_GEANT, S_NEIGE, S_AUBE, S_PLUIE};
    for (int i = 0; i < (int)sizeof ORDRE; i++)
        if (vecu >> ORDRE[i] & 1 && !(m->souvenirs >> ORDRE[i] & 1)) {
            note_en_combat(m, ORDRE[i]);
            return;
        }
}

// Fait d'un souvenir une capacité, à la place de la précédente ou d'une autre au choix.
static void porte_souvenir(Echo *m, int s) {
    int k = CAP_SOUVENIR + s;
    for (int i = 0; i < 4; i++)
        if (est_souvenir(m->capacites[i])) {
            if (m->capacites[i] == k) {
                dit(formate("%s y pense déjà à chaque combat.", nom_de(m)));
                return;
            }
            m->capacites[i] = 255; // un seul à la fois : l'ancien laisse sa place
        }
    apprend(m, k);
}

// Écran des souvenirs d'un Écho.
static void menu_souvenirs(Echo *m) {
    int c = 0;
    for (;;) {
        u8 id[NB_SOUVENIRS];
        int n = 0;
        for (int s = 0; s < NB_SOUVENIRS; s++)
            if (m->souvenirs >> s & 1) id[n++] = s;
        fond_menu(formate("Souvenirs : %s", nom_de(m)));
        if (m->lieu)
            ecrit(10, 21, formate("%s, niveau %d.", CARTES[m->lieu - 1].nom, m->niveau_origine), CLAIR);
        else
            ecrit(10, 21, "Il ne sait plus où vous vous êtes connus.", CLAIR);
        cadre(6, 36, 228, 84);
        if (!n)
            ecrit_lignes(16, 44, 208, "Rien encore. Les moments forts viendront avec les combats.", GRIS, 13);
        int t = c > 4 ? c - 4 : 0;
        for (int j = 0; j < 5 && t + j < n; j++) {
            int y = 42 + j * 14, choisi = t + j == c;
            if (choisi) rectangle(12, y, 216, 14, ORANGE);
            ecrit(18, y, SOUVENIRS[id[t + j]], choisi ? BLANC : ENCRE);
        }
        if (n) {
            const Capacite *v = &CAPACITES[CAP_SOUVENIR + id[c]];
            ecrit(10, 125,
                  formate(v->puissance ? "%s : puissance %d, Souffle %d." : "%s : soin, Souffle %d.", v->nom,
                          v->puissance ? v->puissance : v->cout, v->cout),
                  BLANC);
        }
        ecrit(10, 143, n ? "A : en faire une capacité   B : retour" : "B : retour", CLAIR);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (n && touches_neuves & T_HAUT) c = (c + n - 1) % n;
        if (n && touches_neuves & T_BAS) c = (c + 1) % n;
        if (touches_neuves & T_B) return;
        if (n && touches_neuves & T_A) {
            u8 avant = en_combat;
            en_combat = 1; // la fiche occupe tout l'écran : pas de portrait par-dessus
            porte_souvenir(m, id[c]);
            en_combat = avant;
        }
    }
}
