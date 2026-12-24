# Échos de Lueur

Jeu de rôle original : 161 Échos, 42 cartes, 16 chapitres en deux actes, un tournoi, des Échos rares, 4 difficultés.

- `dist/index.html` : version web, un seul fichier. S'ouvre dans un navigateur sur téléphone, Windows, Mac ou Linux.
- `dist/echos-de-lueur.gba` : ROM pour Game Boy Advance, GBA SP, et émulateurs (mGBA). Pas pour Game Boy ou Game Boy Color d'origine.

- `dist/guide/index.html` : guide illustré (personnages, histoire, règles, 161 Échos).

## Jouer
- mGBA : Fichier, Charger la ROM. La sauvegarde du jeu se fait par START, Sauver.
- GBA SP : copier la ROM sur une cartouche flash GBA. Type de sauvegarde : SRAM 32 Ko.
- Les parties des versions précédentes sont converties au chargement.

## Difficultés (modifiables en parlant à Claude dans le menu START)
- Balade : adversaires plus faibles, apprentissage rapide.
- Aventure : l'équilibre prévu.
- Défi : adversaires plus forts et plus malins, les grands dresseurs se soignent. Les Quatre Vents se passent d'une traite.
- Tempête : comme Défi, en plus dur, et sans sac pendant les duels.

## À côté de l'histoire
- Jour et nuit (vingt minutes par jour), météo, Échos plus fréquents selon l'heure.
- Échos irisés : une rencontre sur 128.
- Petites annonces dans les Haltes, club de duels en bas de la Tour Miroir, revanches (ces deux derniers après l'acte I), 27 médailles.
- Carnet : A affiche les lieux. Refuge : résumé, tri, relâcher.
- Options : texte rapide, animations, course par défaut, musique, sauvegarde automatique (active après une première sauvegarde manuelle).
- Version web : vitesse x3 (bouton, ou Tab maintenu), volume, vibration, sauvegarde en fichier .sav échangeable avec mGBA.

## Tricher
START, Claude, « Tricher ? ». Claude réussit environ 4 fois sur 10. Ses erreurs ne retirent jamais rien.

## Construire
`python3 build.py` (Python 3 et Node nécessaires ; le reste s'installe dans `.toolchain/`).
`python3 build.py --test` puis `node tools/run_web.mjs build/game-test.async.wasm 400000 build` : un robot joue toute l'histoire.
Ajouter `-DNATUREL -DBOTDIFF=0` (à 3) : le robot s'entraîne seul, sans niveau offert, dans la difficulté choisie.
`python3 build.py --test -DANNEXES` : vérifie ce que l'histoire ne traverse pas (rencontres rares, objets, évolutions, capacités, cartes, duels).
`.toolchain/venv/bin/python tools/guide.py` : refait le guide depuis `web/guide.html`, après `build.py`.

## Modifier
- `tools/content.py` : capacités, premiers Échos, cartes et dresseurs de l'acte I, musiques.
- `tools/contenu2.py` : acte II, cartes, dresseurs, chapitres, répartition sauvage.
- `tools/bestiaire.py` : dessins, noms et textes des 134 Échos ajoutés. `tools/creatures.py` : les 27 premiers et les portraits.
- `src/story.c`, `src/acte2.c` : dialogues et scènes.
- Ajouter drapeaux, dresseurs, cartes et Échos à la fin des listes : les sauvegardes dépendent de l'ordre.
