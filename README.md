# Echoes of Glimmer

(Français : [LISEZMOI.md](LISEZMOI.md))

> This project is the full 3D Nintendo 3DS version: see [docs/3D.md](docs/3D.md) (in French). The GBA, web and layered 3DS versions live in [their own repository](https://github.com/vthuillier/echos-de-lueur).

An original creature-collecting RPG: 175 Echoes, 64 maps, 14 towns and villages, 24 chapters in two acts, a tournament, rare Echoes and 4 difficulty levels.
The story is told with playable scenes and animated cinematics (START skips them).
Playable in English and French: choose at first launch, or later in START, Options, Language.

## Files
`python3 build.py --3ds` makes `dist/echos-de-lueur-3d.3dsx`, for the Homebrew Launcher. `python3 build.py --cia` also makes `dist/echos-de-lueur-3d.cia`, to install with FBI.

## Playing
- Copy the `.3dsx` to the `3ds` folder of the SD card, then start it from the Homebrew Launcher (Luma3DS, or the Azahar emulator). The 3D slider sets the depth, X changes the picture size. Sound needs `dspfirm.cdc`, once: L + Down + SELECT, Miscellaneous options, Dump DSP firmware.
- Save: `3ds/echos-de-lueur-3d/echos-de-lueur.sav`, same format as mGBA. Without one, the game reads the save of the layered 3DS version.

## Four ideas of its own
- **Born from a word**: after the first Glimmer, Isidore lets you write one word a day in the Port Question lighthouse. An Echo is born from it. The same word always gives the same Echo.
- **Talk**: watch what a wild Echo does, then listen, reassure, ask or joke. Once convinced, it joins you without a battle.
- **Promises**: six people ask for your word. Keeping it, owning up or lying changes your reputation and the Market prices.
- **Memories**: an Echo remembers its great moments. In Team, Memories, each one can become a move.

## Along the way
- **Conversations**: fifty townspeople ask you something. You pick your answer, and they remember it when you come back.
- **Evenings by the fire**: twelve nights, one question from Claude each time. Your answers come back at the very end.
- **Lila's question**, Noah's four drafts and five blank pages: small quests that change a few scenes of the story.

## Building
`python3 build.py --3ds` (needs Python 3, Node, and devkitARM or Docker; everything else is installed in `.toolchain/`).

The code and its comments are in French. Start with [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
The English texts are in `langues/en.json`; the build fails if one is missing.

This repository uses SHA-256 object names. A remote must be created with SHA-256 too, or the push is refused.

## License
Two licenses, © 2026 Valentin THUILLIER:
- **Code**: [MIT](LICENSE). The engine, the menus, the rules, the tools and the build scripts.
- **Content**: [CC BY-NC 4.0](LICENSE-CONTENT). Drawings, maps, music, characters, story and texts, including where they are described in code (`tools/`, `langues/`, `src/histoire/`, `src/cinema/`, `web/guide.html`). You may share and adapt them with credit, not for commercial use.

The built game contains the content, so it may not be sold.
