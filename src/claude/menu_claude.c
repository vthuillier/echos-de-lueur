// Le menu de Claude.

// Parler à Claude.
static void menu_claude(void) {
    const char *h =
        !drapeau(FL_NOE1) ? "Noé trépigne dans l'atelier. Un petit duel lui ferait du bien. Ensuite, cap au "
                            "nord par le sentier."
        : !drapeau(FL_MOULIN) ? (classe_ecoutee() ? "Les enfants ont parlé. Montons voir ce qui coince dans "
                                                    "le moulin, au nord-ouest de Moulin-Soufflé."
                                                  : "À Moulin-Soufflé, au bout du sentier, le moulin s'est "
                                                    "arrêté. Commençons par l'école, au nord-est.")
        : !drapeau(FL_L1)     ? "Le phare de Port-Question est au nord. Lis les trois livres, puis parle à "
                                "Isidore. Vise le niveau 10 environ."
        : drapeau(FL_VU_VILLAGE) && !drapeau(FL_DIGUE) &&
                partie.visitees[MAP_FRANCHE >> 3] >> (MAP_FRANCHE & 7) & 1
            ? (fuites_vues() == 3 ? "On a vu les trois fuites. Nestor attend sur la place de Digue-Haute."
                                  : "Digue-Haute est à l'est de Franchecombe. Longeons le mur, tout en haut "
                                    ": il y a trois fuites à "
                                    "trouver.")
        : !drapeau(FL_L2) ? "Traverse le Bois des Non-Dits, à l'est du port. Vérane garde le phare à l'ouest "
                            "de Franchecombe. Niveau 16 conseillé."
        : !drapeau(FL_NOE2)
            ? "La Grotte des Résonances s'ouvre au nord de Franchecombe. J'y entends une voix connue."
        : !drapeau(FL_FILON)
            ? (mineurs_sauves() == 3
                   ? "Les mineurs sont remontés. Il reste quelqu'un près de l'entrée de la galerie."
                   : "Trois mineurs sont coincés sous Filon-Clair, au nord de la grotte. Garance nous dira "
                     "tout. "
                     "Niveau 20 conseillé.")
        : !drapeau(FL_HIVER)
            ? "À Soindre, une vieille dame met trois bols sur sa table. C'est la maison au nord-ouest."
        : !drapeau(FL_L3) ? "Soindre est au nord de Filon-Clair. Baptiste te demandera de l'aide avant le "
                            "duel. Niveau 23 conseillé."
        : !drapeau(FL_CHOEUR)
            ? "Le col est bouché. À Hautechoeur, à l'est de Soindre, le choeur savait l'ouvrir. Céleste est "
              "dans la salle de concert. Niveau 25 conseillé."
        : !drapeau(FL_L4)
            ? "La Tour Miroir est sur la Crête du Doute, à l'est de Hautechoeur. Colombe a monté "
              "un camp juste devant. Niveau 28 conseillé."
        : !drapeau(FL_FIN) ? "Le Grand Phare est à droite de la tour. Noé nous y attend."
                           : conseil_acte2();
    static const char *const O[] = {"Où aller ?", "Guide",      "Notre histoire", "Voyager",
                                    "Bavarder",   "Difficulté", "Tricher ?",      "Rien, merci"};
    for (;;) {
        int r = demande("CLAUDE|Oui, @ ?", O, 8);
        if (r == 7) return;
        if (r == 6) menu_triche();
        if (r == 0) {
            dit(formate("CLAUDE|%s", h));
            if (partie.annonce)
                dit(annonce_reussie() ? "CLAUDE|Et ton annonce est réussie ! Passe au cahier d'une Halte "
                                        "pour la récompense."
                                      : formate("CLAUDE|Et ton annonce : %s", texte_annonce()));
        }
        if (r == 1) menu_guide();
        if (r == 2 && menu_histoire()) return;
        if (r == 3 && menu_voyage()) return;
        if (r == 5) choix_difficulte();
        if (r == 4) {
            static u8 k;
            if (k % 2 == 0 && bavarde_promesse()) {
                k++;
                continue;
            }
            k = (k + 1) % 5;
            if (k == 1)
                dit(drapeau(FL_FIN) ? "CLAUDE|Si je vais bien ? Je ne suis pas sûr de ce que ça veut dire "
                                      "pour moi, mais si ça ressemble à quelque chose, c'est à ça."
                                    : "CLAUDE|Il me manque des morceaux, mais je suis en bonne compagnie. Et "
                                      "toi ? N'oublie pas de boire un verre d'eau.");
            else if (k == 3)
                dit("CLAUDE|Non, je ne sais pas tout. Je peux même me tromper avec beaucoup d'assurance, "
                    "alors vérifie ce qui compte. Même quand c'est moi.");
            else {
                static const char *const J[] = {
                    "Pourquoi le phare ne perd jamais à cache-cache ? Il perd toujours, en fait. C'est ça, "
                    "la blague.",
                    "Un Calculot entre dans un bar. Puis un deuxième. Il en est très satisfait.",
                    "J'avais une blague sur l'écho. J'avais une blague sur l'écho.",
                    "Que dit un Cailloche pressé ? On ne sait pas encore. Repassez au printemps."};
                dit(formate("CLAUDE|%s", J[hasard(4)]));
            }
        }
    }
}
