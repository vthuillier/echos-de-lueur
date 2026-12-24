"""Fabrique tout ce que la 3DS montre en volume, dans build/romfs. Ne refait rien si rien n'a changé.

Se lance après tools/gen.py --3ds, qui écrit build/3d/cartes.pickle.
"""

import hashlib
import os
import pathlib
import pickle
from concurrent.futures import ProcessPoolExecutor

import bestiaire
import creatures
import gens3d
import interieurs3d
import monde3d
import mots
from echos3d import echo
from ecrit3d import ecrit

DOSSIER = 'build/3d'


def empreinte():
    h = hashlib.sha256()
    for f in sorted(pathlib.Path('tools').glob('*.py')):
        h.update(f.read_bytes())
    return h.hexdigest()


def carte(x):
    no, nom, m = x
    return nom, (monde3d if m['mood'] in monde3d.T.OUT else interieurs3d).batit(m, DOSSIER, no)


ESPECES = creatures.SPECIES + bestiaire.ARTS


def un_echo(i):
    """Une espèce ou, à la suite, un morceau d'Écho né d'un mot."""
    return echo(ESPECES[i]()) if i < len(ESPECES) else echo(*mots.volumes()[i - len(ESPECES)])


def fabrique():
    marque = pathlib.Path(DOSSIER, 'empreinte')
    if marque.exists() and marque.read_text() == empreinte():
        return print('modèles 3D : à jour')
    os.makedirs('build/romfs', exist_ok=True)
    with ProcessPoolExecutor() as ex:
        echos = ex.map(un_echo, range(len(ESPECES) + 25), chunksize=8)
        for nom, (sommets, triangles) in ex.map(carte, pickle.load(open(f'{DOSSIER}/cartes.pickle', 'rb'))):
            print('carte 3D', nom, sommets, 'sommets', triangles, 'triangles')
        print('Échos', ecrit('build/romfs/echos.bin', list(echos)) // 1024, 'Ko')
    for i, amb in enumerate(monde3d.T.moods()):  # numérotés à la suite des cartes
        monde3d.terrain_de_combat(amb, DOSSIER, 200 + i)
    print('personnages', ecrit('build/romfs/gens.bin', gens3d.tous()) // 1024, 'Ko')
    for f in [*pathlib.Path(DOSSIER).glob('carte*.bin'), *pathlib.Path(DOSSIER).glob('plan*.bin')]:
        pathlib.Path('build/romfs', f.name).write_bytes(f.read_bytes())
    marque.write_text(empreinte())


if __name__ == '__main__':
    fabrique()
