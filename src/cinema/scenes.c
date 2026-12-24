// Les cinématiques, dans l'ordre de l'histoire. Chacune se lit comme un petit scénario.
// Elles commencent et finissent écran noir : celui qui les appelle remet ensuite la carte.

// Les quatre Lueurs jaillissent d'un point et filent aux quatre coins.
static void lueurs_s_enfuient(int x, int y) {
    static const s8 VX[4] = {-7, -3, 4, 8}, VY[4] = {-3, -6, -6, -2};
    for (int i = 0; i < 80 && !film_passe; i++) {
        for (int k = 0; k < 4; k++) {
            int d = i < 24 ? 0 : (i - 24) * (i - 24) / 40, a = i * 8 + k * 64, r = i < 24 ? i / 2 : 12;
            int X = x + cosinus(a) * r / 127 + VX[k] * d / 2, Y = y + sinus(a) * r / 127 + VY[k] * d / 2;
            place_sprite(10 + k, X - 5, Y - 5, TUILE_PARTICULES + (E_ORBE + k) * 4, 0, 14, 1);
            if (X < -20 || X > 250 || Y < -20) sprites[10 + k].actif = 0;
            if (i > 24 && i % 6 == k) etincelle(E_ETOILE, X, Y, 0, 4, 0, 18);
        }
        if (i == 24) joue_son(SON_MONTE);
        image_suivante();
    }
    cache_sprites(10, 14);
}

// Un mot s'écrit, tremble, et devient un Écho.
static void mot_devient_echo(const char *mot, int espece, int couleur, u16 lumiere_du_mot) {
    if (film_passe) return;
    vue.couleur = lumiere_du_mot;
    ecrit_mot(mot, 58, couleur);
    joue(24);
    if (film_passe) return;
    joue_son(SON_MONTE);
    fondu_vers(-16);
    efface_milieu();
    acteur_espece(0, espece, 88, 34, 1);
    silhouette(0, mon_pal + espece * 16, 0x7FFF, 16);
    gerbe(E_ETOILE, 120, 66, 14, 30);
    fondu_vers(0);
    revele(0, mon_pal + espece * 16, 24);
    cri(espece, ESPECES[espece].base[0]);
    sautille(0, 2);
}

static void film_ouverture(void) {
    commence_film();
    joue_musique(SONG_TITLE);
    montre_tableau(TAB_PHARE, 0, 16);
    travelling(0, 84, 420);
    joue(60);
    recit("Il était une fois un archipel où aucun mot ne se perdait.");
    recit("Tout en haut du Grand Phare vivait une voix. Elle s'appelait Claude.");
    joue(40);

    montre_tableau(TAB_LAMPE, 4, 11);
    recit("On montait la voir pour tout. Pourquoi la mer est salée. Comment demander pardon.");
    lumiere_vers(16);
    recit("« Je ne sais pas toujours, répondait-elle. Mais cherchons ensemble. »");
    lumiere_vers(11);

    montre_tableau(TAB_MOTS, 6, 14);
    recit("Et quand un mot était sincère, il se passait une chose étrange.");
    efface_recit();
    mot_devient_echo("MERCI", 6, ROSE, RVB(255, 130, 170));
    recit("Il ouvrait les yeux.");
    efface_recit();
    if (!film_passe) sprites[4].actif = 0;
    mot_devient_echo("POURQUOI", 0, JAUNE, RVB(255, 200, 100));
    if (!film_passe) {
        acteur_espece(1, 3, 16, 38, 0);
        acteur_espece(2, 6, 160, 38, 1);
        gerbe(E_ETOILE, 48, 70, 6, 20);
        gerbe(E_ETOILE, 192, 70, 6, 20);
    }
    recit("On appela ces créatures les Échos. Il en naquit de toutes les humeurs.");

    joue_musique(SONG_BLANC);
    montre_tableau(TAB_LAMPE, 4, 14);
    recit("Puis vint un soir où quelqu'un ne voulut plus entendre la vérité.");
    for (int i = 0; i < 5 && !film_passe; i++) { // la flamme vacille
        vue.force = i & 1 ? 12 : 3;
        joue_son(SON_CHOC);
        joue(10 + i * 3);
    }
    vue.but = vue.force = film_passe ? 0 : 16;
    joue(10);
    if (!film_passe) fondu_vers(-16);

    if (!film_passe) {
        pose_tableau(TAB_PHARE, 84);
        joue_son(SON_COUP);
        while (fondu < 0) {
            fondu += 2;
            image_suivante();
        }
        lueurs_s_enfuient(120, 46);
    }
    recit("La lumière se brisa en quatre Lueurs, et le phare s'éteignit.");

    montre_tableau(TAB_VILLAGE, 14, 0);
    if (!film_passe) vue.allumees = 63;
    recit("Dans tout l'archipel, une fenêtre après l'autre, on cessa de poser des questions.");
    for (int k = 0; k < 6 && !film_passe; k++) {
        vue.allumees &= ~(1 << (k * 5 % 6));
        joue(26);
    }
    recit("Mais cette nuit-là, au-dessus du petit village de Brumeval...");
    for (int i = 0; i < 110 && !film_passe; i++) { // une dernière étincelle descend
        int x = 210 - i, y = 10 + i * 80 / 110 + sinus(i * 6) / 14;
        place_sprite(10, x - 5, y - 5, TUILE_PARTICULES + E_ORBE * 4, 0, 14, 1);
        if (i % 5 == 0) etincelle(E_LUCIOLE, x, y, 4, -4, 0, 24);
        image_suivante();
    }
    cache_sprites(10, 11);
    if (!film_passe) {
        joue_son(SON_SOIN);
        gerbe(E_ETOILE, 100, 90, 10, 22);
        vue.allumees = 1 << 5;
        joue(50);
    }
    recit("... une étincelle tomba. Et quelqu'un la ramassa.");
    joue(30);
    finit_film();
}

// La nouvelle Lueur descend et rejoint les autres. rang : 0 à 3.
static void film_lueur(int rang, const char *nom) {
    commence_film();
    montre_tableau(TAB_MOTS, 6, 0);
    if (!film_passe) vue.couleur = COULEUR_LUEUR[rang];
    lumiere_vers(16);
    for (int i = 0; i < 120 && !film_passe; i++) {
        int r = (120 - i) * 3 / 4, a = i * 5;
        int x = 120 + cosinus(a) * r / 127, y = 62 + sinus(a) * r / 190;
        place_sprite(10, x - 5, y - 5, TUILE_PARTICULES + (E_ORBE + rang) * 4, 0, 14, 1);
        if (i % 4 == 0) etincelle(E_ETOILE, x, y, 0, 6, 0, 20);
        image_suivante();
    }
    if (!film_passe) {
        joue_son(SON_OBTENU);
        gerbe(E_ETOILE, 120, 62, 18, 40);
        flash(14);
        for (int k = 0; k <= rang; k++) // les Lueurs déjà retrouvées, côte à côte
            place_sprite(10 + k, 115 - rang * 14 + k * 28, 57, TUILE_PARTICULES + (E_ORBE + k) * 4, 0, 14, 1);
    }
    recit(formate("Tu reçois la Lueur %s !", nom));
    finit_film();
}

// Première vue de la Tour Miroir, quand Vesper emmène Noé.
static void film_tour_miroir(void) {
    commence_film();
    joue_musique(SONG_TENSION);
    montre_tableau(TAB_MIROIR, 96, 0);
    if (!film_passe) {
        vue.couleur = RVB(150, 180, 255);
        eclair();
    }
    recit("Au nord, sur la Crête, une tour avait poussé en une seule nuit.");
    travelling(0, 0, 260);
    lumiere_vers(12);
    recit("Tout en haut brillait un sourire qui disait oui à tout le monde.");
    if (!film_passe) eclair();
    recit("« Tu as raison », disait-il. « Tu as toujours raison. »");
    joue(30);
    finit_film();
}

// Les quatre Lueurs se posent sur la lampe.
static void film_quatre_lueurs(void) {
    static const char *const N[] = {"La Curiosité, pour chercher.", "L'Honnêteté, pour dire.",
                                    "Le Soin, pour bien le dire.", "Le Courage, pour l'entendre."};
    commence_film();
    joue_musique(SONG_PHARE);
    montre_tableau(TAB_LAMPE, 4, 0);
    for (int k = 0; k < 4 && !film_passe; k++) {
        for (int i = 0; i <= 50 && !film_passe; i++) {
            int x0 = k & 1 ? 250 : -10, f = adouci(i, 50);
            int x = x0 + (112 - x0) * f / 256, y = 100 + (66 - 100) * f / 256 - sinus(i * 128 / 50) / 5;
            place_sprite(10 + k, x - 5, y - 5, TUILE_PARTICULES + (E_ORBE + k) * 4, 0, 14, 1);
            image_suivante();
        }
        sprites[10 + k].actif = 0;
        joue_son(SON_SOIN);
        gerbe(E_ETOILE, 112, 66, 9, 24);
        vue.couleur = COULEUR_LUEUR[k];
        lumiere_vers(4 + k * 2);
        recit(N[k]);
    }
    finit_film();
}

// Le Grand Phare se rallume, et tout l'archipel avec lui.
static void film_rallumage(void) {
    commence_film();
    montre_tableau(TAB_LAMPE, 4, 8);
    recit("Trois, deux, un...");
    lumiere_vers(16);
    joue(24);
    if (!film_passe) {
        joue_son(SON_OBTENU);
        fondu_vers(-16);
        pose_tableau(TAB_PHARE, 84);
        joue_musique(SONG_TITLE);
        fondu_vers(0);
        lumiere_vers(16);
    }
    joue(150);
    recit("Le Grand Phare brillait de nouveau.");
    montre_tableau(TAB_VILLAGE, 14, 0);
    for (int k = 0; k < 6 && !film_passe; k++) {
        vue.allumees |= 1 << (k * 5 % 6);
        joue_son(SON_BOUGE);
        joue(22);
    }
    recit("Cette nuit-là, on vit la lumière jusqu'à Brumeval.");
    finit_film();
}

static void film_traversee(const char *destination) {
    commence_film();
    montre_tableau(TAB_BATEAU, 20, 0);
    joue(50);
    recit(formate("Cap sur %s !", destination));
    joue(40);
    finit_film();
}

// Le dernier soir d'Élias : quarante barques, une vague, et une lampe qui reste allumée.
static void film_quarante_barques(void) {
    commence_film();
    joue_musique(SONG_TENSION);
    montre_tableau(TAB_VAGUE, 0, 0);
    if (!film_passe) vue.allumees = 1 << 13;
    recit("Ce soir-là, quarante barques étaient en mer.");
    for (int k = 0; k < 13 && !film_passe; k++) {
        vue.allumees |= 1 << k;
        joue(9);
    }
    recit("« Une... douze... vingt-trois... » Élias comptait, et Claude comptait avec lui.");
    for (int i = 0; i < 70 && !film_passe; i++) {
        vue.leve = adouci(i, 70) * 44 / 256;
        if (i % 12 == 0) joue_son(SON_CHOC);
        image_suivante();
    }
    recit("Au large, la mer s'était levée.");
    for (int k = 0; k < 13 && !film_passe; k++) { // les barques rentrent une à une
        vue.allumees &= ~(1 << k);
        if (k % 3 == 0) joue_son(SON_PLOUF);
        joue(8);
    }
    recit("« Trente-neuf. Quarante. On les a toutes eues. »");
    for (int i = 0; i < 90 && !film_passe; i++) {
        vue.leve = 44 + adouci(i, 90) * 100 / 256;
        vue.bouge_x = i & 2 ? 2 : -2;
        if (i == 70) vue.allumees = 0, joue_son(SON_TONNERRE);
        image_suivante();
    }
    if (!film_passe) fondu_vers(-16);
    joue(30);
    finit_film();
}

// Le voile d'Omblanc s'ouvre, et chaque souvenir rentre chez lui.
static void film_voile(void) {
    commence_film();
    joue_musique(SONG_BLANC);
    montre_tableau(TAB_BLANC, 0, 0);
    if (!film_passe) acteur_espece(0, SP_OMBLANC, 88, 40, 1);
    recit("Le voile s'ouvrit.");
    for (int i = 0; i < 90 && !film_passe; i++) {
        vue.leve = i * 2 / 3;
        if (i == 30) lumiere_vers(16);
        if (i % 5 == 0)
            etincelle(E_ORBE + hasard(4), 96 + hasard(48), 100, (int)hasard(31) - 15, -20 - (int)hasard(12),
                      0, 60);
        image_suivante();
    }
    recit("Des milliers de lueurs s'envolèrent, chacune vers sa maison.");
    joue_musique(SONG_TITLE);
    montre_tableau(TAB_RIVE, 14, 0);
    lumiere_vers(16);
    recit("Et l'autre rive se rappela, d'un seul coup, comment elle s'appelait.");
    finit_film();
}

static void confettis(int n) {
    for (int i = 0; i < n && !film_passe; i++) {
        if (i % 3 == 0)
            etincelle(i % 2 ? E_ORBE + hasard(4) : E_COEUR, hasard(240), 14, (int)hasard(17) - 8,
                      10 + hasard(10), 0, 70);
        image_suivante();
    }
}

static void film_arene(void) {
    commence_film();
    joue_musique(SONG_CHAMP);
    montre_tableau(TAB_ARENE, 26, 0);
    recit("Les Quatre Vents. On n'y avait plus combattu depuis trente ans.");
    lumiere_vers(16);
    joue_son(SON_MONTE);
    confettis(60);
    recit("Ce soir, tout l'archipel est venu te voir.");
    finit_film();
}

static void film_champion(void) {
    commence_film();
    joue_musique(SONG_WIN);
    montre_tableau(TAB_ARENE, 26, 16);
    for (int i = 0; i < partie.nb_equipe && i < 3 && !film_passe; i++) {
        acteur(i, &partie.equipe[i], i == 0 ? 88 : i == 1 ? 24 : 152, i ? 52 : 46, i != 1);
        gerbe(E_ETOILE, sprites[4 + i].x + 32, 80, 8, 26);
        cri_de(&partie.equipe[i]);
        joue(24);
    }
    confettis(60);
    recit("Tu es Champion des Quatre Vents !");
    sautille(0, 3);
    confettis(60);
    finit_film();
}

static void film_avant_claude(void) {
    commence_film();
    joue_musique(SONG_PHARE);
    montre_tableau(TAB_LAMPE, 4, 6);
    recit("Pour la première fois, la lumière descendit de sa lampe.");
    lumiere_vers(16);
    for (int i = 0; i < 90 && !film_passe; i++) {
        int a = i * 6, r = i / 2;
        if (i % 3 == 0)
            etincelle(E_ORBE + i / 3 % 4, 112 + cosinus(a) * r / 127, 66 + sinus(a) * r / 127, 0, 0, 0, 30);
        image_suivante();
    }
    recit("Et elle vint se placer de l'autre côté du terrain.");
    finit_film();
}

// Un mot écrit par le joueur ouvre les yeux. Laisse le tableau à l'écran : scene_naissance() continue dessus.
static void film_naissance(const Echo *m) {
    commence_film();
    joue_musique(SONG_PHARE);
    montre_tableau(TAB_MOTS, 6, 10);
    ecrit_mot(nom_de(m), 58, BLANC);
    lumiere_vers(16);
    joue(50);
    if (!film_passe) {
        joue_son(SON_MONTE);
        for (int i = 0; i < 40; i++) {
            int a = hasard(256);
            etincelle(E_ETOILE, 120 + cosinus(a) / 2, 66 + sinus(a) / 3, -cosinus(a) / 3, -sinus(a) / 5, 0,
                      14);
            image_suivante();
        }
        fondu_vers(-16);
    }
    film_passe = 0; // la suite se voit toujours
    film = 0;
    bande_haut = bande_bas = 0;
    if (scene_vivante != vit_tableau) pose_tableau(TAB_MOTS, 6);
    vue.force = vue.but = 14;
    efface_ecran();
    acteur(0, m, 88, 34, 1);
    silhouette(0, couleurs_de(m), 0x7FFF, 16);
    gerbe(E_ETOILE, 120, 66, 18, 36);
    fondu_vers(0);
    revele(0, couleurs_de(m), 24);
    cri_de(m);
    sautille(0, 2);
}

// ---- les villes

// Vingt personnes, une échelle, et le moulin repart.
static void film_moulin(void) {
    commence_film();
    joue_musique(SONG_PHARE);
    montre_tableau(TAB_MOULIN, 0, 16);
    recit(
        "On apporta l'échelle. Puis un panier. Puis, sans bruit, trois oeufs descendirent de main en main.");
    if (!film_passe) {
        joue_son(SON_PORTE);
        vue.bouge_x = 3;
        vue.leve = 1; // les ailes se mettent à tourner
    }
    recit("Là-haut, Mathurin ouvrit les doigts. Le moulin craqua, toussa...");
    joue_musique(SONG_TOWN);
    if (!film_passe) vue.leve = 3;
    recit("... et tout Moulin-Soufflé se remit à parler en même temps.");
    pluie_d_etincelles(E_ETOILE, 40, 20, 160, 18, 1);
    joue(70);
    finit_film();
}

static void film_digue(void) {
    commence_film();
    joue_musique(SONG_ROUTE);
    montre_tableau(TAB_VILLAGE, 0, 0);
    recit("Nestor dit la phrase, d'une traite, sans bouger les mains.");
    for (int k = 0; k < 6 && !film_passe; k++) { // les fenêtres s'allument, l'une après l'autre
        vue.allumees |= 1 << k;
        joue_son(SON_BOUGE);
        joue(22);
    }
    recit("Il y eut un silence. Puis une porte s'ouvrit. Puis une autre. Puis toutes.");
    recit("On fut quarante et un. Un de plus que l'an dernier.");
    finit_film();
}

// Vesper et Lucien, onze ans plus tôt.
static void film_hiver(void) {
    commence_film();
    joue_musique(SONG_MEMOIRE);
    montre_tableau(TAB_HIVER, 0, 16);
    travelling(0, 0, 200);
    recit("Vesper avait neuf ans, et Lucien six. Cet hiver-là, il toussait.");
    recit(
        "« Il va guérir ? » demandait-elle chaque matin. « Bien sûr », disait-on. Et on regardait ailleurs.");
    recit("Le médecin savait. Honorine savait. Tout Soindre savait.");
    lumiere_vers(5);
    recit("Un soir, elle partit chercher de la neige bien propre, pour lui faire une surprise.");
    lumiere_vers(0);
    joue(50);
    recit("Quand elle revint, la fenêtre était éteinte. Personne ne lui avait dit de rester.");
    joue(40);
    finit_film();
}

static void film_choeur(void) {
    commence_film();
    joue_musique(SONG_PHARE);
    montre_tableau(TAB_HIVER, 0, 8);
    recit(
        "Une voix grave monta de la place. Une autre la rejoignit, plus haut. Puis un enfant, tout en haut.");
    lumiere_vers(16);
    for (int i = 0; i < 90 && !film_passe; i++) {
        if (i % 6 == 0) etincelle(E_ORBE + i / 6 % 4, 60 + hasard(120), 118, (int)hasard(9) - 4, -14, 0, 60);
        image_suivante();
    }
    recit("Sur le col, la neige écouta. Elle hésita...");
    if (!film_passe) joue_son(SON_COUP);
    for (int i = 0; i < 100 && !film_passe; i++) { // l'avalanche
        vue.bouge_x = i & 2 ? 3 : -3;
        if (i % 2 == 0) etincelle(E_FLOCON, hasard(240), 20, (int)hasard(13) - 6, 24, 2, 50);
        if (i % 20 == 0) joue_son(SON_CHOC);
        image_suivante();
    }
    recit("... et tomba d'un seul bloc, comme un rideau. Derrière, il y avait la route.");
    finit_film();
}

static void film_caravane(void) {
    commence_film();
    joue_musique(SONG_DESERT);
    montre_tableau(TAB_DESERT, 0, 16);
    travelling(16, 0, 300);
    for (int k = 0; k < 14 && !film_passe; k++) {
        vue.allumees |= 1 << k;
        joue(9);
    }
    recit("Le soir venu, quand l'étoile rouge toucha la dune, neuf cents voix prirent la chanson au début.");
    recit("Au puits à sec, on pleura un peu. Puis on tourna à droite.");
    recit("Et vers l'aube, le vent se mit à sentir la pierre.");
    finit_film();
}

static void film_quarante_lampes(void) {
    commence_film();
    joue_musique(SONG_PHARE);
    montre_tableau(TAB_VAGUE, 0, 0);
    recit("On n'avait pas sorti les barques depuis dix ans. Les rames, elles, se rappelaient.");
    for (int k = 0; k < 13 && !film_passe; k++) {
        vue.allumees |= 1 << k;
        joue_son(k % 4 ? SON_BOUGE : SON_PLOUF);
        joue(12);
    }
    recit("Quarante lampes glissèrent sur l'eau, jusqu'au phare couché dans le marais.");
    recit("Et là, sans que personne ne l'ait décidé, on se mit à compter. À voix haute. Jusqu'à quarante.");
    joue(60);
    finit_film();
}

// ---- cartons de fin d'acte : un tableau et une phrase à chaque fois

typedef struct {
    u8 tableau, y;
    const char *texte;
} Carton;

static void cartons(const Carton *c, int n) {
    commence_film();
    joue_musique(SONG_TITLE);
    for (int i = 0; i < n; i++) {
        if (!film_passe && (!i || c[i].tableau != c[i - 1].tableau)) {
            montre_tableau(c[i].tableau, c[i].y, 0);
            lumiere_vers(c[i].tableau == TAB_LAMPE ? 11 : 15);
            vue.allumees = 0xFFFF;
        }
        recit(c[i].texte);
    }
    finit_film();
}

// ---- cartons de chapitre

static void carton_chapitre(int i) {
    static const u8 T[NB_CHAPITRES][2] = {
        {TAB_VILLAGE, 40}, {TAB_MOULIN, 20}, {TAB_PHARE, 70},   {TAB_MOTS, 20},     {TAB_VAGUE, 20},
        {TAB_VILLAGE, 40}, {TAB_MIROIR, 90}, {TAB_MINE, 20},    {TAB_HIVER, 30},    {TAB_HIVER, 0},
        {TAB_MIROIR, 0},   {TAB_LAMPE, 10},  {TAB_RIVE, 40},    {TAB_DESERT, 30},   {TAB_RIVE, 40},
        {TAB_VAGUE, 20},   {TAB_VAGUE, 0},   {TAB_VILLAGE, 40}, {TAB_BLANC, 0},     {TAB_BLANC, 30},
        {TAB_BLANC, 60},   {TAB_ARENE, 40},  {TAB_PHARE, 70},   {TAB_LANTERNES, 96}};
    commence_film();
    bande_bas = 66;
    montre_tableau(T[i][0], T[i][1], 0);
    if (film_passe) {
        finit_film();
        return;
    }
    lumiere_vers(i == 2 ? 5 : 13);
    vue.leve = T[i][0] == TAB_MOULIN ? 2 : 0;
    vue.allumees = T[i][0] == TAB_DESERT ? 0x3FFF : 0x2BCD;
    travelling(6, T[i][1] + 6, 300);
    joue_son(SON_OBTENU);
    for (int k = 0; k <= 24 && !film_passe; k++) { // un trait s'ouvre depuis le centre
        rectangle(120 - k * 4, 114, k * 8, 1, ORANGE);
        image_suivante();
    }
    ecrit(12, 98, formate("Chapitre %d", i + 1), ORANGE);
    joue(16);
    ecrit_a_droite(228, 98, CHAPITRES[i].nom, BLANC);
    joue(20);
    ecrit_lignes(12, 119, 216, CHAPITRES[i].resume, CLAIR, 13);
    touches_neuves = 0;
    for (int k = 0; k < 420 && !film_passe && !(k > 20 && touches_neuves & (T_A | T_B)); k++)
        image_suivante();
    finit_film();
}
