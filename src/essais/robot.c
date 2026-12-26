// Robot de test : il joue toute l'histoire seul. Compilé seulement avec --test.

typedef struct {
    void (*action)(void);
    u8 drapeau, niveau;
} But;

static const But BUTS[] = {
    {ev_colombe, FL_STARTER, 0},   {ev_noe_lab, FL_NOE1, 0},       {ev_papa, FL_PAPA, 0},
    {ev_eleve1, FL_ELEVE1, 0},     {ev_eleve2, FL_ELEVE2, 0},      {ev_eleve3, FL_ELEVE3, 0},
    {ev_nid, FL_NID, 0},           {ev_mathurin, FL_MOULIN, 0},    {ev_livre1, FL_LIV1, 0},
    {ev_livre2, FL_LIV2, 0},       {ev_livre3, FL_LIV3, 0},        {ev_isidore, FL_L1, 12},
    {ev_statue2, FL_PORTE, 16},    {ev_fuite1, FL_FUITE1, 0},      {ev_fuite2, FL_FUITE2, 0},
    {ev_fuite3, FL_FUITE3, 0},     {ev_nestor, FL_DIGUE, 16},      {ev_verane, FL_L2, 18},
    {ev_noe_cave, FL_NOE2, 21},    {ev_mineur1, FL_MINEUR1, 0},    {ev_mineur2, FL_MINEUR2, 0},
    {ev_mineur3, FL_MINEUR3, 0},   {ev_faustin2, FL_FILON, 22},    {ev_honorine, FL_HIVER, 0},
    {ev_malade, FL_MALADE, 0},     {ev_baptiste, FL_L3, 25},       {ev_celeste, FL_CHOEUR, 27},
    {ev_camp, FL_CAMP, 0},         {ev_vesper, FL_L4, 32},         {ev_page_blanche, FL_PB1, 0},
    {ev_page_blanche, FL_PB2, 0},  {ev_page_blanche, FL_PB3, 0},   {ev_page_blanche, FL_PB4, 0},
    {ev_page_blanche, FL_PB5, 0},  {ev_brouillon, FL_LN1, 0},      {ev_brouillon, FL_LN2, 0},
    {ev_brouillon, FL_LN3, 0},     {ev_brouillon, FL_LN4, 0},      {ev_noe_final, FL_NOE3, 35},
    {ev_verilumine, FL_FIN, 0},    {ev_octave, FL_ENCR, 0},        {ev_plume, FL_PLUME, 36},
    {ev_lettre, FL_LETTRE, 0},     {ev_couplet1, FL_COUPLET1, 0},  {ev_couplet2, FL_COUPLET2, 0},
    {ev_couplet3, FL_COUPLET3, 0}, {ev_shera, FL_OASIS, 39},       {ev_nom1, FL_NOM1, 0},
    {ev_nom2, FL_NOM2, 0},         {ev_nom3, FL_NOM3, 0},          {ev_lacune, FL_PG1, 40},
    {ev_journal1, FL_JRN1, 0},     {ev_ambre1, FL_PG2, 47},        {ev_journal2, FL_JRN2, 0},
    {ev_lampe1, FL_LAMPE1, 0},     {ev_lampe2, FL_LAMPE2, 0},      {ev_lampe3, FL_LAMPE3, 0},
    {ev_corentin, FL_BARQUES, 49}, {ev_vesper_forge, FL_VESP2, 0}, {ev_sibylle, FL_PG3, 52},
    {ev_ambre2, FL_PG4, 57},       {ev_lucien, FL_MEM_LUCIEN, 0},  {ev_elias, FL_MEM_ELIAS, 0},
    {ev_page, FL_MEM_PAGE, 0},     {ev_noe_blanc, FL_NOEB, 0},     {ev_omblanc, FL_FIN2, 60},
    {ev_octave, FL_JARD, 0},       {ev_octave, FL_VENTS, 0},       {ev_champ, FL_AR1, 65},
    {ev_champ, FL_AR2, 65},        {ev_champ, FL_AR3, 66},         {ev_champ, FL_AR4, 67},
    {ev_champ, FL_CHAMP, 70},      {ev_isidore, FL_LETTRE2, 0},    {ev_claude_duel, FL_FETE, 74},
    {ev_fete, FL_FIN3, 0}};
#define NB_BUTS (int)(sizeof BUTS / sizeof *BUTS)
#ifndef BOTDIFF
#define BOTDIFF 1
#endif
__attribute__((used)) volatile u32 bilan[256] = {
    0xB07B07B0,
    0x51A7E5}; // 2 but, 3 images, 4 carte, 5 x, 6 y, 7 défaites, 8 combats, 16+ niveau atteint par but, 136+ niveau avant ajustement, 14 défaites sur le but en cours
static u8 td[64 * 32], tf[64 * 32];
static u8 tm[NB_CARTES];
static u8 t_arene, t_stop, t_box;

static int choix_force(const char *const *o, int n) {
    if (t_box && commence_par(o[0], "Prendre", 7)) return t_box - 1;
    if (t_box && commence_par(o[0], "Le garder", 9)) return 1;
    if (commence_par(o[0], "Duel suivant", 12)) return t_stop ? --t_stop == 0 : 0;
    if (t_arene)
        for (int i = 0; i < n; i++)
            if (o[i] == CARTES[MAP_ARENE].nom) return i;
#ifdef ANNEXES
    extern u8 t_parle, t_choix;
    if (commence_par(o[0], "Viens avec moi", 14)) return t_parle == 3;
    if (t_choix) return t_choix - 1;
#endif
    if (commence_par(o[0], "Au combat !", 11)) return 0;
    if (commence_par(o[0], "Balade", 6)) return BOTDIFF;
    if (commence_par(o[0], "Anselme", 7)) return !drapeau(FL_NOM1) ? 0 : !drapeau(FL_NOM2) ? 1 : 2;
    if (commence_par(o[0], "Le puits", 8)) return couplet_attendu;
    for (int i = 0; i < n; i++)
        if (commence_par(o[i], "La Lune", 7) || commence_par(o[i], "56", 2) ||
            commence_par(o[i], "Quarante", 8) || commence_par(o[i], "Je ne sais pas", 14))
            return i;
    return n == 5 ? 3 : -1;
}

static int chemin_vers(int tx, int ty, int adj) { // direction vers la cible, -1 impossible, 4 arrivé
    memset(td, 255, sizeof td);
    int W = carte->w, H = carte->h, a = 0, b = 0;
    static u16 q[2048];
#define SEED(X, Y)                                                                                         \
    do {                                                                                                   \
        int x_ = X, y_ = Y;                                                                                \
        if (x_ >= 0 && y_ >= 0 && x_ < W && y_ < H && !(type_de_case(x_, y_) & 1) && !entite_en(x_, y_) && \
            td[y_ * W + x_] == 255) {                                                                      \
            td[y_ * W + x_] = 4;                                                                           \
            q[b++] = y_ * W + x_;                                                                          \
        }                                                                                                  \
    } while (0)
    if (adj) {
        for (int r = 1; r < 3 && !b; r++)
            for (int d = 0; d < 4; d++) SEED(tx + DX[d] * r, ty + DY[d] * r);
    } else
        SEED(tx, ty);
    while (a < b) {
        int c = q[a++], x = c % W, y = c / W;
        if (x == HEROS.x && y == HEROS.y) return td[c];
        for (int d = 0; d < 4; d++) {
            int X = x - DX[d], Y = y - DY[d];
            if (X < 0 || Y < 0 || X >= W || Y >= H || td[Y * W + X] != 255 || type_de_case(X, Y) & 1 ||
                entite_en(X, Y) || (type_de_case(X, Y) & 4 && !(X == HEROS.x && Y == HEROS.y)))
                continue;
            td[Y * W + X] = d;
            q[b++] = Y * W + X;
        }
    }
    return -1;
}

static int sortie_vers(int to) { // première sortie à prendre pour rejoindre une carte
    static u8 q[NB_CARTES], fw[NB_CARTES];
    int a = 0, b = 0;
    memset(tm, 0, NB_CARTES);
    tm[partie.carte] = 1;
    q[b++] = partie.carte;
    fw[partie.carte] = 255;
    while (a < b) {
        int m = q[a++];
        if (m == to) return fw[m];
        for (int i = 0; i < CARTES[m].nb_passages; i++) {
            const Passage *w = &CARTES[m].passages[i];
            if (w->drapeau && !drapeau(w->drapeau)) continue;
            int t = w->genre == 2 ? partie.retour_carte : w->to;
            if (t >= NB_CARTES || tm[t]) continue;
            tm[t] = 1;
            fw[t] = m == partie.carte ? i : fw[m];
            q[b++] = t;
        }
    }
    return -1;
}

static int train; // mode naturel : après une défaite, s'entraîner dans l'herbe jusqu'à ce niveau

static int vers_les_herbes(void) { // va vers une carte sauvage, puis s'y promène
    static u8 gx, gy;
    static int wm = -1;
    int L = partie.equipe[0].niveau;
    if (partie.carte != wm || hasard(400) == 0) {
        int b = -1, bs = -999;
        for (int m = 0; m < NB_CARTES; m++) {
            if (!CARTES[m].sauvages[0].w) continue;
            int h = CARTES[m].sauvages[0].hi, s = h > L + 3 ? -h : h;
            if (s > bs && (m == partie.carte || sortie_vers(m) >= 0)) bs = s, b = m;
        }
        wm = b;
        if (b < 0) return -1;
    }
    if (partie.carte != wm) {
        int h = sortie_vers(wm);
        if (h < 0) return -1;
        int d = chemin_vers(carte->passages[h].x, carte->passages[h].y, 0);
        return d == 4 ? (carte->passages[h].genre == 2 ? 0 : HEROS.dir) : d;
    }
    for (int k = 0; k < 60; k++) {
        if (gx < carte->w && gy < carte->h && !(gx == HEROS.x && gy == HEROS.y) &&
            (type_de_case(gx, gy) & (carte->sombre ? 0 : 2) ||
             (carte->sombre && !(type_de_case(gx, gy) & 5)))) {
            int d = chemin_vers(gx, gy, 0);
            if (d >= 0 && d < 4) return d;
        }
        gx = hasard(carte->w);
        gy = hasard(carte->h);
    }
    return -1;
}

#ifdef NATUREL
static int fort(void) { // niveau du plus fort de l'équipe
    int n = 0;
    for (int i = 0; i < partie.nb_equipe; i++)
        if (partie.equipe[i].niveau > n) n = partie.equipe[i].niveau;
    return n;
}
#endif

static const u16 *t_scr;
static int t_wait;

// Touches que presse le robot à cette image.
static u16 touches_robot(void) {
#ifdef ANNEXES
    static u32 ta;
    ta++;
    if (t_scr) {
        if (++t_wait % 8) return 0;
        if (!*t_scr) {
            t_scr = 0;
            return 0;
        }
        return *t_scr++;
    }
    if (en_combat && allie.echo && adverse.echo && allie.echo->pv && adverse.echo->pv) {
        int k = meilleure_capacite(&allie, &adverse, 1);
        for (int i = 1; i < 4; i++)
            if (allie.echo->capacites[i] == k) {
                allie.echo->capacites[i] = allie.echo->capacites[0];
                allie.echo->capacites[0] = k;
            }
    }
    if (en_combat && allie.echo && !allie.echo->pv && ta % 8 == 2) {
        u32 z = ta / 8 * 2654435761u >> 30;
        return z == 0 ? T_GAUCHE : z == 1 ? T_DROITE : z == 2 ? T_HAUT : T_BAS;
    }
    return ta % 8 == 0 ? T_A : 0;
#endif
    static u8 g;
    static u32 t, stuck;
    t++;
    bilan[3] = t;
    bilan[4] = partie.carte;
    bilan[5] = HEROS.x;
    bilan[6] = HEROS.y;
    bilan[2] = g;
    bilan[9] = en_combat ? 1 : fondu ? 2 : ecran_ui[((150 >> 3) * 30 + 15) * 8 + 6] ? 3 : 4;
    if (ecran_ui[((150 >> 3) * 30 + 15) * 8 + 6] || en_combat || fondu) {
        static u8 ob;
        if (en_combat && !ob) bilan[8]++;
        ob = en_combat;
        if (en_combat && allie.echo && adverse.echo && allie.echo->pv && adverse.echo->pv) {
            int k = meilleure_capacite(&allie, &adverse, 1);
            for (int i = 1; i < 4; i++)
                if (allie.echo->capacites[i] == k) {
                    allie.echo->capacites[i] = allie.echo->capacites[0];
                    allie.echo->capacites[0] = k;
                }
        }
        if (en_combat && allie.echo && !allie.echo->pv && t % 8 == 2) {
            u32 z = t / 8 * 2654435761u >> 30;
            return z == 0 ? T_GAUCHE : z == 1 ? T_DROITE : z == 2 ? T_HAUT : T_BAS;
        }
        return t % 8 == 0 ? T_A : t % 8 == 4 ? T_START : 0;
    }
    if (!carte || HEROS.px != HEROS.x * 16 || HEROS.py != HEROS.y * 16) return touches & ~T_A & ~T_START;
    while (g < NB_BUTS && drapeau(BUTS[g].drapeau)) {
        bilan[16 + g] = partie.equipe[0].niveau << 16 | partie.nb_equipe;
        g++;
    }
    if (perdu) {
        perdu = 0;
        bilan[7]++;
        train = partie.equipe[0].niveau + 2;
#ifdef NATUREL
        train = fort() + 1;
#endif
    }
#ifdef NATUREL
    {
        static const u8 at[] = {11, 13, 17, 26, 40},
                        ty[] = {SP_BAVARDEAU, SP_GRIBOU, SP_TOHUBOHU, SP_LOUBROUILLARD, SP_CHAUDRONDE};
        int L = partie.equipe[0].niveau; // les captures qu'un joueur ferait en route
        if (partie.nb_equipe && partie.nb_equipe < 6 && g >= at[partie.nb_equipe - 1])
            accueille(nouvel_echo(ty[partie.nb_equipe - 1], L > 3 ? L - 2 : 3));
        for (int i = 1; i < partie.nb_equipe; i++)
            if (partie.equipe[0].niveau < partie.equipe[i].niveau && 0) {}
    }
    // comme un joueur : le plus faible devant pour s'entraîner, le plus fort devant pour l'histoire
    if (partie.nb_equipe) {
        int k = 0;
        for (int i = 1; i < partie.nb_equipe; i++) {
            int a = partie.equipe[i].niveau, b = partie.equipe[k].niveau;
            if (a < train - 5 ? a < b : b >= train - 5 && a > b) k = i;
        }
        if (k) {
            Echo z = partie.equipe[0];
            partie.equipe[0] = partie.equipe[k];
            partie.equipe[k] = z;
        }
    }
    if (partie.nb_equipe && (partie.equipe[0].niveau < train - 5 || fort() < train)) {
        if (partie.equipe[0].pv * 2 < pv_max(&partie.equipe[0])) soigne_tout();
        int d = vers_les_herbes();
        if (d >= 0) return (1 << (d == 0 ? 7 : d == 1 ? 6 : d == 2 ? 5 : 4)) | T_B;
    }
#endif
    if (g >= NB_BUTS) {
        bilan[10] = 0xF1F1F1F1;
        return 0;
    }
#ifndef NATUREL
    int faible = partie.equipe[0].niveau < BUTS[g].niveau; // seuls ceux qui se battent progressent : on suit toute l'équipe
    for (int i = 1; i < partie.nb_equipe && i < 3; i++) faible |= partie.equipe[i].niveau < BUTS[g].niveau - 2;
    if (BUTS[g].niveau && partie.nb_equipe && faible) {
        Echo *m = &partie.equipe[0];
        bilan[136 + g] = m->niveau;
        if (m->niveau < BUTS[g].niveau) *m = nouvel_echo(partie.depart * 3 + (BUTS[g].niveau >= 28 ? 2 : BUTS[g].niveau >= 14),
                         BUTS[g].niveau);
        int L = BUTS[g].niveau - 2;
        partie.equipe[1] = nouvel_echo(L >= 36 ? SP_CHAUDRONDE : L >= 16 ? SP_ORATEIGLE : SP_BAVARDEAU, L);
        partie.equipe[2] = nouvel_echo(L >= 36 ? SP_LOUBROUILLARD : L >= 17 ? SP_TOHUBOHU : SP_GRIBOU, L);
        if (L >= 36 && partie.nb_equipe < 5) {
            partie.equipe[3] = nouvel_echo(SP_KALLIGRAKEN, L);
            partie.equipe[4] = nouvel_echo(SP_MONTAGRAVE, L);
            partie.nb_equipe = 5;
        }
        if (partie.nb_equipe < 3) partie.nb_equipe = 3;
    }
#endif
    if (partie.nb_equipe && partie.equipe[0].pv * 2 < pv_max(&partie.equipe[0])) {
        soigne_tout();
        bilan[11]++;
    }
    t_arene = BUTS[g].action == ev_champ;
    int gm = -1, gx = 0, gy = 0;
    void (*fn)(void) = BUTS[g].action;
    for (int p = 0; p < 2 && gm < 0; p++) {
        if (p) fn = ev_octave; // but hors d'atteinte à pied : prendre le bateau
        for (int m = 0; m < NB_CARTES; m++)
            for (int i = 0; i < CARTES[m].nb_personnages; i++) {
                const Personnage *n = &CARTES[m].personnages[i];
                if (n->action == fn && est_visible(n) && (gm != partie.carte) &&
                    (m == partie.carte || sortie_vers(m) >= 0)) {
                    gm = m;
                    gx = n->x;
                    gy = n->y;
                }
            }
    }
    if (gm < 0) {
        bilan[12] = 2000 + g;
        return 0;
    }
    int d;
    if (partie.carte == gm) {
        for (int i = 0; i < carte->nb_personnages; i++)
            if (carte->personnages[i].action == fn && entites[i + 2].actif) {
                gx = entites[i + 2].x;
                gy = entites[i + 2].y;
            }
        d = chemin_vers(gx, gy, 1);
        if (d == 4) {
            int f = gy > HEROS.y ? 0 : gy < HEROS.y ? 1 : gx < HEROS.x ? 2 : 3;
            if (HEROS.dir == f) return t % 8 == 0 ? T_A : 0;
            return 1 << (f == 0 ? 7 : f == 1 ? 6 : f == 2 ? 5 : 4);
        }
    } else {
        int h = sortie_vers(gm);
        if (h < 0 || h >= carte->nb_passages) {
            bilan[12] = 1000 + gm;
            return 0;
        }
        d = chemin_vers(carte->passages[h].x, carte->passages[h].y, 0);
        if (d == 4) d = carte->passages[h].genre == 2 ? 0 : HEROS.dir;
    }
    if (d < 0) {
        if (++stuck > 400) {
            bilan[12] = 1;
        }
        return 0;
    }
    stuck = 0;
    return (1 << (d == 0 ? 7 : d == 1 ? 6 : d == 2 ? 5 : 4)) | T_B;
}
#ifdef __wasm__
__attribute__((export_name("tstat"))) volatile u32 *w_ts(void) { return bilan; }
#endif
