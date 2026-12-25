// La Tour sans fin, le but de l'après-jeu. On monte avec trois Échos copiés au niveau 50, étage après étage,
// sans Sac ni expérience. Après chaque victoire, une faveur à choisir parmi trois. L'équipe d'origine attend en bas.
//
// Ce que le combat doit savoir est dans en_tour (combat/regles.c).

#define NIVEAU_TOUR 50

enum {
    FV_SOUPE,
    FV_MAIN,
    FV_COUP,
    FV_PRET,
    FV_SOUFFLE,
    FV_VUE,
    FV_LECON,
    FV_ECHANGE,
    FV_PARI,
    FV_FESTIN,
    FV_FUREUR,
    FV_CARAPACE,
    FV_PACTE,
    NB_FAVEURS
};

typedef struct {
    const char *nom, *effet;
    u8 image, prix; // prix : la faveur se paie
} Faveur;

static const Faveur FAVEURS[NB_FAVEURS] = {
    {"Soupe partagée", "Ceux qui tiennent debout reprennent 30 % de leurs PV.", IT_SOUPE, 0},
    {"Main tendue", "Ranime un Écho, avec la moitié de ses PV.", IT_VIF, 0},
    {"Coup sûr", "Tes coups font 10 % de plus, jusqu'au bout.", IT_GANT, 0},
    {"Objet prêté", "Un Écho porte cet objet le temps de monter.", IT_PANIER, 0},
    {"Souffle coupé", "Les adversaires commencent avec 3 points de Souffle en moins.", IT_BRUIT, 0},
    {"Longue-vue", "Regarde les trois prochains étages, et saute l'un d'eux.", IT_LOUPE, 0},
    {"Leçon", "Un Écho gagne 2 niveaux.", IT_PAGE, 0},
    {"Échange", "Prends le dernier vaincu à la place d'un des tiens.", IT_FIL, 0},
    {"Pari", "Étage suivant plus dur. Gagne-le, et choisis deux faveurs.", IT_TREFLE, 1},
    {"Grand festin", "Tous les PV reviennent. Mais les adversaires gagnent 2 niveaux.", IT_MIEL, 1},
    {"Fureur", "Tes coups : 20 % de plus. Ceux qu'on te porte : 10 % de plus.", IT_POIVRE, 1},
    {"Carapace", "Les coups que tu reçois font 10 % de moins.", IT_ECHARPE, 0},
    {"Pacte", "Un Écho gagne 5 niveaux. Les deux autres perdent un cinquième de leurs PV.", IT_ECLAT, 1}};

// les thèmes d'étage
enum { TH_EQUILIBRE, TH_HUMEUR, TH_VIFS, TH_GEANT, TH_MURS, TH_COGNEURS, TH_FOULE, NB_THEMES };

typedef struct {
    const char *nom, *avant, *apres;
    s8 portrait;
    u8 espece[3];
} Gardien;

// Un gardien tous les dix étages, dans cet ordre, puis on recommence. À partir du trentième, un Premier Mot.
static const Gardien GARDIENS[] = {
    {"Isidore", "Tiens, @ ! Je pensais être seul à aimer les escaliers. On se mesure ?",
     "Belle leçon. Monte, je garde ta place au chaud.", 3, {SP_CHUTMITE, SP_SCARABULLE, SP_LOGIBOU}},
    {"Vérane", "Je ne vais pas te mentir : je ne compte pas te laisser passer.",
     "Tu as gagné, et je le dis. Sans détour.", 4, {SP_ORATEIGLE, SP_CALCULOT, SP_LEXICARABE}},
    {"Baptiste", "Regarde bien leurs pattes, @. Les miens sont reposés. Et les tiens ?",
     "Prends soin d'eux. La suite est haute.", 5, {SP_PANDAMOUR, SP_MONOMUET, SP_AXIARQUE}},
    {"Vesper", "La Tour répète ce qu'on lui dit. Moi, je dis : tu n'iras pas plus haut.",
     "Encore raté. Ça me fait presque plaisir.", 6, {SP_FLORILGE, SP_ORATEIGLE, SP_AXIARQUE}},
    {"Noé", "Devine qui est monté par l'escalier de service ? Allez, en garde !",
     "Bon. Je redescends m'entraîner. Ne le dis à personne.", 2, {SP_CARILLOURD, SP_KALLIGRAKEN, SP_AXIARQUE}}};
#define NB_GARDIENS (int)(sizeof GARDIENS / sizeof *GARDIENS)

static struct {
    u16 etage, saute, avant; // saute : étage qu'on passera sans combattre ; avant : le record au départ
    u32 graine;
    u8 festin, pari, faveurs[NB_FAVEURS];
    Echo vaincu;
} monte;

static Echo equipe_gardee[6]; // la vraie équipe, rendue telle quelle en redescendant
static u8 nb_gardee;

#ifdef ANNEXES
static u8 tour_robot;      // 1 : le robot choisit au hasard
static u16 tour_robot_max; // le robot redescend au premier palier à partir de cet étage
#endif

// ---- les étages

// Un tirage qui ne dépend que de l'ascension et de l'étage : la Longue-vue peut l'annoncer à l'avance.
static u32 sort_etage(int f, u32 n) {
    u32 h = (monte.graine ^ (u32)f * 2654435761u) * 2246822519u;
    h ^= h >> 15;
    h *= 3266489917u;
    return (h >> 13) % n;
}

// Doucement jusqu'au trentième étage, puis un niveau par étage.
static int niveau_etage(int f) {
    int l = 45 + (f <= 30 ? (f - 1) / 2 : f - 16) + monte.festin * 2 + (monte.pari ? 4 : 0);
    return l > 100 ? 100 : l;
}

static int est_gardien(int f) { return f % 10 == 0; }

static int theme_etage(int f) { return f < 4 ? TH_EQUILIBRE : (int)sort_etage(f, NB_THEMES); }

static int humeur_etage(int f) { return sort_etage(f + 977, 6); }

// L'annonce d'un étage, en une ligne.
static const char *annonce_etage(int f) {
    static const char *const T[NB_THEMES] = {"Une équipe équilibrée",   "",           "Tous rapides",
                                             "Un seul, très fort",      "Tous des murs", "Tous des cogneurs",
                                             "La foule, un peu plus faible"};
    if (est_gardien(f)) return formate("Le gardien : %s", GARDIENS[(f / 10 - 1) % NB_GARDIENS].nom);
    int t = theme_etage(f);
    return t == TH_HUMEUR ? formate("Tous d'humeur %s", HUMEURS[humeur_etage(f)]) : T[t];
}

// Combien d'adversaires attendent à l'étage f.
static int nombre_etage(int f) {
    int t = theme_etage(f);
    if (est_gardien(f)) return 3;
    if (t == TH_GEANT) return 1;
    int n = f < 6 ? 1 : f < 16 ? 2 : 3;
    return t == TH_FOULE ? n + (n < 3) : n;
}

// Une espèce sauvage (jamais rare ni légendaire) qui colle au thème, à sa forme de ce niveau.
static int tire_espece(int theme, int humeur, int lv) {
    int sp = 0;
    for (int essai = 0; essai < 300; essai++) {
        int k = hasard(NB_ESPECES);
        if (ESPECES[k].facilite <= 45 || est_legendaire(k) || (k && ESPECES[k - 1].evolue_a)) continue;
        sp = forme_adulte(k, lv);
        const Espece *e = &ESPECES[sp];
        if (theme == TH_HUMEUR && e->type != humeur) continue;
        if (theme == TH_VIFS && e->base[3] < 85) continue;
        if (theme == TH_MURS && e->base[2] < 85) continue;
        if (theme == TH_COGNEURS && e->base[1] < 90) continue;
        break;
    }
    return sp;
}

static void adversaire_etage(int i, int sp, int lv, int talent) {
    Echo *m = &en_tour.ennemis[i];
    *m = nouvel_echo(sp, lv);
    m->talent = talent;
    m->pv = pv_max(m);
}

// Compose les adversaires de l'étage f.
static void prepare_etage(int f, Dresseur *t) {
    int lv = niveau_etage(f), n = nombre_etage(f), th = theme_etage(f), h = humeur_etage(f);
    memset(t, 0, sizeof *t);
    t->nom = "La Tour";
    t->portrait = -1;
    t->avant = t->apres = "";
    en_tour.nb = n;
    if (est_gardien(f)) {
        const Gardien *g = &GARDIENS[(f / 10 - 1) % NB_GARDIENS];
        t->nom = g->nom;
        t->lumens = 1600; // sa musique
        for (int i = 0; i < 3; i++) {
            int sp = g->espece[i];
            if (est_legendaire(sp)) // avant le trentième étage, un autre prend sa place
                sp = f < 30 ? tire_espece(TH_EQUILIBRE, 0, lv)
                            : SP_LEGENDE + (int)sort_etage(f, NB_ESPECES - SP_LEGENDE);
            else
                sp = forme_adulte(sp, lv + 2);
            adversaire_etage(i, sp, lv + 2 > 100 ? 100 : lv + 2, 31);
        }
        return;
    }
    if (th == TH_GEANT) lv = lv + 7 > 100 ? 100 : lv + 7;
    if (th == TH_FOULE) lv -= 4;
    for (int i = 0; i < n; i++) {
        int sp = 0;
        for (int essai = 0; essai < 8; essai++) { // l'équipe équilibrée évite les humeurs en double
            sp = tire_espece(th, h, lv);
            int double_ = 0;
            for (int j = 0; j < i; j++) double_ |= ESPECES[en_tour.ennemis[j].espece].type == ESPECES[sp].type;
            if (!double_ || th != TH_EQUILIBRE) break;
        }
        int talent = hasard(8) + (f > 23 ? 23 : f);
        adversaire_etage(i, sp, lv, th == TH_GEANT ? 31 : talent > 31 ? 31 : talent);
    }
}

// ---- les écrans

// Attend une des touches demandées.
static void attend_touche(u16 masque) {
    do image_suivante();
    while (!(touches_neuves & masque));
}

// Les trois Échos de l'ascension : nom, PV, et ce qu'ils portent.
static void bande_equipe(int y) {
    for (int i = 0; i < partie.nb_equipe; i++) {
        Echo *m = &partie.equipe[i];
        int x = 5 + i * 79;
        rectangle(x, y, 74, 20, ENCRE);
        rectangle(x + 1, y + 1, 72, 18, CREME);
        ecrit(x + 4, y + 1, nom_de(m), m->pv ? ENCRE : ROUGE);
        barre(x + 5, y + 14, 64, m->pv, pv_max(m));
    }
}

// Un nombre en grands chiffres, centré sur x.
static void grand_nombre(int x, int y, int n, int e, u32 c) {
    char b[8];
    ajoute_nombre(b, n);
    int w = 0;
    for (const char *s = b; *s; s++) w += largeur_lettre(*s) * e;
    x -= w / 2;
    for (const char *s = b; *s; s++) {
        const u16 *g = font_rows + (u8)*s * 12;
        for (int j = 0; j < 11; j++)
            for (int i = 0; i < g[0]; i++)
                if (g[j + 1] >> (g[0] - 1 - i) & 1) rectangle(x + i * e, y + j * e, e, e, c);
        x += largeur_lettre(*s) * e;
    }
}

// L'ambiance change tous les dix étages.
static int ambiance_etage(int f) {
    static const u8 A[] = {MOOD_TOWER, MOOD_CAVE,   MOOD_DUSK,  MOOD_SNOW,  MOOD_ENGLOUTI,
                           MOOD_LAVA,  MOOD_BIBLI,  MOOD_MARSH, MOOD_SAND,  MOOD_BLANC};
    return A[(f - 1) / 10 % (int)sizeof A];
}

static void fond_etage(int f) {
    en_tour.decor = ambiance_etage(f) + 1;
    cache_sprites(0, NB_SPRITES);
    charge_decor_de_combat();
    palette_ui();
    efface_ecran();
    rectangle(0, 112, 240, 48, NUIT); // sous l'horizon, les décors de combat sont vides
    charge_particules();
}

// Le héros et les siens gravissent l'escalier. A passe.
static void montee(int f) {
    fond_etage(f);
    int look = HEROS.apparence;
    memcpy(palette + 256 + 8 * 16, look_pal + look * 16, 32);
    for (int i = 0; i < partie.nb_equipe; i++) {
        charge_dessin(512 + i * 16, &partie.equipe[i], VUE_ICONE);
        memcpy(palette + 256 + (9 + i) * 16, couleurs_de(&partie.equipe[i]), 32);
    }
    joue_son(SON_PORTE);
    for (int t = 0; t < 110; t++) {
        int d = t / 2 % 24; // l'escalier descend sous leurs pieds
        rectangle(0, 56, 240, 56, 0);
        rectangle(0, 112, 240, 48, NUIT);
        for (int k = 0; k < 13; k++) {
            int x = k * 24 - d, y = 152 - k * 8 + d / 3;
            rectangle(x, y, 24, 160 - y, ENCRE);
            rectangle(x, y, 24, 2, ROSE);
            rectangle(x, y + 2, 24, 2, ORANGE);
            rectangle(x, y + 4, 1, 156 - y, SOMBRE);
        }
        for (int i = -1; i < partie.nb_equipe; i++) { // -1 : le héros, en tête
            int px = i < 0 ? 132 : 100 - i * 30, k = (px + 8 + d) / 24, sol = 152 - k * 8 + d / 3,
                saut = (t + i * 5) / 6 & 1;
            if (i < 0) {
                charge_sprites_avec(560, look_gfx + (look * 9 + 6 + (t / 6 & 1) + 1) * 64, 64);
                place_sprite(0, px, sol - 32 - saut, 560, 1, 8, 0);
                sprites[0].miroir = 1;
            } else
                place_sprite(1 + i, px - 8, sol - 30 - saut * 2, 512 + i * 16, 2, 9 + i, 0);
        }
        ecrit_au_centre(121, 5, "Étage", ENCRE);
        ecrit_au_centre(120, 4, "Étage", BLANC);
        if (!t) {
            grand_nombre(123, 19, f, 3, ENCRE);
            grand_nombre(120, 16, f, 3, BLANC);
        }
        if (!t) fondu_vers(0);
        image_suivante();
        if (t > 8 && touches_neuves & (T_A | T_B)) break;
    }
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
}

// Ce qui attend derrière la porte. A : monter combattre.
static void annonce_combat(int f, const Dresseur *t) {
    fond_etage(f);
    cadre(4, 4, 232, 106);
    ecrit_au_centre(120, 10, formate("Étage %d", f), ORANGE);
    rectangle(60, 25, 120, 1, ORANGE);
    int n = en_tour.nb, lv = en_tour.ennemis[0].niveau;
    if (est_gardien(f)) {
        const Gardien *g = &GARDIENS[(f / 10 - 1) % NB_GARDIENS];
        ecrit(84, 30, annonce_etage(f), ENCRE);
        ecrit_lignes(84, 45, 144, formate(g->avant), GRIS, 12);
        charge_sprites(448, face_gfx + g->portrait * 512, 512);
        memcpy(palette + 256 + 15 * 16, face_pal + g->portrait * 16, 32);
        rectangle(11, 29, 68, 68, ENCRE);
        rectangle(12, 30, 66, 66, ORANGE);
        rectangle(13, 31, 64, 64, NUIT);
        place_sprite(0, 13, 31, 448, 3, 15, 0);
    } else {
        ecrit_au_centre(120, 36, annonce_etage(f), ENCRE);
        ecrit_au_centre(120, 56, formate(n > 1 ? "%d adversaires, niveau %d" : "%d adversaire, niveau %d", n, lv),
                        GRIS);
        for (int i = 0; i < n; i++) { // une ombre par adversaire
            int x = 120 - n * 18 + i * 36;
            rectangle(x + 6, 76, 24, 24, NUIT);
            rectangle(x + 4, 80, 28, 16, NUIT);
            ecrit_au_centre(x + 18, 82, "?", BLANC);
        }
    }
    if (monte.pari) ecrit_au_centre(120, 93, "Le pari : adversaires plus forts.", ROUGE);
    bande_equipe(117);
    ecrit(8, 145, "A : au combat", CLAIR);
    fondu_vers(0);
    attend_touche(T_A);
    joue_son(SON_OK);
    cache_sprites(0, 1);
}

// Le gardien battu a un mot.
static void salut_du_gardien(int f) {
    const Gardien *g = &GARDIENS[(f / 10 - 1) % NB_GARDIENS];
    fond_etage(f);
    cadre(4, 30, 232, 84);
    charge_sprites(448, face_gfx + g->portrait * 512, 512);
    memcpy(palette + 256 + 15 * 16, face_pal + g->portrait * 16, 32);
    rectangle(11, 37, 68, 68, ENCRE);
    rectangle(13, 39, 64, 64, NUIT);
    place_sprite(0, 13, 39, 448, 3, 15, 0);
    ecrit(86, 40, g->nom, ORANGE);
    ecrit_lignes(86, 56, 142, formate(g->apres), ENCRE, 13);
    fondu_vers(0);
    attend_touche(T_A);
    fondu_vers(16);
    cache_sprites(0, 1);
}

// Les faveurs déjà prises, en une ligne.
static void rappel_faveurs(int y) {
    static const u8 R[] = {FV_COUP, FV_FUREUR, FV_CARAPACE, FV_SOUFFLE, FV_FESTIN, FV_PARI};
    int x = 6;
    for (int i = 0; i < (int)sizeof R; i++) {
        int k = R[i], n = monte.faveurs[k];
        if (k == FV_PARI ? !monte.pari : !n) continue;
        const char *s = k != FV_PARI && n > 1 ? formate("%s x%d", FAVEURS[k].nom, n) : FAVEURS[k].nom;
        if (x + largeur_texte(s) > 236) break;
        x = ecrit(x, y, s, CLAIR) + 8;
    }
    if (x == 6) ecrit(x, y, "Aucune faveur en cours.", CLAIR);
}

// ---- les faveurs

static int debout(void) {
    int n = 0;
    for (int i = 0; i < partie.nb_equipe; i++) n += partie.equipe[i].pv != 0;
    return n;
}

// Cette faveur a-t-elle un sens maintenant ?
static int faveur_possible(int k) {
    switch (k) {
        case FV_SOUPE:
            for (int i = 0; i < partie.nb_equipe; i++)
                if (partie.equipe[i].pv && partie.equipe[i].pv < pv_max(&partie.equipe[i])) return 1;
            return 0;
        case FV_MAIN: return debout() < partie.nb_equipe;
        case FV_COUP: return en_tour.plus < 5;
        case FV_SOUFFLE: return en_tour.souffle < 6;
        case FV_VUE: return monte.saute <= monte.etage;
        case FV_ECHANGE: return monte.vaincu.niveau && !est_legendaire(monte.vaincu.espece);
        case FV_FUREUR: return en_tour.plus < 4;
        case FV_CARAPACE: return en_tour.moins < 3;
    }
    return 1;
}

// Un objet à prêter : ceux qui se portent et servent en combat.
static int objet_a_preter(void) {
    static const u8 L[] = {IT_EMBLEME, IT_TOUPIE, IT_ATTRAPE, IT_CLOCHE,    IT_MEDAILLON, IT_ENCRIER, IT_GANT,
                           IT_ECHARPE, IT_SEMELLES, IT_MOUSSE, IT_HARMONICA, IT_RUBAN,    IT_BONNET,  IT_CAPE,
                           IT_LOUPE,   IT_TREFLE};
    return L[hasard(sizeof L)];
}

// Sur quel Écho ? Rend -1 si on renonce. tombe : seulement un Écho à terre.
static int choisit_cible(int tombe) {
#ifdef ANNEXES
    if (tour_robot) {
        int i;
        do i = hasard(partie.nb_equipe);
        while (tombe && partie.equipe[i].pv);
        return i;
    }
#endif
    if (tombe && debout() == partie.nb_equipe - 1)
        for (int i = 0;; i++)
            if (!partie.equipe[i].pv) return i;
    for (;;) {
        int i = menu_equipe(3);
        if (i < 0 || !tombe || !partie.equipe[i].pv) return i;
        joue_son(SON_NON);
    }
}

static void gagne_niveaux(Echo *m, int n) {
    int h = pv_max(m);
    m->niveau = m->niveau + n > 100 ? 100 : m->niveau + n;
    if (m->pv) m->pv += pv_max(m) - h;
}

// La Longue-vue : les trois étages suivants, et celui qu'on passera.
static int longue_vue(void) {
    int c = 0, f = monte.etage;
    for (;;) {
        fond_menu("Longue-vue");
        for (int i = 0; i < 3; i++) {
            int y = 24 + i * 34;
            cadre(6, y, 228, 30);
            if (i == c) rectangle(12, y + 6, 216, 18, ORANGE);
            ecrit(18, y + 9, formate("Étage %d", f + 1 + i), i == c ? BLANC : GRIS);
            ecrit(84, y + 9, annonce_etage(f + 1 + i), i == c ? BLANC : ENCRE);
        }
        ecrit(8, 130, est_gardien(f + 1 + c) ? "On ne passe pas devant un gardien." : "A : sauter cet étage.", CLAIR);
        ecrit(8, 145, "B : retour", CLAIR);
        fondu_vers(0);
        attend_touche(T_A | T_B | T_HAUT | T_BAS);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_HAUT) c = (c + 2) % 3;
        if (touches_neuves & T_BAS) c = (c + 1) % 3;
        if (touches_neuves & T_B) return 0;
        if (touches_neuves & T_A) {
#ifdef ANNEXES
            if (tour_robot)
                while (est_gardien(f + 1 + c)) c = (c + 1) % 3;
#endif
            if (!est_gardien(f + 1 + c)) {
                monte.saute = f + 1 + c;
                return 1;
            }
            joue_son(SON_NON);
        }
    }
}

// Applique la faveur k. Rend 0 si le joueur renonce, pour en choisir une autre.
static int applique_faveur(int k, int objet) {
    int i = 0;
    Echo *m;
    switch (k) {
        case FV_SOUPE:
        case FV_FESTIN:
            for (i = 0; i < partie.nb_equipe; i++) {
                m = &partie.equipe[i];
                int x = pv_max(m), h = m->pv + x * 3 / 10;
                if (k == FV_FESTIN)
                    m->pv = x;
                else if (m->pv)
                    m->pv = h > x ? x : h;
            }
            if (k == FV_FESTIN) monte.festin++;
            break;
        case FV_MAIN:
            if ((i = choisit_cible(1)) < 0) return 0;
            partie.equipe[i].pv = pv_max(&partie.equipe[i]) / 2;
            break;
        case FV_COUP: en_tour.plus++; break;
        case FV_PRET:
            if ((i = choisit_cible(0)) < 0) return 0;
            partie.equipe[i].porte = objet + 1; // une copie : rien ne sort du sac
            break;
        case FV_SOUFFLE: en_tour.souffle += 3; break;
        case FV_VUE:
            if (!longue_vue()) return 0;
            break;
        case FV_LECON:
            if ((i = choisit_cible(0)) < 0) return 0;
            gagne_niveaux(&partie.equipe[i], 2);
            break;
        case FV_ECHANGE:
            if ((i = choisit_cible(0)) < 0) return 0;
            m = &partie.equipe[i];
            *m = monte.vaincu;
            m->niveau = NIVEAU_TOUR;
            m->pv = pv_max(m);
            monte.vaincu.niveau = 0;
            break;
        case FV_PARI: monte.pari = 2; break; // 2 : posé ; il vaut pour le prochain combat
        case FV_FUREUR:
            en_tour.plus += 2;
            en_tour.moins--;
            break;
        case FV_CARAPACE: en_tour.moins++; break;
        case FV_PACTE:
            if ((i = choisit_cible(0)) < 0) return 0;
            gagne_niveaux(&partie.equipe[i], 5);
            for (int j = 0; j < partie.nb_equipe; j++) {
                m = &partie.equipe[j];
                if (j == i || !m->pv) continue;
                int d = pv_max(m) / 5;
                m->pv = m->pv > d ? m->pv - d : 1;
            }
            break;
    }
    monte.faveurs[k]++;
    joue_son(SON_OBTENU);
    return 1;
}

// Une carte à trois propositions : on en prend une.
static void choisit_faveur(int reste) {
    u8 id[3], objet = objet_a_preter();
    for (int i = 0; i < 3; i++) {
        int k, pris;
        do {
            k = hasard(NB_FAVEURS);
            pris = !faveur_possible(k);
            for (int j = 0; j < i; j++) pris |= id[j] == k;
        } while (pris);
        id[i] = k;
    }
    int c = 0;
#ifdef ANNEXES
    if (tour_robot == 1) c = hasard(3);
    if (tour_robot == 2) { // le joueur avisé : ce qui renforce d'abord
        static const u8 NOTE[NB_FAVEURS] = {6, 7, 10, 8, 5, 4, 9, 1, 0, 3, 8, 10, 6};
        int bas = 0;
        for (int i = 0; i < partie.nb_equipe; i++) bas += partie.equipe[i].pv * 2 < pv_max(&partie.equipe[i]);
        for (int i = 1; i < 3; i++) {
            int a = NOTE[id[i]] + (bas > 1 && id[i] == FV_SOUPE ? 8 : 0),
                b = NOTE[id[c]] + (bas > 1 && id[c] == FV_SOUPE ? 8 : 0);
            if (a > b) c = i;
        }
    }
#endif
    for (;;) {
        const Faveur *v = &FAVEURS[id[c]];
        fond_menu(reste > 1 ? "Choisis deux faveurs" : "Choisis une faveur");
        ecrit_a_droite(232, 2, formate("Étage %d", monte.etage), BLANC);
        for (int i = 0; i < 3; i++) {
            const Faveur *w = &FAVEURS[id[i]];
            int x = 5 + i * 79, y = i == c ? 21 : 24;
            cadre(x, y, 74, 70);
            if (i == c) rectangle(x + 5, y + 5, 64, 60, ORANGE);
            rectangle(x + 19, y + 7, 36, 34, ENCRE);
            rectangle(x + 20, y + 8, 34, 32, i == c ? CREME : CLAIR);
            dessine_objet(i, id[i] == FV_PRET ? objet : w->image, 512 + i * 16, x + 21, y + 8, 1);
            const char *nom = id[i] == FV_PRET ? OBJETS[objet].nom : w->nom;
            if (largeur_texte(nom) <= 66)
                ecrit_au_centre(x + 37, y + 47, nom, i == c ? BLANC : ENCRE);
            else
                ecrit_lignes(x + 6, y + 41, 64, nom, i == c ? BLANC : ENCRE, 11);
            if (w->prix) { // un coin rouge : celle-là se paie
                rectangle(x + 59, y + 6, 9, 11, ROUGE);
                ecrit(x + 62, y + 6, "!", BLANC);
            }
        }
        cadre(4, 94, 232, 34);
        ecrit_lignes(11, 98, 220,
                     id[c] == FV_PRET ? formate("%s : %s", OBJETS[objet].nom, OBJETS[objet].description) : v->effet,
                     v->prix ? ROUGE : ENCRE, 12);
        rappel_faveurs(128);
        bande_equipe(140);
        fondu_vers(0);
        attend_touche(T_A | T_GAUCHE | T_DROITE);
        if (touches_neuves & T_GAUCHE) c = (c + 2) % 3;
        if (touches_neuves & T_DROITE) c = (c + 1) % 3;
        joue_son(SON_BOUGE);
        if (touches_neuves & T_A && applique_faveur(id[c], objet)) break;
    }
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
}

// Entre deux étages, ceux qui tiennent debout reprennent un quart de leurs PV.
static void reprend_souffle(void) {
    for (int i = 0; i < partie.nb_equipe; i++) {
        Echo *m = &partie.equipe[i];
        int x = pv_max(m), h = m->pv + x / 3;
        if (m->pv) m->pv = h > x ? x : h;
    }
}

// Un palier de repos. Rend 0 si l'on redescend.
static int palier(void) {
    for (int i = 0; i < partie.nb_equipe; i++) {
        Echo *m = &partie.equipe[i];
        int x = pv_max(m), h = m->pv ? m->pv + x / 2 : x / 3;
        m->pv = h > x ? x : h;
    }
    int c = 0;
#ifdef ANNEXES
    if (tour_robot && monte.etage >= tour_robot_max) c = 1;
#endif
    joue_son(SON_SOIN);
    for (;;) {
        static const char *const O[] = {"Continuer à monter", "Redescendre"};
        fond_etage(monte.etage);
        cadre(4, 4, 232, 100);
        ecrit_au_centre(120, 10, "Palier de repos", ORANGE);
        rectangle(60, 25, 120, 1, ORANGE);
        ecrit_lignes(14, 30, 214, "On souffle. Chacun reprend la moitié de ses PV, et qui était à terre se relève.",
                     ENCRE, 12);
        ecrit_au_centre(120, 56, formate("Étages passés : %d", monte.etage), GRIS);
        for (int i = 0; i < 2; i++) {
            int y = 70 + i * 14;
            if (i == c) rectangle(50, y, 140, 14, ORANGE);
            ecrit_au_centre(120, y, O[i], i == c ? BLANC : ENCRE);
        }
        rappel_faveurs(108);
        bande_equipe(122);
        fondu_vers(0);
        attend_touche(T_A | T_HAUT | T_BAS);
        joue_son(SON_BOUGE);
        if (touches_neuves & (T_HAUT | T_BAS)) c ^= 1;
        if (touches_neuves & T_A) break;
    }
    fondu_vers(16);
    efface_ecran();
    return !c;
}

// ---- le départ et le retour

// Choisit trois Échos de l'équipe. Rend 0 si l'on renonce.
static int choisit_trois(u8 *pris) {
    int c = 0, n = 0;
    u8 mis[6] = {0};
    for (;;) {
        fond_menu("Trois Échos pour monter");
        ecrit_a_droite(232, 2, formate("%d/3", n), BLANC);
        for (int i = 0; i < partie.nb_equipe; i++) {
            Echo *m = &partie.equipe[i];
            int x = 4 + (i & 1) * 118, y = 21 + (i >> 1) * 37;
            rectangle(x, y, 114, 35, ENCRE);
            rectangle(x + 1, y + 1, 112, 33, i == c ? ORANGE : mis[i] ? TURQUOISE : CREME);
            if (i == c) rectangle(x + 3, y + 3, 108, 29, mis[i] ? TURQUOISE : CREME);
            icone(i, m, x + 2, y + 1);
            ecrit(x + 37, y + 5, nom_de(m), ENCRE);
            int t = ESPECES[m->espece].type;
            rectangle(x + 37, y + 19, 54, 12, COULEUR_HUMEUR[t]);
            ecrit_au_centre(x + 64, y + 19, HUMEURS[t], ENCRE);
        }
        rectangle(66, 133, 108, 14, n < 3 ? SOMBRE : c == 6 ? ORANGE : CREME);
        ecrit_au_centre(120, 134, "Monter !", n < 3 ? GRIS : c == 6 ? BLANC : ENCRE);
        ecrit(8, 148, "A : choisir   START : monter   B : retour", CLAIR);
        fondu_vers(0);
        attend_touche(T_A | T_B | T_START | T_HAUT | T_BAS | T_GAUCHE | T_DROITE);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_B) break;
        if (n == 3 && (touches_neuves & T_START || (touches_neuves & T_A && c == 6))) {
            for (int i = 0, k = 0; i < partie.nb_equipe; i++)
                if (mis[i]) pris[k++] = i;
            cache_sprites(0, NB_SPRITES);
            efface_ecran();
            return 1;
        }
        if (c == 6) {
            if (touches_neuves & T_HAUT) c = partie.nb_equipe - 1;
            continue;
        }
        if (touches_neuves & T_GAUCHE && c) c--;
        if (touches_neuves & T_DROITE && c + 1 < partie.nb_equipe) c++;
        if (touches_neuves & T_HAUT && c > 1) c -= 2;
        if (touches_neuves & T_BAS) c = c + 2 < partie.nb_equipe ? c + 2 : 6;
        if (touches_neuves & T_A) {
            if (!mis[c] && n == 3) {
                joue_son(SON_NON);
                continue;
            }
            mis[c] ^= 1;
            n += mis[c] ? 1 : -1;
            if (mis[c]) { // le curseur file au suivant
                if (n == 3)
                    c = 6;
                else
                    do c = (c + 1) % partie.nb_equipe;
                    while (mis[c]);
            }
        }
    }
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
    return 0;
}

// Met l'équipe de côté, et prépare les trois copies qui montent.
static void commence_ascension(const u8 *pris) {
    memcpy(equipe_gardee, partie.equipe, sizeof equipe_gardee);
    nb_gardee = partie.nb_equipe;
    memset(&en_tour, 0, sizeof en_tour);
    memset(&monte, 0, sizeof monte);
    memset(partie.equipe, 0, sizeof partie.equipe);
    for (int i = 0; i < 3; i++) {
        Echo *m = &partie.equipe[i];
        *m = equipe_gardee[pris[i]];
        m->niveau = NIVEAU_TOUR;
        m->xp = m->au_repos = 0;
        m->pv = pv_max(m);
    }
    partie.nb_equipe = 3;
    en_tour.actif = 1;
    monte.graine = graine ^ (image * 2654435761u);
    monte.avant = partie.record_tour;
    if (partie.tours_montees < 0xFFFF) partie.tours_montees++;
}

// Rend l'équipe d'origine, au bit près.
static void finit_ascension(void) {
    memcpy(partie.equipe, equipe_gardee, sizeof equipe_gardee);
    partie.nb_equipe = nb_gardee;
    memset(&en_tour, 0, sizeof en_tour);
}

// Monte jusqu'à la défaite ou la redescente. Rend le nombre d'étages passés.
static int monte_la_tour(void) {
    int passes = 0;
    for (int f = 1; f < 1000; f++) {
        static Dresseur t;
        monte.etage = f;
        montee(f);
        if (monte.saute == f) {
            fond_etage(f);
            cadre(20, 50, 200, 50);
            ecrit_au_centre(120, 60, formate("Étage %d", f), ORANGE);
            ecrit_au_centre(120, 76, "Tu passes par l'escalier de service.", ENCRE);
            fondu_vers(0);
            attend_touche(T_A);
            fondu_vers(16);
        } else {
            if (monte.pari == 2) monte.pari = 1;
            prepare_etage(f, &t);
            annonce_combat(f, &t);
            fondu_vers(16);
            int r = combat(&t, 0);
            if (r != GAGNE) break;
            reprend_souffle();
            monte.vaincu = en_tour.ennemis[en_tour.nb - 1];
        }
        passes = f;
        if (f > partie.record_tour) partie.record_tour = f;
        if (monte.saute != f) {
            if (est_gardien(f)) salut_du_gardien(f);
            int deux = monte.pari == 1;
            monte.pari = 0;
            if (deux) choisit_faveur(2);
            choisit_faveur(1);
        }
        if (f % 5 == 0 && !palier()) break;
    }
    return passes;
}

// L'écran de fin : ce qu'on a fait là-haut.
static void bilan_ascension(int passes) {
    fond_menu("Bilan de l'ascension");
    cadre(4, 22, 92, 68);
    ecrit_au_centre(50, 28, "Étages passés", GRIS);
    grand_nombre(50, 44, passes, 3, ORANGE);
    ecrit_au_centre(50, 75, formate("Record : %d", partie.record_tour), ENCRE);
    cadre(100, 22, 136, 68);
    int n = 0;
    for (int k = 0; k < NB_FAVEURS && n < 5; k++)
        if (monte.faveurs[k]) {
            ecrit(108, 27 + n * 11, FAVEURS[k].nom, ENCRE);
            ecrit_a_droite(228, 27 + n * 11, formate("x%d", monte.faveurs[k]), GRIS);
            n++;
        }
    if (!n) ecrit(108, 27, "Aucune faveur.", GRIS);
    if (partie.record_tour > monte.avant) ecrit_au_centre(120, 93, "Nouveau record !", JAUNE);
    for (int i = 0; i < 3; i++) {
        Echo *m = &partie.equipe[i];
        int x = 6 + i * 78;
        cadre(x, 108, 72, 50);
        icone(i, m, x + 20, 109);
        ecrit_au_centre(x + 36, 141, nom_de(m), ENCRE);
    }
    fondu_vers(0);
    attend(20);
    attend_touche(T_A | T_B);
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
}

// Une petite récompense, seulement la première fois qu'on passe chaque dizaine.
static void recompense_tour(int avant, int apres) {
    static const u8 R[] = {IT_MIEL, IT_PANIER, IT_SOUPE, IT_VIF, IT_THE};
    for (int i = 0; i < 5; i++) {
        int seuil = 10 * (i + 1);
        if (avant >= seuil || apres < seuil) continue;
        dit(formate("ASCELINE|%d étages pour la première fois. Ça, ça se marque.", seuil));
        donne(R[i], 1);
    }
}

// Une ascension entière, du choix des trois au retour au vestibule.
static void ascension(void) {
    u8 pris[3];
    fondu_vers(16);
    int ok = choisit_trois(pris);
    if (ok) {
        fondu_vers(16);
        commence_ascension(pris);
        int passes = monte_la_tour(), avant = monte.avant;
        bilan_ascension(passes);
        finit_ascension();
        retour_au_monde();
        actualise_personnages();
        dit(passes ? "ASCELINE|Te revoilà. Tout le monde est comme avant de monter."
                   : "ASCELINE|La première marche est la plus traître. Tout le monde va bien.");
        recompense_tour(avant, partie.record_tour);
        a_verifier = 1; // médailles, puis sauvegarde
    } else
        retour_au_monde();
}

// La gardienne, au pied de l'escalier.
static void ev_tour_gardienne(void) {
    static const char *const O[] = {"Monter", "Comment ça marche ?", "Non merci"};
    int r = partie.record_tour;
    const char *q =
        !r       ? "ASCELINE|Voilà l'escalier qui ne finit pas. Personne n'en a vu le haut. Tu montes ?"
        : r < 10 ? "ASCELINE|Record : %d. Les premières marches te connaissent. Tu y retournes ?"
        : r < 20 ? "ASCELINE|Record : %d. Tu as dépassé le premier gardien. On remet ça ?"
        : r < 30 ? "ASCELINE|Record : %d. Plus haut, on dit que les Premiers Mots écoutent. Tu montes ?"
        : r < 50 ? "ASCELINE|Record : %d. Je n'avais jamais gravé un nombre pareil. Encore ?"
                 : "ASCELINE|Record : %d. Franchement, je ne sais plus quoi te dire. Si : bon courage.";
    for (;;) {
        int c = demande(formate(q, r), O, 3);
        if (c == 2) return;
        if (c == 0) break;
        dit("ASCELINE|Trois de tes Échos montent, copiés au niveau 50 : tu retrouveras les tiens tels quels en "
            "bas.");
        dit("ASCELINE|Pas de Sac, pas d'expérience : après chaque étage, on reprend un peu de PV, et tu choisis "
            "une faveur parmi trois.");
        dit("ASCELINE|Tous les cinq étages on se repose, et tu peux redescendre ; tous les dix, un gardien.");
    }
    if (partie.nb_equipe < 3) {
        dit("ASCELINE|Il faut trois Échos dans ton équipe. Reviens accompagné.");
        return;
    }
    ascension();
}

// La stèle, où le record est gravé.
static void ev_tour_stele(void) {
    if (!partie.record_tour)
        dit("La stèle est lisse. On a laissé de la place pour un nombre.");
    else
        dit(formate("Gravé dans la pierre : @, %d étages. Ascensions : %d.", partie.record_tour,
                    partie.tours_montees));
}
