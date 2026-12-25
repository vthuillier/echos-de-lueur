// Ce que portent les adversaires (Echo.porte), et les petites icônes qui le montrent pendant le combat.

// L'objet des dresseurs marquants, reconnus à leur portrait. Il va à leur dernier Écho, le plus fort.
static const struct {
    s8 portrait;
    u8 objet;
} OBJETS_FETICHES[] = {
    {0, IT_RUBAN},     // Claude ne lâche pas
    {2, IT_GANT},      // Noé joue pour gagner
    {3, IT_LOUPE},     // Isidore regarde de près
    {4, IT_BONNET},    // Vérane ne se laisse pas embrouiller
    {5, IT_MOUSSE},    // Baptiste prend soin des siens
    {6, IT_CAPE},      // Vesper : rien ne doit l'atteindre
    {11, IT_GANT},     // Sibylle, la forgeronne
    {16, IT_HARMONICA}, // Céleste et son choeur
    {23, IT_ECHARPE},  // Corentin, par tous les temps
};

// L'objet de l'humeur d'un Écho ; un Écho neutre prend le gant.
static int objet_d_humeur(const Echo *m) {
    int t = ESPECES[m->espece].type;
    return t < 6 ? IT_EMBLEME + t : IT_GANT;
}

// L'objet du dernier Écho : celui du personnage s'il en a un, sinon celui de son humeur.
static int objet_fetiche(const Dresseur *d, const Echo *m) {
    int it = objet_d_humeur(m);
    if (d->nom == DRESSEURS[TR_MIROIR].nom) it = IT_ECHARPE;
    for (int i = 0; i < (int)(sizeof OBJETS_FETICHES / sizeof *OBJETS_FETICHES); i++)
        if (d->portrait == OBJETS_FETICHES[i].portrait) it = OBJETS_FETICHES[i].objet;
    if (it == IT_RUBAN && !drapeau(FL_FIN)) it = objet_d_humeur(m); // pas de Ruban avant la fin de l'acte I
    return it;
}

// Équipe les gardiens, rivaux et grands dresseurs. En Balade : personne. Aventure : le dernier Écho.
// Défi : les deux derniers. Tempête : tous.
static void equipe_adversaires(const Dresseur *d, Echo *e, int n) {
    // Miroir n'a pas de portrait, mais c'est un grand duel
    if ((d->portrait < 0 && d->nom != DRESSEURS[TR_MIROIR].nom) || d->equipe[0].niveau <= 15) return;
    int combien = partie.difficulte < 3 ? partie.difficulte : n;
    for (int i = n - 1; i >= 0 && i >= n - combien; i--)
        e[i].porte = 1 + (i == n - 1 ? objet_fetiche(d, &e[i]) : objet_d_humeur(&e[i]));
}

// À l'entrée en scène, le joueur apprend ce que porte l'adversaire.
static void annonce_objet_adverse(void) {
    if (adverse.echo->porte)
        message(formate("%s porte : %s.", nom_de(adverse.echo), OBJETS[adverse.echo->porte - 1].nom));
}

// L'icône de ce que porte un Écho, dans un petit cadre. Les sprites 6 et 7 et les couleurs 10 et 11 sont libres
// en combat ; dessine_objet prend le même numéro pour les deux, puis on déplace le sprite.
static void icone_portee(int k, const Echo *m, int x, int y) {
    if (!m->porte) {
        rectangle(x, y, 20, 20, 0);
        sprites[6 + k].actif = 0;
        return;
    }
    cadre(x, y, 20, 20);
    dessine_objet(10 + k, m->porte - 1, 576 + k * 4, x + 2, y + 2, 0);
    sprites[6 + k] = sprites[10 + k];
    sprites[10 + k].actif = 0;
}

static void icones_portees(void) {
    icone_portee(0, adverse.echo, 116, 18);
    icone_portee(1, allie.echo, 104, 91);
}
