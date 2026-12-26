#!/usr/bin/env python3
"""Construit le jeu : la ROM Game Boy Advance, la page web, et la version Nintendo 3DS.

    python3 build.py                 construit dist/echos-de-lueur.gba et dist/index.html
    python3 build.py --3ds           construit seulement dist/echos-de-lueur-3d.3dsx
    python3 build.py --cia           idem, et dist/echos-de-lueur-3d.cia, qui s'installe dans le menu
    python3 build.py --test          construit la version jouée par le robot (build/test.gba et .wasm)
    python3 build.py --test -DNOM    idem, avec une option de compilation (voir docs/ARCHITECTURE.md)

Au premier lancement, les outils (zig, numpy, binaryen, gbafix) sont installés dans .toolchain/.
Rien n'est installé dans le système. La version 3DS demande en plus devkitARM : celui de la machine s'il y en a un
(variable DEVKITPRO), sinon l'image Docker devkitpro/devkitarm.
"""

import base64
import os
import platform
import pathlib
import shutil
import subprocess
import sys
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent
OUTILS = RACINE / ".toolchain"
PYTHON = OUTILS / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
WASM_OPT = OUTILS / "node/node_modules/binaryen/bin/wasm-opt"
GBAFIX = OUTILS / "gbafix"
CTR = "https://github.com/3DSGuy/Project_CTR/releases/download"
MAKEROM = OUTILS / "3ds/cia/makerom/makerom"
BANNERTOOL = OUTILS / "3ds/cia/bannertool/bannertool"
BANNERTOOL_SOURCE = (
    "https://github.com/carstene1ns/3ds-bannertool/releases/download/1.2.3/bannertool-1.2.3.tar.gz"
)
VERSION_CIA = "1056"  # 1.2.0 ; à augmenter à chaque version installée
GBAFIX_SOURCE = "https://raw.githubusercontent.com/devkitPro/gba-tools/master/src/gbafix.c"

ESSAI = "--test" in sys.argv
CIA = "--cia" in sys.argv  # la version 3DS, plus son installateur
TROIS_DS = "--3ds" in sys.argv or CIA
DEFINITIONS = [a for a in sys.argv if a.startswith("-D")] + (["-DTEST"] if ESSAI else [])
OPTIONS_C = [
    "-std=gnu11", "-O2", "-g0", "-ffreestanding", "-fno-sanitize=all", "-fno-stack-protector",
    "-Wno-invalid-source-encoding", "-Wno-multichar", "-Wno-invalid-utf8", *DEFINITIONS,
]  # fmt: skip
SRC = "build/src"


def lance(*commande):
    subprocess.run([str(c) for c in commande], check=True)


def zig(*arguments):
    lance(PYTHON, "-m", "ziglang", *arguments)


def installe_outils():
    if not PYTHON.exists():
        lance(sys.executable, "-m", "venv", OUTILS / "venv")
        lance(PYTHON, "-m", "pip", "-q", "install", "ziglang==0.17.1", "numpy==2.5.5")
    if not WASM_OPT.exists():
        subprocess.run("npm --prefix .toolchain/node install binaryen@134.0.0", shell=True, check=True)


def prepare_sources():
    """Copie src/ dans build/src en latin-1, l'encodage de la police (œ et … y ont une case à part)."""
    shutil.rmtree(SRC, ignore_errors=True)
    for fichier in (RACINE / "src").rglob("*"):
        if not fichier.is_file() or fichier.name.startswith("."):
            continue
        texte = fichier.read_text("utf-8")
        if fichier.suffix == ".c":
            texte = texte.replace("œ", "\\001").replace("…", "\\002")
        copie = RACINE / SRC / fichier.relative_to(RACINE / "src")
        copie.parent.mkdir(parents=True, exist_ok=True)
        copie.write_bytes(texte.encode("latin-1", "replace"))


def construit_web():
    zig("cc", "-target", "wasm32-freestanding", *OPTIONS_C, "-nostdlib", "-Wl,--no-entry",
        "-Wl,-z,stack-size=65536", "-o", "build/game.wasm", f"{SRC}/main.c", f"{SRC}/plateforme/web.c")  # fmt: skip
    # Asyncify permet au C d'attendre l'image suivante, ce que le navigateur interdit sinon.
    sortie = f"build/game{'-test' if ESSAI else ''}.async.wasm"
    lance("node", WASM_OPT, "build/game.wasm", "-O2", "--asyncify", "--pass-arg=asyncify-imports@env.frame",
          "--enable-bulk-memory", "--enable-nontrapping-float-to-int", "--enable-sign-ext",
          "--enable-mutable-globals", "--enable-multivalue", "--enable-reference-types", "-o", sortie)  # fmt: skip
    if ESSAI:
        return
    page = (RACINE / "web/index.html").read_text("utf-8")
    code = base64.b64encode((RACINE / sortie).read_bytes()).decode()
    finale = RACINE / "dist/index.html"
    finale.write_text(page.replace("/*WASM*/", code), "utf-8")
    print("Web", finale.stat().st_size // 1024, "Ko")


def construit_gba():
    cible = ["-target", "thumb-freestanding-eabi", "-mcpu=arm7tdmi", "-mthumb",
             "-fno-unwind-tables", "-fno-asynchronous-unwind-tables", "-c"]  # fmt: skip
    zig("cc", *cible, *OPTIONS_C, "-o", "build/main.o", f"{SRC}/main.c")
    zig("cc", *cible, *OPTIONS_C, "-o", "build/gba.o", f"{SRC}/plateforme/gba.c")
    zig("cc", "-target", "arm-freestanding-eabi", "-mcpu=arm7tdmi", "-c", "-o", "build/crt0.o",
        "src/plateforme/crt0.s")  # fmt: skip
    zig("cc", "-target", "arm-freestanding-eabi", "-mcpu=arm7tdmi", "-c", "-o", "build/gba_rapide.o",
        "src/plateforme/gba_rapide.s")  # fmt: skip
    zig("ld.lld", "-T", "src/plateforme/gba.ld", "-o", "build/game.elf",
        "build/crt0.o", "build/gba_rapide.o", "build/main.o", "build/gba.o")  # fmt: skip
    zig("objcopy", "-O", "binary", "build/game.elf", "build/game.gba")
    # La vraie console refuse une ROM sans en-tête valide : gbafix (devkitPro) l'écrit.
    if not GBAFIX.exists():
        urllib.request.urlretrieve(GBAFIX_SOURCE, OUTILS / "gbafix.c")
        zig("cc", "-w", '-DPACKAGE_VERSION="1"', '-DPACKAGE_STRING="gbafix"', "-o", GBAFIX, OUTILS / "gbafix.c")
    rom = RACINE / ("build/test.gba" if ESSAI else "dist/echos-de-lueur.gba")
    contenu = (RACINE / "build/game.gba").read_bytes()
    rom.write_bytes(contenu + b"\0" * (-len(contenu) % 4))
    lance(GBAFIX, rom, "-tECHOSLUEUR", "-cELUF", "-mCL", "-r0")
    print("ROM", rom.stat().st_size // 1024, "Ko")


def construit_3ds():
    nom = f"build/n3ds{'-test' if ESSAI else ''}"
    sortie = nom + ".3dsx" if ESSAI else "dist/echos-de-lueur-3d.3dsx"
    lance(PYTHON, "tools/icone.py", "build/icone.png")
    gcc = " ".join(["$DEVKITPRO/devkitARM/bin/arm-none-eabi-gcc -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft",
                    "-I$DEVKITPRO/libctru/include -D__3DS__ -std=gnu11 -O2 -g -ffunction-sections -Wno-multichar -Wno-attributes",
                    *DEFINITIONS])  # fmt: skip
    etapes = f"""set -e
        export PATH=$DEVKITPRO/tools/bin:$DEVKITPRO/devkitARM/bin:$PATH
        for s in n3ds scene3d; do
            picasso -o build/$s.shbin src/plateforme/$s.v.pica
            bin2s -a 4 -H build/${{s}}_shbin.h build/$s.shbin > build/${{s}}_shbin.s
        done
        for f in build/3d/sol*.png; do
            t=build/romfs/$(basename $f .png).t3x
            [ $t -nt $f ] || echo $f $t
        done | xargs -r -P 4 -n 2 sh -c 'tex3ds -f etc1 -m box -q medium -o $1 $0'
        for i in 0 1; do
            [ build/romfs/matiere$i.t3x -nt build/3d/matiere$i.png ] || tex3ds -f rgb565 -m box -o build/romfs/matiere$i.t3x build/3d/matiere$i.png
        done
        {gcc} -c -o {nom}-jeu.o {SRC}/main.c & jeu=$!
        {gcc} -Wall -Wextra -Ibuild -c -o {nom}-console.o src/plateforme/n3ds.c
        {gcc} -Wall -Wextra -Ibuild -c -o {nom}-scene.o src/plateforme/scene3d.c
        wait $jeu
        {gcc} -specs=3dsx.specs -Wl,--gc-sections -o {nom}.elf {nom}-jeu.o {nom}-console.o {nom}-scene.o build/n3ds_shbin.s build/scene3d_shbin.s \\
            -L$DEVKITPRO/libctru/lib -lcitro3d -lctru -lm
        smdhtool --create "Echos de Lueur 3D" "Echoes of Glimmer 3D" "Claumon" build/icone.png build/n3ds.smdh
        3dsxtool {nom}.elf {sortie} --smdh=build/n3ds.smdh --romfs=build/romfs"""
    if os.environ.get("DEVKITPRO"):
        lance("sh", "-c", etapes)
    else:
        lance(
            "docker", "run", "--rm", "-v", f"{RACINE}:/jeu", "-w", "/jeu", "devkitpro/devkitarm", "sh", "-c", etapes
        )
    print("3DS", (RACINE / sortie).stat().st_size // 1024, "Ko")


def installe_outils_cia():
    """makerom (Project_CTR) et bannertool, pris aux sources de leurs auteurs."""
    if not MAKEROM.exists():
        machine = {"Darwin": f"macos_{platform.machine()}", "Linux": "ubuntu_x86_64"}[platform.system()]
        MAKEROM.parent.mkdir(parents=True, exist_ok=True)
        archive = MAKEROM.parent / "makerom.zip"
        urllib.request.urlretrieve(f"{CTR}/makerom-v0.19.0/makerom-v0.19.0-{machine}.zip", archive)
        lance("unzip", "-oq", archive, "-d", MAKEROM.parent)
        MAKEROM.chmod(0o755)
    if not BANNERTOOL.exists():
        dossier = BANNERTOOL.parent
        dossier.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(BANNERTOOL_SOURCE, dossier / "bannertool.tar.gz")
        lance("tar", "xzf", dossier / "bannertool.tar.gz", "-C", dossier, "--strip-components", "1")
        source = dossier / "source/3ds/lz11.cpp"  # une ligne que clang refuse
        source.write_text(source.read_text().replace("u8 pad[padLength] = {0};", "u8 pad[4] = {0};"))
        zig("c++", "-std=c++17", "-O2", "-w", '-DVERSION="1.2.3"', "-DSTBI_ONLY_PNG", "-DSTBI_NO_LINEAR",
            "-DSTBI_NO_STDIO", "-DSTB_VORBIS_NO_PUSHDATA_API", "-DSTB_VORBIS_NO_STDIO", "-DDR_WAV_NO_STDIO",
            f"-I{dossier}/source/pc", f"-I{dossier}/source", "-o", BANNERTOOL,
            *sorted((dossier / "source").rglob("*.cpp")))  # fmt: skip


def construit_cia():
    """La version qui s'installe dans le menu de la console, à partir du programme de construit_3ds()."""
    installe_outils_cia()
    nom = f"build/n3ds{'-test' if ESSAI else ''}"
    sortie = nom + ".cia" if ESSAI else "dist/echos-de-lueur-3d.cia"
    lance(PYTHON, "tools/carillon.py", "build/carillon.wav")
    lance(BANNERTOOL, "makebanner", "-i", "installeur/banniere.png", "-a", "build/carillon.wav",
          "-o", "build/n3ds.bnr")  # fmt: skip
    lance(BANNERTOOL, "makesmdh", "-s", "Échos de Lueur 3D", "-l", "Échos de Lueur 3D", "-es", "Echoes of Glimmer 3D",
          "-el", "Echoes of Glimmer 3D", "-p", "Claumon", "-i", "build/icone.png", "-f", "visible,allow3d,recordusage",
          "-o", "build/n3ds.icn")  # fmt: skip
    lance(MAKEROM, "-f", "cia", "-target", "t", "-exefslogo", "-rsf", "installeur/cia.rsf", "-elf", nom + ".elf",
          "-icon", "build/n3ds.icn", "-banner", "build/n3ds.bnr", "-ver", VERSION_CIA, "-o", sortie)  # fmt: skip
    print("CIA", (RACINE / sortie).stat().st_size // 1024, "Ko")


if __name__ == "__main__":
    os.chdir(RACINE)
    installe_outils()
    for dossier in ("build", "dist"):
        os.makedirs(dossier, exist_ok=True)
    lance(PYTHON, "tools/gen.py", *(a for a in sys.argv if a in ("--sans-controle", "--3ds")), *(["--3ds"] if CIA else []))
    if TROIS_DS:
        lance(PYTHON, "tools/modeles3d.py")
    prepare_sources()
    if TROIS_DS:
        construit_3ds()
        if CIA:
            construit_cia()
    else:
        construit_gba()
        construit_web()
