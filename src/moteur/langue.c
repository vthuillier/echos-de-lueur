// Langue du jeu. Le français est écrit dans le code ; l'anglais est cherché au moment d'afficher, dans une table
// triée construite par tools/gen.py à partir de langues/en.json.

#ifdef ANGLAIS // essais : tout le jeu en anglais, quelle que soit l'option
#define EN_ANGLAIS 1
#else
#define EN_ANGLAIS (partie.options & OPT_ANGLAIS)
#endif

static char tampons[4][512];      // résultats de formate, déjà dans la bonne langue
static char mots_affiches[4][10]; // mots écrits par le joueur : jamais traduits

static int dans(const char *s, const void *zone, u32 taille) {
    return s >= (const char *)zone && s < (const char *)zone + taille;
}

// Rend le texte dans la langue choisie. Un texte inconnu est rendu tel quel.
static const char *traduit(const char *s) {
    if (!EN_ANGLAIS || dans(s, tampons, sizeof tampons) || dans(s, mots_affiches, sizeof mots_affiches))
        return s;
    u32 h = 2166136261u;
    for (const char *p = s; *p; p++) h = (h ^ (u8)*p) * 16777619u;
    int a = 0, b = NB_TRADUCTIONS - 1;
    while (a <= b) {
        int c = (a + b) >> 1;
        if (TRADUCTIONS[c].empreinte == h) return TRADUCTIONS[c].texte;
        if (TRADUCTIONS[c].empreinte < h)
            a = c + 1;
        else
            b = c - 1;
    }
    return s;
}

static u8 langue_connue; // 0 tant que le joueur n'a pas choisi, au tout premier lancement

#ifdef __wasm__
// Pour que la page web parle la langue du jeu : 0 français, 1 anglais, -1 pas encore choisie.
__attribute__((export_name("langue"))) int langue_de_la_page(void) {
    return langue_connue ? !!EN_ANGLAIS : -1;
}
#endif
