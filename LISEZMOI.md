# Échos de Lueur

> Ce projet est la version 3DS en vraie 3D : voir [docs/3D.md](docs/3D.md). Les versions GBA, web et 3DS en couches sont dans [leur propre dépôt](https://github.com/vthuillier/echos-de-lueur).

(English: [README.md](README.md))

Jeu de rôle original : 175 Échos, 64 cartes, 14 villes et villages, 24 chapitres en deux actes, un tournoi, des Échos rares, 4 difficultés.
L'histoire se raconte en scènes jouées et en cinématiques animées (START les passe).
En français et en anglais : le choix se fait au premier lancement, puis dans START, Options, Langue.

## Fichiers
`python3 build.py --3ds` fait `dist/echos-de-lueur-3d.3dsx`, pour le Homebrew Launcher. `python3 build.py --cia` fait en plus `dist/echos-de-lueur-3d.cia`, à installer avec FBI.

## Jouer
- Copier le `.3dsx` dans le dossier `3ds` de la carte SD, puis le lancer depuis le Homebrew Launcher (Luma3DS, ou l'émulateur Azahar). Le curseur 3D règle le relief, X change la taille de l'image. Pour le son, il faut une fois pour toutes `dspfirm.cdc` : L + Bas + SELECT, Miscellaneous options, Dump DSP firmware.
- Sauvegarde : `3ds/echos-de-lueur-3d/echos-de-lueur.sav`, le même format que mGBA. S'il n'y en a pas, le jeu lit celle de la version en couches.
- Les parties des versions précédentes sont converties au chargement.

## Difficultés (modifiables en parlant à Claude dans le menu START)
- Balade : adversaires plus faibles, apprentissage rapide.
- Aventure : l'équilibre prévu.
- Défi : adversaires plus forts et plus malins, les grands dresseurs se soignent. Les Quatre Vents se passent d'une traite.
- Tempête : comme Défi, en plus dur, et sans sac pendant les duels.

## Quatre idées propres au jeu
- **Naître d'un mot** : après la première Lueur, Isidore (phare de Port-Question) laisse écrire un mot par jour. Un Écho en naît. Le même mot donne toujours le même Écho.
- **Parler** : face à un Écho sauvage, observer ce qu'il fait, puis écouter, rassurer, questionner ou plaisanter. Convaincu, il rejoint l'équipe sans combat.
- **Promesses** : six habitants demandent ta parole. Tenue, avouée ou niée, elle change ta réputation et les prix du Marché.
- **Souvenirs** : un Écho retient ses moments forts. Équipe, Souvenirs : chacun peut devenir une capacité.

## À côté de l'histoire
- Conversations : cinquante habitants te demandent quelque chose. Tu choisis ta réponse, et ils s'en souviennent à ta visite suivante.
- Veillées : douze soirs au coin du feu, une question de Claude à chaque fois. Les réponses reviennent à la fin. Une soirée manquée se rattrape par START, Claude, Notre histoire.
- La question de Lila (Brumeval, au bord de l'eau), les quatre brouillons de Noé, les cinq pages blanches.
- Jour et nuit (vingt minutes par jour), météo, Échos plus fréquents selon l'heure.
- Échos irisés : une rencontre sur 128.
- Petites annonces dans les Haltes, club de duels en bas de la Tour Miroir, revanches (ces deux derniers après l'acte I), 36 médailles.
- Échodex : A ouvre la fiche (cinq pages), L, R et SELECT changent de filtre. Refuge : résumé, tri, relâcher.
- Options : texte rapide, animations, course par défaut, musique, sauvegarde automatique (active après une première sauvegarde manuelle).

## Tricher
START, Claude, « Tricher ? ». Claude réussit environ 4 fois sur 10. Ses erreurs ne retirent jamais rien.

## Construire
`python3 build.py --3ds` (Python 3, Node, et devkitARM ou Docker ; le reste s'installe dans `.toolchain/`).
`.toolchain/venv/bin/python tools/guide.py` : refait le guide depuis `web/guide.html`, après `build.py`.

## Comprendre et modifier le code
Tout est dans [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) : où trouver quoi, recettes, essais.

## Dépôt Git
Ce dépôt utilise SHA-256. Un dépôt distant doit être créé en SHA-256 lui aussi, sinon l'envoi est refusé.

## Licence
Deux licences, © 2026 Valentin THUILLIER :
- **Code** : [MIT](LICENSE). Le moteur, les menus, les règles, les outils et la construction.
- **Contenu** : [CC BY-NC 4.0](LICENSE-CONTENT). Dessins, cartes, musiques, personnages, histoire et textes, y compris là où ils sont décrits dans du code (`tools/`, `langues/`, `src/histoire/`, `src/cinema/`, `web/guide.html`). On peut les partager et les adapter en citant l'auteur, sans usage commercial.

Le jeu construit contient ce contenu : il ne peut donc pas être vendu.
