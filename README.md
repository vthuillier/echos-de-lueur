# Echoes of Glimmer

(Français : [LISEZMOI.md](LISEZMOI.md))

An original creature-collecting RPG: 175 Echoes, 64 maps, 14 towns and villages, 24 chapters in two acts, a tournament, rare Echoes and 4 difficulty levels.
The story is told with playable scenes and animated cinematics (START skips them).
Playable in English and French: choose at first launch, or later in START, Options, Language.

- `dist/index.html`: web version, a single file. Opens in a browser on phones, Windows, Mac and Linux.
- `dist/echos-de-lueur.gba`: ROM for Game Boy Advance, GBA SP and emulators (mGBA). Not for the original Game Boy or Game Boy Color.
- `dist/echos-de-lueur.3dsx`: Nintendo 3DS version, in stereoscopic 3D. For a console with Luma3DS, or the Azahar emulator.
- `dist/guide/index.html`: illustrated guide, in both languages.

## Playing
- mGBA: File, Load ROM. Save in the game with START, Save.
- GBA SP: copy the ROM to a GBA flash cartridge. Save type: SRAM, 32 KB.
- 3DS: copy the `.3dsx` to the `3ds` folder of the SD card, then start it from the Homebrew Launcher. The 3D slider sets the depth, X changes the picture size. Sound needs `dspfirm.cdc`, once: L + Down + SELECT, Miscellaneous options, Dump DSP firmware.
- 3DS save: `3ds/echos-de-lueur/echos-de-lueur.sav`, same format as mGBA. You can copy your GBA save there.
- Web: arrows, X (A), C (B), Enter (Start), hold Tab to speed up. Gamepads and touch work too.

## Four ideas of its own
- **Born from a word**: after the first Glimmer, Isidore lets you write one word a day in the Port Question lighthouse. An Echo is born from it. The same word always gives the same Echo.
- **Talk**: watch what a wild Echo does, then listen, reassure, ask or joke. Once convinced, it joins you without a battle.
- **Promises**: six people ask for your word. Keeping it, owning up or lying changes your reputation and the Market prices.
- **Memories**: an Echo remembers its great moments. In Team, Memories, each one can become a move.

## Along the way
- **Evenings by the fire**: twelve nights, one question from Claude each time. Your answers come back at the very end.
- **Lila's question**, Noah's four drafts and five blank pages: small quests that change a few scenes of the story.

## Building
`python3 build.py` (needs Python 3 and Node; everything else is installed in `.toolchain/`).
`python3 build.py --3ds` builds the 3DS version (needs devkitARM, or Docker).

The code and its comments are in French. Start with [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
The English texts are in `langues/en.json`; the build fails if one is missing.

## Automatic builds
GitHub Actions builds every version and lets the robot play the whole story on each push ([construction.yml](.github/workflows/construction.yml)). The files are attached to each run. Pushing a tag such as `v1.0` publishes them as a release.

This repository uses SHA-256 object names. A remote must be created with SHA-256 too, or the push is refused.

## License
Two licenses, © 2026 Valentin THUILLIER:
- **Code**: [MIT](LICENSE). The engine, the menus, the rules, the tools and the build scripts.
- **Content**: [CC BY-NC 4.0](LICENSE-CONTENT). Drawings, maps, music, characters, story and texts, including where they are described in code (`tools/`, `langues/`, `src/histoire/`, `src/cinema/`, `web/guide.html`). You may share and adapt them with credit, not for commercial use.

The built game (ROM, web page, 3DS version) contains the content, so it may not be sold.
