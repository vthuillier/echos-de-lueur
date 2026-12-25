// Médailles, et sauvegarde automatique.

// Compte les bits levés parmi les n premiers.
static int compte_bits(const u8 *p, int n) {
    int c = 0;
    for (int i = 0; i < n; i++) c += p[i >> 3] >> (i & 7) & 1;
    return c;
}

// Niveau du meilleur Écho de l'équipe.
static int plus_haut_niveau(void) {
    int l = 1;
    for (int i = 0; i < partie.nb_equipe; i++)
        if (partie.equipe[i].niveau > l) l = partie.equipe[i].niveau;
    return l;
}

// Rien n'est écrit tant que le joueur n'a pas sauvegardé une première fois lui-même.
static void sauvegarde_auto(void) {
    if (!partie.magie || partie.options & OPT_NOAUTO || en_tour.actif) return;
    partie.x = HEROS.x;
    partie.y = HEROS.y;
    partie.dir = HEROS.dir;
    sauvegarde();
}

// ---- médailles
typedef struct {
    const char *nom, *comment;
} Medaille;

static const Medaille MEDAILLES[] = {{"Premier pas", "Choisir un partenaire."},
                                     {"Quatre Lueurs", "Réunir les quatre Lueurs."},
                                     {"Phare rallumé", "Finir l'acte I."},
                                     {"Les noms rendus", "Finir l'acte II."},
                                     {"Champion", "Gagner aux Quatre Vents."},
                                     {"Dernière page", "Battre Claude."},
                                     {"Dix amis", "Accorder 10 espèces."},
                                     {"Bonne oreille", "Accorder 50 espèces."},
                                     {"Cent voix", "Accorder 100 espèces."},
                                     {"Échodex complet", "Accorder toutes les espèces."},
                                     {"Coup de chance", "Accorder un Écho irisé."},
                                     {"Arc-en-ciel", "Accorder 5 espèces irisées."},
                                     {"Ça pousse", "Voir une évolution."},
                                     {"Bien entraîné", "Gagner 50 combats."},
                                     {"Vieux loup", "Gagner 300 combats."},
                                     {"Bonnes chaussures", "Faire 5000 pas."},
                                     {"Partout chez soi", "Visiter toutes les cartes."},
                                     {"Bas de laine", "Avoir 20000 lumens."},
                                     {"À mi-chemin", "Un Écho au niveau 50."},
                                     {"Au sommet", "Un Écho au niveau 100."},
                                     {"Habitué du club", "10 victoires de suite au club."},
                                     {"Légende du club", "25 victoires de suite au club."},
                                     {"Coup de main", "Réussir une petite annonce."},
                                     {"Voisin modèle", "Réussir 10 petites annonces."},
                                     {"Mauvaise influence", "Faire tricher Claude 10 fois."},
                                     {"Oiseau de nuit", "Accorder un Écho la nuit."},
                                     {"Six raretés", "Accorder les 6 Échos rares."},
                                     {"Au commencement", "Faire naître un Écho d'un mot."},
                                     {"Sans un coup", "Convaincre un Écho en lui parlant."},
                                     {"Grande oreille", "Convaincre 20 Échos en leur parlant."},
                                     {"Parole d'or", "Tenir les 6 promesses."},
                                     {"Longue mémoire", "Un Écho avec 5 souvenirs."},
                                     {"Douze feux", "Vivre toutes les veillées."},
                                     {"Dix réponses", "Rapporter à Lila ce qu'elle cherche."},
                                     {"Cinq pages", "Réveiller les pages d'Élias."},
                                     {"Facteur", "Retrouver les 4 brouillons de Noé."},
                                     {"Fine mouche", "Accorder les huit Échos des eaux."},
                                     {"Dixième marche", "Passer 10 étages de la Tour sans fin."},
                                     {"Tête dans les nuages", "Passer 30 étages de la Tour sans fin."},
                                     {"Les Premiers Mots", "Entendre la phrase des six."}};
#define NB_MEDAILLES (int)(sizeof MEDAILLES / sizeof *MEDAILLES)

// La condition de la médaille i est-elle remplie ? c : nombre d'espèces accordées, ir : d'espèces irisées. On les
// compte une seule fois pour toutes les médailles : les recompter à chacune figeait l'image après chaque dialogue.
static int medaille_meritee(int i, int c, int ir) {
    int n = 0;
    switch (i) {
        case 0: return drapeau(FL_STARTER);
        case 1: return drapeau(FL_L4);
        case 2: return drapeau(FL_FIN);
        case 3: return drapeau(FL_FIN2);
        case 4: return drapeau(FL_CHAMP);
        case 5: return drapeau(FL_FIN3);
        case 6: return c >= 10;
        case 7: return c >= 50;
        case 8: return c >= 100;
        case 9: return c == NB_ESPECES;
        case 10: return ir > 0;
        case 11: return ir > 4;
        case 12: return partie.evolutions > 0;
        case 13: return partie.victoires >= 50;
        case 14: return partie.victoires >= 300;
        case 15: return partie.pas >= 5000;
        case 16: { // les sanctuaires des Premiers Mots ne comptent pas : on n'y va que par une énigme
            int n_ = 0;
            for (int m = 0; m < NB_CARTES; m++)
                n_ += (m >= MAP_SANCT0 && m <= MAP_SANCT5) || partie.visitees[m >> 3] >> (m & 7) & 1;
            return n_ == NB_CARTES;
        }
        case 17: return partie.lumens >= 20000;
        case 18: return plus_haut_niveau() >= 50;
        case 19: return plus_haut_niveau() >= 100;
        case 20: return partie.record_club >= 10;
        case 21: return partie.record_club >= 25;
        case 22: return partie.annonces_reussies > 0;
        case 23: return partie.annonces_reussies >= 10;
        case 24: return partie.triches >= 10;
        case 25: return partie.misc & MISC_NUIT;
        case 26:
            for (int k = 0; k < NB_ESPECES; k++) n += est_rare(k) && partie.accordes[k >> 3] >> (k & 7) & 1;
            return n == 6;
        case 27: return partie.mots_nes > 0;
        case 28: return partie.paix > 0;
        case 29: return partie.paix >= 20;
        case 30:
            for (int p = 0; p < NB_PROMESSES; p++) n += partie.promesse[p] == TENUE;
            return n == NB_PROMESSES;
        case 32: return veillees_vecues() == NB_VEILLEES;
        case 33: return drapeau(FL_LILA2);
        case 34: return drapeau(FL_PB_LU);
        case 35: return drapeau(FL_LN1) && drapeau(FL_LN2) && drapeau(FL_LN3) && drapeau(FL_LN4);
        case 36:
            for (int k = SP_EAUX; k < SP_LEGENDE; k++) n += partie.accordes[k >> 3] >> (k & 7) & 1;
            return n == SP_LEGENDE - SP_EAUX;
        case 37: return partie.record_tour >= 10;
        case 38: return partie.record_tour >= 30;
        case 39: { // les six Premiers Mots réunis
            int n_ = 0;
            for (int h = 0; h < 6; h++) n_ += partie.legende_etat[h] == 3;
            return n_ == 6;
        }
        default:
            for (int k = 0; k < partie.nb_equipe; k++) {
                u16 v = partie.equipe[k].souvenirs;
                n |= compte_bits((u8 *)&v, 16) >= 5;
            }
            return n;
    }
}

// Remet les médailles gagnées depuis la dernière fois.
static void verifie_medailles(void) {
    int n = 0, k = 0, c = compte_bits(partie.accordes, NB_ESPECES), ir = compte_bits(partie.iris, NB_ESPECES);
    for (int i = 0; i < NB_MEDAILLES; i++)
        if (!(partie.medailles[i >> 3] >> (i & 7) & 1) && medaille_meritee(i, c, ir)) {
            partie.medailles[i >> 3] |= 1 << (i & 7);
            n++;
            k = i;
        }
    if (!n) return;
    joue_son(SON_OBTENU);
    dit(n == 1 ? formate("Médaille gagnée : %s !", MEDAILLES[k].nom)
               : formate("%d médailles gagnées ! Elles sont dans START, Médailles.", n));
}

// Liste des médailles.
static void menu_medailles(void) {
    int c = 0;
    for (;;) {
        int t = c > 6 ? c - 6 : 0;
        fond_menu("Médailles");
        ecrit_a_droite(232, 2, formate("%d/%d", compte_bits(partie.medailles, NB_MEDAILLES), NB_MEDAILLES),
                       BLANC);
        cadre(6, 22, 228, 108);
        for (int j = 0; j < 7 && t + j < NB_MEDAILLES; j++) {
            int i = t + j, g = partie.medailles[i >> 3] >> (i & 7) & 1, y = 27 + j * 14;
            if (i == c) rectangle(12, y, 216, 14, ORANGE);
            rectangle(17, y + 3, 8, 8, g ? JAUNE : CLAIR);
            rectangle(19, y + 5, 4, 4, g ? ORANGE : GRIS);
            ecrit(32, y, MEDAILLES[i].nom, i == c ? BLANC : g ? ENCRE : GRIS);
        }
        ecrit(10, 140, MEDAILLES[c].comment, CLAIR);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_HAUT) c = (c + NB_MEDAILLES - 1) % NB_MEDAILLES;
        if (touches_neuves & T_BAS) c = (c + 1) % NB_MEDAILLES;
        if (touches_neuves & (T_A | T_B)) {
            efface_ecran();
            return;
        }
    }
}
