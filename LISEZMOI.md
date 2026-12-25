# Échos de Lueur

(English: [README.md](README.md))

Jeu de rôle original : 175 Échos, 64 cartes, 14 villes et villages, 24 chapitres en deux actes, un tournoi, des Échos rares, 4 difficultés.
L'histoire se raconte en scènes jouées et en cinématiques animées (START les passe).
En français et en anglais : le choix se fait au premier lancement, puis dans START, Options, Langue.

## Télécharger
Dernière version, construite par GitHub Actions :

| Version | Fichier |
|---|---|
| Game Boy Advance, GBA SP, émulateurs (mGBA) | [echos-de-lueur.gba](https://github.com/vthuillier/echos-de-lueur/releases/latest/download/echos-de-lueur.gba) |
| Nintendo 3DS, en relief (Luma3DS, ou l'émulateur Azahar) | [echos-de-lueur.3dsx](https://github.com/vthuillier/echos-de-lueur/releases/latest/download/echos-de-lueur.3dsx) |
| Web, un seul fichier : le télécharger, puis l'ouvrir dans un navigateur (téléphone, Windows, Mac, Linux) | [echos-de-lueur.html](https://github.com/vthuillier/echos-de-lueur/releases/latest/download/echos-de-lueur.html) |
| Guide illustré (personnages, histoire, règles, 175 Échos) | [guide.zip](https://github.com/vthuillier/echos-de-lueur/releases/latest/download/guide.zip) |

[Toutes les versions](https://github.com/vthuillier/echos-de-lueur/releases). La ROM ne marche pas sur Game Boy ou Game Boy Color d'origine.
Une construction faite chez soi arrive dans `dist/`.

## Jouer
- mGBA : Fichier, Charger la ROM. La sauvegarde du jeu se fait par START, Sauver.
- GBA SP : copier la ROM sur une cartouche flash GBA. Type de sauvegarde : SRAM 32 Ko.
- 3DS : copier le `.3dsx` dans le dossier `3ds` de la carte SD, puis le lancer depuis le Homebrew Launcher. Le curseur 3D règle le relief, X change la taille de l'image. Pour le son, il faut une fois pour toutes `dspfirm.cdc` : L + Bas + SELECT, Miscellaneous options, Dump DSP firmware.
- 3DS, sauvegarde : `3ds/echos-de-lueur/echos-de-lueur.sav`, le même format que mGBA. On peut y copier sa partie GBA.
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
- Version web : vitesse x3 (bouton, ou Tab maintenu), volume, vibration, sauvegarde en fichier .sav échangeable avec mGBA.

## Tricher
START, Claude, « Tricher ? ». Claude réussit environ 4 fois sur 10. Ses erreurs ne retirent jamais rien.

## Construire
`python3 build.py` (Python 3 et Node nécessaires ; le reste s'installe dans `.toolchain/`).
`.toolchain/venv/bin/python tools/guide.py` : refait le guide depuis `web/guide.html`, après `build.py`.

## Comprendre et modifier le code
Tout est dans [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) : où trouver quoi, recettes, essais.

## Constructions automatiques
À chaque envoi, GitHub Actions construit toutes les versions et laisse le robot jouer l'histoire entière ([construction.yml](.github/workflows/construction.yml)). Les fichiers sont joints à chaque passage. Envoyer une étiquette comme `v1.0` les publie dans une « release ».

## Dépôt Git
Ce dépôt utilise SHA-256. Un dépôt distant doit être créé en SHA-256 lui aussi, sinon l'envoi est refusé.

## Licence
Deux licences, © 2026 Valentin THUILLIER :
- **Code** : [MIT](LICENSE). Le moteur, les menus, les règles, les outils et la construction.
- **Contenu** : [CC BY-NC 4.0](LICENSE-CONTENT). Dessins, cartes, musiques, personnages, histoire et textes, y compris là où ils sont décrits dans du code (`tools/`, `langues/`, `src/histoire/`, `src/cinema/`, `web/guide.html`). On peut les partager et les adapter en citant l'auteur, sans usage commercial.

Le jeu construit (ROM, page web, version 3DS) contient ce contenu : il ne peut donc pas être vendu.
