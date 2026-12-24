"""Traductions. Le français est écrit dans le code ; langues/en.json donne l'anglais de chaque texte.

python3 tools/langue.py        liste les textes sans traduction, les traductions inutiles et les incohérences
"""

import json
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
FICHIER = RACINE / 'langues/en.json'
LITTERAL = r'"(?:[^"\\]|\\.)*"'
# textes qui n'ont pas de langue
IGNORES = {
    '%s|%s',
    '%d/%d',
    's',
    'P. %d',
    'x%d',
    '%s  (x%d)',
    'ALEX',
    "ABCDEFGHIJKLMNOPQRSTUVWXYZÉÈÇ'-.",
    'English',
    'français',
    'Français',
    'PartieV3 et Partie divergent',  # message du compilateur
    'ces drapeaux doivent se suivre',
    'trop de veillées',
    'A', 'B', 'START', '3D',  # sur l'écran tactile
    'langue',  # nom d'une fonction pour la page web
}


def _decode(lit):
    s = re.sub(r'\\([0-7]{3})', lambda m: {1: 'œ', 2: '…'}.get(int(m[1], 8), chr(int(m[1], 8))), lit[1:-1])
    return s.replace('\\"', '"').replace('\\\\', '\\')


def textes_du_c(source):
    """Les chaînes d'un fichier C ; celles qui se suivent n'en font qu'une."""
    source = re.sub(
        r'(%s)|//[^\n]*|/\*.*?\*/|^\s*#include[^\n]*' % LITTERAL, lambda m: m[1] or '', source, flags=re.S | re.M
    )
    for m in re.finditer(r'%s(?:\s*%s)*' % (LITTERAL, LITTERAL), source):
        yield ''.join(_decode(x) for x in re.findall(LITTERAL, m[0]))


def tous_les_textes():
    vus = {}
    fichiers = [f for f in sorted((RACINE / 'src').rglob('*.c')) if f.parent.name not in ('essais', 'plateforme')]
    fichiers.append(RACINE / 'build/data.h')
    for f in fichiers:
        source = f.read_text('utf-8')
        if f.name == 'data.h':
            # ce fichier pèse plusieurs Mo : ne garder que les lignes qui contiennent du texte à traduire
            lignes = (l for l in source.split('\n') if '"' in l)
            source = '\n'.join(l for l in lignes if 'LEXIQUE' not in l and 'TRADUCTIONS' not in l)
        for t in textes_du_c(source):
            if t in IGNORES or not re.search(r'[A-Za-zÀ-ÿ?]', re.sub(r'%[sd]| ', '', t)):
                continue
            vus.setdefault(t, f.name)
    return vus


def empreinte(t):
    """La même que dans src/moteur/langue.c."""
    h = 2166136261
    for o in t.replace('œ', '\x01').replace('…', '\x02').encode('latin-1'):
        h = ((h ^ o) * 16777619) & 0xFFFFFFFF
    return h


def controle():
    """Rend la table français vers anglais, et la liste des problèmes."""
    en = json.loads(FICHIER.read_text('utf-8')) if FICHIER.exists() else {}
    textes = tous_les_textes()
    soucis = [f'sans traduction ({f}) : {t}' for t, f in textes.items() if t not in en]
    soucis += [f'traduction inutile : {t}' for t in en if t not in textes]
    for fr, a in en.items():
        if re.findall(r'%[sd]|@', fr).count('%s') != a.count('%s') or [
            x for x in re.findall(r'%[sd]', fr)
        ] != re.findall(r'%[sd]', a):
            soucis.append(f'%s ou %d différents : {fr}')
        if ('|' in fr) != ('|' in a):
            soucis.append(f'nom de personnage manquant : {fr}')
        if a in en and en[a] != a:
            soucis.append(f'« {a} » est aussi un texte français, traduit autrement : {fr}')
        try:
            a.replace('œ', '').replace('…', '').encode('latin-1')
        except UnicodeEncodeError:
            soucis.append(f'caractère hors police : {a}')
    if len({empreinte(t) for t in en}) != len(en):
        soucis.append('deux textes ont la même empreinte')
    return en, soucis


if __name__ == '__main__':
    table, soucis = controle()
    print(len(table), 'traductions,', len(soucis), 'soucis')
    for s in soucis:
        print(' ', s)
    sys.exit(bool(soucis))
