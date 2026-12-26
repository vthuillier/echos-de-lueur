// Portes, personnages, dresseurs qui repèrent le joueur, Échos sauvages.

static int perdu;
static int revanche(int id);

// Lance un duel. Rend 0 si le joueur a perdu.
static int duel_contre(const Dresseur *t) {
    int r = combat(t, 0);
    if (!r) {
        perdu = 1;
        retour_au_soin();
        return 0;
    }
    recharge_monde();
    actualise_personnages();
    joue_musique(carte->musique);
    dessine_monde();
    fondu_vers(0);
    return 1;
}

// Duel contre un dresseur du jeu (TR_*).
static int duel(int t) { return duel_contre(&DRESSEURS[t]); }

// L'image se referme en rond sur le héros.
static void ferme_iris(void) {
    int x = HEROS.px + 8 - vue_x, y = HEROS.py - vue_y;
    static const u8 R[] = {150, 118, 90, 66, 46, 30, 17, 7};
    s16 bord[40][2]; // ce qui est déjà noir à gauche, et ce qui ne l'est pas encore à droite
    for (int j = 0; j < 40; j++) bord[j][0] = 0, bord[j][1] = 240;
    for (int k = 0; k < (int)sizeof R; k++) {
        int r = R[k];
        for (int j = 0; j < 160; j += 4) {
            s16 *b = bord[j >> 2];
            int d = j + 2 - y, l = 0;
            if (d < 0) d = -d;
            if (d < r)
                for (l = r; l * l + d * d > r * r; l -= 2) {}
            if (x - l > b[0]) rectangle(b[0], j, x - l - b[0], 4, NUIT), b[0] = x - l;
            if (x + l < b[1]) rectangle(x + l, j, b[1] - x - l, 4, NUIT), b[1] = x + l;
        }
        image_monde();
    }
    fondu = 16;
    image_suivante();
    efface_ecran();
}

// Le héros disparaît dans l'ouverture de la porte.
static void saute_le_seuil(void) {
    for (int i = 0; i < 8; i++) {
        HEROS.py--;
        HEROS.anim += 2;
        image_monde();
    }
    HEROS.py += 8;
    HEROS.actif = 0;
    image_monde();
    HEROS.actif = 1;
}

static void decouvre_lieu(void);
static void pose_question(void); // annexe/question.c

// Passe la porte sur laquelle se trouve le héros.
static void franchit(void) {
    for (int i = 0; i < carte->nb_passages; i++) {
        const Passage *w = &carte->passages[i];
        if (w->x != HEROS.x || w->y != HEROS.y) continue;
        if (w->drapeau && !drapeau(w->drapeau)) {
            HEROS.anim = 0;
            dit(w->message);
            marche(&HEROS, HEROS.dir ^ 1, 1);
            return;
        }
        if (w->genre != 1 || 1) joue_son(SON_PORTE);
        if (HEROS.dir == 1 && w->genre == 1) saute_le_seuil();
        ferme_iris();
        if (w->genre == 1) {
            partie.retour_carte = partie.carte;
            partie.retour_x = HEROS.x;
            partie.retour_y = HEROS.y + 1;
            charge_carte(w->to, w->tx, w->ty, 1);
        } else if (w->genre == 2)
            charge_carte(partie.retour_carte, partie.retour_x, partie.retour_y, 0);
        else
            charge_carte(w->to, w->tx, w->ty, w->dir);
        LANTERNE.px += 8;
        a_verifier = 1;
        annonce_chapitre();
        affiche_lieu();
        dessine_monde();
        fondu_vers(0);
        for (int k = 0; k < 40 && !touches; k++) image_monde();
        range_lieu();
        decouvre_lieu();
        return;
    }
}

static void parle_habitant(int i, const char *parole); // dans histoire/causeries.c

// Parle à un personnage : objet, dresseur, scène ou simple réplique.
static void active_personnage(int i) {
    const Personnage *n = &carte->personnages[i - 2];
    personnage_actif = i;
    recentre();
    Entite *e = &entites[i];
    perdu = 0;
    HEROS.anim = 0;
    if (e->apparence < LK_ITEM && e->echo < 0)
        e->dir = HEROS.x < e->x ? 2 : HEROS.x > e->x ? 3 : HEROS.y < e->y ? 1 : 0;
    image_monde();
    if (n->objets >= 0) {
        int it = n->objets >> 4, q = n->objets & 15;
        nombre_de(it) = nombre_de(it) + q > 99 ? 99 : nombre_de(it) + q;
        leve(n->cache_si);
        joue_son(SON_OBTENU);
        gerbe(E_ETOILE, e->px + 8 - vue_x, e->py + 4 - vue_y, 10, 22);
        for (int k = 0; k < 14; k++) { // l'objet saute dans le sac
            e->py -= 2;
            image_monde();
        }
        actualise_personnages();
        objet_montre = it;
        dit(formate("Tu trouves : %s x%d !", OBJETS[it].nom, q));
        return;
    }
    if (n->dresseur >= 0) {
        const Dresseur *t = &DRESSEURS[n->dresseur];
        if (drapeau(DRAPEAU_DRESSEUR(n->dresseur))) {
            dit(formate("%s|%s", t->nom, t->apres));
            revanche(n->dresseur);
            return;
        }
        dit(formate("%s|%s", t->nom, t->avant));
        if (duel(n->dresseur)) {
            leve(DRAPEAU_DRESSEUR(n->dresseur));
            dit(formate("%s|%s", t->nom, t->apres));
        }
        return;
    }
    a_verifier = 1;
    if (n->voix >= 0) { // la dernière parole que l'histoire permet
        const char *t = VOIX[n->voix].texte;
        for (const Voix *v = VOIX + n->voix; v->texte; v++)
            if (!v->drapeau || drapeau(v->drapeau)) t = v->texte;
        parle_habitant(i, t);
        pose_question();
        return;
    }
    if (n->action)
        n->action();
    else
        parle_habitant(i, n->texte);
}

// Un dresseur voit-il le héros ? Si oui, il vient le défier.
static int reperage(void) {
    for (int i = 0; i < carte->nb_personnages; i++) {
        const Personnage *n = &carte->personnages[i];
        Entite *e = &entites[i + 2];
        if (!n->vue || !e->actif || (n->dresseur >= 0 && drapeau(DRAPEAU_DRESSEUR(n->dresseur)))) continue;
        for (int k = 1, x = e->x + DX[n->dir], y = e->y + DY[n->dir]; k <= n->vue;
             k++, x += DX[n->dir], y += DY[n->dir]) {
            if (x == HEROS.x && y == HEROS.y) {
                recentre();
                HEROS.anim = 0;
                e->dir = n->dir;
                bulle(e);
                if (k > 1) marche(e, n->dir, k - 1);
                HEROS.dir = n->dir ^ 1;
                active_personnage(i + 2);
                return 1;
            }
            if (type_de_case(x, y) & 1 || entite_en(x, y)) break;
        }
    }
    return 0;
}

// Rêve et Silence sortent la nuit, Raison et Coeur le jour : deux fois plus de chances, jamais zéro
static int poids_selon_heure(const Sauvage *w) {
    int t = ESPECES[w->espece].type;
    return w->w * (dehors() && (fait_nuit() ? t == 2 || t == 3 : t == 0 || t == 4) ? 2 : 1);
}

#define CHANCE_IRIS 128

static void lance_rencontre(void);

// Tire au sort une rencontre dans les herbes ou les grottes.
static void rencontre(void) {
    int c = type_de_case(HEROS.x, HEROS.y);
    if (!carte->sauvages[0].w || premier_debout() < 0) return;
    if (partie.encens) {
        partie.encens--;
        return;
    }
    if (carte->sombre) {
        if (hasard(100) >= 5) return;
    } else if (!(c & 2) || hasard(100) >= 11)
        return;
    lance_rencontre();
}

// Un Écho sauvage de cette carte se montre.
static void lance_rencontre(void) {
    int t = 0;
    for (const Sauvage *w = carte->sauvages; w->w; w++) t += poids_selon_heure(w);
    t = hasard(t);
    const Sauvage *w = carte->sauvages;
    while (t >= poids_selon_heure(w)) t -= poids_selon_heure(w), w++;
    Echo m = nouvel_echo(w->espece, niveau_adverse(w->lo + hasard(w->hi - w->lo + 1), 0));
    if (!hasard(CHANCE_IRIS)) m.iris = 1;
    HEROS.anim = 0;
    if (!combat(0, &m)) {
        retour_au_soin();
        return;
    }
    recharge_monde();
    joue_musique(carte->musique);
    dessine_monde();
    fondu_vers(0);
}
