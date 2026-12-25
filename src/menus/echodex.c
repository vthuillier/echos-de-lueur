// Menu Échodex : la liste de tous les Échos, ses filtres et ses compteurs. La fiche est dans echodex_fiche.c.

enum { F_TOUS, F_VUS, F_ACCORDES, F_MANQUANTS, F_HUMEUR, NB_FILTRES = F_HUMEUR + 6 };

#define EX_LIGNES 4 // fiches à l'écran : quatre icônes de 32 points de haut, sans qu'elles se touchent

static u16 ex_liste[NB_ESPECES];
static u8 ex_filtre;
static u16 ex_voulu; // l'espèce sous le curseur : on la retrouve d'un filtre à l'autre, et à la réouverture

// Une espèce passe-t-elle le filtre ? Par humeur, seules les espèces vues : l'humeur des autres est inconnue.
static int ex_retient(int f, int sp) {
    int vu = ex_bit(partie.vus, sp), accorde = ex_bit(partie.accordes, sp);
    if (f == F_TOUS) return 1;
    if (f == F_VUS) return vu;
    if (f == F_ACCORDES) return accorde;
    if (f == F_MANQUANTS) return !accorde;
    return vu && ESPECES[sp].type == f - F_HUMEUR;
}

// Dresse la liste du filtre, et rend sa longueur. *pos : où remettre le curseur.
static int ex_dresse(int *pos) {
    int n = 0;
    *pos = 0;
    for (int i = 0; i < NB_ESPECES; i++)
        if (ex_retient(ex_filtre, i)) {
            if (i <= ex_voulu) *pos = n;
            ex_liste[n++] = i;
        }
    return n;
}

// La barre de titre : le filtre sur sa couleur, entre ses deux flèches, et le nombre d'Échos qu'il garde.
static void ex_titre(int n) {
    static const char *const FILTRES[F_HUMEUR] = {"Tous", "Vus", "Accordés", "Manquants"};
    static const u8 TEINTES[F_HUMEUR] = {BLANC, JAUNE, VERT, CLAIR};
    fond_menu("Échodex");
    rectangle(81, 2, 78, 14, ENCRE);
    rectangle(82, 3, 76, 12, ex_filtre < F_HUMEUR ? TEINTES[ex_filtre] : COULEUR_HUMEUR[ex_filtre - F_HUMEUR]);
    ecrit_au_centre(120, 3, ex_filtre < F_HUMEUR ? FILTRES[ex_filtre] : HUMEURS[ex_filtre - F_HUMEUR], ENCRE);
    for (int k = 0; k < 4; k++) {
        rectangle(72 + k, 9 - k, 1, 1 + 2 * k, BLANC);
        rectangle(167 - k, 9 - k, 1, 1 + 2 * k, BLANC);
    }
    ecrit_a_droite(232, 2, formate("%d", n), BLANC);
}

// Les compteurs de toute la collection, et la barre : vus en jaune, accordés en vert.
static void ex_compteurs(void) {
    int vus = compte_bits(partie.vus, NB_ESPECES), accordes = compte_bits(partie.accordes, NB_ESPECES);
    cadre(2, 108, 80, 50);
    ecrit(8, 112, "Vus", ENCRE);
    ecrit_a_droite(76, 112, formate("%d", vus), ENCRE);
    ecrit(8, 125, "Accordés", ENCRE);
    ecrit_a_droite(76, 125, formate("%d", accordes), ENCRE);
    rectangle(8, 141, 68, 10, ENCRE);
    rectangle(9, 142, 66, 8, CLAIR);
    rectangle(9, 142, vus * 66 / NB_ESPECES, 8, JAUNE);
    rectangle(9, 142, accordes * 66 / NB_ESPECES, 8, VERT);
}

// Une ligne de la liste : icône, numéro, nom, pastille et étoile.
static void ex_ligne(int j, int sp, int ici) {
    int y = 19 + j * 35, vu = ex_bit(partie.vus, sp);
    rectangle(85, y, 145, 34, ENCRE);
    rectangle(86, y + 1, 143, 32, ici ? ORANGE : CREME);
    rectangle(86, y + 1, 143, 1, ici ? ROSE : BLANC);
    ex_dessin(1 + j, sp, VUE_ICONE, 0, 88, y + 1);
    ecrit(124, y + 5, ex_numero(sp), ici ? CREME : GRIS);
    ecrit(124, y + 18, vu ? ESPECES[sp].nom : "- - - - -", ici ? BLANC : vu ? ENCRE : GRIS);
    if (ex_bit(partie.iris, sp)) {
        rectangle(204, y + 6, 9, 9, CREME); // sinon l'étoile se perd sur la ligne du curseur
        etoile(206, y + 8);
    }
    if (ex_bit(partie.accordes, sp)) ex_pastille(216, y + 7);
}

// La liste, sa barre de défilement, et à gauche le portrait de celui qui est sous le curseur.
static void ex_dessine_liste(int n, int pos, int haut) {
    cache_sprites(0, 1 + EX_LIGNES);
    rectangle(0, 18, 240, 90, 0);
    rectangle(82, 108, 158, 52, 0);
    vignette(8, 20);
    for (int j = 0; j < EX_LIGNES && haut + j < n; j++) ex_ligne(j, ex_liste[haut + j], haut + j == pos);
    if (!n) {
        ecrit_au_centre(42, 48, "?", CLAIR);
        cadre(85, 52, 150, 52);
        ecrit_lignes(95, 64, 134,
                     ex_filtre == F_MANQUANTS ? "Il n'en manque aucun !" : "Aucun Écho ici pour l'instant.",
                     ENCRE, 13);
        return;
    }
    int sp = ex_liste[pos];
    ex_dessin(0, sp, VUE_FACE, 0, 10, 22);
    if (ex_bit(partie.vus, sp))
        ex_humeur(8, 91, 68, ESPECES[sp].type);
    else {
        rectangle(8, 91, 68, 13, GRIS);
        ecrit_au_centre(42, 92, "???", BLANC);
    }
    int h = n > EX_LIGNES ? 137 * EX_LIGNES / n : 137;
    if (h < 8) h = 8;
    rectangle(232, 19, 6, 139, ENCRE);
    rectangle(233, 20, 4, 137, SOMBRE);
    rectangle(233, 20 + (n > EX_LIGNES ? (137 - h) * haut / (n - EX_LIGNES) : 0), 4, h, ORANGE);
}

// Haut et bas : un Écho ; gauche et droite : une page ; L, R et SELECT : le filtre ; A : la fiche.
static void menu_echodex(void) {
    int pos, haut = 0, n = ex_dresse(&pos), refais = 1;
    for (;;) {
        if (pos < haut) haut = pos;
        if (pos >= haut + EX_LIGNES) haut = pos - EX_LIGNES + 1;
        if (haut > n - EX_LIGNES) haut = n - EX_LIGNES;
        if (haut < 0) haut = 0;
        if (refais) {
            ex_titre(n);
            ex_compteurs();
            refais = 0;
        }
        ex_dessine_liste(n, pos, haut);
        do image_suivante();
        while (!(touches_neuves &
                 (T_A | T_B | T_HAUT | T_BAS | T_GAUCHE | T_DROITE | T_L | T_R | T_SELECT)));
        int avant = pos;
        if (touches_neuves & T_B) break;
        if (touches_neuves & (T_L | T_R | T_SELECT)) {
            ex_filtre = (ex_filtre + (touches_neuves & T_L ? NB_FILTRES - 1 : 1)) % NB_FILTRES;
            n = ex_dresse(&pos);
            haut = 0;
            refais = 1;
            joue_son(SON_PAGE);
            continue;
        }
        if (touches_neuves & T_A) {
            if (!n || !ex_bit(partie.vus, ex_liste[pos])) {
                joue_son(SON_NON);
                continue;
            }
            joue_son(SON_OK);
            ex_fiche(ex_liste, n, &pos);
            ex_voulu = ex_liste[pos];
            refais = 1;
            continue;
        }
        if (!n) continue;
        if (touches_neuves & T_HAUT) pos = (pos + n - 1) % n;
        if (touches_neuves & T_BAS) pos = (pos + 1) % n;
        if (touches_neuves & T_GAUCHE) pos = pos > EX_LIGNES ? pos - EX_LIGNES : 0;
        if (touches_neuves & T_DROITE) pos = pos + EX_LIGNES < n ? pos + EX_LIGNES : n - 1;
        if (pos != avant) {
            ex_voulu = ex_liste[pos];
            joue_son(SON_BOUGE);
        }
    }
    joue_son(SON_BOUGE);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
}
