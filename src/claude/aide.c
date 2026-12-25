// Ce que Claude propose dans son menu : difficulté, roue, guide, récit, voyage, conseils.

// Fait choisir la difficulté.
static void choix_difficulte(void) {
    static const char *const
        O[] = {"Balade", "Aventure", "Défi", "Tempête"},
        *const D[] = {"Balade : pour l'histoire. Adversaires plus faibles, apprentissage rapide.",
                      "Aventure : l'équilibre prévu pour une première partie.",
                      "Défi : adversaires plus forts et plus malins. Les grands dresseurs se soignent.",
                      "Tempête : tout est plus dur, et pas de sac pendant les duels. Courage."};
    for (;;) {
        if (en_combat) rectangle(0, 0, 240, 112, NUIT);
        dit_et_garde("Quelle difficulté ? Tu pourras en changer plus tard, en parlant à Claude.", 1);
        int r = choisit(140, 30, 90, O, 4, partie.difficulte, 0);
        dit(D[r]);
        dit_et_garde("On garde ce choix ?", 1);
        int y = choisit(180, 74, 54, OUI_NON, 2, 0, 0);
        if (!en_combat) efface_ecran();
        if (!y) {
            partie.difficulte = r;
            return;
        }
    }
}

static void menu_roue(void) { // les six humeurs en cercle ; celle du haut est choisie
    static const u8 X[6] = {120, 184, 184, 120, 56, 56}, Y[6] = {34, 58, 94, 116, 94, 58};
    int c = 0;
    for (;;) {
        fond_menu("La roue des humeurs");
        for (int i = 0; i < 6; i++) {
            int k = (i - c + 6) % 6, x = X[k], y = Y[k], r = efficacite(c, i);
            rectangle(x - 29, y - 9, 58, 19,
                      i == c             ? BLANC
                      : r == 3           ? VERT
                      : k == 4 || k == 5 ? ROUGE
                                         : ENCRE);
            rectangle(x - 27, y - 7, 54, 15, COULEUR_HUMEUR[i]);
            ecrit_au_centre(x, y - 6, HUMEURS[i], ENCRE);
        }
        ecrit_au_centre(120, 62, HUMEURS[c], BLANC);
        ecrit_au_centre(120, 76, "vert : fort", VERT);
        ecrit_au_centre(120, 88, "rouge : faible", ROSE);
        ecrit(8, 143, "Gauche, droite : tourner   B : retour", CLAIR);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & (T_GAUCHE | T_HAUT)) c = (c + 5) % 6;
        if (touches_neuves & (T_DROITE | T_BAS)) c = (c + 1) % 6;
        if (touches_neuves & (T_A | T_B)) {
            efface_ecran();
            recharge_monde();
            dessine_monde();
            return;
        }
    }
}

// Le guide du débutant.
static void menu_guide(void) {
    static const char *const O[] = {
        "La roue des humeurs", "Combattre", "Accorder un Écho", "Progresser", "Se soigner",
        "Jour, nuit, raretés", "Retour"};
    for (;;) {
        int r = demande("CLAUDE|Que veux-tu savoir ?", O, 7);
        if (r == 6) return;
        if (r == 5) {
            dit("CLAUDE|La nuit, les Échos de Rêve et de Silence sortent plus souvent. Le jour, c'est Raison "
                "et Coeur. Un jour entier dure vingt minutes.");
            dit("CLAUDE|Une fois sur cent vingt-huit, un Écho sauvage est irisé : ses couleurs sont "
                "différentes. Ne le laisse pas filer !");
            dit("CLAUDE|Dans les Haltes, un cahier propose des petites annonces. Et quand le Grand Phare "
                "brillera, un club de duels ouvrira en bas de la Tour Miroir.");
        }
        if (r == 0) menu_roue();
        if (r == 1) {
            dit("CLAUDE|Chaque tour, tu choisis une action. Une capacité dépense du Souffle, et trois points "
                "reviennent à chaque tour. Garde les grosses pour le bon moment.");
            dit("CLAUDE|Il n'y a pas de réserve qui s'épuise : au combat suivant, ton Souffle est plein. "
                "Utiliser une capacité de la même humeur que ton Écho la rend plus forte.");
            dit("CLAUDE|Le temps suit les combats. Il renforce une humeur, et affaiblit celle d'en face sur la "
                "roue. La Girouette appelle celui de ton Écho, pour cinq tours.");
        }
        if (r == 2) {
            dit("CLAUDE|Affaiblis un Écho sauvage dans l'herbe, puis Sac, Diapason. Moins il a de PV, plus "
                "il accepte. Troublé ou usé, encore plus.");
            dit("CLAUDE|Ton équipe compte six Échos. Les suivants t'attendent au Refuge, dans n'importe "
                "quelle Halte, la maison rose au coeur.");
            dit("CLAUDE|Certains Échos ne vivent que dans l'eau. Un pêcheur de Port-Question, après ta première "
                "Lueur, a une canne à donner. Face à l'eau, presse A.");
        }
        if (r == 3) {
            dit("CLAUDE|Seuls les Échos qui se battent gagnent de l'expérience. À certains niveaux, ils "
                "apprennent une capacité ou se transforment.");
            dit("CLAUDE|Le Marché vend aussi des livres, qui enseignent une capacité, et l'Éclat d'éveil, qui "
                "fait évoluer plus tôt. Il s'agrandit à chaque Lueur.");
            dit("CLAUDE|Chaque Écho peut garder un objet sur lui : Sac, rayon À donner. Gauche et droite changent "
                "de rayon.");
            if (drapeau(FL_FIN))
                dit("CLAUDE|À la Tour Miroir, en bas à gauche, un escalier descend vers la Tour sans fin. On y "
                    "monte à trois, et on n'y perd rien.");
            dit("CLAUDE|Bloqué contre quelqu'un ? Change l'ordre dans Équipe, cherche une humeur Forte, ou "
                "gagne deux niveaux dans l'herbe. Et demande-moi où aller, je sais le niveau conseillé.");
        }
        if (r == 4) {
            dit("CLAUDE|La Halte soigne tout le monde gratuitement. Les Baumes du Marché soignent en route. "
                "Si toute l'équipe tombe, tu te réveilles au dernier lieu de soin, sans rien perdre.");
            dit("CLAUDE|Sauvegarde une première fois : START, puis Sauver. Ensuite, je le fais aussi à "
                "chaque porte. Ça se règle dans Options.");
        }
    }
}

static int menu_veillees(void); // histoire/veillees.c

// Relire les chapitres déjà commencés. Rend 1 si une veillée a été vécue entre-temps.
static int menu_histoire(void) {
    int c = partie.chapitre ? partie.chapitre - 1 : 0;
    for (;;) {
        fond_menu("Notre histoire");
        ecrit_a_droite(232, 2, formate("%d/%d", c + 1, NB_CHAPITRES), BLANC);
        cadre(6, 24, 228, 112);
        ecrit_au_centre(120, 34, formate("Chapitre %d", c + 1), ORANGE);
        ecrit_au_centre(120, 50, CHAPITRES[c].nom, ENCRE);
        rectangle(90, 68, 60, 1, ORANGE);
        ecrit_lignes(20, 78, 200, CHAPITRES[c].resume, ENCRE, 14);
        ecrit(8, 143, "A : nos veillées   B : retour", CLAIR);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & (T_HAUT | T_GAUCHE) && c) c--;
        if (touches_neuves & (T_BAS | T_DROITE) && c + 1 < partie.chapitre) c++;
        if (touches_neuves & T_A && menu_veillees()) return 1;
        if (touches_neuves & T_B) {
            efface_ecran();
            recharge_monde();
            dessine_monde();
            return 0;
        }
    }
}

// Voyage rapide vers une carte.
static void voyage_vers(int m) { // arrivée par bateau ou par la lumière
    joue_son(SON_PORTE);
    fondu_vers(16);
    efface_ecran();
    if (m == MAP_ARENE) {
        partie.retour_carte = partie.carte;
        partie.retour_x = HEROS.x;
        partie.retour_y = HEROS.y;
        charge_carte(m, CARTES[m].passages[0].x, CARTES[m].passages[0].y - 1, 1);
    } else
        charge_carte(m, ARRIVEES[m * 2], ARRIVEES[m * 2 + 1], 0);
    LANTERNE.px += 8;
    annonce_chapitre();
    affiche_lieu();
    dessine_monde();
    fondu_vers(0);
    for (int k = 0; k < 40; k++) image_monde();
    range_lieu();
    decouvre_lieu();
}

// Choix de la ville où aller par la lumière.
static int menu_voyage(void) {
    if (!drapeau(FL_FIN)) {
        dit("CLAUDE|Quand le Grand Phare brillera, je pourrai te guider d'une ville à l'autre par la "
            "lumière. Pour l'instant, on marche. C'est joli aussi.");
        return 0;
    }
    if (partie.carte == MAP_GREVE && !drapeau(FL_FIN3)) {
        dit("CLAUDE|Partir maintenant ? Ils sont tous là, @. Colombe t'attend au bout du ponton.");
        return 0;
    }
    if (carte->ambiance > MOOD_LAVA) {
        dit("CLAUDE|Il me faut le ciel au-dessus de nous. Sortons d'abord.");
        return 0;
    }
    static const u8 T[2][8] = {
        {MAP_MOULIN, MAP_PORT, MAP_FRANCHE, MAP_DIGUE, MAP_FILON, MAP_SOINDRE, MAP_CHOEUR, MAP_GREVE},
        {MAP_ENCRIER, MAP_OASIS, MAP_PALIM, MAP_BARQUES, MAP_FORGE, MAP_ENCRIER, MAP_ENCRIER}};
    static const char *const RIVES[] = {"Notre rive", "L'autre rive"};
    int rive = drapeau(FL_ENCR) ? demande("CLAUDE|De quel côté de l'eau ?", RIVES, 2) : 0;
    const char *o[9];
    u8 id[9];
    int n = 0;
    for (int i = 0; i < (rive ? 5 : 8); i++) {
        int m = T[rive][i];
        int connue = partie.visitees[m >> 3] >> (m & 7) & 1 || (m == MAP_GREVE && drapeau(FL_FIN3));
        if (m != partie.carte && connue && ARRIVEES[m * 2]) {
            o[n] = CARTES[m].nom;
            id[n++] = m;
        }
    }
    o[n++] = "Rester ici";
    int r = demande("CLAUDE|Où va la lumière ?", o, n);
    if (r == n - 1) return 0;
    voyage_vers(id[r]);
    return 1;
}

// Prochain but, pendant et après l'acte II.
static const char *conseil_acte2(void) {
    return !drapeau(FL_ENCR)
               ? "Un marin vient d'accoster au quai de Port-Question. Il connaît peut-être cette côte."
           : !drapeau(FL_PLUME)
               ? "Il y a une jeune fille près du quai d'Encrier. Elle a l'air d'avoir des ennuis."
           : !drapeau(FL_OASIS) ? "La caravane de Shéra tourne en rond à Mille-Tentes, après les dunes. Il "
                                  "manque trois couplets à sa "
                                  "chanson. Niveau 38 conseillé."
           : !drapeau(FL_NOM3) || !drapeau(FL_NOM1) || !drapeau(FL_NOM2)
               ? "À Palimpseste, trois habitants ont perdu leur nom. La mairie, au nord-ouest, garde un "
                 "registre."
           : !drapeau(FL_PG1)     ? "Lacune attend sur la place de Palimpseste. Niveau 38 conseillé."
           : !drapeau(FL_PG2)     ? "Le phare du Marais des Virgules s'est enfoncé dans l'eau. Il faut "
                                    "descendre. Niveau 46 conseillé."
           : !drapeau(FL_BARQUES) ? "À Quarante-Barques, au nord du marais, trois lampes sont éteintes sur "
                                    "le quai. Le capitaine habite la "
                                    "maison à la bouée. Niveau 47 conseillé."
           : !drapeau(FL_PG3)
               ? "Sibylle, la forgeronne de Forgecoeur, garde la clé de la Bibliothèque. Niveau 51 conseillé."
           : !drapeau(FL_PG4)
               ? "Ambre est au sommet de la Bibliothèque Blanche, à Forgecoeur. Niveau 56 conseillé."
           : !drapeau(FL_MEMOIRE) ? "Derrière Ambre, il y a la Ville d'Avant. Trois souvenirs nous attendent "
                                    ": un enfant, un gardien, et une "
                                    "page de moi."
           : !drapeau(FL_FIN2)
               ? "Au bout de la Ville d'Avant, il y a le Blanc. Je suis avec toi. Niveau 60 conseillé."
           : !drapeau(FL_CHAMP) ? "Octave peut te mener aux Quatre Vents. Cinq amis t'y attendent, et aucun "
                                  "ne te fera de cadeau. Niveau 65 conseillé."
           : !drapeau(FL_FETE) && !drapeau(FL_FIN3)
               ? "Viens me voir en haut du Grand Phare. J'ai une faveur à te demander."
           : !drapeau(FL_FIN3)
               ? "Colombe t'attend au bout du ponton. Prends le temps de dire bonsoir à tout le monde."
               : "On a tout vécu, ou presque. Des Échos rares se cachent encore : au jardin, "
                 "sur la crête, dans le bois, à la Bibliothèque et dans le Blanc. Et Colombe "
                 "récompense un Échodex bien rempli.";
}
