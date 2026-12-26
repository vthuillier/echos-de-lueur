"""Fabrique tout ce que la 3DS montre en volume, dans build/romfs. Ne refait rien si rien n'a changé.

Se lance après tools/gen.py --3ds, qui écrit build/3d/cartes.pickle.
"""

import hashlib
import os
import pathlib
import pickle
from concurrent.futures import ProcessPoolExecutor

import bestiaire
import content
import contenu2  # noqa: F401  (complète content.SPECIES)
import creatures
import gens3d
import interieurs3d
import matieres
import monde3d
import mots
from echos3d import echo
from ecrit3d import alentour, ecrit, elague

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
# ce dont est fait un Écho quand son dessin ne le dit pas
MATIERES = {
    'peau': '''
        Nuaxo Songaxo Onirolotl Scarabulle Lexicarabe Germot Calculot Ouiroir Marélune Colimaçot Spiralente
        Labyrescargot Sablin Dunard Encrillon Encrevague Kalligraken Champinote Symphonge Coassin Crapolémique Rature
        Gommorphe Libellune Vagabulle Raillerie Bougivre Logorque''',
    'poil': '''
        Câlinda Pandamour Titandre Chutmite Phalénuit Moussin Matelou Capitanoue Lumignon Lanterlu Grognon Grommelours
        Ourageux Grelottin Frimarmotte Barbotin Castorchitecte Poussiérin Aubéole Axiarque Mutombre Cordialion''',
    'laine': '''
        Gribouï Tohubohu Vaporin Nébulon Cumulonimbe Moutonoir''',
    'feuille': '''
        Florilège Tournesolo Héliorateur''',
    'pierre': '''
        Cailloche Monomuet Gravillon Éboulis Montagrave Volcandide Carillourd Méandrin Labyrinthon Fossilence Corailleur
        Récifée Scorilège Magmage''',
    'acier': '''
        Bugule Erratum Mijotin Marmitou Chaudronde Théiron Samovaste Clochin Boussolin''',
    'eau': '''
        Médusonge Gélatin Flasquelet Blobaroque Mirageau Oasilence Zéphibulle''',
    'plume': '''
        Vérilumine Phosphorêve Cadenard''',
    'ecaille': '''
        Virgulin Pointvirgule Serpentexte Plouffin Ondulune Étincelin Flambavard Siroccobra Pincenez Homardeur Ammonoir
        Demoisaile Anguillustre Murénigme Souvenille Tempêtrice Logosaure Tourmalice''',
    'veines': '''
        Cactounet Épinoble Saguarroi Lutrain Pupitroll Métronhomme''',
    'etoffe': '''
        Feuillard Grimoirin Encyclopage Parapluch Averseau Papelin Origrue Nordacle Spectaclou Masquarade Omblanc
        Onirelle''',
    'liege': '''
        Racinelle''',
}
MATIERE = {nom: m for m, noms in MATIERES.items() for nom in noms.split()}
TRIANGLES = 16000  # au plus, pour un Écho : ils sont deux en combat, dessinés deux fois pour le contour et deux fois pour le relief


def un_echo(i):
    """Une espèce ou, à la suite, un morceau d'Écho né d'un mot."""
    vues = alentour(12, (-12, 12, 38, 62))
    if i >= len(ESPECES):
        return elague(echo(*mots.volumes()[i - len(ESPECES)]), vues)
    for fin in (1.0, 0.85, 0.7, 0.6, 0.5):  # un dessin aux formes innombrables se contente d'un maillage plus large
        v = elague(echo(ESPECES[i](), None, MATIERE.get(content.SPECIES[i][0], 'peau'), fin), vues)
        if sum(map(len, v.f)) <= TRIANGLES:
            break
    return v


def une_figurine(i):
    return elague(gens3d.tous()[i], alentour())


def fabrique():
    marque = pathlib.Path(DOSSIER, 'empreinte')
    if marque.exists() and marque.read_text() == empreinte():
        return print('modèles 3D : à jour')
    os.makedirs('build/romfs', exist_ok=True)
    matieres.ecrit(DOSSIER)
    with ProcessPoolExecutor() as ex:
        echos = ex.map(un_echo, range(len(ESPECES) + 25), chunksize=8)
        for nom, (sommets, triangles) in ex.map(carte, pickle.load(open(f'{DOSSIER}/cartes.pickle', 'rb'))):
            print('carte 3D', nom, sommets, 'sommets', triangles, 'triangles')
        print('Échos', ecrit('build/romfs/echos.bin', list(echos)) // 1024, 'Ko')
        n = len(gens3d.tous())
        print('personnages', ecrit('build/romfs/gens.bin', list(ex.map(une_figurine, range(n), chunksize=4))) // 1024, 'Ko')
    for i, amb in enumerate(monde3d.T.moods()):  # numérotés à la suite des cartes
        monde3d.terrain_de_combat(amb, DOSSIER, 200 + i)
    for f in [*pathlib.Path(DOSSIER).glob('carte*.bin'), *pathlib.Path(DOSSIER).glob('plan*.bin')]:
        pathlib.Path('build/romfs', f.name).write_bytes(f.read_bytes())
    marque.write_text(empreinte())


if __name__ == '__main__':
    fabrique()
