# Comment le jeu est fait

## L'idée en une minute

Le jeu est écrit en C, une seule fois. Il croit tourner sur une petite console imaginaire, décrite dans
`src/plateforme/hal.h` : un écran de 240x160, des plans de décor, des sprites, dix boutons, un haut-parleur.
Trois fichiers font exister cette console :

- `src/plateforme/gba.c` la branche sur la vraie Game Boy Advance (`gba_rapide.s` : ses calculs les plus répétés, en assembleur) ;
- `src/plateforme/web.c` la dessine dans une image, que `web/index.html` affiche ;
- `src/plateforme/n3ds.c` la dessine avec la puce graphique de la Nintendo 3DS, une fois par œil.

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
| `src/moteur/` | Son (`son.c`), bruitages, temps, langue, dessin, étincelles, dialogues, clavier. |
| `src/combat/` | Règles, décor, affichage, attaques, parole, Échos nés d'un mot, progression, déroulement. |
| `src/monde/` | Cartes, ciel, lumières, déplacements, rencontres, boucle principale. |
| `src/cinema/` | Les cinématiques : le projecteur (gestes de base), les films, les évolutions. |
| `src/histoire/` | Les scènes. Une fonction `ev_*` par personnage. `villes1.c` et `villes2.c` : les villes de chaque acte. `veillees.c` : les douze soirs au coin du feu. `trouvailles.c` : les brouillons de Noé et les pages d'Élias. `legendes.c` : les six Premiers Mots (stèle, énigmes, rencontres) ; leurs cartes sont dans `tools/sanctuaires.py`. |
| `src/claude/` | Le menu de Claude : aide, conseils, triche. |
| `src/annexe/` | Médailles, annonces, club, promesses, souvenirs, la question de Lila, la Tour sans fin (`tour.c`). |
| `src/menus/` | Un fichier par écran. L'Échodex : `echodex.c` (liste et filtres) et `echodex_fiche.c` (fiche en cinq pages). |
| `src/essais/` | Le robot qui teste le jeu. Absent du jeu livré. |
| `langues/en.json` | Traduction anglaise du jeu : texte français, texte anglais. |
| `langues/guide.json` | Traduction des textes propres au guide. |
| `web/` | La page autour du jeu, et le guide. |

| Script | Contenu |
|---|---|
| `tools/content.py` | Acte I : capacités, objets, espèces de base, dresseurs, cartes. |
| `tools/contenu2.py` | Acte II : la suite des mêmes listes. |
| `tools/villes.py` | Les sept villes ajoutées, leurs habitants, et l'ordre des 24 chapitres. |
| `tools/fin.py` | La Nuit des Lanternes : la grève, ses habitants. |
| `tools/route.py` | Ce qu'on trouve en plus le long de la route : brouillons, pages blanches, Lila. |
| `tools/objets.py` | La suite des objets, leurs rayons, et le dessin de tous. À lancer seul pour les voir. |
| `tools/gens.py` | Les personnages qui marchent : `marcheur(peau, cheveux, habit, ...)`. |
| `tools/tableaux.py` | Les grandes images des cinématiques. À lancer seul pour les voir. |
| `tools/atelier.py` | De quoi dessiner un Écho : palette, courbes, matières, yeux, et la planche de contrôle. |
| `tools/echos_a.py` à `echos_h.py` | Le dessin de 161 Échos, par sortes : oiseaux, quadrupèdes, dragons, pierre et machines, objets, eaux, insectes, plantes. |
| `tools/legendes.py` | Le dessin des six Premiers Mots. |
| `tools/creatures.py` | Les portraits, et le premier dessin de 27 Échos. |
| `tools/bestiaire.py` | La liste de tous les dessins. Ceux de l'atelier y remplacent les anciens. |
| `tools/mots.py` | Échos nés d'un mot : silhouettes, couleurs, lexique des humeurs. |
| `tools/langue.py` | Contrôle des traductions. À lancer seul pour lister les oublis. |
| `tools/guide.py` | Construit le guide dans `dist/guide/`. |
| `tools/instruments.py` | Les instruments, la batterie, les bruits et les ambiances, calculés sans aucun enregistrement. |
| `tools/partition.py` | De quoi écrire une musique : accords, chant, arpèges, nappes, basse, batterie. |
| `tools/causeries.py` | Les conversations avec les habitants : question, trois réponses, réactions, souvenir. Leur déroulement est dans `src/histoire/causeries.c`. |
| `tools/musique.py` | Les 44 morceaux, et le lieu où chacun se joue. |
| `tools/ecoute.mjs` | Écrit un morceau ou un bruitage en `.wav`, sans lancer le jeu. |
| `tools/peche.py` | La canne, le bouchon, les ronds dans l'eau, ce qu'on remonte, et les cases où pêcher. |
| `tools/tiles.py` | Décors, maisons et meubles des cartes. |
| `tools/decors.py` | Les quinze décors de combat. |
| `tools/lumieres.py` | Halos des lampes et ombres des nuages. |
| `tools/pix.py` | Le moteur de dessin utilisé par les autres. |

## Trois choses à savoir en lisant le C

1. **Tout passe par `image_suivante()`.** Elle affiche, attend un soixantième de seconde, lit les touches. Un menu ou
   une scène est donc une simple boucle qui l'appelle, sans machine à états.
2. **Les drapeaux racontent l'avancement.** `leve(FL_STARTER)` note un événement, `drapeau(FL_STARTER)` le vérifie.
3. **`palette`, `sprites`, `plans`, `ecran_ui`** sont l'écran de la console imaginaire : on écrit dedans, l'image
   suivante le montre.

## Recettes

- **Changer une réplique d'un passant** : la chercher dans `tools/content.py` ou `tools/contenu2.py`.
- **Faire parler un passant selon l'avancement** : `voix(look, direction, ('', 'au début'), ('L4', 'après la quatrième
  Lueur'))`. Le dernier drapeau levé l'emporte.
- **Ajouter une cinématique** : une fonction dans `src/cinema/scenes.c`, écrite comme une suite de gestes
  (`montre_tableau`, `travelling`, `recit`, `joue`). Le mode d'emploi est en tête de `src/cinema/projecteur.c`.
- **Changer une scène** : la chercher dans `src/histoire/`.
- **Ajouter une veillée** : une entrée à la fin de `VEILLEES` dans `src/histoire/veillees.c` : le drapeau qui la permet,
  l'invité, deux répliques, une question, trois réponses, et ce que Claude en dira à la fin. Seize au plus.
- **Poser un objet ou quelqu'un sur une carte existante** : `pose(carte, x, y, ...)` dans `tools/route.py`.
- **Ajouter une carte** : appeler `M(...)` à la fin de `tools/contenu2.py`. Le plan se dessine avec des lettres :
  `T` arbre, `"` herbes, `~` eau, `:` chemin, `H` maison, `1` à `9` les personnages.
- **Fermer un passage** : sur un lien ou une porte, ajouter le drapeau qui l'ouvre et ce qu'on dit avant. Si c'est un
  personnage qui bouche le chemin, `barre='1'` fait vérifier par `gen.py` qu'on n'atteint pas le personnage 1 sans lui.
- **Ajouter un objet** : à la fin de `SUITE` dans `tools/objets.py`, avec son rayon et sa Lueur, puis son dessin à la fin de
  `DESSINS`. Son effet va dans `src/menus/sac.c`, ou dans `src/combat/` s'il se porte (`porte(m, IT_...)`). 94 au plus.
- **Redessiner un Écho** : sa fonction est dans `ARTS`, en bas de son `tools/echos_*.py`. Pour la regarder (face, dos,
  icône, silhouette, yeux fermés, irisé) : `.toolchain/venv/bin/python tools/atelier.py echos_a planche.png Logibou`.
- **Faire converser un habitant** : une entrée à la fin de `tools/causeries.py` (son mode d'emploi est en tête), pour quelqu'un
  posé avec `talk` ou `voix`. 96 au plus.
- **Ajouter une musique** : une fonction dans `tools/musique.py`, son nom dans la liste du bas, ses lieux dans `LIEUX`.
- **Écouter une musique** : `python3 build.py --test`, puis
  `node tools/ecoute.mjs build/game-test.async.wasm . 60 m:0` écrit `m00.wav`.
- **Ajouter un texte** : l'écrire en français, puis sa traduction dans `langues/en.json`. La construction s'arrête
  s'il en manque une (`--sans-controle` pour passer outre pendant le travail).
- **Ajouter un texte à la page web ou au guide** : l'anglais s'écrit à côté, dans l'attribut `data-en`.

## Les décors

Chaque carte a son propre jeu de tuiles, 1024 au plus. `gen.py` affiche la carte la plus chargée. Ajouter un dessin à une
ville ne coûte donc rien aux autres. L'ambiance (`MOOD_*`) donne les couleurs, et `style` le papier peint et le sol.

Les herbes sont derrière les personnages. Leurs brins de devant (`touffe` dans `tiles.py`) sont des sprites, posés par
`pose_touffes` sur les pieds de ceux qui traversent.

## La 3DS

`python3 build.py --3ds` construit `dist/echos-de-lueur.3dsx`. Il faut devkitARM (variable `DEVKITPRO`), ou Docker. Avec
Colima : `colima start claumon`, puis `DOCKER_CONTEXT=colima-claumon python3 build.py --3ds`.

- **Régler le relief** : le tableau `RELIEFS` de `n3ds.c` donne la profondeur du haut et du bas de chaque plan, pour la
  carte, les combats, les menus et les cinématiques. L'interface reste à zéro, au niveau de l'écran.
- **Le son** est celui du navigateur, avec 24 voix. `PETITE_CONSOLE` désigne la GBA seule, qui a son propre mélangeur.
- **Essayer sans console** : `tools/essai_3ds.c` fait tourner le jeu dans le noyau libretro d'Azahar et prend des images.
  Son rendu logiciel ne montre que l'œil gauche, un pixel trop bas. Avec `--test`, L et R y montrent chaque œil, et
  l'écran du bas donne le temps de calcul.

## À ne jamais faire

Les sauvegardes retiennent des numéros. Dans les listes d'espèces, de capacités, d'objets, de dresseurs, de cartes et
de drapeaux : **ajouter à la fin, ne jamais réordonner ni supprimer**. Si la structure `Partie` change, augmenter la
version et écrire la conversion dans `src/sauvegarde.c`.

Les drapeaux 0 à 127 et 192 à 255 servent à l'histoire, 128 à 191 aux dresseurs battus. `gen.py` les numérote seul.

## Essais

    python3 build.py --test                        le robot joue toute l'histoire
    python3 build.py --test -DNATUREL -DBOTDIFF=2  idem, en s'entraînant comme un joueur (difficulté 0 à 3)
    python3 build.py --test -DANNEXES              tout ce qui est hors de l'histoire
    python3 build.py --test -DANNEXES -DTOUR_EQUILIBRE   quarante ascensions de la Tour : les étages atteints
    python3 build.py --test -DVITRINE              fait défiler les écrans
    python3 build.py --test -DVITRINE=18 -DCARTE_VUE=MAP_PORT -DQUI=1   une conversation, puis le retour chez la même personne
    python3 build.py --test -DVITRINE=5            toutes les cinématiques (6 : celles des villes, et les portraits ; 7 : la fin ; 10 : les veillées ; 11 : nouvelle capacité, Marché, herbes)
    node tools/run_web.mjs build/game-test.async.wasm 300000 /tmp    lance un essai sans navigateur

Ajouter `-DANGLAIS` à un essai le joue en anglais.
