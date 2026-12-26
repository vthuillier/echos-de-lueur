// Parler à un Écho sauvage au lieu de se battre. À chaque tour, son attitude trahit ce dont il a besoin ; le
// joueur choisit une approche. Assez de bonnes réponses, et il accepte de venir, ou repart en paix.

enum { ECOUTER, RASSURER, QUESTIONNER, PLAISANTER };

// Le joueur a déjà parlé à un Écho : Claude n'explique qu'une fois.
#define MISC_PARLER 2

static struct {
    u8 confiance; // bonnes réponses obtenues
    u8 besoin;    // approche attendue ce tour-ci
    u8 vexe;      // la dernière réponse était mauvaise
} parole;

// Nombre de bonnes réponses nécessaires : les espèces difficiles à accorder sont aussi les plus méfiantes.
static int confiance_requise(const Echo *m) {
    int f = ESPECES[m->espece].facilite;
    return f >= 100 ? 3 : f >= 50 ? 4 : 5;
}

// Les Premiers Mots ne se comportent comme personne : leurs attitudes, dans l'ordre des humeurs puis des besoins.
static const char *const ATTITUDES_MOTS[6][4] = {
    {"%s déroule un long raisonnement.", "%s doute de lui, un instant.", "%s guette ta question.",
     "%s cherche la faille dans une blague."},
    {"%s dit le contraire de ce qu'il pense.", "%s tournoie, pris de vertige.", "%s propose : et si... ?",
     "%s se noue en riant."},
    {"%s raconte un rêve, les yeux clos.", "%s frissonne, au bord du réveil.", "%s attend qu'on rêve avec lui.",
     "%s joue avec une étoile."},
    {"%s ne dit rien. Il est là.", "%s recule devant le bruit.", "%s désigne sa bouche close.",
     "%s hausse une épaule de pierre."},
    {"%s ronronne et se confie.", "%s cherche si tu vas rester.", "%s incline sa crinière vers toi.",
     "%s tape le sol de la queue."},
    {"%s chante très longuement.", "%s replonge à demi.", "%s attend ta réponse, l'oeil vif.",
     "%s t'éclabousse exprès."}};

// Ce que montre un Écho selon son besoin. C'est l'indice que le joueur doit lire.
static const char *attitude(int besoin) {
    static const char *const A[4][3] = {
        {"%s murmure quelque chose, tout bas.", "%s fredonne, et guette ton regard.",
         "%s commence une longue histoire."},
        {"%s tremble un peu.", "%s se fait tout petit.", "%s sursaute au moindre bruit."},
        {"%s penche la tête, intrigué.", "%s te montre son trésor, tout fier.",
         "%s attend visiblement qu'on lui demande."},
        {"%s te fait une grimace.", "%s sautille sur place.", "%s se retient de pouffer."}};
    if (premier_mot_en_combat) return formate(ATTITUDES_MOTS[premier_mot_en_combat - 1][besoin], nom_de(adverse.echo));
    return formate(A[besoin][hasard(3)], nom_de(adverse.echo));
}

// Besoin du tour : une fois sur trois celui de son humeur, sinon au hasard.
static int tire_besoin(int humeur) {
    static const u8 PREFERE[7] = {QUESTIONNER, PLAISANTER, ECOUTER, ECOUTER, RASSURER, QUESTIONNER, RASSURER};
    return hasard(3) ? (int)hasard(4) : PREFERE[humeur];
}

// Fait choisir une approche sous l'indice. Rend -1 si le joueur change d'avis.
static int choisit_approche(void) {
    static const char *const O[4] = {"Écouter", "Rassurer", "Questionner", "Plaisanter"};
#ifdef ANNEXES
    extern u8 t_parle;
    if (t_parle) return t_parle != 2 ? parole.besoin : (parole.besoin + 1) % 4;
#endif
    int c = 0;
    for (;;) {
        for (int i = 0; i < 4; i++) {
            int x = 10 + (i & 1) * 112, y = 130 + (i >> 1) * 13;
            rectangle(x, y, 108, 12, i == c ? ORANGE : CREME);
            ecrit(x + 6, y, O[i], i == c ? BLANC : ENCRE);
        }
        do images_combat(1);
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & (T_GAUCHE | T_DROITE)) c ^= 1;
        if (touches_neuves & (T_HAUT | T_BAS)) c ^= 2;
        if (touches_neuves & T_A) return c;
        if (touches_neuves & T_B) return -1;
    }
}

// Les petits coeurs sous la barre de l'adversaire : la confiance gagnée.
static void affiche_confiance(void) {
    if (dresseur || !parole.confiance) return;
    for (int i = 0; i < confiance_requise(adverse.echo); i++) {
        int x = 12 + i * 11, c = i < parole.confiance ? ROUGE : GRIS;
        rectangle(x, 42, 3, 3, c);
        rectangle(x + 4, 42, 3, 3, c);
        rectangle(x, 44, 7, 2, c);
        rectangle(x + 1, 46, 5, 1, c);
        rectangle(x + 2, 47, 3, 1, c);
    }
}

// Un tour de parole. Rend -1 si le joueur renonce, 0 si la discussion continue, 1 si l'Écho est convaincu.
static int parle(void) {
    if (!(partie.misc & MISC_PARLER)) {
        partie.misc |= MISC_PARLER;
        dit("Claude : regarde bien ce qu'il fait. S'il tremble, rassure-le. S'il raconte, écoute. S'il a "
            "l'air "
            "curieux, pose une question. S'il fait l'andouille... fais pire.");
        redessine_combat();
    }
    parole.vexe = 0;
    parole.besoin = tire_besoin(ESPECES[adverse.echo->espece].type);
    redessine_combat();
    ecrit(10, 117, attitude(parole.besoin), ENCRE);
    int a = choisit_approche();
    redessine_combat();
    if (a < 0) return -1;
    static const char *const FAIT[4] = {"Tu te tais, et tu écoutes vraiment.",
                                        "Tu t'accroupis et tu parles tout doucement.",
                                        "Tu lui poses une vraie question.", "Tu fais ta meilleure grimace."};
    message(FAIT[a]);
    if (a != parole.besoin) {
        parole.vexe = 1;
        if (adverse.attaque < 4) adverse.attaque++;
        joue_son(SON_BAISSE);
        message(formate("%s se sent mal compris et se vexe !", nom_de(adverse.echo)));
        return 0;
    }
    parole.confiance++;
    joue_son(SON_SOIN);
    redessine_combat();
    if (parole.confiance < confiance_requise(adverse.echo)) {
        message(formate("%s se détend un peu.", nom_de(adverse.echo)));
        return 0;
    }
    message(formate("%s te fait confiance.", nom_de(adverse.echo)));
    return 1;
}
