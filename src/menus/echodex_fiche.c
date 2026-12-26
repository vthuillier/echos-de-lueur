// Échodex : la fiche d'un Écho, en cinq pages. La liste est dans echodex.c.

enum { P_PORTRAIT, P_LIEUX, P_VALEURS, P_FAMILLE, P_CAPACITES, NB_PAGES };

#define EX_LIGNES_LIEUX 4
#define EX_LIGNES_CAPACITES 7

// Le bit d'une espèce dans les listes de la partie : vus, accordés, irisés.
static int ex_bit(const u8 *p, int sp) { return p[sp >> 3] >> (sp & 7) & 1; }

// Numéro d'une espèce à l'Échodex, sur trois chiffres.
static const char *ex_numero(int sp) {
    int n = sp + 1;
    return formate("%d%d%d", n / 100, n / 10 % 10, n % 10);
}

// D'autres façons de rencontrer une espèce, hors des herbes et des grottes. 0 : aucune.
static const char *ou_pecher(int sp); // annexe/peche.c
static const char *piste_legende(int sp); // histoire/legendes.c
static const char *lieu_special(int sp) {
    if (est_legendaire(sp)) return piste_legende(sp);
    if (sp && ESPECES[sp - 1].evolue_a) return 0; // la page le dit déjà
    return ou_pecher(sp);
}

// Charge le dessin d'une espèce avec ses couleurs, ou sa silhouette. i : son sprite, et ses couleurs.
static void ex_dessin(int i, int sp, int vue, int iris, int x, int y) {
    static const u16 OMBRE[16] = {0,      0x0842, 0x0842, 0x0842, 0x0842, 0x0842, 0x0842, 0x0842,
                                  0x0842, 0x0842, 0x0842, 0x0842, 0x0842, 0x0842, 0x0842, 0x0842};
    int grand = vue == VUE_FACE, tuile = grand ? 448 : 512 + i * 16, pal = grand ? 15 : i;
    charge_sprites_avec(tuile, grand ? mon_front + sp * 512 : mon_icon + sp * 128, grand ? 512 : 128);
    memcpy(palette + 256 + pal * 16,
           !ex_bit(partie.vus, sp) ? OMBRE
           : iris                  ? iris_pal + sp * 16
                                   : mon_pal + sp * 16,
           32);
#ifdef __3DS__
    if (grand) { // en volume ; une espèce inconnue n'est qu'une ombre
        Echo m = {.espece = sp, .iris = iris};
        scene.dessins[tuile >> 6] = volume_de(&m);
        if (!ex_bit(partie.vus, sp)) scene.dessins[tuile >> 6].blanc = 16, scene.dessins[tuile >> 6].lumiere = 0x0842;
    }
#endif
    place_sprite(i, x, y, tuile, grand ? 3 : 2, pal, 0);
}

// Étiquette d'une humeur, sur sa couleur.
static void ex_humeur(int x, int y, int w, int t) {
    rectangle(x, y, w, 13, COULEUR_HUMEUR[t]);
    ecrit_au_centre(x + w / 2, y + 1, HUMEURS[t], ENCRE);
}

// La pastille verte des espèces accordées.
static void ex_pastille(int x, int y) {
    rectangle(x + 1, y, 5, 7, ENCRE);
    rectangle(x, y + 1, 7, 5, ENCRE);
    rectangle(x + 1, y + 1, 5, 5, VERT);
    rectangle(x + 2, y + 2, 2, 1, BLANC);
}

// Le titre de la fiche et ses onglets.
static void ex_entete(int sp, int page) {
    static const char *const ONGLETS[NB_PAGES] = {"Portrait", "Lieux", "Valeurs", "Famille", "Capacités"};
    fond_menu(ESPECES[sp].nom);
    ecrit_a_droite(232, 2, ex_numero(sp), BLANC);
    if (ex_bit(partie.accordes, sp)) ex_pastille(206, 5);
    if (ex_bit(partie.iris, sp)) etoile(198, 6);
    for (int i = 0; i < NB_PAGES; i++) {
        int x = 3 + i * 47;
        rectangle(x, 19, 46, 13, i == page ? ORANGE : SOMBRE);
        if (i == page) rectangle(x, 19, 46, 1, ROSE);
        ecrit_au_centre(x + 23, 20, ONGLETS[i], i == page ? BLANC : CLAIR);
    }
}

// Dans le titre : quel écran d'une liste trop longue, et la touche qui fait voir la suite.
static void ex_suite(int ecran, int nb) {
    if (nb > 1) ecrit_au_centre(150, 2, formate("A : %d/%d", ecran + 1, nb), BLANC);
}

// Ce qui ne se découvre qu'en accordant l'Écho.
static void ex_secret(int x, int y) {
    for (int k = 0; k < 2; k++) rectangle(x - 5 + k * 9, y + 2, 2, 8, GRIS); // un cadenas
    rectangle(x - 4, y, 9, 2, GRIS);
    rectangle(x - 8, y + 8, 17, 13, ENCRE);
    rectangle(x - 7, y + 9, 15, 11, JAUNE);
    rectangle(x - 1, y + 12, 3, 5, ENCRE);
    ecrit_au_centre(x, y + 26, "Accorde-le pour en savoir plus.", GRIS);
}

static void ex_page_portrait(int sp) {
    int accorde = ex_bit(partie.accordes, sp), iris = ex_bit(partie.iris, sp);
    vignette(6, 36);
    ex_dessin(0, sp, VUE_FACE, 0, 8, 38);
    cadre(78, 34, 158, 72);
    ex_humeur(86, 42, 64, ESPECES[sp].type);
    ecrit(86, 60, accorde ? "Accordé" : "Seulement vu", accorde ? ENCRE : GRIS);
    ecrit(86, 84, "A : son cri", GRIS);
    if (iris) { // la version irisée, à côté
        ex_dessin(1, sp, VUE_ICONE, 1, 190, 44);
        etoile(187, 85);
        ecrit(195, 82, "Irisé", ENCRE);
    }
    cadre(4, 108, 232, 50);
    if (accorde)
        ecrit_lignes(12, 113, 217, ESPECES[sp].description, ENCRE, 13);
    else
        ecrit_au_centre(120, 126, "Accorde-le pour en savoir plus.", GRIS);
}

// Un endroit où vit l'espèce : ses niveaux et sa part des rencontres.
typedef struct {
    u8 carte, lo, hi, part;
} ExLieu;

static ExLieu ex_lieux[NB_CARTES];

// Relève les cartes où vit une espèce.
static int ex_cherche_lieux(int sp) {
    int n = 0;
    for (int m = 0; m < NB_CARTES; m++) {
        int total = 0, poids = 0, lo = 255, hi = 0;
        for (const Sauvage *w = CARTES[m].sauvages; w->w; w++) {
            total += w->w;
            if (w->espece != sp) continue;
            poids += w->w;
            if (w->lo < lo) lo = w->lo;
            if (w->hi > hi) hi = w->hi;
        }
        if (poids) ex_lieux[n++] = (ExLieu){m, lo, hi, poids * 100 / total};
    }
    return n;
}

// Rend le nombre d'écrans.
static int ex_page_lieux(int sp, int ecran) {
    int n = ex_cherche_lieux(sp), t = ESPECES[sp].type;
    const char *special = lieu_special(sp);
    int total = n + !!special, nb = total ? (total + EX_LIGNES_LIEUX - 1) / EX_LIGNES_LIEUX : 1;
    int avant = sp && ESPECES[sp - 1].evolue_a, pied = avant && total;
    ecran %= nb;
    cadre(4, 34, 232, 124);
    for (int j = 0; j < EX_LIGNES_LIEUX && ecran * EX_LIGNES_LIEUX + j < total; j++) {
        int i = ecran * EX_LIGNES_LIEUX + j, y = 39 + j * 26;
        if (j) rectangle(12, y - 2, 216, 1, CLAIR);
        if (i == n) {
            ecrit_lignes(12, y, 216, special, ENCRE, 12);
            continue;
        }
        const ExLieu *l = &ex_lieux[i];
        ecrit(12, y, CARTES[l->carte].nom, ENCRE);
        ecrit_a_droite(228, y, formate("niv. %d-%d", l->lo, l->hi), ENCRE);
        int f = l->part >= 20 ? 0 : l->part >= 10 ? 1 : 2;
        static const char *const FREQUENCES[3] = {"Commun", "Peu commun", "Rare"};
        static const u8 TEINTES[3] = {VERT, BLEU, VIOLET};
        rectangle(20, y + 15, 5, 5, TEINTES[f]);
        ecrit(29, y + 12, FREQUENCES[f], TEINTES[f]);
        const char *quand = "à toute heure"; // voir poids_selon_heure dans monde/rencontres.c
        if (CARTES[l->carte].ambiance <= MOOD_LAVA && (t == 2 || t == 3)) quand = "surtout la nuit";
        if (CARTES[l->carte].ambiance <= MOOD_LAVA && (t == 0 || t == 4)) quand = "surtout le jour";
        ecrit_a_droite(228, y + 12, quand, GRIS);
    }
    const char *origine =
        avant ? formate("Évolution de %s, niveau %d.",
                        ex_bit(partie.vus, sp - 1) ? ESPECES[sp - 1].nom : "???", ESPECES[sp - 1].evolue_a)
              : 0;
    if (pied) {
        rectangle(8, 141, 224, 1, ORANGE);
        ecrit_au_centre(120, 143, origine, BLEU);
    } else if (!total)
        ecrit_lignes(20, 80, 200, avant ? origine : "Rencontre unique. Claude a peut-être une piste.", ENCRE, 14);
    ex_suite(ecran, nb);
    return nb;
}

// La plus haute valeur de base de toutes les espèces : elle donne l'échelle des barres.
static int ex_plus_haute_valeur(void) {
    int m = 1;
    for (int i = 0; i < NB_ESPECES; i++)
        for (int k = 0; k < 4; k++)
            if (ESPECES[i].base[k] > m) m = ESPECES[i].base[k];
    return m;
}

static void ex_page_valeurs(int sp) {
    static const char *const VALEURS[4] = {"PV", "Attaque", "Défense", "Vitesse"};
    if (!ex_bit(partie.accordes, sp)) {
        cadre(4, 34, 232, 124);
        ex_secret(120, 66);
        return;
    }
    int max = ex_plus_haute_valeur(), total = 0, t = ESPECES[sp].type;
    cadre(4, 34, 232, 80);
    for (int k = 0; k < 4; k++) {
        int v = ESPECES[sp].base[k], y = 39 + k * 14, f = v * 136 / max;
        total += v;
        ecrit(12, y, VALEURS[k], ENCRE);
        ecrit_a_droite(82, y, formate("%d", v), ENCRE);
        rectangle(89, y + 2, 138, 7, ENCRE);
        rectangle(90, y + 3, 136, 5, CLAIR);
        rectangle(90, y + 3, f, 5, v >= 80 ? VERT : v >= 55 ? JAUNE : ORANGE);
    }
    ecrit(12, 96, "Total", GRIS);
    ecrit_a_droite(82, 96, formate("%d", total), GRIS);
    cadre(4, 116, 232, 42);
    ecrit(12, 122, "Fort contre", ENCRE);
    ecrit(12, 138, "Faible contre", ENCRE);
    int fort = 0, faible = 0;
    for (int a = 0; a < 6; a++) { // la roue des humeurs
        if (efficacite(t, a) == 3) ex_humeur(96 + 66 * fort++, 121, 62, a);
        if (efficacite(a, t) == 3) ex_humeur(96 + 66 * faible++, 137, 62, a);
    }
    if (!fort) ecrit(96, 122, "personne", GRIS);
    if (!faible) ecrit(96, 138, "personne", GRIS);
}

static void ex_page_famille(int sp) {
    int racine = ancetre(sp), n = 1;
    while (n < 3 && ESPECES[racine + n - 1].evolue_a) n++;
    cadre(4, 34, 232, 124);
    for (int i = 0; i < n; i++) {
        int k = racine + i, cx = 120 + (2 * i - n + 1) * 42, vu = ex_bit(partie.vus, k);
        rectangle(cx - 21, 58, 42, 42, k == sp ? ORANGE : CLAIR);
        if (k == sp) rectangle(cx - 21, 58, 42, 1, ROSE);
        rectangle(cx - 18, 61, 36, 36, k == sp ? BLANC : CREME);
        ex_dessin(i, k, VUE_ICONE, 0, cx - 16, 63);
        ecrit_au_centre(cx, 104, ex_numero(k), GRIS);
        ecrit_au_centre(cx, 117, vu ? ESPECES[k].nom : "???", vu ? ENCRE : GRIS);
        if (ex_bit(partie.accordes, k)) ex_pastille(cx + 14, 54);
        if (i == n - 1) continue;
        rectangle(cx + 25, 78, 30, 3, ROUGE); // la flèche, et le niveau du passage
        for (int j = 0; j < 4; j++) rectangle(cx + 55 + j, 76 + j, 1, 7 - 2 * j, ROUGE);
        ecrit_au_centre(cx + 42, 64, formate("niv. %d", ESPECES[k].evolue_a), ENCRE);
    }
    ecrit_au_centre(120, 138, n == 1 ? "Il n'évolue pas." : "Sa lignée", GRIS);
}

// Rend le nombre d'écrans.
static int ex_page_capacites(int sp, int ecran) {
    cadre(4, 34, 232, 124);
    if (!ex_bit(partie.accordes, sp)) {
        ex_secret(120, 66);
        return 1;
    }
    const u8 *l = ESPECES[sp].apprend;
    int n = 0;
    while (l[2 * n]) n++;
    int nb = (n + EX_LIGNES_CAPACITES - 1) / EX_LIGNES_CAPACITES;
    ecran %= nb;
    ecrit(12, 39, "Niv.", GRIS);
    ecrit(38, 39, "Capacité", GRIS);
    ecrit_au_centre(161, 39, "Humeur", GRIS);
    ecrit_a_droite(228, 39, "Force", GRIS);
    rectangle(10, 51, 220, 1, ORANGE);
    for (int j = 0; j < EX_LIGNES_CAPACITES && ecran * EX_LIGNES_CAPACITES + j < n; j++) {
        int i = ecran * EX_LIGNES_CAPACITES + j, y = 54 + j * 14, k = l[2 * i + 1];
        const Capacite *v = &CAPACITES[k];
        ecrit_a_droite(28, y, formate("%d", l[2 * i]), ENCRE);
        ecrit(38, y, v->nom, ENCRE);
        ex_humeur(131, y - 1, 60, v->type == 7 ? ESPECES[sp].type : v->type);
        ecrit_a_droite(228, y, v->puissance ? formate("%d", v->puissance) : "-", ENCRE);
    }
    ex_suite(ecran, nb);
    return nb;
}

// La fiche de l'espèce liste[*pos]. Gauche et droite tournent les pages, haut et bas passent à l'Écho voisin.
static void ex_fiche(const u16 *liste, int n, int *pos) {
    int page = P_PORTRAIT, ecran = 0, neuf = 1;
    for (;;) {
        int sp = liste[*pos], nb = 1;
        ex_entete(sp, page);
        if (page == P_PORTRAIT) ex_page_portrait(sp);
        if (page == P_LIEUX) nb = ex_page_lieux(sp, ecran);
        if (page == P_VALEURS) ex_page_valeurs(sp);
        if (page == P_FAMILLE) ex_page_famille(sp);
        if (page == P_CAPACITES) nb = ex_page_capacites(sp, ecran);
        if (neuf) cri(sp, ESPECES[sp].base[0]);
        neuf = 0;
        do image_suivante();
        while (!(touches_neuves & (T_A | T_B | T_GAUCHE | T_DROITE | T_HAUT | T_BAS)));
        if (touches_neuves & T_B) {
            joue_son(SON_BOUGE);
            return;
        }
        if (touches_neuves & T_A) {
            if (nb > 1) {
                ecran = (ecran + 1) % nb;
                joue_son(SON_PAGE);
            } else
                cri(sp, ESPECES[sp].base[0]);
        } else if (touches_neuves & (T_GAUCHE | T_DROITE)) {
            page = (page + (touches_neuves & T_DROITE ? 1 : NB_PAGES - 1)) % NB_PAGES;
            ecran = 0;
            joue_son(SON_BOUGE);
        } else { // les inconnus n'ont pas de fiche : on les saute
            int p = *pos, pas = touches_neuves & T_BAS ? 1 : n - 1;
            do p = (p + pas) % n;
            while (!ex_bit(partie.vus, liste[p]));
            if (p != *pos) {
                *pos = p;
                ecran = 0;
                neuf = 1;
            }
        }
    }
}
