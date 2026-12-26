// Règles des Échos : valeurs, expérience, création, roue des humeurs.

// La Tour sans fin (annexe/tour.c) : ce que le combat doit savoir pendant une ascension.
static struct {
    u8 actif;       // une ascension est en cours : rien de ce qui suit un combat ne compte
    u8 plus;        // dixièmes de dégâts en plus pour le joueur
    s8 moins;       // dixièmes de dégâts en moins pour ce qu'il reçoit
    u8 souffle;     // Souffle que les adversaires ont en moins au départ
    u8 decor;       // ambiance du décor, plus 1 ; 0 : celle de la carte
    u8 nb;          // les adversaires de l'étage
    Echo ennemis[3];
} en_tour;

// Niveau d'un adversaire selon la difficulté : 0 Balade, 1 Aventure, 2 Défi, 3 Tempête.
static int niveau_adverse(int lv, int boss) {
    int d = partie.difficulte;
    if (d > 1 && lv < 10) return lv;
    lv += d == 0 ? -(lv / 8) : d == 1 ? 0 : d == 2 ? lv / 14 + boss : lv / 9 + 1 + boss;
    return lv < 2 ? 2 : lv > 100 ? 100 : lv;
}

// les huit Échos des eaux (pêche), puis les six Premiers Mots : les quatorze dernières espèces
#define SP_EAUX SP_CLAPOTIN
#define SP_LEGENDE SP_AXIARQUE

// Est-ce un Écho des eaux, qu'on n'obtient qu'à la pêche ?
static int est_des_eaux(int sp) { return sp >= SP_EAUX && sp < SP_LEGENDE; }

// Est-ce l'un des six Premiers Mots ?
static int est_legendaire(int sp) { return sp >= SP_LEGENDE && sp < NB_ESPECES; }

#define IS_DIAP(i) (OBJETS[i].rayon == R_DIAPASONS)

// Un Écho porte-t-il cet objet ?
static int porte(const Echo *m, int it) { return m->porte == it + 1; }

// PV maximum d'un Écho.
static int pv_max(const Echo *m) {
    return (2 * base_de(m, 0) + m->talent) * m->niveau / 100 + m->niveau + 10;
}

// Valeur k d'un Écho : 1 attaque, 2 défense, 3 vitesse.
static int valeur(const Echo *m, int k) { return (2 * base_de(m, k) + m->talent) * m->niveau / 100 + 5; }

// Vitesse en combat, avec ce qu'il porte.
static int vitesse(const Echo *m) { return valeur(m, 3) * (porte(m, IT_SEMELLES) ? 5 : 4) / 4; }

// Expérience nécessaire pour passer au niveau suivant.
static int xp_requise(int lv) { return 4 * lv * lv / 5 + 6 * lv; }

// Inscrit une espèce à l'Échodex, vue ou accordée.
static void note_vu(int s, int got) {
    if (en_tour.actif) return;
    partie.vus[s >> 3] |= 1 << (s & 7);
    if (got) partie.accordes[s >> 3] |= 1 << (s & 7);
}

// Crée un Écho, avec les capacités de son niveau.
static Echo nouvel_echo(int sp, int lv) {
    Echo m = {0};
    m.espece = sp;
    m.niveau = lv;
    m.talent = 8 + hasard(20);
    int n = 0;
    memset(m.capacites, 255, 4);
    for (const u8 *l = ESPECES[sp].apprend; l[0] && l[0] <= lv; l += 2) {
        if (n < 4)
            m.capacites[n++] = l[1];
        else {
            int k = 0;
            for (int i = 1; i < 4; i++)
                if (CAPACITES[m.capacites[i]].puissance &&
                    CAPACITES[m.capacites[i]].puissance < CAPACITES[m.capacites[k]].puissance)
                    k = i;
            m.capacites[k] = l[1];
        }
    }
    m.pv = pv_max(&m);
    return m;
}

static void soigne_tout(void) {
    for (int i = 0; i < partie.nb_equipe; i++) partie.equipe[i].pv = pv_max(&partie.equipe[i]);
    for (int h = 0; h < 6; h++) // un Premier Mot qui s'était éloigné revient pendant qu'on se repose
        if (partie.legende_etat[h] == 2) partie.legende_pas[h] = 0;
}

// Premier Écho encore debout, ou -1.
static int premier_debout(void) {
    for (int i = 0; i < partie.nb_equipe; i++)
        if (partie.equipe[i].pv) return i;
    return -1;
}

// Ajoute un Écho : 1 dans l'équipe, 2 au Refuge, 0 si tout est plein.
static int accueille(Echo m) {
    note_vu(m.espece, 1);
    if (!m.lieu) {
        m.lieu = partie.carte + 1;
        m.niveau_origine = m.niveau;
    }
    if (m.iris) partie.iris[m.espece >> 3] |= 1 << (m.espece & 7);
    if (partie.nb_equipe < 6) {
        partie.equipe[partie.nb_equipe++] = m;
        return 1;
    }
    if (partie.nb_refuge < PLACES_REFUGE) {
        m.pv = pv_max(&m);
        partie.refuge[partie.nb_refuge++] = m;
        return 2;
    }
    return 0;
}

// Roue des types : chacun domine les deux suivants. x2 de l'efficacité : 3 fort, 2 neutre, 1 faible
static int efficacite(int a, int d) {
    if (a == 6 || d == 6) return 2;
    int k = (d - a + 6) % 6;
    return k == 1 || k == 2 ? 3 : k == 4 || k == 5 ? 1 : 2;
}
