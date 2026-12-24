// La Nuit des Lanternes et le générique de fin. Appelés par src/histoire/finale.c.

// Un mot écrit sur du papier, avec une flamme dedans, monte de la foule vers le ciel.
static void mot_s_envole(const char *mot, int x, int couleur) {
    if (film_passe) return;
    mot = traduit(mot);
    int w = largeur_texte(mot), X = x - w / 2;
    joue_son(SON_OK);
    for (int i = 0; i <= 85 && !film_passe; i++) {
        int y = 100 - i, vieux = X + sinus((i - 1) * 4) / 32, gauche = X + sinus(i * 4) / 32;
        rectangle(vieux - 1, y + 1, w + 3, 13, 0);
        if (y > 15) {
            ecrit(gauche + 1, y + 1, mot, ENCRE);
            ecrit(gauche, y, mot, couleur);
        }
        if (i % 6 == 0) etincelle(E_LUCIOLE, gauche + (int)hasard(w + 1), y + 14, 0, 5, 0, 26);
        image_suivante();
    }
}

// Chacun confie un mot à la nuit. Le tien part en dernier, et toutes les lanternes le suivent.
static void film_lanternes(const char *mot) {
    int nom = partie.veillee[10]; // le nom que tu lui as rendu, un soir (histoire/veillees.c)

    const struct {
        const char *recit, *mot;
        u8 x;
    } GENS[] = {{"Isidore écrivit le plus long, bien sûr.", "pourquoi", 42},
                {"Vérane écrivit le plus court.", "vrai", 196},
                {"Noé demanda comment ça s'écrivait. À voix haute, devant tout le monde.", "de l'aide", 76},
                {"Vesper et Baptiste écrivirent le même, sans s'être concertés.", "parlons", 160},
                {"Céleste en choisit un qui ne rimait avec rien.", "fausse note", 88},
                {nom == 2   ? "Plume écrivit son nom. Celui qu'elle avait gagné. Deux fois."
                 : nom == 3 ? "Aurore écrivit ses deux noms, côte à côte. Il y avait la place."
                            : "Aurore écrivit son nom. En entier. Deux fois.",
                 nom == 2 ? "Plume" : "Aurore", 178},
                {"Ambre garda le sien longtemps dans la main. Puis elle ouvrit les doigts.", "Élias", 122}};

    commence_film();
    joue_musique(SONG_LANTERNES);
    montre_tableau(TAB_LANTERNES, 96, 16);
    recit("Cette nuit-là, chacun écrivit un mot sur du papier, et mit une flamme dedans.");
    for (int i = 0; i < 7 && !film_passe; i++) {
        efface_milieu();
        recit(GENS[i].recit);
        mot_s_envole(GENS[i].mot, GENS[i].x, i & 1 ? CREME : JAUNE);
        vue.allumees |= 1 << i;
    }
    recit(partie.sort_miroir == 1
              ? "Miroir en écrivit un tout petit. C'était « non ». Il en était très fier."
              : "Quelqu'un en déposa un pour Miroir, qui n'avait jamais appris à l'écrire.");
    mot_s_envole("non", 216, ROSE);
    vue.allumees |= 1 << 7;
    recit("Alors tout le monde se tourna vers toi.");
    efface_recit();
    efface_milieu();
    ecrit_mot(mot, 62, JAUNE);
    joue(50);
    if (!film_passe) {
        joue_son(SON_OBTENU);
        fondu_vers(-16);
        efface_milieu();
        gerbe(E_ETOILE, 120, 68, 20, 40);
        vue.allumees = 0xFFFF;
        fondu_vers(0);
    }
    travelling(0, 0, 420);
    joue(260);
    recit("Et la nuit entière se mit à parler.");
    joue(60);
    finit_film();
}

// De ville en ville, quelqu'un lève les yeux et répond. Ce que tu as fait change ce qu'on y raconte.
static void film_archipel(void) {
    int tenues = 0;
    for (int p = 0; p < 6; p++) tenues += partie.promesse[p] == 3; // 3 : TENUE (annexe/promesses.c)

    // le vers laissé aux caravanes, un soir
    static const char *const VERS[3] = {
        "Un vers était de toi. « Le sable oublie, pas nous. » On le chantait tout doucement.",
        "Un vers était de toi. « À plusieurs, c'est moins loin. » Il tombait juste sur le pas.",
        "Un vers était de toi. « J'ai du sable partout. » Les enfants le hurlaient."};

    const struct {
        u8 tableau, y;
        const char *a, *b, *c;
    } VILLES[] = {
        {TAB_MOULIN, 0, "À Moulin-Soufflé, on arrêta les ailes une minute, pour mieux voir.",
         "À l'école de Maîtresse Craie, il a fallu ajouter vingt chaises."},
        {TAB_MINE, 0, "Au fond de la mine, un cristal s'alluma tout seul.",
         "Faustin entend les plafonds craquer avant tout le monde. On l'écoute."},
        {TAB_HIVER, 0, "Dans la neige, une fenêtre répondit.",
         "Chez Honorine, il y a trois bols sur la table. Baptiste prend le troisième."},
        {TAB_VILLAGE, 14, "À Brumeval, on compta les lanternes jusqu'à s'endormir.",
         tenues >= 4 ? "On y dit de toi : « quand c'est oui, c'est oui »."
                     : "On y raconte tes erreurs avec tendresse. Il y en a de très bonnes.",
         drapeau(FL_LILA2)
             ? "Lila demanda où vont les lanternes, quand elles ont fini. On fut dix à répondre."
             : 0},
        {TAB_DESERT, 0, "À Mille-Tentes, Shéra trouva enfin la fin de sa chanson.",
         "Elle parle d'une lanterne qui posait des questions.",
         partie.veillee[6] ? VERS[partie.veillee[6] - 1] : 0},
        {TAB_BLANC, 30, "Omblanc ouvrit un oeil. Il ne portait plus rien. Il se rendormit.",
         partie.paix ? "Les Échos que tu as convaincus sans un coup dormaient tout contre lui."
                     : "Quelqu'un lui avait laissé un livre ouvert, à la bonne page."},
        {TAB_VAGUE, 0, "Et en mer, quarante barques allumèrent leur lampe.", "Aucune ne manquait.",
         drapeau(FL_PB_LU) ? "Au bout du quai, Ambre lisait cinq pages à voix haute. Sans trembler." : 0}};

    commence_film();
    for (int i = 0; i < 7 && !film_passe; i++) {
        montre_tableau(VILLES[i].tableau, VILLES[i].y, 5);
        vue.leve = VILLES[i].tableau == TAB_MOULIN ? 2 : 0;
        lumiere_vers(16);
        travelling(6, VILLES[i].y + 6, 300);
        vue.allumees = 0x1111;
        recit(VILLES[i].a);
        vue.allumees = 0xFFFF;
        recit(VILLES[i].b);
        if (VILLES[i].c) recit(VILLES[i].c);
    }
    montre_tableau(TAB_PHARE, 84, 2);
    travelling(0, 0, 500);
    recit("Tout en haut, la grande lampe brûlait doucement. Elle n'avait plus besoin d'éclairer seule.");
    lumiere_vers(16);
    joue(120);
    finit_film();
}

// ---- le générique : l'équipe marche jusqu'à l'aube, et tout le monde vient saluer au bord du chemin

#define PAS_LIGNE 14 // hauteur d'une ligne du générique
#define BAS_TEXTE 74 // le texte naît à cette hauteur, au-dessus des têtes

static const struct {
    u8 apparence;
    const char *role;
} SALUT[] = {{LK_COLOMBE, "Colombe, qui a sauvé une étincelle"},
             {LK_PAPA, "Papa, et le pull"},
             {LK_NOE, "Noé, trois cent douze pages d'erreurs"},
             {LK_MATHURIN, "Mathurin, le meunier"},
             {LK_CRAIE, "Maîtresse Craie, et ses vingt chaises"},
             {LK_ISIDORE, "Isidore, gardien de la Curiosité"},
             {LK_NESTOR, "Nestor, le maçon"},
             {LK_VERANE, "Vérane, gardienne de l'Honnêteté"},
             {LK_GARANCE, "Garance, la mineuse"},
             {LK_FAUSTIN, "Faustin, qui écoute les plafonds"},
             {LK_HONORINE, "Honorine, et ses trois bols"},
             {LK_BAPTISTE, "Baptiste, gardien du Soin"},
             {LK_CELESTE, "Céleste, et sa fausse note"},
             {LK_VESPER, "Vesper, qui a rouvert les fenêtres"},
             {LK_OCTAVE, "Octave, le marin"},
             {LK_PLUME, "Aurore, qu'on appelait Plume"},
             {LK_SHERA, "Shéra, la caravanière"},
             {LK_LACUNE, "Basile, qu'on appelait Lacune"},
             {LK_CORENTIN, "Corentin, le capitaine"},
             {LK_SIBYLLE, "Sibylle, la forgeronne"},
             {LK_LUCIEN, "Lucien, le temps d'un souvenir"},
             {LK_ELIAS, "Élias, resté allumer la lampe"},
             {LK_AMBRE, "Ambre, qui les a tous comptés"}};

#define NB_SALUT (int)(sizeof SALUT / sizeof *SALUT)

// Le bilan du voyage. Ce qui vaut zéro n'est pas montré.
static const char *const VOYAGE[] = {"Temps de voyage",         "Pas",
                                     "Combats gagnés",          "Échos accordés",
                                     "Convaincus sans un coup", "Nés d'un de tes mots",
                                     "Promesses tenues",        "Tricheries de Claude"};

static int valeur_voyage(int k) {
    int tenues = 0;
    for (int p = 0; p < 6; p++) tenues += partie.promesse[p] == 3; // 3 : TENUE (annexe/promesses.c)
    return k == 0   ? 1
           : k == 1 ? (int)partie.pas
           : k == 2 ? partie.victoires
           : k == 3 ? compte_bits(partie.accordes, NB_ESPECES)
           : k == 4 ? partie.paix
           : k == 5 ? partie.mots_nes
           : k == 6 ? tenues
                    : partie.triches;
}

static int lignes_voyage(void) {
    int n = 0;
    for (int k = 0; k < 8; k++) n += valeur_voyage(k) != 0;
    return n;
}

// Ligne i du générique, et sa couleur. Rend 0 après la dernière.
static const char *ligne_generique(int i, int *couleur) {
    static const char *const TETE[] = {"!ÉCHOS DE LUEUR",
                                       "",
                                       "Histoire, dessins, musique et code",
                                       "Claude",
                                       "",
                                       "Une idée de quelqu'un",
                                       "qui avait envie d'y jouer",
                                       "",
                                       "",
                                       "!Dans leur propre rôle",
                                       ""};
    static const char *const PIED[] = {"",
                                       "",
                                       "!Merci",
                                       "",
                                       "à qui répare les phares,",
                                       "à qui ose demander,",
                                       "à qui dit non gentiment,",
                                       "à qui reste pendant qu'on lit,",
                                       "",
                                       "et à toi, @."};
    const int tete = sizeof TETE / sizeof *TETE, pied = sizeof PIED / sizeof *PIED;
    const char *s = 0;
    *couleur = BLANC;
    if (i < tete)
        s = TETE[i];
    else if ((i -= tete) < NB_SALUT)
        s = SALUT[i].role;
    else if ((i -= NB_SALUT) < 4)
        s = i == 2 ? "!Et l'équipe de @" : "";
    else if ((i -= 4) < partie.nb_equipe) {
        const Echo *m = &partie.equipe[i];
        return m->lieu ? formate("%s, depuis %s", nom_de(m), CARTES[m->lieu - 1].nom) : nom_de(m);
    } else if ((i -= partie.nb_equipe) < 4)
        s = i == 2 ? "!Ton voyage" : "";
    else if ((i -= 4) < lignes_voyage()) {
        for (int k = 0;; k++)
            if (valeur_voyage(k) && !i--)
                return k ? formate("%s : %d", VOYAGE[k], valeur_voyage(k))
                         : formate("%s : %d h %d", VOYAGE[0], (int)(partie.temps / 3600),
                                   (int)(partie.temps / 60 % 60));
    } else if ((i -= lignes_voyage()) < pied)
        s = PIED[i];
    else
        return 0;
    s = formate(s);
    if (*s == '!') {
        *couleur = JAUNE;
        s++;
    }
    return s;
}

// Les pieds des marcheurs : le héros, la lanterne, l'équipe derrière.
static void pose_equipe(int marche) {
    int n = partie.nb_equipe, pas = marche && image >> 3 & 1 ? 1 + (image >> 4 & 1) : 0;
    static int pose = -1;
    if (pose != pas || !marche) charge_sprites(0, look_gfx + (LK_HERO * 9 + 6 + pas) * 64, 64);
    pose = pas;
    place_sprite(8, 176, 90, 0, 1, 0, 1);
    sprites[8].miroir = 1;
    place_sprite(9, 196, 86 + sinus(image * 3) / 50, 16, 1, 1, 1);
    for (int i = 0; i < n; i++) {
        int saut = marche ? sinus(image * 10 + i * 50) / 32 : sinus(image * 3 + i * 40) / 100;
        place_sprite(10 + i, 144 - i * 26, 92 - (saut > 0 ? saut : 0), 32 + i * 16, 2, 2 + i, 1);
    }
}

// Les gens attendent au bord du chemin, un tous les 88 pixels, et sautent quand l'équipe passe.
static void pose_salut(int chemin) {
    static s8 charge[4] = {-1, -1, -1, -1};
    if (!chemin) memset(charge, -1, 4);
    for (int k = 0; k < 4; k++) sprites[20 + k].actif = 0;
    for (int i = 0; i < NB_SALUT; i++) {
        int x = 420 + i * 88 - chemin, k = i & 3;
        if (x < -16 || x > 240) continue;
        if (charge[k] != i) {
            charge[k] = i;
            charge_sprites(128 + k * 16, look_gfx + SALUT[i].apparence * 9 * 64, 64);
            memcpy(palette + 256 + (8 + k) * 16, look_pal + SALUT[i].apparence * 16, 32);
        }
        int saut = x > 90 && x < 200 ? sinus(image * 9 + i * 30) / 18 : 0;
        place_sprite(20 + k, x, 76 - (saut > 0 ? saut : 0), 128 + k * 16, 1, 8 + k, 1);
        if (x == 170 && !(chemin & 1)) etincelle(E_COEUR, x + 8, 76, 0, -10, 0, 30);
    }
}

// Déroule le texte dans le ciel pendant que l'aube se lève. A ou B maintenu : plus vite.
static void deroule_generique(void) {
    int lignes = 0, c, avance = 0, chemin = 0;
    while (ligne_generique(lignes, &c)) lignes++;
    int fin = lignes * PAS_LIGNE + BAS_TEXTE;
    while (avance < fin && !film_passe) {
        int vite = touches & (T_A | T_B) ? 3 : 1;
        if (image % 4 == 0 || vite > 1) {
            avance++;
            rectangle(0, 14, 240, BAS_TEXTE, 0);
            int i = (avance - BAS_TEXTE + 14) / PAS_LIGNE;
            for (i = i < 0 ? 0 : i; i < lignes && i * PAS_LIGNE < avance; i++) {
                int y = BAS_TEXTE + i * PAS_LIGNE - avance;
                const char *s = ligne_generique(i, &c);
                int x = 120 - largeur_texte(s) / 2;
                ecrit(x + 1, y + 1, s, ENCRE);
                ecrit(x, y, s, c);
            }
            rectangle(0, 0, 240, 14, NUIT);
            rectangle(0, BAS_TEXTE, 240, 13, 0);
            vue.nuit = avance < fin / 3 ? 14 : 14 - 14 * (avance - fin / 3) / (fin - fin / 3);
        }
        if (image & 1 || vite > 1) chemin++;
        vue.leve = chemin;
        pose_equipe(1);
        pose_salut(chemin);
        image_suivante();
    }
    rectangle(0, 14, 240, 146, 0);
    vue.nuit = 0;
}

// Un mot en lettres énormes, qui se posent une par une. e : taille d'un point.
static void ecrit_geant(const char *mot, int y, int e) {
    int x = 120 - largeur_texte(mot) * e / 2;
    for (; *mot; mot++) {
        const u16 *g = font_rows + (u8)*mot * 12;
        int w = g[0];
        for (int passe = 0; passe < 2; passe++) // l'ombre, puis la lettre
            for (int j = 0; j < 11; j++)
                for (int i = 0; i < w; i++)
                    if (g[j + 1] >> (w - 1 - i) & 1)
                        rectangle(x + i * e + 2 - passe * 2, y + j * e + 2 - passe * 2, e, e,
                                  passe ? BLANC : ENCRE);
        gerbe(E_ETOILE, x + w * e / 2, y + 5 * e, 6, 22);
        x += (w + 1) * e;
        for (int k = 0; k < 14; k++) image_suivante();
    }
}

static void film_generique(void) {
    commence_film();
    joue_musique(SONG_FIN);
    if (!film_passe) {
        fondu_vers(16);
        bande_bas = 0;
        efface_ecran();
        pose_tableau(TAB_AUBE, 0);
        vue.nuit = 14;
        lumiere_vers(16);
        memcpy(palette + 256, look_pal + LK_HERO * 16, 32);
        memcpy(palette + 256 + 16, look_pal + LK_CLAUDE * 16, 32);
        charge_sprites(16, look_gfx + LK_CLAUDE * 9 * 64, 64);
        for (int i = 0; i < partie.nb_equipe; i++) {
            charge_sprites(32 + i * 16, mon_icon + partie.equipe[i].espece * 128, 128);
            memcpy(palette + 256 + (2 + i) * 16, couleurs_de(&partie.equipe[i]), 32);
        }
        pose_salut(0);
        pose_equipe(1);
        fondu_vers(0);
        ecrit_a_droite(234, 1, "START : passer", GRIS);
        film = 2;
        deroule_generique();
    }
}
