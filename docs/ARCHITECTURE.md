# Comment le jeu est fait

## L'idée en une minute

Le jeu est écrit en C, une seule fois. Il croit tourner sur une petite console imaginaire, décrite dans
`src/plateforme/hal.h` : un écran de 240x160, des plans de décor, des sprites, dix boutons, quatre voies de son.
Deux fichiers font exister cette console :

- `src/plateforme/gba.c` la branche sur la vraie Game Boy Advance ;
- `src/plateforme/web.c` la dessine dans une image, que `web/index.html` affiche.

Rien d'autre dans `src/` ne sait sur quelle machine il tourne.

Les dessins, cartes, dialogues de passants, Échos et musiques sont décrits en Python dans `tools/`.
`tools/gen.py` les transforme en tableaux C (`build/data.h`).

    tools/*.py ── gen.py ──> build/data.h ─┐
    src/*.c ───────────────────────────────┴─ build.py ──> dist/echos-de-lueur.gba, dist/index.html

## Où trouver quoi

| Dossier | Contenu |
|---|---|
| `src/main.c` | Point d'entrée. Liste tous les fichiers, dans l'ordre où les lire. |
| `src/jeu.h` | Les structures : Écho, Espèce, Capacité, Carte, Partie... À lire en premier. |
| `src/moteur/` | Temps, son, langue, dessin, dialogues, clavier. |
| `src/combat/` | Règles, affichage, attaques, parole, Échos nés d'un mot, progression, déroulement. |
| `src/monde/` | Cartes, ciel, déplacements, rencontres, boucle principale. |
| `src/histoire/` | Les scènes. Une fonction `ev_*` par personnage. |
| `src/claude/` | Le menu de Claude : aide, conseils, triche. |
| `src/annexe/` | Médailles, annonces, club, promesses, souvenirs. |
| `src/menus/` | Un fichier par écran. |
| `src/essais/` | Le robot qui teste le jeu. Absent du jeu livré. |
| `langues/en.json` | Traduction anglaise du jeu : texte français, texte anglais. |
| `langues/guide.json` | Traduction des textes propres au guide. |
| `web/` | La page autour du jeu, et le guide. |

| Script | Contenu |
|---|---|
| `tools/content.py` | Acte I : capacités, objets, espèces de base, dresseurs, cartes, musiques. |
| `tools/contenu2.py` | Acte II : la suite des mêmes listes. |
| `tools/creatures.py` | Dessin des 27 premiers Échos et des portraits. |
| `tools/bestiaire.py` | Les 134 autres Échos. |
| `tools/mots.py` | Échos nés d'un mot : silhouettes, couleurs, lexique des humeurs. |
| `tools/langue.py` | Contrôle des traductions. À lancer seul pour lister les oublis. |
| `tools/guide.py` | Construit le guide dans `dist/guide/`. |
| `tools/tiles.py` | Décors et personnages qui marchent. |
| `tools/pix.py` | Le moteur de dessin utilisé par les autres. |

## Trois choses à savoir en lisant le C

1. **Tout passe par `image_suivante()`.** Elle affiche, attend un soixantième de seconde, lit les touches. Un menu ou
   une scène est donc une simple boucle qui l'appelle, sans machine à états.
2. **Les drapeaux racontent l'avancement.** `leve(FL_STARTER)` note un événement, `drapeau(FL_STARTER)` le vérifie.
3. **`palette`, `sprites`, `plans`, `ecran_ui`** sont l'écran de la console imaginaire : on écrit dedans, l'image
   suivante le montre.

## Recettes

- **Changer une réplique d'un passant** : la chercher dans `tools/content.py` ou `tools/contenu2.py`.
- **Changer une scène** : la chercher dans `src/histoire/`.
- **Ajouter une carte** : appeler `M(...)` à la fin de `tools/contenu2.py`. Le plan se dessine avec des lettres :
  `T` arbre, `"` herbes, `~` eau, `:` chemin, `H` maison, `1` à `9` les personnages.
- **Ajouter un texte** : l'écrire en français, puis sa traduction dans `langues/en.json`. La construction s'arrête
  s'il en manque une (`--sans-controle` pour passer outre pendant le travail).
- **Ajouter un texte à la page web ou au guide** : l'anglais s'écrit à côté, dans l'attribut `data-en`.

## À ne jamais faire

Les sauvegardes retiennent des numéros. Dans les listes d'espèces, de capacités, d'objets, de dresseurs, de cartes et
de drapeaux : **ajouter à la fin, ne jamais réordonner ni supprimer**. Si la structure `Partie` change, augmenter la
version et écrire la conversion dans `src/sauvegarde.c`.

## Essais

    python3 build.py --test                        le robot joue toute l'histoire
    python3 build.py --test -DNATUREL -DBOTDIFF=2  idem, en s'entraînant comme un joueur (difficulté 0 à 3)
    python3 build.py --test -DANNEXES              tout ce qui est hors de l'histoire
    python3 build.py --test -DVITRINE              fait défiler les écrans
    node tools/run_web.mjs build/game-test.async.wasm 300000 /tmp    lance un essai sans navigateur

Ajouter `-DANGLAIS` à un essai le joue en anglais.
