// Point d'entrée du jeu.
//
// Tous les fichiers sont inclus ici, les uns après les autres, et compilés ensemble en un seul bloc. L'ordre
// compte : un fichier peut utiliser ce que les précédents définissent. Lis-les dans cet ordre pour comprendre
// le jeu. docs/ARCHITECTURE.md donne la carte complète.
#include "jeu.h"
#include "../evenements.h" // produit par tools/gen.py : déclare les fonctions ev_* des personnages
#include "../data.h"       // produit par tools/gen.py : dessins, cartes, Échos, dresseurs, musiques

// Moteur : le son, le temps, la langue, les dessins, les dialogues
#include "moteur/son.c"
#include "moteur/bruitages.c"
#include "moteur/temps.c"
#include "moteur/langue.c"
#include "moteur/dessin.c"
#include "moteur/etincelles.c"
#include "moteur/dialogue.c"
#include "moteur/clavier.c"

// Qui est où, et le ciel : le décor des combats en dépend
#include "monde/entites.c"
#include "monde/ciel.c"

// Combat : des règles jusqu'au déroulement complet d'un duel
#include "combat/mots.c"
#include "combat/regles.c"
#include "combat/meteo.c"
#include "combat/decor.c"
#include "combat/affichage.c"
#include "combat/equipement.c"
#include "combat/effets.c"
#include "combat/progression.c"
#include "combat/attaque.c"
#include "combat/capture.c"
#include "combat/entree.c"
#include "combat/parole.c"
#include "combat/combat.c"

// Menus et sauvegarde
#include "menus/fiche.c"
#include "menus/equipe.c"
#include "menus/sac.c"
#include "menus/echodex_fiche.c"
#include "menus/echodex.c"
#include "menus/marche.c"
#include "menus/refuge.c"
#include "sauvegarde.c"

// Monde : lumières, cartes, déplacements, rencontres
#include "monde/lumieres.c"
#include "monde/affichage.c"
#ifdef __3DS__
#include "monde/vue3d.c"
#endif
#include "monde/deplacements.c"
#include "monde/marche_libre.c"
#include "monde/rencontres.c"

// Cinéma : les tableaux animés, la caméra, et toutes les cinématiques
#include "cinema/projecteur.c"
#include "cinema/monde_filme.c"
#include "cinema/evolution.c"
#include "cinema/scenes.c"
#include "cinema/finale.c"
#include "monde/lieux.c"

// Histoire, Claude, et ce qu'on fait à côté
#include "histoire/outils.c"
#include "histoire/causeries.c"
#include "histoire/trouvailles.c"
#include "histoire/villes1.c"
#include "histoire/acte1.c"
#include "histoire/generique.c"
#include "claude/aide.c"
#include "claude/triche.c"
#include "annexe/souvenirs.c"
#include "annexe/promesses.c"
#include "histoire/villes2.c"
#include "histoire/acte2.c"
#include "histoire/veillees.c"
#include "histoire/finale.c"
#include "histoire/legendes.c"
#include "annexe/medailles.c"
#include "histoire/naissance.c"
#include "annexe/question.c"
#include "menus/options.c"
#include "annexe/annonces.c"
#include "annexe/club.c"
#include "annexe/peche.c"
#include "annexe/tour.c"
#include "claude/menu_claude.c"
#include "menus/start.c"
#include "bas/ecran_bas.c"
#include "monde/boucle.c"
#include "histoire/debut.c"

#ifdef TEST
#include "essais/robot.c"
#include "essais/essais_base.c"
#include "essais/essais_annexes.c"
#include "essais/vitrine.c"
#endif

void jeu(void) {
    console_init();
    palette_ui();
    int partie_trouvee = charge_partie();
#ifdef TEST
#ifdef ANNEXES
    essais_annexes();
#endif
#ifdef VITRINE
    vitrine();
#endif
    essais_de_base();
    partie_trouvee = 0;
#endif
    ecran_titre(partie_trouvee);
    boucle_monde();
}
