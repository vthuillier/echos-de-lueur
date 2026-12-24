"""Toutes les musiques du jeu. Compositions originales ; tools/partition.py explique la notation.

Le thème de la Lueur ("sol, mi sol la...") ouvre le jeu et revient partout : en berceuse, en ruine à la Ville d'Avant,
en choeur dans le dernier combat, en entier au générique. Celui de Miroir est le même, retourné.
"""

from partition import Morceau, tables

LUEUR = 'o5 g4 e2g2 a6 g2 | e4 c2d2 e8 | f4 d2f2 a4 g2f2 | e2d2 c4 d8 | g4 e2g2 >c6 <b2 | a4 f2a2 g8 | a2g2 f2e2 d2e2 f2d2 | c12 r4'  # fmt: skip
LUEUR_AC = 'C F | C . | Dm G | C G | C Am | F C | Dm G | C .'
LUEUR_B = 'o6 c6 <b2 a4 e4 | g6 a2 b8 | a6 g2 f4 c4 | e12 r4 | f4 g2a2 >d6 c2 | <a4 e4 a8 | a+4 a2g2 f4 d4 | g8 b4 >d4'
LUEUR_B_AC = 'Am . | Em . | F . | C . | Dm . | Am/C . | Bb . | Gsus4 G'
BRUME = 'o5 e2g2 a2g2 e4 d2c2 | d4 e2d2 c8 | a2>c2 d2c2 <a4 g2e2 | g8 r8 | e2g2 a2g2 >c4 <b2a2 | g4 e2g2 a8 | f2a2 g2e2 d4 e2d2 | c8 r8'  # fmt: skip


def titre():
    m = Morceau('title', 8, salle=110)
    harpe, celesta, flute = m.piste('harpe', 54, 40), m.piste('celesta', 82, 76), m.piste('flute', 84, 58)
    cordes, choeur, cor = m.piste('cordes', 58, 64), m.piste('choeur', 54, 64), m.piste('cor', 62, 34)
    basse, loin, cloche = m.piste('contrebasse', 70, 64), m.piste('celesta', 40, 110), m.piste('cloche', 46, 90)
    perc = m.piste('batterie', 93, 64)
    i = m.partie('Fmaj7 . | C/E . | Dm7 . | Gsus4 G')
    i.arpege(harpe, '01234567 65432123', 41, 12).nappe(choeur, 48).coup(cloche, 'triangle', 0, 1)
    i.chant(celesta, 'r16 | r8 o6 g4 e2g2 | a16 | r16', force=80)
    m.ici()
    a = m.partie(LUEUR_AC)
    a.chant(celesta, LUEUR).echo(loin).arpege(harpe, '0-2-3-4-', 41, 8).nappe(cordes, 48, force=70).basse(basse, 'R-------')  # fmt: skip
    a = m.partie(LUEUR_AC)
    a.chant(flute, LUEUR).double(cor, octave=-1).echo(loin, octave=1).arpege(harpe, '02132434', 41, 6).nappe(cordes, 50)
    a.basse(basse, 'R---5---').coup(perc, 'cymbale', 0, 60)
    b = m.partie(LUEUR_B_AC)
    b.chant(cor, LUEUR_B, -1, 112).nappe(choeur, 48).nappe(cordes, 55).arpege(harpe, '0-1-2-3-4-3-2-1-', 41, 8)
    b.basse(basse, 'R-------').echo(celesta, 4, 52)
    a = m.partie(LUEUR_AC)
    a.chant(flute, LUEUR).chant(cordes, LUEUR, 0, 96).double(cor, octave=-1).nappe(choeur, 48).basse(basse, 'R---5---')
    a.arpege(harpe, '02132434', 41, 6).batterie(perc, 'cymbale x' + '.' * 63 + ' ; timbale x.......o...o.o.', 72)


def brumeval():
    m = Morceau('town', 8, salle=60)
    flute, clar, nuit = m.piste('flute', 86, 70, 1), m.piste('clarinette', 66, 46, 1), m.piste('celesta', 74, 70, 2)
    gui, gui2, accord = m.piste('guitare', 66, 34), m.piste('guitare', 58, 96), m.piste('accordeon', 40, 64, 1)
    basse, perc, cordes = m.piste('basse', 72), m.piste('batterie', 81, 74, 1), m.piste('cordes', 46)
    A, B = 'C . | G/B Am | F C | G . | C Am | C F | F G | C .', 'F . | G/F . | Em . | Am . | Dm . | G . | C/E F | G .'
    chant_b = 'o5 a4 g2a2 >c4 <a4 | b4 a2b2 >d8 | <b4 g4 e4 g2b2 | a8 >c4 <b2a2 | f4 a4 >d4 c2<a2 | b6 a2 g8 | g4 >c4 c2<b2 a4 | g4 a2b2 >d4 <b4'  # fmt: skip
    m.ici()
    a = m.partie(A)
    a.chant(flute, BRUME).chant(nuit, BRUME).arpege(gui, '0-2-1-3-2-1-3-2-', 43, 6).basse(basse, 'R-----5-R---5---')
    a.batterie(perc, 'balai ..o...o...o...o. ; maracas o.i.o.i.')
    a = m.partie(A)
    a.chant(flute, BRUME).chant(nuit, BRUME).double(clar).arpege(gui, '0-2-1-3-2-1-3-2-', 43, 6).plaque(gui2, '....x.......x.o.', 55)  # fmt: skip
    a.basse(basse, 'R-----5-R---5-a-').nappe(cordes, 50, force=66)
    a.batterie(perc, 'grosse o.......o....... ; balai ....x.......x..o ; maracas o.i.o.i.')
    b = m.partie(B)
    b.chant(clar, chant_b).chant(nuit, chant_b, 0, 80).nappe(accord, 50).nappe(cordes, 48, force=70).arpege(gui, '0-1-2-3-4-3-2-1-', 43, 6)  # fmt: skip
    b.basse(basse, 'R-------5---R---').batterie(perc, 'maracas o.i.o.i. ; balai ....o.......o...')
    b = m.partie(B)
    b.chant(flute, chant_b).double(clar).chant(nuit, chant_b, 0, 80).nappe(accord, 50).arpege(gui, '02132132', 43, 4)
    b.basse(basse, 'R---5---R---8-5-').plaque(gui2, '..o.x...o.o.x...', 55)
    b.batterie(perc, 'grosse o.....o.o....... ; balai ....x.......x..o ; maracas o.i.o.i.')


def sentier():
    m = Morceau('route', 6, salle=50)
    flute, clar, nuit = m.piste('flute', 88, 72, 1), m.piste('hautbois', 70, 48, 1), m.piste('celesta', 74, 72, 2)
    gui, cor = m.piste('guitare', 70, 30), m.piste('cor', 56, 90)
    basse, perc, cordes = m.piste('basse', 78), m.piste('batterie', 102, 64, 1), m.piste('cordes', 48)
    perc_n = m.piste('batterie', 62, 64, 2)
    A = 'C . | F G | C Am | C G | C Am | F G | Dm G | C .'
    a1 = 'o5 c2e2 g4 f2e2 d2e2 | f4 a4 g8 | e2f2 g2>c2 <b2a2 g2f2 | e2d2 e2c2 d8 | c2e2 g4 >c2<b2 a2g2 | f4 a2>c2 <b8 | a2g2 f2e2 d2g2 f2d2 | c12 r4'  # fmt: skip
    B = 'Am . | F . | C . | G . | Am . | F . | Dm . | G .'
    b1 = 'o5 a4 e2a2 b2>c2 <b2a2 | >c4 <a4 f4 a2>c2 | e4 c2e2 g4 e2c2 | d6 c2 <b4 g4 | >e4 <a2>e2 f2e2 d2c2 | <a4 >c4 f4 e2d2 | d4 f2a2 g2f2 e2d2 | g8 <g4 b4'  # fmt: skip
    marche = 'grosse x.....o.x....... ; claire ....x..o....x.oo ; charley o.i.o.i.'
    m.ici()
    a = m.partie(A)
    a.chant(flute, a1).chant(nuit, a1).plaque(gui, 'x..xo.x.x..xo.x.', 48).basse(basse, 'R---5---R---5---').batterie(perc, marche)  # fmt: skip
    a.batterie(perc_n, 'maracas o.i.o.i.')
    a = m.partie(A)
    a.chant(flute, a1).chant(nuit, a1).double(clar).plaque(gui, 'x..xo.x.x..xo.x.', 48).nappe(cordes, 52, force=66)
    a.basse(basse, 'R---5---R-8-5-a-').batterie(perc, marche + ' ; tambourin ....o.......o...').batterie(perc_n, 'maracas o.i.o.i.')  # fmt: skip
    b = m.partie(B)
    b.chant(clar, b1, -1, 104).chant(nuit, b1, -1).nappe(cor, 46, 2, 70).arpege(gui, '0212321202123212', 48, 3)
    b.basse(basse, 'R-----R-5---R---').batterie(perc, 'grosse x...x...x...x... ; claire ......o.......oo ; charley o.i.o.i.')  # fmt: skip
    b = m.partie(B)
    b.chant(flute, b1).double(clar, octave=0).chant(nuit, b1, -1).nappe(cor, 46, 2, 78).nappe(cordes, 52).plaque(gui, 'x..xo.x.x..xo.x.', 48)  # fmt: skip
    b.basse(basse, 'R-----R-5---8-5-').batterie(perc, marche).batterie(perc_n, 'maracas o.i.o.i.')


def bois():
    m = Morceau('bois', 8, salle=120)
    haut, flute, harpe = m.piste('hautbois', 78, 52), m.piste('flute', 78, 84), m.piste('harpe', 48, 30)
    mar, verre, basse = m.piste('marimba', 64, 92), m.piste('verre', 26, 64), m.piste('contrebasse', 72)
    loin, perc = m.piste('flute', 34, 110), m.piste('batterie', 62, 64)
    A = 'Dm7 . | G/D . | Dm7 . | Am7 . | Bbmaj7 . | F/A . | Gm7 . | A7sus4 A7'
    a1 = 'o5 d6 e2 f4 a4 | g8 b4 a4 | a6 g2 f4 e4 | e12 r4 | f6 e2 d4 a4 | >c6 <a2 f8 | g4 a2a+2 >d4 <a+4 | a8 e4 c+4'
    B = 'Gm7 . | C . | Fmaj7 . | Bb . | Em7b5 . | A7 . | Dm . | . .'
    b1 = 'o5 a+4 a2g2 >d4 <a+4 | >c6 <a+2 g4 e4 | a8 >c4 <a4 | f6 g2 a+8 | g4 e2g2 a+4 >d4 | c+6 <a2 g4 e4 | f4 e2d2 a8 | r8 a4 d4'  # fmt: skip
    m.ici()
    m.partie('Dm7 . | G/D .').arpege(mar, '0.2.1.3.2.4.3.1.', 48).basse(basse, 'R-----..5---....').nappe(verre, 53, 2)
    a = m.partie(A)
    a.chant(haut, a1).echo(loin, 6, 60).arpege(mar, '0.2.1.3.2.4.3.1.', 48).basse(basse, 'R-----..5---....').nappe(verre, 53, 2)  # fmt: skip
    a = m.partie(A)
    a.chant(haut, a1).double(flute, octave=1, force=60).arpege(mar, '0.2.1.3.2.4.3.1.', 48).arpege(harpe, '....4-3-....5-4-', 50, 6)  # fmt: skip
    a.basse(basse, 'R-----..5---....').nappe(verre, 53, 2).batterie(perc, 'bois ......o.........')
    b = m.partie(B)
    b.chant(flute, b1).echo(loin, 4, 60).arpege(harpe, '0-1-2-3-4-3-2-1-', 43, 8).nappe(verre, 53).basse(basse, 'R-------5-------')  # fmt: skip


def port():
    m = Morceau('port', 7, 12, salle=60)
    acc, acc2, flute = m.piste('accordeon', 96, 56), m.piste('accordeon', 40, 88), m.piste('flute', 72, 80, 1)
    gui, basse, perc = m.piste('guitare', 70, 30), m.piste('contrebasse', 84), m.piste('batterie', 90, 70, 1)
    A = 'Dm | C | Bb | F | Gm | Dm | A7 | Dm A7'
    a1 = 'o5 d4 e2 f4 g2 | e4 c2 g6 | f4 g2 a+4 a2 | a4 g2 f4 c2 | g4 a2 a+4 g2 | a4 f2 d6 | e4 f2 g4 c+2 | d6 e4 c+2'
    B = 'F | C/E | Dm | Am | Bb | F/A | Gm | C7'
    b1 = 'o6 c6 <a4 f2 | g6 e4 c2 | f4 g2 a4 >d2 | c6 <a6 | a+4 >d2 c4 <a+2 | a6 f6 | g4 a2 a+4 >d2 | c6 <g4 a+2'
    houle = 'grosse x.....o..... ; balai ....x.....x. ; tambourin ......o.....'
    m.ici()
    for tour in range(2):
        a = m.partie(A)
        a.chant(acc, a1).plaque(gui, '..x.x...x.x.', 48).basse(basse, 'R-----5-----').batterie(perc, houle)
        if tour:
            a.double(flute, octave=1, force=70).nappe(acc2, 48, force=70)
        b = m.partie(B)
        b.chant(flute if tour else acc, b1).plaque(gui, '..x.x...x.x.', 48).basse(basse, 'R-----5---R-').nappe(acc2, 48)
        if tour:
            b.double(acc).chant(acc, b1, -1, 70)
        b.batterie(perc, houle)


def moulin():
    m = Morceau('moulin', 8, 12, salle=80)
    haut, flute, harpe = m.piste('hautbois', 80, 50), m.piste('flute', 74, 82), m.piste('harpe', 50, 34)
    cordes, basse, perc = m.piste('cordes', 52), m.piste('contrebasse', 74), m.piste('batterie', 62, 80, 1)
    A = 'G | D/F# | Em | C | G/B | Am7 | D | G'
    a1 = 'o5 d4 g4 b4 | a8 f+4 | g4 b4 >e4 | e8 <b2a2 | b4 d4 g4 | a6 g2 e4 | f+4 a4 d4 | g12'
    B = 'Em | Bm | C | G | Am | Em | C | Dsus4 D'
    b1 = 'o5 b8 >e4 | d6 c2 <b4 | e4 g4 >c4 | <b8 g4 | a4 b2 >c2 e4 | <b8 g4 | g4 e2 g2 >c4 | <a6 f+6'
    ailes = 'bois o.......i... ; balai ....o...o...'
    m.ici()
    a = m.partie(A)
    a.chant(haut, a1).arpege(harpe, '0-2-3-4-3-2-', 43, 8).basse(basse, 'R-----------').batterie(perc, ailes)
    b = m.partie(B)
    b.chant(flute, b1).arpege(harpe, '0-2-3-4-3-2-', 43, 8).nappe(cordes, 50).basse(basse, 'R-------5---').batterie(perc, ailes)  # fmt: skip
    a = m.partie(A)
    a.chant(haut, a1).double(flute, octave=1, force=74).arpege(harpe, '0-2-3-4-3-2-', 43, 8).nappe(cordes, 50)
    a.basse(basse, 'R---5---5---').batterie(perc, ailes)
    b = m.partie(B)
    b.chant(haut, b1).chant(cordes, b1, 0, 80).arpege(harpe, '021324132412', 43, 6).nappe(cordes, 48).basse(basse, 'R-------5---')  # fmt: skip


def franchecombe():
    m = Morceau('franche', 7, salle=65)
    clar, flute, gui = m.piste('clarinette', 84, 54), m.piste('flute', 66, 88), m.piste('guitare', 76, 32)
    gui2, basse, perc = m.piste('guitare', 56, 98), m.piste('basse', 74), m.piste('batterie', 74, 64, 1)
    cordes = m.piste('cordes', 48)
    A = 'Em . | D . | C . | G . | Am . | G/B . | C . | D .'
    a1 = 'o5 e4 g2a2 b6 a2 | a4 f+4 d8 | e4 g2a2 >c4 <b2a2 | b12 r4 | >c4 <b2a2 e4 a4 | b4 g4 d8 | e4 g4 >c4 <b2a2 | a12 r4'  # fmt: skip
    B = 'G . | D/F# . | Em . | C . | G/B . | Am . | D . | Em .'
    b1 = 'o6 d6 c2 <b4 g4 | a6 b2 a4 f+4 | g4 b4 >e4 d2<b2 | >c8 <g8 | d4 g4 b4 >d4 | c6 <b2 a8 | f+4 a4 >d4 c2<a2 | g4 f+2 e10'  # fmt: skip
    pas = 'grosse o.......o.o..... ; balai ....o.......o... ; charley ..i...i...i...i.'
    m.ici()
    m.partie('Em . | .').arpege(gui, '0-2-3-4-3-2-4-3-', 40, 8)
    a = m.partie(A)
    a.chant(clar, a1).arpege(gui, '0-2-3-4-3-2-4-3-', 40, 8).basse(basse, 'R-------5---R---').batterie(perc, pas)
    a = m.partie(A)
    a.chant(clar, a1).double(flute, octave=1, force=70).arpege(gui, '0-2-3-4-3-2-4-3-', 40, 8).plaque(gui2, '....x.......x.o.', 52)  # fmt: skip
    a.basse(basse, 'R-----R-5---R---').nappe(cordes, 48, force=64).batterie(perc, pas)
    b = m.partie(B)
    b.chant(flute, b1).double(clar).arpege(gui, '0232132402321324', 40, 5).nappe(cordes, 48).basse(basse, 'R-----5-8---5---').batterie(perc, pas)  # fmt: skip


def grotte():
    m = Morceau('cave', 9, salle=200)
    cel, verre, mar = m.piste('celesta', 72, 74), m.piste('verre', 54, 64), m.piste('marimba', 62, 32)
    basse, perc, loin, cor = m.piste('contrebasse', 78), m.piste('batterie', 81), m.piste('celesta', 36, 14), m.piste('cor', 54, 96)  # fmt: skip
    A = 'Am . | Fmaj7 . | Dm6 . | E7 . | Am . | F . | Bb . | E7 .'
    a1 = 'o5 a6 >c2 <b4 e4 | a8 r4 >c4 | d6 c2 <b4 f4 | g+8 r8 | a6 >c2 e4 d2c2 | <a8 r4 f4 | a+4 >d4 f4 d4 | e4 d2<b2 g+8'  # fmt: skip
    pouls = 'timbale o..........i.... ; tic ......i.......i.'
    m.ici()
    m.partie('Am . | Fmaj7 .').arpege(mar, '0..1..2..1..0.2.', 40).nappe(verre, 48, 2).basse(basse, 'R-------........')
    a = m.partie(A)
    a.chant(cel, a1).echo(loin, 6, 90).arpege(mar, '0..1..2..1..0.2.', 40).nappe(verre, 48, 2).basse(basse, 'R-------....5---').batterie(perc, pouls)  # fmt: skip
    a = m.partie(A)
    a.chant(cor, a1, -1, 100).echo(cel, 3, 70, 1).arpege(mar, '0..1..2..1..0.2.', 40).nappe(verre, 48).basse(basse, 'R-------....5---')  # fmt: skip
    a.batterie(perc, pouls)


def digue():
    m = Morceau('digue', 7, salle=85)
    cor, cor2, cordes = m.piste('cor', 92, 46), m.piste('cor', 58, 88), m.piste('cordes', 56)
    clar, harpe, basse = m.piste('clarinette', 74, 80), m.piste('harpe', 44, 30), m.piste('basse', 78)
    perc = m.piste('batterie', 93, 64, 1)
    A = 'D . | A/C# . | Bm . | F#m . | G . | D/F# . | Em7 . | A .'
    a1 = 'o5 d6 e2 f+4 a4 | a8 e4 c+4 | d4 f+4 b6 a2 | a12 r4 | b6 a2 g4 d4 | f+4 g2a2 d8 | e4 g4 b4 a2g2 | a8 >c+4 <e4'
    B = 'Bm . | G . | D . | A . | Bm . | G . | Em . | A7 .'
    b1 = 'o6 d4 <b4 f+4 b4 | d4 g4 b8 | a6 f+2 d4 f+4 | e12 r4 | >d4 c+2<b2 f+4 b4 | >d4 <b4 g8 | g4 f+2e2 b4 g4 | a4 g4 e4 c+4'  # fmt: skip
    eau = 'grosse x.......x.x..... ; claire ....o..i....o..i ; charley i.i.i.i.'
    m.ici()
    a = m.partie(A)
    a.chant(cor, a1, -1, 106).arpege(harpe, '0212321202123212', 43, 5).basse(basse, 'R---R---5---R---').batterie(perc, eau)
    b = m.partie(B)
    b.chant(clar, b1).nappe(cordes, 48).arpege(harpe, '0212321202123212', 43, 5).basse(basse, 'R-------5-------').batterie(perc, 'charley i.i.i.i. ; balai ....o.......o...')  # fmt: skip
    a = m.partie(A)
    a.chant(cor, a1, -1, 106).double(cor2, octave=-1, force=90).chant(clar, a1, 0, 70).nappe(cordes, 50).arpege(harpe, '0212321202123212', 43, 5)  # fmt: skip
    a.basse(basse, 'R---R---5---R-a-').batterie(perc, eau)
    b = m.partie(B)
    b.chant(cordes, b1, 0, 104).double(cor2, octave=-1, force=84).nappe(cordes, 48, force=66).basse(basse, 'R---5---R---5---').batterie(perc, eau)  # fmt: skip


def soindre():
    m = Morceau('soindre', 9, 12, salle=130)
    boite, cel, cordes = m.piste('boite', 80, 60), m.piste('celesta', 50, 92), m.piste('cordes', 54)
    harpe, flute, basse = m.piste('harpe', 52, 34), m.piste('flute', 70, 76), m.piste('contrebasse', 62)
    A = 'F | C/E | Dm | Bb | F/A | Gm7 | C7 | F'
    a1 = 'o5 c4 f4 a4 | g8 e4 | f4 a4 >d4 | d8 c2<a+2 | a4 f4 c4 | d4 g4 a+4 | a+4 g4 e4 | f12'
    B = 'Dm | Am | Bb | F | Gm | Dm/F | Bb | C'
    b1 = 'o6 d8 <a4 | >c8 <a4 | a+4 >d4 f4 | c8 <a4 | a+6 a2 g4 | a8 f4 | d4 f4 a+4 | g12'
    m.ici()
    a = m.partie(A)
    a.chant(boite, a1).arpege(cel, '0-2-1-3-2-1-', 53, 6).basse(basse, 'R-----------')
    a = m.partie(A)
    a.chant(boite, a1).double(flute).arpege(harpe, '0-2-3-4-3-2-', 41, 8).nappe(cordes, 48).basse(basse, 'R-----------')
    b = m.partie(B)
    b.chant(flute, b1).echo(cel, 4, 70).arpege(harpe, '0-2-3-4-3-2-', 41, 8).nappe(cordes, 48).basse(basse, 'R-------5---')
    a = m.partie(A)
    a.chant(cordes, a1, 0, 92).chant(boite, a1, 1, 74).nappe(cordes, 48, force=64).arpege(harpe, '0-2-3-4-3-2-', 41, 8).basse(basse, 'R-----------')  # fmt: skip


def crete():
    m = Morceau('crete', 7, salle=130)
    piano, piano2, cordes = m.piste('piano', 94, 60), m.piste('piano', 44, 40), m.piste('cordes', 62)
    cor, basse, perc, flute = m.piste('cor', 78, 40), m.piste('contrebasse', 82), m.piste('batterie', 93), m.piste('flute', 70, 86)  # fmt: skip
    A = 'Em . | C . | G . | D . | Em . | C . | Am . | B .'
    a1 = 'o5 e4 b4 >e6 d2 | c8 <g8 | b4 >d4 g6 f+2 | f+8 d4 <a4 | b4 >e4 g4 f+2e2 | e8 c4 <g4 | a4 >c4 e4 d2c2 | <b8 d+4 f+4'  # fmt: skip
    B = 'G . | D/F# . | Am . | C . | G . | D . | C . | B7 .'
    b1 = 'o6 d8 <b4 g4 | a6 f+2 d8 | e4 a4 >c4 <b2a2 | g12 r4 | >d4 <b2>d2 g4 d4 | f+6 e2 d8 | e4 d2c2 <g4 >c4 | <b8 a4 f+4'
    m.ici()
    m.partie('Em . | .').arpege(piano2, '0213243502132435', 40, 4)
    a = m.partie(A)
    a.chant(piano, a1).arpege(piano2, '0213243502132435', 40, 4).nappe(cordes, 48, 2, 64).basse(basse, 'R-------5-------')
    a = m.partie(A)
    a.chant(flute, a1).chant(cor, a1, -1).arpege(piano2, '0213243502132435', 40, 4).nappe(cordes, 50).basse(basse, 'R---5---R---5---')  # fmt: skip
    a.batterie(perc, 'timbale x.......o...o... ; charley i.i.i.i.')
    b = m.partie(B)
    b.chant(cordes, b1, 0, 104).double(cor, octave=-1).nappe(cordes, 48, force=70).arpege(piano2, '0213243502132435', 40, 4)
    b.basse(basse, 'R---5---8---5---').batterie(perc, 'timbale x.....o.x...o... ; charley i.i.i.i. ; cymbale o' + '.' * 63)


def filon():
    m = Morceau('filon', 6, salle=90)
    clar, basson, gui = m.piste('clarinette', 82, 74), m.piste('basson', 66, 40), m.piste('guitare', 66, 26)
    basse, perc, cuivre = m.piste('basse', 84), m.piste('batterie', 102), m.piste('cuivres', 44, 96)
    A, B = 'Am . | D . | Am . | G . | Am . | D . | F G | Am .', 'C . | G . | D/F# . | Am . | C . | G . | F . | E .'
    a1 = 'o5 a4 e2g2 a4 >c2<a2 | f+4 a4 d8 | e2g2 a4 >c4 e4 | d4 <b4 g8 | a4 e2g2 a4 >c2e2 | d4 c2<a2 f+8 | a4 f4 b4 g4 | a12 r4'  # fmt: skip
    b1 = 'o5 g6 e2 g4 >c4 | <b6 g2 d8 | a4 f+2a2 >d4 <a4 | >c8 <a8 | g4 >c4 e6 d2 | d4 <b4 g4 b4 | a4 >c4 f4 e2c2 | <b8 g+4 e4'  # fmt: skip
    pioche = 'enclume x.......x....... ; grosse x.....x.x....... ; claire ....o.......o..i ; charley i.i.i.i.'
    m.ici()
    a = m.partie(A)
    a.chant(clar, a1).plaque(gui, '..x...x...x...x.', 48).basse(basse, 'R-R-..5-R-R-8-5-').batterie(perc, pioche, 90)
    a = m.partie(A)
    a.chant(clar, a1).chant(basson, a1, -1, 90).plaque(gui, '..x...x...x...x.', 48).basse(basse, 'R-R-..5-R-R-8-5-').batterie(perc, pioche, 90)  # fmt: skip
    b = m.partie(B)
    b.chant(basson, b1, -1, 116).double(clar, octave=0, force=70).nappe(cuivre, 45, force=70).plaque(gui, '..x...x...x...x.', 48)  # fmt: skip
    b.basse(basse, 'R---5---R---5-a-').batterie(perc, pioche, 90)


def hautechoeur():
    m = Morceau('choeur', 10, salle=220)
    ch, mur, sop = m.piste('choeur', 66, 64), m.piste('murmure', 44, 64), m.piste('choeur', 104, 64)
    flute, basse, cloche = m.piste('flute', 60, 90), m.piste('murmure', 56, 64), m.piste('cloche', 44, 30)
    A = 'G D/F# | Em Bm | C G/B | Am7 D | G/B C | G/D Em | Am7 D | G .'
    a1 = 'o5 b8 a8 | g8 f+8 | e4 f+4 g8 | a12 r4 | >d8 c8 | <b8 g8 | >c4 <b4 a8 | g12 r4'
    B = 'Em . | C . | G . | D . | Em . | Am . | C D | G .'
    b1 = 'o5 b12 g4 | >c12 <g4 | b8 >d8 | <a12 r4 | g4 b4 >e8 | e4 d4 c8 | c4 <b2a2 a8 | g12 r4'
    m.ici()
    a = m.partie(A)
    a.chant(sop, a1, force=92).nappe(mur, 47, 3).basse(basse, 'R-------', 31, 80)
    b = m.partie(B)
    b.chant(sop, b1).nappe(ch, 47, 4, 74).basse(basse, 'R---------------', 31, 86).coup(cloche, 'triangle', 0, 1)
    a = m.partie(A)
    a.chant(sop, a1).chant(flute, a1, 1, 60).nappe(ch, 47, 4, 80).nappe(mur, 52, 3, 70).basse(basse, 'R-------', 31, 90)


def tour():
    m = Morceau('tour', 6, salle=150)
    clav, tre, lead = m.piste('clavecin', 84, 30), m.piste('tremolo', 46), m.piste('murmure', 74, 74)
    basse, perc, reflet = m.piste('synthe', 66), m.piste('batterie', 78), m.piste('clavecin', 40, 104)
    A = 'Cm . | Ab . | Fm . | G . | Cm . | Db . | Fm G | Cm .'
    a1 = 'o5 g4 >c2<g2 d+6 f2 | g+4 >c2d+2 c8 | <g+4 f2g+2 >c4 <g+2f2 | g8 b8 | >c4 d+2c2 <g8 | g+4 f4 >c+8 | c4 <g+4 b4 g4 | >c12 r4'  # fmt: skip
    m.ici()
    a = m.partie(A)  # le motif se lit pareil à l'envers : c'est la tour d'un miroir
    a.arpege(clav, '0123432101234321', 48).arpege(reflet, '4321012343210123', 60).basse(basse, 'R-------R---....', 24)
    a.batterie(perc, 'tic o...i...o...i...')
    a = m.partie(A)
    a.chant(lead, a1).arpege(clav, '0123432101234321', 48).nappe(tre, 48, force=70).basse(basse, 'R---R---R-R-8-5-', 24)
    a.batterie(perc, 'tic o...i...o...i... ; timbale o.........i.....')
    a = m.partie(A)
    a.chant(clav, a1, 0, 120).double(reflet, octave=0).chant(lead, a1, -1, 80).nappe(tre, 48).basse(basse, 'R-R-8-R-R-R-8-5-', 24)  # fmt: skip
    a.batterie(perc, 'tic o.i.o.i. ; timbale x.....o...o.....')


def phare():
    m = Morceau('phare', 9, salle=170)
    cor, cordes, harpe = m.piste('cor', 80, 46), m.piste('cordes', 64), m.piste('harpe', 48, 34)
    choeur, basse, flute, cloche = m.piste('choeur', 50), m.piste('contrebasse', 70), m.piste('flute', 72, 84), m.piste('cloche', 50, 90)  # fmt: skip
    A = 'C G7 | Am C/G | Am G | F C | C F | Am C/G | Dm G | C .'
    a1 = 'o5 c4 g4 f2e2 d4 | e4 c4 <g8 | a4 >e4 d2c2 <b4 | >c4 d4 e8 | c4 g4 a2g2 f4 | e4 a4 g8 | f2e2 d2c2 <b4 >d4 | c16'
    B = 'F . | C/E . | Dm . | Am . | F . | C/E . | D7/F# . | Gsus4 G'
    b1 = 'o5 a8 f4 >c4 | <g8 e4 c4 | f6 e2 d4 a4 | a8 e8 | a4 >c4 f6 e2 | e4 d4 c4 <g4 | a8 >d4 c4 | c8 <b8'
    m.ici()
    a = m.partie(A)
    a.chant(cor, a1, 0, 96).arpege(harpe, '0-1-2-3-4-3-2-1-', 41, 10).basse(basse, 'R-------').coup(cloche, 'triangle', 0, 1)
    b = m.partie(B)
    b.chant(flute, b1).arpege(harpe, '0-1-2-3-4-3-2-1-', 41, 10).nappe(cordes, 48).basse(basse, 'R-------5-------')
    a = m.partie(A)
    a.chant(cordes, a1, 0, 100).double(cor, octave=-1).nappe(choeur, 48).arpege(harpe, '0-1-2-3-4-3-2-1-', 41, 10).basse(basse, 'R---5---')  # fmt: skip


def encrier():
    m = Morceau('encrier', 8, 12, salle=70)
    piano, main, clar = m.piste('piano', 82, 74), m.piste('piano', 42, 48), m.piste('clarinette', 70, 40)
    basse, perc, cordes = m.piste('contrebasse', 84), m.piste('batterie', 71, 70, 1), m.piste('cordes', 44)
    A = 'Fmaj7 | Em7b5 A7 | Dm7 | Cm7 F7 | Bbmaj7 | Am7 D7 | Gm7 | C7'
    a1 = 'o5 a4 >c4 e4 | d6 c+6 | c8 <a4 | a+6 a6 | a8 f4 | g6 f+6 | f8 d4 | e8 g4'
    B = 'Bbmaj7 | C/Bb | Am7 | Dm7 | Gm7 | C7 | Fmaj7 | A7'
    b1 = 'o5 d4 f4 a4 | g8 e4 | c4 e4 g4 | f8 a4 | a+4 a4 g4 | e8 g4 | a12 | g8 c+4'
    valse = 'balai ....x...x..i ; grosse o...........'
    m.ici()
    for tour in range(2):
        a = m.partie(A)
        a.chant(clar if tour else piano, a1).plaque(main, '....x...x...', 52, 4, dure=2).basse(basse, 'R-------5---').batterie(perc, valse)  # fmt: skip
        if tour:
            a.nappe(cordes, 50, 3, 66).echo(piano, 6, 60, 1)
        b = m.partie(B)
        b.chant(piano, b1, 1 - tour).plaque(main, '....x...x...', 52, 4, dure=2).basse(basse, 'R-------5---').batterie(perc, valse)  # fmt: skip
        if tour:
            b.double(clar).nappe(cordes, 50, 3, 66)


def dunes():
    m = Morceau('desert', 7, salle=90)
    haut, oud, flute = m.piste('hautbois', 80, 72), m.piste('oud', 78, 34), m.piste('flute', 56, 100)
    basse, perc, tenue = m.piste('oud', 64, 60), m.piste('batterie', 108, 56), m.piste('cordes', 44)
    A = 'D . | Eb . | D . | Cm . | D . | Gm . | Eb . | D .'
    a1 = 'o5 a4 a+2a2 g2f+2 g2a2 | g6 f2 d+8 | f+4 g2a2 a+4 a4 | g4 d+4 c8 | d4 f+2a2 >c4 <a+2a2 | a+4 a2g2 d8 | d+4 g4 a+4 a2g2 | f+8 d8'  # fmt: skip
    B = 'Gm . | . . | Cm . | D . | Gm . | Eb . | Cm D | D .'
    b1 = 'o6 d6 c2 <a+4 g4 | g4 a2a+2 >d8 | c4 d+2c2 <g8 | f+4 g2a2 d8 | >d6 d+2 d4 <a+4 | >d+4 d2c2 <a+4 g4 | >c4 <g4 a4 f+4 | d12 r4'  # fmt: skip
    pas = 'doum x.....x.x....... ; tek ....x..o....x.o. ; maracas i.i.i.i.'
    m.ici()
    m.partie('D . | .').arpege(oud, '0-..2.1.0-..3.2.', 38).batterie(perc, pas, 80).nappe(tenue, 43, 2)
    a = m.partie(A)
    a.chant(haut, a1).arpege(oud, '0-..2.1.0-..3.2.', 38).nappe(tenue, 43, 2).basse(basse, 'R-----..R---5---', 26).batterie(perc, pas, 86)  # fmt: skip
    a = m.partie(A)
    a.chant(oud, a1, 0, 116).echo(flute, 4, 70, 1).nappe(tenue, 43).basse(basse, 'R-----R-R---5---', 26).batterie(perc, pas + ' ; tambourin ....o.......o...', 90)  # fmt: skip
    b = m.partie(B)
    b.chant(haut, b1).chant(oud, b1, -1, 86).nappe(tenue, 43).basse(basse, 'R-----R-R---5---', 26).batterie(perc, pas + ' ; tambourin ....o.......o...', 90)  # fmt: skip


def tentes():
    m = Morceau('tentes', 6, salle=60)
    clar, oud, haut = m.piste('clarinette', 84, 74), m.piste('oud', 74, 34), m.piste('hautbois', 66, 50)
    basse, perc, gui = m.piste('basse', 80), m.piste('batterie', 100, 60), m.piste('guitare', 58, 98)
    A, B = 'Gm . | D . | Gm . | Cm D | Gm . | F . | Eb D | Gm .', 'Cm . | Gm . | D . | Gm . | Cm . | Gm . | Eb . | D .'
    a1 = 'o5 g2a2 a+4 a2g2 d4 | f+4 a4 d8 | g2a2 a+4 >d2c2 <a+4 | >c4 <g4 a4 f+4 | >d4 <a+2>d2 g4 d4 | c4 <a4 f8 | g4 a+4 a4 f+4 | g12 r4'  # fmt: skip
    b1 = 'o6 c4 <g2>c2 d+4 d2c2 | d4 <a+4 g8 | a4 f+2a2 >c4 <a4 | a+8 g8 | >d+6 d2 c4 <g4 | a+4 >d4 <g8 | g4 a+4 >d+4 d2c2 | <a8 f+4 d4'  # fmt: skip
    fete = 'doum x..x....x....... ; tek ..o...x...o.x.oo ; tambourin i.i.o.i.i.i.o.i. ; mains ............o...'
    m.ici()
    a = m.partie(A)
    a.chant(clar, a1).plaque(oud, 'x..x..x.x..x..x.', 43, 2).basse(basse, 'R--R--5-R---5---').batterie(perc, fete, 88)
    a = m.partie(A)
    a.chant(clar, a1).double(haut).plaque(oud, 'x..x..x.x..x..x.', 43, 2).plaque(gui, '..x...x...x...x.', 50).basse(basse, 'R--R--5-R---5-a-').batterie(perc, fete, 88)  # fmt: skip
    b = m.partie(B)
    b.chant(haut, b1).chant(oud, b1, -1, 90).plaque(gui, '..x...x...x...x.', 50).basse(basse, 'R--R--5-R---5---').batterie(perc, fete, 88)  # fmt: skip
    b = m.partie(B)
    b.chant(clar, b1).double(haut).chant(oud, b1, -1, 80).plaque(gui, '..x...x...x...x.', 50).basse(basse, 'R-8-R-5-R-8-5-R-').batterie(perc, fete, 96)  # fmt: skip


def palimpseste():
    m = Morceau('palim', 9, salle=120)
    piano, main, cordes = m.piste('piano', 80, 70), m.piste('piano', 54, 50), m.piste('cordes', 52)
    flute, basse = m.piste('flute', 62, 86), m.piste('contrebasse', 66)
    A, B = 'Am . | Em . | F . | C . | Dm . | Am . | F . | E .', 'F . | G . | Em . | Am . | F . | G . | Am . | . .'
    a1 = 'o5 a4 r4 >c4 <b2a2 | g8 r4 e4 | a4 r4 >c4 r4 | <g12 r4 | f4 a4 r4 >d4 | c4 <b2a2 r8 | a4 r4 f4 e2d2 | e12 r4'
    b1 = 'o6 c6 <b2 a4 f4 | b6 a2 g8 | g4 b4 >e4 <b4 | >c8 <a8 | >c6 d2 c4 <a4 | b4 >d4 g4 d4 | e12 r4 | r16'
    m.ici()
    a = m.partie(A)  # il manque des notes, comme il manque des noms
    a.chant(piano, a1).arpege(main, '0-2-..3-1-..2-..', 40, 8).basse(basse, 'R-----------....')
    b = m.partie(B)
    b.chant(piano, b1).nappe(cordes, 48).arpege(main, '0-2-3-..1-2-3-..', 40, 8).basse(basse, 'R-------5-------')
    a = m.partie(A)
    a.chant(flute, a1).nappe(cordes, 48, force=70).echo(piano, 4, 74).arpege(main, '0-2-..3-1-..2-..', 40, 8).basse(basse, 'R-----------....')  # fmt: skip


def marais():
    m = Morceau('marais', 8, 20, salle=140)
    clar, basson, mar = m.piste('clarinette', 78, 76), m.piste('basson', 66, 44), m.piste('marimba', 56, 100)
    verre, perc, basse = m.piste('verre', 26), m.piste('batterie', 71, 40), m.piste('contrebasse', 76)
    A = 'Em | F | Em | F#dim | G | F | Em | B7'  # cinq temps : on ne sait jamais où poser le pied
    a1 = 'o4 e4 g4 b4 a4 g4 | a8 f4 c8 | e4 g4 b8 a4 | a4 >c4 <a4 f+8 | b8 a2b2 g8 | a4 g2f2 c12 | e8 b4 g8 | f+8 d+4 <b8'
    m.ici()
    a = m.partie(A)
    a.chant(basson, a1, -1, 110).arpege(mar, '0...2...1.3.....2...', 52).basse(basse, 'R-------....5---....').batterie(perc, 'bois o.........i......... ; tom ............i...i...')  # fmt: skip
    a = m.partie(A)
    a.chant(clar, a1).echo(mar, 5, 80, 1).nappe(verre, 50, 2).basse(basse, 'R-------....5---....').arpege(basson, '0---....1---........', 36)  # fmt: skip
    a.batterie(perc, 'bois o.........i......... ; tom ............i...i... ; maracas ....i.......i...i...')


def englouti():
    m = Morceau('englouti', 10, salle=230)
    cel, verre, mur = m.piste('celesta', 82, 76), m.piste('verre', 42), m.piste('murmure', 50)
    harpe, basse, loin = m.piste('harpe', 60, 36), m.piste('contrebasse', 70), m.piste('celesta', 44, 16)
    A = 'Dm9 . | Bbmaj7 . | Gm9 . | A7sus4 . | Dm9 . | Fmaj7 . | Ebmaj7 . | A7sus4 A7'
    a1 = 'o5 a8 f4 e4 | d12 r4 | a+8 a4 d4 | e12 r4 | a8 >c4 <a4 | >e8 c8 | d8 <a+4 g4 | a8 g8'
    m.ici()
    a = m.partie(A)
    a.chant(cel, a1).echo(loin, 6, 80).arpege(harpe, '0---1---2---3---', 38, 14).nappe(verre, 50).basse(basse, 'R---------------')  # fmt: skip
    a = m.partie(A)
    a.chant(mur, a1, 0, 110).echo(cel, 4, 60, 1).arpege(harpe, '0-1-2-3-4-3-2-1-', 38, 12).nappe(verre, 50).basse(basse, 'R-------5-------')  # fmt: skip


def braises():
    m = Morceau('braises', 6, salle=90)
    cuivre, cor, cordes = m.piste('cuivres', 96, 56), m.piste('cor', 62, 88), m.piste('tremolo', 52)
    basse, perc, clar = m.piste('basse', 88), m.piste('batterie', 103), m.piste('hautbois', 66, 40)
    A = 'Em . | F . | Em . | G . | Am . | F . | D . | B .'
    a1 = 'o5 !e2e2 g4 b6 a2 | a4 f4 c8 | !e2e2 g4 b4 >e4 | d8 <b8 | >c4 <b2a2 e4 a4 | f4 a4 >c8 | d4 c2<a2 f+4 a4 | b8 d+4 f+4'  # fmt: skip
    peaux = 'taiko X..x..x.X..x..oo ; tom ......o.......o. ; enclume ....i.......i...'
    m.ici()
    a = m.partie(A)
    a.chant(cor, a1, -1, 112).nappe(cordes, 45, force=66).basse(basse, 'R-RRR-R-R-RRR-R-').batterie(perc, peaux, 92)
    a = m.partie(A)
    a.chant(cuivre, a1, 0, 104).double(cor, octave=-1).nappe(cordes, 50).basse(basse, 'R-RRR-R-R-RRR-8-').batterie(perc, peaux, 100)  # fmt: skip
    b = m.partie('C . | D . | Em . | . . | C . | D . | B . | B7 .')
    b.chant(clar, 'o5 e6 d2 c4 g4 | f+6 e2 d8 | g4 f+2e2 b4 g4 | e12 r4 | e4 g4 >c6 <b2 | a4 f+4 d8 | d+4 f+4 b6 a2 | a8 f+8')
    b.nappe(cordes, 48).nappe(cor, 45, 2).basse(basse, 'R---R---5---R---').batterie(perc, 'taiko x.......x..o.... ; tek ....o..i....o..i', 90)  # fmt: skip


def forgecoeur():
    m = Morceau('forge', 7, salle=100)
    cuivre, cor, cordes = m.piste('cuivres', 98, 70), m.piste('cor', 62, 40), m.piste('cordes', 60)
    basse, perc, piano = m.piste('basse', 86), m.piste('batterie', 100), m.piste('piano', 60, 92)
    A, B = 'Cm . | . . | Ab . | Bb . | Cm . | Eb . | F . | G .', 'Ab . | Bb . | Gm . | Cm . | Ab . | Fm . | Dm7b5 . | G .'
    a1 = 'o5 c4 d+4 g6 f2 | d+4 d2c2 <g8 | g+4 >c4 d+6 c2 | d8 <a+8 | >c4 <g2>c2 d+4 d2c2 | d+4 <a+4 g8 | a4 >c4 f4 c4 | d8 <b4 g4'  # fmt: skip
    b1 = 'o6 c6 <a+2 g+4 d+4 | f4 a+4 >d8 | d4 c2<a+2 g4 a+4 | >c12 r4 | c4 d+4 g+6 g2 | g4 f4 c8 | d4 f4 g+4 f4 | g8 d8'
    marteau = 'enclume x.......x..o.... ; taiko x.......x....... ; claire ....o.......o... ; charley i.i.i.i.'
    m.ici()
    a = m.partie(A)
    a.chant(cor, a1, -1, 114).plaque(piano, '....x.......x...', 48, dure=3).basse(basse, 'R---R-R-5---R---').batterie(perc, marteau, 90)  # fmt: skip
    a = m.partie(A)
    a.chant(cuivre, a1).double(cor, octave=-1).nappe(cordes, 48).basse(basse, 'R---R-R-5---R-a-').batterie(perc, marteau, 96)
    b = m.partie(B)
    b.chant(cordes, b1, -1, 110).nappe(cordes, 46, force=70).arpege(piano, '0-2-3-4-3-2-4-3-', 44, 6).basse(basse, 'R-------5---R---')  # fmt: skip
    b.batterie(perc, 'taiko x.........o..... ; charley i.i.i.i.', 84)


def barques():
    m = Morceau('barques', 9, 12, salle=100)
    acc, gui, flute = m.piste('accordeon', 92, 60), m.piste('guitare', 74, 34), m.piste('flute', 70, 84)
    basse, cordes = m.piste('contrebasse', 74), m.piste('cordes', 50)
    A, B = 'Am | Em | F | C | Dm | Am | E7 | Am', 'C | G/B | Am | Em | F | C/E | Dm | E'
    a1 = 'o5 e6 a4 b2 | b6 g6 | a4 b2 >c4 <a2 | g12 | f4 a2 >d4 c2 | c6 <a6 | b4 g+2 e4 d2 | c4 <b2 a6'
    b1 = 'o6 c6 <g4 e2 | d4 g2 b6 | a4 >c2 e4 d2 | <b12 | a4 >c2 f4 e2 | e6 c4 <g2 | a4 f2 d4 f2 | e6 g+6'
    m.ici()
    a = m.partie(A)
    a.chant(acc, a1).arpege(gui, '0-2-3-4-3-2-', 40, 8).basse(basse, 'R-----5-----')
    b = m.partie(B)
    b.chant(flute, b1).arpege(gui, '0-2-3-4-3-2-', 40, 8).nappe(cordes, 48).basse(basse, 'R-----5-----')
    a = m.partie(A)
    a.chant(acc, a1).double(flute, octave=1, force=66).arpege(gui, '0-2-3-4-3-2-', 40, 8).nappe(cordes, 48, force=68).basse(basse, 'R-----5-----')  # fmt: skip
    b = m.partie(B)
    b.chant(acc, b1, -1).echo(flute, 6, 74).arpege(gui, '021324021324', 40, 5).nappe(cordes, 48).basse(basse, 'R-----5---R-')


def bibliotheque():
    m = Morceau('bibli', 6, salle=170)
    clav, cel, cordes = m.piste('clavecin', 108, 40), m.piste('celesta', 40, 90), m.piste('cordes', 46)
    basson, perc = m.piste('basson', 66, 54), m.piste('batterie', 56)
    A = 'Dm . | Gm A | Dm . | Bb A | F . | C . | Gm A | Dm .'
    a1 = 'o5 d4 f2e2 d2f2 a4 | a+4 g4 a4 e4 | d4 a4 f2e2 d4 | f4 a+4 e4 c+4 | a4 >c2<a2 f4 a4 | g4 e2g2 >c8 | <a+4 a2g2 a2g2 e2c+2 | d12 r4'  # fmt: skip
    B = 'Bb . | C . | Am . | Dm . | Gm . | C . | F . | A .'
    b1 = 'o5 f4 d2f2 a+4 f4 | e4 g2a+2 >c4 <g4 | a4 e4 c4 e4 | f12 r4 | >d4 <a+2>d2 g4 d4 | c4 <g4 e4 g4 | a4 f2a2 >c4 <a4 | a8 e8'  # fmt: skip
    pages = 'tic o...i...o...i...'
    m.ici()
    a = m.partie(A)
    a.chant(clav, a1).basse(basson, 'R---5---', 26).batterie(perc, pages)
    a = m.partie(A)
    a.chant(cel, a1, 1).echo(clav, 2, 66).arpege(clav, '0123210101232101', 45).basse(basson, 'R---5---', 26).nappe(cordes, 48, force=64).batterie(perc, pages)  # fmt: skip
    b = m.partie(B)
    b.chant(clav, b1).double(cel, octave=1).nappe(cordes, 48).basse(basson, 'R---3---5---R---', 26).batterie(perc, pages)


def blanc():
    m = Morceau('blanc', 12, salle=255)
    verre, cel, mur = m.piste('verre', 38), m.piste('celesta', 66, 80), m.piste('murmure', 44)
    piano, loin = m.piste('piano', 80, 46), m.piste('celesta', 40, 20)
    a = m.partie('Csus2 . | . . | Fsus2 . | . . | Am7 . | . . | G . | . .')  # le thème de la Lueur, presque effacé
    a.chant(cel, 'o5 g4 r4 e4 r4 | r16 | g4 r4 a8 | r16 | e4 r12 | c4 r4 d8 | r16 | r16').echo(loin, 6, 80).nappe(verre, 50)
    b = m.partie('Fmaj7 . | . . | Em7 . | . . | Dm7 . | . . | Gsus4 . | . .')
    b.chant(piano, 'o4 a4 r4 >c4 r4 | r16 | b4 r4 g8 | r16 | o4 f4 r4 a4 r4 | >c8 r8 | r16 | r16').nappe(verre, 50, 2).nappe(mur, 45, 2, 70)  # fmt: skip


def ville_avant():
    m = Morceau('memoire', 10, salle=230)
    boite, mur, verre = m.piste('boite', 80, 64), m.piste('murmure', 54), m.piste('verre', 48)
    basse, loin, cordes = m.piste('contrebasse', 62), m.piste('boite', 40, 108), m.piste('cordes', 46)
    A = 'Am . | F . | C . | G . | Am . | Em F | F G | Am .'  # l'air de Brumeval, plus vieux et en mineur
    m.ici()
    a = m.partie(A)
    a.chant(boite, BRUME).echo(loin, 5, 80).nappe(verre, 50, 2)
    a = m.partie(A)
    a.chant(boite, BRUME).echo(loin, 5, 80).nappe(mur, 47).basse(basse, 'R---------------')
    b = m.partie('F . | G/F . | Em . | Am . | Dm . | G . | C/E F | E .')
    b.chant(mur, 'o5 a8 >c8 | <b8 >d8 | <b8 g8 | a12 r4 | f8 a8 | b8 g8 | g8 a8 | g+12 r4', 0, 116).arpege(boite, '4---3---2---3---', 55, 10, 70)  # fmt: skip
    b.nappe(cordes, 48, force=74).basse(basse, 'R---------------')


def jardin():
    m = Morceau('jardin', 7, 12, salle=70)
    flute, haut, harpe = m.piste('flute', 84, 78), m.piste('hautbois', 68, 46), m.piste('harpe', 52, 30)
    cordes, basse, perc, cel = m.piste('cordes', 52), m.piste('contrebasse', 78), m.piste('batterie', 74, 64, 1), m.piste('celesta', 52, 96)  # fmt: skip
    A, B = 'D | A/C# | Bm | F#m | G | D/F# | E7 | A7', 'G | A | F#m | Bm | Em | A | D | A7'
    a1 = 'o5 f+4 a4 >d4 | c+8 <a4 | b4 a2b2 f+4 | a8 f+4 | g4 b4 >d4 | <a8 f+4 | g+4 b4 >e4 | <a4 b2>c+2 e4'
    b1 = 'o5 b4 >d4 g4 | e8 c+4 | c+4 <a4 f+4 | b4 >d4 f+4 | g4 f+2e2 <b4 | >c+4 e4 <a4 | a4 f+4 d4 | e4 g4 a4'
    valse = 'balai ....x...o... ; grosse o........... ; triangle ........i...'
    m.ici()
    for tour in range(2):
        a = m.partie(A)
        a.chant(flute, a1).plaque(harpe, '....x...x...', 52, dure=4).basse(basse, 'R-------....').batterie(perc, valse)
        if tour:
            a.double(haut).nappe(cordes, 50, force=70)
        b = m.partie(B)
        b.chant(haut if not tour else flute, b1).echo(cel, 4, 66, 1).arpege(harpe, '0-2-3-4-3-2-', 43, 6).nappe(cordes, 50).basse(basse, 'R-------5---').batterie(perc, valse)  # fmt: skip


def maison():
    m = Morceau('maison', 9, salle=55)
    piano, gui, basse = m.piste('piano', 78, 66), m.piste('guitare', 62, 36), m.piste('contrebasse', 66)
    cordes, flute = m.piste('cordes', 40), m.piste('flute', 52, 88)
    A = 'F . | C/E . | Bb . | C . | F/A . | Dm . | Bb . | C .'
    a1 = 'o5 a4 >c4 <a2g2 f4 | g8 e4 c4 | d4 f4 a+4 a2f2 | g12 r4 | a4 >c4 f4 e2c2 | d4 <a4 f8 | a+4 a2g2 f4 d4 | e4 g4 c8'
    B = 'Dm . | Am . | Bb . | F . | Gm . | F/A . | Bb C | F .'
    b1 = 'o5 f4 a4 >d6 c2 | c8 <a8 | a+4 a2f2 d4 f4 | a12 r4 | a+4 >d4 <a+4 g4 | a4 >c4 <a4 f4 | d4 f4 e4 g4 | f12 r4'
    m.ici()
    a = m.partie(A)
    a.chant(piano, a1).arpege(gui, '0-2-3-2-4-3-2-3-', 41, 8).basse(basse, 'R-------5-------')
    b = m.partie(B)
    b.chant(piano, b1).arpege(gui, '0-2-3-2-4-3-2-3-', 41, 8).nappe(cordes, 48).basse(basse, 'R-------5-------')
    a = m.partie(A)
    a.chant(piano, a1).chant(flute, a1, 1, 70).arpege(gui, '0-2-3-2-4-3-2-3-', 41, 8).nappe(cordes, 48).basse(basse, 'R-------5-------')  # fmt: skip


def halte():
    m = Morceau('halte', 8, salle=80)
    cel, marimba, flute = m.piste('celesta', 82, 72), m.piste('marimba', 60, 38), m.piste('flute', 64, 88)
    basse, cordes, perc = m.piste('basse', 66), m.piste('cordes', 46), m.piste('batterie', 59, 80)
    A = 'C . | Am . | F . | G . | Em . | Am . | Dm G | C .'
    a1 = 'o5 e4 g2>c2 <b4 g4 | a4 e4 c8 | f4 a2>c2 d4 c2<a2 | b8 g8 | >e4 d2<b2 g8 | a4 >c4 e8 | d2c2 <a4 b4 >d4 | c12 r4'
    m.ici()
    a = m.partie(A)
    a.chant(cel, a1).arpege(marimba, '0.2.1.2.3.2.1.2.', 48).basse(basse, 'R-------5-------')
    a = m.partie(A)
    a.chant(cel, a1).double(flute).arpege(marimba, '0.2.1.2.3.2.1.2.', 48).nappe(cordes, 50).basse(basse, 'R-----5-R---5---').batterie(perc, 'maracas o.i.o.i. ; triangle ........i.......')  # fmt: skip


def marche():
    m = Morceau('marche', 7, salle=40)
    clar, gui, cel = m.piste('clarinette', 80, 72), m.piste('guitare', 70, 34), m.piste('celesta', 48, 100)
    basse, perc = m.piste('contrebasse', 88), m.piste('batterie', 93, 60)
    A = 'Fmaj7 . | D7 . | Gm7 . | C7 . | Am7 . | D7 . | Gm7 C7 | Fmaj7 .'
    a1 = 'o5 a4 g2a2 r2>c4<a2 | f+6 a2 >c4 <a4 | a+6 a2 g2d2 f4 | e6 g2 a+8 | >c4 <g2>c2 r2e4c2 | c6 <a2 f+4 d4 | d4 f2a+2 a+4 g4 | a12 r4'  # fmt: skip
    bossa = 'grosse x..xx..xx..xx..x ; bois o..o..o...o..o.. ; maracas i.i.i.i. ; charley ....o.......o...'
    m.ici()
    for tour in range(2):
        a = m.partie(A)
        a.chant(clar, a1).plaque(gui, 'x..x..x...x..x..', 48, 4, dure=2).basse(basse, 'R-----5-5-----R-').batterie(perc, bossa, 84)  # fmt: skip
        if tour:
            a.double(cel, octave=1)


def ecole():
    m = Morceau('ecole', 7, salle=60)
    flute, mar, clar = m.piste('flute', 82, 72), m.piste('marimba', 70, 38), m.piste('clarinette', 62, 90)
    basson, perc = m.piste('basson', 74, 56), m.piste('batterie', 93)
    A = 'G . | D . | G . | D . | Em . | C . | G D | G .'
    a1 = 'o5 g4 b4 d4 g2a2 | f+4 a4 d8 | g2a2 b2>c2 d4 <b4 | a12 r4 | b4 e4 g4 b4 | >c4 <g4 e8 | >d4 <g2b2 a4 f+4 | g12 r4'
    B = 'C . | G/B . | Am . | D . | C . | G/B . | Am D | G .'
    b1 = 'o6 e4 c4 <g4 >c4 | d4 <b4 g8 | a4 >c4 e4 c4 | d12 r4 | e2d2 c4 <g4 >c4 | d2c2 <b4 g8 | a4 >c4 <a4 f+4 | g12 r4'
    ronde = 'grosse x.......x....... ; claire ....o.......o.oo ; tambourin i...o...i...o...'
    m.ici()
    a = m.partie(A)
    a.chant(flute, a1).plaque(mar, '..x...x...x...x.', 50, 2).basse(basson, 'R-..5-..R-..5-..', 31).batterie(perc, ronde, 80)
    b = m.partie(B)
    b.chant(clar, b1, -1, 110).chant(mar, b1, 0, 90).basse(basson, 'R-..5-..R-..5-..', 31).batterie(perc, ronde, 80)
    a = m.partie(A)
    a.chant(flute, a1).double(clar).plaque(mar, '..x...x...x...x.', 50, 2).basse(basson, 'R-..5-..R-..5-..', 31).batterie(perc, ronde, 86)  # fmt: skip


ROC = 'grosse x..x..x.x..x.... ; claire ....X.......X..o ; charley x.o.x.o.x.o.x.o.'
ROC2 = 'grosse x.x...x.x.x..... ; claire ....X..o....X.oo ; charley x.o.x.o. ; ouvert ..............o.'


def combat():
    m = Morceau('battle', 5, salle=30, se_reprend=0)
    lead, cuivre, clav = m.piste('dent', 66, 66), m.piste('cuivres', 84, 92), m.piste('clavecin', 70, 34)
    cordes, basse, perc = m.piste('tremolo', 44), m.piste('synthe', 84), m.piste('batterie', 108)
    A = 'Am G | Am . | F . | Dm E | Am . | G Am | F E | Am .'
    a1 = 'o5 a2r2a2>c2 <b2a2 g2a2 | e4 a2b2 >c2<b2 a2g2 | f2r2f2a2 g2f2 e2f2 | d4 e2f2 g+4 b4 | a2r2a2>c2 e4 d2c2 | <b2g2 b2>d2 c4 <a4 | f2a2 >c2<a2 b2g+2 e2g+2 | a8 r8'  # fmt: skip
    B = 'F . | G . | Em . | Am . | Dm . | C/E . | F . | E .'
    b1 = 'o6 c4 <a2>c2 f4 e2c2 | d4 <b2>d2 g4 f2d2 | e6 d2 <b4 g4 | a4 >c4 e8 | f4 e2d2 a4 f4 | g4 e4 c4 e4 | f2e2 d2c2 <a4 >c4 | <b8 g+4 b4'  # fmt: skip
    i = m.partie('Am . | E .')
    i.arpege(clav, '4321432143214321', 57).batterie(perc, 'grosse x...x...x.x.x.x. ; claire ........o.o.xxXX ; cymbale X...............').basse(basse, 'R-R-R-R-')  # fmt: skip
    m.ici()
    a = m.partie(A)
    a.chant(lead, a1).arpege(clav, '0212021202120212', 57).basse(basse, 'R-R-8-R-R-R-8-R-').batterie(perc, ROC)
    a = m.partie(A)
    a.chant(lead, a1).double(cuivre).arpege(clav, '0212021202120212', 57).basse(basse, 'R-R-8-R-R-R-8-R-').batterie(perc, ROC2)  # fmt: skip
    b = m.partie(B)
    b.chant(cuivre, b1, 0, 110).nappe(cordes, 50).arpege(clav, '0232143202321432', 52).basse(basse, 'R-RRR-R-5-55R-R-').batterie(perc, ROC)  # fmt: skip
    b = m.partie(B)
    b.chant(lead, b1).double(cuivre).nappe(cordes, 50).basse(basse, 'R-RRR-R-5-55R-R-').batterie(perc, ROC2 + ' ; cymbale o' + '.' * 63)  # fmt: skip


def duel():
    m = Morceau('duel', 5, salle=30, se_reprend=0)
    lead, cuivre, cordes = m.piste('cuivres', 106, 60), m.piste('cor', 62, 94), m.piste('tremolo', 50)
    piano, basse, perc = m.piste('piano', 40, 34), m.piste('basse', 90), m.piste('batterie', 111)
    A = 'Dm . | Bb . | C . | A . | Dm . | Gm . | Bb C | Dm A'
    a1 = 'o5 !d2d2 f2a2 >d4 c2<a2 | a+4 f2a+2 >d8 | c2c2 <g2>c2 e4 d2c2 | c+4 <a4 e4 a4 | >d4 <a2>d2 f4 e2d2 | d4 <a+4 g4 a+4 | >d4 <a+4 >c4 <g4 | a4 >d4 <a4 >c+4'  # fmt: skip
    B = 'F . | C . | Gm . | Dm . | Bb . | F/A . | Gm . | A .'
    b1 = 'o5 a6 >c2 f4 c4 | e6 d2 c4 <g4 | a+4 >d4 g4 f2d2 | f8 d8 | d4 c2<a+2 f4 a+4 | >c6 <a2 f8 | g4 a+2>d2 g4 d4 | e8 c+8'
    i = m.partie('Dm . | A .')
    i.arpege(piano, '0246024602460246', 45, 2).batterie(perc, 'taiko X.....x.X.x.x.xx ; cymbale X...............').basse(basse, 'R-R-R-R-R-R-RRRR')  # fmt: skip
    m.ici()
    a = m.partie(A)
    a.chant(lead, a1).arpege(piano, '0123212301232123', 50, 2).basse(basse, 'R-RRR-R-8-R-R-5-').batterie(perc, ROC)
    b = m.partie(B)
    b.chant(cuivre, b1, 0, 112).nappe(cordes, 50).arpege(piano, '0123212301232123', 50, 2).basse(basse, 'R-R-5-R-R-R-5-a-').batterie(perc, ROC2)  # fmt: skip
    a = m.partie(A)
    a.chant(lead, a1).double(cuivre).nappe(cordes, 50).basse(basse, 'R-RRR-R-8-R-R-5-').batterie(perc, ROC2)
    b = m.partie(B)
    b.chant(lead, b1).double(cuivre).nappe(cordes, 50).arpege(piano, '0123212301232123', 50, 2).basse(basse, 'R-RRR-RR5-55R-R-').batterie(perc, ROC2 + ' ; cymbale o' + '.' * 63)  # fmt: skip


def gardien():
    m = Morceau('gardien', 5, salle=45, se_reprend=0)
    lead, cor, cordes = m.piste('cuivres', 100, 56), m.piste('cor', 68, 90), m.piste('cordes', 62)
    clav, basse, perc, choeur = m.piste('clavecin', 64, 30), m.piste('basse', 90), m.piste('batterie', 113), m.piste('choeur', 50)  # fmt: skip
    A = 'Em . | C . | D . | B . | Em . | Am . | C D | Em .'
    a1 = 'o5 !e4 b2>e2 d2<b2 g2b2 | >c4 <g2>c2 e4 c4 | d4 <a2>d2 f+4 e2d2 | d+8 <b4 f+4 | >!e4 <b2>e2 g4 f+2e2 | e4 c4 <a8 | >c4 e4 d4 f+4 | e12 r4'  # fmt: skip
    B = 'G . | D . | Am . | Em . | C . | G/B . | Am . | B7 .'
    b1 = 'o5 d4 g2b2 >d4 <b4 | a4 f+2a2 >d8 | c4 <a2>c2 e4 d2c2 | <b12 r4 | g4 >c2e2 g4 e4 | d4 <b4 g4 b4 | a4 >c2e2 a4 e4 | f+8 d+4 <b4'  # fmt: skip
    i = m.partie('Em . | . . | C . | B .')
    i.arpege(clav, '0123456543210123', 40).nappe(choeur, 48).batterie(perc, 'taiko X.......x.....x. ; timbale ............o.oo ; cymbale X' + '.' * 31)  # fmt: skip
    i.basse(basse, 'R-------R-----R-')
    m.ici()
    a = m.partie(A)
    a.chant(lead, a1).arpege(clav, '0123432101234321', 52).nappe(cordes, 48, force=72).basse(basse, 'R-R-R-8-R-R-5-R-').batterie(perc, ROC)  # fmt: skip
    a = m.partie(A)
    a.chant(lead, a1).double(cor).nappe(choeur, 50).nappe(cordes, 48).basse(basse, 'R-R-R-8-R-R-5-R-').batterie(perc, ROC2 + ' ; taiko x.......x.......')  # fmt: skip
    b = m.partie(B)
    b.chant(cordes, b1, 0, 116).double(cor, octave=-1).nappe(cordes, 48, force=70).arpege(clav, '0123432101234321', 52).basse(basse, 'R-R-5-R-8-R-5-a-').batterie(perc, ROC)  # fmt: skip


def miroir():
    m = Morceau('boss', 5, salle=60, se_reprend=0)
    lead, clav, choeur = m.piste('dent', 66, 60), m.piste('clavecin', 70, 32), m.piste('choeur', 58)
    cor, basse, perc, tre = m.piste('cuivres', 84, 90), m.piste('synthe', 90), m.piste('batterie', 116), m.piste('tremolo', 50)  # fmt: skip
    A = 'Cm . | Ab . | Fm . | G . | Cm . | Db . | Fm G | Cm .'
    a1 = 'o5 !g4 >c2<g2 d+6 f2 | g+4 >c2d+2 c8 | <g+4 f2g+2 >c4 <g+2f2 | g8 b8 | >!c4 d+2c2 <g8 | g+4 f4 >c+8 | c4 <g+4 b4 g4 | >c12 r4'  # fmt: skip
    B = 'Ab . | Bb . | Gm . | Cm . | Ab . | Bb . | Db . | G .'
    b1 = 'o6 c4 <g+2>c2 d+4 c4 | d4 <a+2>d2 f8 | d4 <a+4 g4 a+4 | >c12 r4 | d+4 c2d+2 g+4 g2d+2 | f4 d4 <a+8 | >c+4 f4 g+4 f4 | g8 d4 <b4'  # fmt: skip
    i = m.partie('Cm . | Db . | Cm . | G .')
    i.arpege(clav, '0123432101234321', 48).nappe(tre, 48).batterie(perc, 'timbale X...o...x...o.oo ; cymbale X' + '.' * 31).basse(basse, 'R-------R-------')  # fmt: skip
    m.ici()
    a = m.partie(A)
    a.chant(lead, a1).arpege(clav, '0123432101234321', 60).basse(basse, 'R-RRR-R-R-RR8-5-').batterie(perc, ROC)
    a = m.partie(A)
    a.chant(lead, a1).double(cor).nappe(choeur, 48).arpege(clav, '4321012343210123', 60).basse(basse, 'R-RRR-R-R-RR8-5-').batterie(perc, ROC2)  # fmt: skip
    b = m.partie(B)
    b.chant(cor, b1, 0, 112).nappe(choeur, 48).nappe(tre, 50).basse(basse, 'R-R-8-R-R-R-8-R-').batterie(perc, 'grosse x...x...x...x... ; claire ....X.......X... ; charley o.o.o.o. ; taiko x.......x.......')  # fmt: skip


def champion():
    m = Morceau('champ', 6, salle=60, se_reprend=0)
    lead, cor, cordes = m.piste('cuivres', 112, 60), m.piste('cor', 66, 36), m.piste('cordes', 60)
    basse, perc, flute = m.piste('basse', 88), m.piste('batterie', 111), m.piste('flute', 70, 92)
    A = 'D . | G/D . | D . | A . | Bm . | G . | Em A | D .'
    a1 = 'o5 !d4 d2f+2 a6 a2 | b4 g4 d8 | f+4 a2>d2 f+4 d4 | c+4 e4 <a8 | b4 >d2<b2 f+4 b4 | >d4 <b4 g8 | g4 b4 a4 >c+4 | d12 r4'  # fmt: skip
    B = 'G . | A . | F#m . | Bm . | Em . | A . | D/F# G | A .'
    b1 = 'o5 b6 >d2 g4 d4 | c+6 e2 a4 e4 | c+4 <a4 f+4 a4 | b12 r4 | g4 b2>e2 g4 f+2e2 | e4 c+4 <a8 | >d4 <a4 b4 >d4 | c+8 e8'
    pas = 'grosse x...x...x...x.x. ; claire o.ooX.o.o.ooX.oo ; charley ..o...o. ; cymbale o' + '.' * 63
    m.ici()
    a = m.partie(A)
    a.chant(lead, a1).double(cor, octave=0).basse(basse, 'R---5---R-R-5---').batterie(perc, pas).nappe(cordes, 50, force=70)  # fmt: skip
    b = m.partie(B)
    b.chant(cordes, b1, 0, 116).chant(flute, b1, 1, 70).nappe(cor, 50, 2).basse(basse, 'R---5---8---5-a-').batterie(perc, pas, 88)  # fmt: skip
    a = m.partie(A)
    a.chant(lead, a1).chant(flute, a1, 1, 76).double(cor).nappe(cordes, 50).basse(basse, 'R-R-5-R-R-R-5-R-').batterie(perc, pas + ' ; timbale x.......x...o.o.')  # fmt: skip


def dernier():
    m = Morceau('dernier', 5, salle=110, se_reprend=0)
    choeur, lead, cordes = m.piste('choeur', 106), m.piste('cuivres', 100, 56), m.piste('cordes', 60)
    piano, basse, perc, cel = m.piste('piano', 42, 34), m.piste('basse', 88), m.piste('batterie', 116), m.piste('celesta', 46, 94)  # fmt: skip
    A = 'Am . | F . | C . | G . | Am . | F . | Dm . | E .'
    a1 = 'o5 a8 >c8 | <a4 f4 >c8 | <g4 e2g2 a6 g2 | b4 >d4 <g8 | >c4 <b2a2 e4 a4 | a4 >c4 f8 | <f4 d2f2 a4 g2f2 | e8 <b4 >g+4'
    i = m.partie('Am . | F . | Dm . | E .')
    i.nappe(choeur, 48).arpege(piano, '0246420202464202', 45, 3).batterie(perc, 'taiko X.........x..... ; cymbale X' + '.' * 63).basse(basse, 'R---------------')  # fmt: skip
    m.ici()
    a = m.partie(A)
    a.chant(choeur, a1, 0, 112).arpege(piano, '0123432101234321', 45, 2).basse(basse, 'R-RRR-R-5-55R-R-').batterie(perc, ROC)
    a = m.partie(A)
    a.chant(lead, a1).nappe(choeur, 48).nappe(cordes, 52).arpege(piano, '0123432101234321', 45, 2).basse(basse, 'R-RRR-R-5-55R-R-').batterie(perc, ROC2)  # fmt: skip
    b = m.partie(LUEUR_AC)  # et la Lueur répond
    b.chant(cel, LUEUR, 0, 110).nappe(cordes, 50).arpege(piano, '0-2-3-4-3-2-4-3-', 41, 5).basse(basse, 'R---5---').batterie(perc, 'timbale x.......o...o... ; charley i.i.i.i.')  # fmt: skip
    b = m.partie(LUEUR_AC)
    b.chant(lead, LUEUR).chant(choeur, LUEUR, 0, 100).double(cordes, octave=0).basse(basse, 'R-R-5-R-').batterie(perc, ROC2 + ' ; cymbale o' + '.' * 63)  # fmt: skip


def victoire():
    m = Morceau('win', 6, salle=70, se_reprend=0)
    lead, cor, cordes = m.piste('cuivres', 108, 60), m.piste('cor', 60, 90), m.piste('cordes', 56)
    basse, perc, cel, harpe = m.piste('basse', 78), m.piste('batterie', 108), m.piste('celesta', 72, 80), m.piste('harpe', 44, 36)  # fmt: skip
    a = m.partie('C . | F C/E | Dm7 G | C .')
    a.chant(lead, 'o5 !g2g2 g2>c2 <b2a2 g4 | a2b2 >c4 <g2e2 g4 | f2a2 g2f2 d4 b4 | >c12 r4').double(cor)
    a.basse(basse, 'R---5---').nappe(cordes, 50, force=70).batterie(perc, 'grosse x...x...x...x... ; claire ....x..o....x.oo ; cymbale X' + '.' * 63)  # fmt: skip
    m.ici()
    b = m.partie('F . | C/E . | Dm7 . | G . | F . | C/E . | Dm7 G | C .')
    b.chant(cel, 'o5 a4 >c4 <a4 f4 | g4 e4 c8 | d4 f4 a4 >c4 | <b8 g8 | a4 >c4 f4 e2c2 | <g4 >c4 e8 | d4 c2<a2 b4 >d4 | c12 r4')
    b.arpege(harpe, '0-2-3-4-3-2-4-3-', 41, 8).nappe(cordes, 48).basse(basse, 'R-------5-------').batterie(perc, 'maracas o.i.o.i.')  # fmt: skip


def tension():
    m = Morceau('tension', 6, salle=120, se_reprend=0)
    cor, tre, piano = m.piste('cuivres', 92, 50), m.piste('tremolo', 62), m.piste('piano', 48, 80)
    basse, perc, mur = m.piste('contrebasse', 90), m.piste('batterie', 108), m.piste('murmure', 34)
    m.ici()
    a = m.partie('Dm . | . . | Bb . | Edim . | Dm . | Gm . | Edim . | A .')
    a.chant(cor, 'o4 d8 f4 e4 | d12 r4 | a+8 a4 f4 | g8 a+4 g4 | a8 >d4 <a4 | a+8 g4 d4 | e4 g4 a+8 | a16', 0, 104).nappe(tre, 45)  # fmt: skip
    a.arpege(piano, '0...0...0.0.0...', 26).basse(basse, 'R-R-R-R-R-R-R-R-', 26, 80).batterie(perc, 'timbale x.....o.x.....oo')
    a = m.partie('Dm . | . . | Bb . | Edim . | Gm . | Edim . | A . | . .')
    a.nappe(tre, 50).nappe(mur, 45).arpege(piano, '3-2-1-2-3-4-3-2-', 50, 3).basse(basse, 'R-R-R-R-R-R-R-R-', 26, 90)
    a.batterie(perc, 'timbale X...o...x...o.oo ; cymbale o' + '.' * 63)


def tendresse():
    m = Morceau('tendre', 10, salle=130, se_reprend=0)
    piano, main, cordes = m.piste('piano', 82, 68), m.piste('piano', 54, 46), m.piste('cordes', 54)
    flute, basse = m.piste('flute', 58, 86), m.piste('contrebasse', 60)
    A = 'F C/E | Dm Am | Bb F/A | Gm7 C | F C/E | Dm Am | Bb C | F .'
    a1 = 'o5 a8 g4 c4 | f8 e8 | d4 a+4 a8 | g12 r4 | a4 >c4 <g8 | f4 a4 e8 | d4 f4 e4 g4 | f12 r4'
    m.ici()
    a = m.partie(A)
    a.chant(piano, a1).arpege(main, '0-2-3-2-', 41, 8).basse(basse, 'R-------')
    a = m.partie(A)
    a.chant(piano, a1).double(flute).arpege(main, '0-2-3-2-', 41, 8).nappe(cordes, 48).basse(basse, 'R-------')
    b = m.partie('Bb . | F/A . | Gm . | Dm . | Bb . | F/A . | Gm . | C .')
    b.chant(cordes, 'o6 d8 c4 <a+4 | a8 >c8 | <a+4 a4 g8 | a12 r4 | >d4 f4 d4 <a+4 | >c8 <a8 | a+4 g4 d4 g4 | g8 e8', 0, 104)
    b.arpege(main, '0-2-3-4-3-2-4-3-', 41, 8).nappe(cordes, 48, force=70).basse(basse, 'R-------5-------')


def eveil():
    m = Morceau('eveil', 6, salle=150, se_reprend=0)
    harpe, cel, cordes = m.piste('harpe', 54, 40), m.piste('celesta', 60, 90), m.piste('cordes', 92)
    choeur, cor, perc, basse = m.piste('choeur', 76), m.piste('cor', 72, 50), m.piste('batterie', 108), m.piste('contrebasse', 70)  # fmt: skip
    m.ici()
    a = m.partie('C . | D/C . | Eb . | F . | G . | Ab . | Bb . | Gsus4 G')
    a.arpege(harpe, '0123456776543210', 41, 6).nappe(cordes, 48).basse(basse, 'R---------------').arpege(cel, '4.5.6.7.6.5.4.3.', 48, 4, 74)  # fmt: skip
    a.chant(cor, 'o4 g12 g4 | a12 a4 | a+12 g4 | >c12 <a4 | b12 >d4 | d+12 c4 | f12 d4 | c8 <b8').batterie(perc, 'timbale o.......o...o.o.')  # fmt: skip
    b = m.partie(LUEUR_AC)
    b.chant(cordes, LUEUR, 0, 108).nappe(choeur, 48).arpege(harpe, '0123454301234543', 41, 6).double(cor, octave=-1).basse(basse, 'R---5---').batterie(perc, 'cymbale x' + '.' * 63)  # fmt: skip


def lanternes():
    m = Morceau('lanternes', 9, salle=170)
    piano, gui, flute = m.piste('piano', 80, 66), m.piste('guitare', 60, 32), m.piste('flute', 66, 88)
    cordes, mur, basse, cel = m.piste('cordes', 54), m.piste('murmure', 48), m.piste('contrebasse', 64), m.piste('celesta', 46, 104)  # fmt: skip
    A = NUIT
    a1 = 'o5 e8 a8 | a6 g2 f8 | g8 e8 | d12 r4 | e8 a8 | >c8 <a8 | b6 a2 g8 | g12 r4 | >c8 <g8 | a8 f8 | g6 f2 e8 | d8 g8 | e8 a8 | >c8 <a8 | b8 >d8 | <a16'  # fmt: skip
    m.ici()
    a = m.partie(A)
    a.chant(piano, a1).arpege(gui, '0-1-2-3-2-1-2-1-', 43, 10).basse(basse, 'R---------------').echo(cel, 6, 66, 1)
    a = m.partie(A)
    a.chant(flute, a1).chant(piano, a1, -1, 80).nappe(cordes, 48).nappe(mur, 45, 2, 80).arpege(gui, '0-1-2-3-2-1-2-1-', 43, 10)
    a.basse(basse, 'R-------5-------').echo(cel, 6, 66, 1)


NUIT = 'Am . | F . | C . | G . | Am . | F . | G . | C . | C . | F . | C/E . | G . | Am . | F . | G . | Am .'


def fin():
    m = Morceau('fin', 7, salle=100, se_reprend=0)
    piano, flute, cordes = m.piste('piano', 78, 70), m.piste('flute', 78, 84), m.piste('cordes', 74)
    cor, choeur, harpe = m.piste('cor', 58, 40), m.piste('choeur', 56), m.piste('harpe', 44, 32)
    basse, perc, cel, gui = m.piste('basse', 78), m.piste('batterie', 102), m.piste('celesta', 60, 96), m.piste('guitare', 62, 26)  # fmt: skip
    A = 'C . | Em . | F . | C . | C . | F . | G . | C .'
    a1 = 'o5 e4 g4 >c6 <b2 | b4 a2g2 e8 | c4 f4 a6 g2 | a4 g2f2 c8 | e4 g4 >c4 d2e2 | c4 <a4 f4 a2>c2 | <b4 g4 d4 g2b2 | >c12 <g4'  # fmt: skip
    B = 'F . | Em . | Dm . | G . | F . | Am . | Dm . | G .'
    b1 = 'o5 a4 a2b2 >c4 <b2a2 | g4 e4 b8 | a4 f2g2 a4 >c2<a2 | g12 e4 | f4 f2g2 a4 c4 | e4 a4 >c4 <b2a2 | a4 >c4 f4 e2d2 | d8 <b4 g4'  # fmt: skip
    doux = 'grosse x.....o.x....... ; balai ....x.......x..o ; charley o.i.o.i.'
    plein = 'grosse x.....x.x....... ; claire ....x.......x.oo ; charley o.i.o.i. ; cymbale o' + '.' * 127
    a = m.partie(A)
    a.chant(piano, a1).arpege(gui, '0-2-1-3-2-1-3-2-', 43, 8)
    m.ici()
    a = m.partie(A)
    a.chant(piano, a1).double(flute).arpege(gui, '0-2-1-3-2-1-3-2-', 43, 8).basse(basse, 'R-----5-R---5---').batterie(perc, doux).nappe(cordes, 48, force=66)  # fmt: skip
    b = m.partie(B)
    b.chant(flute, b1).nappe(cordes, 48).arpege(gui, '0-2-1-3-2-1-3-2-', 43, 8).basse(basse, 'R-----5-R---5-a-').batterie(perc, doux)  # fmt: skip
    c = m.partie(LUEUR_AC)
    c.chant(cor, LUEUR, 0, 108).chant(cordes, LUEUR, 0, 96).nappe(choeur, 48).arpege(harpe, '02132434', 41, 6).basse(basse, 'R---5---').batterie(perc, plein)  # fmt: skip
    d = m.partie(LUEUR_B_AC)
    d.chant(flute, LUEUR_B).double(piano).nappe(cordes, 48).arpege(harpe, '0-1-2-3-4-3-2-1-', 41, 8).basse(basse, 'R-------5-------').batterie(perc, doux)  # fmt: skip
    c = m.partie(LUEUR_AC)
    c.chant(cor, LUEUR, 0, 112).chant(flute, LUEUR, 1, 84).double(cordes, octave=0, force=90).nappe(choeur, 50).arpege(harpe, '02132434', 41, 6)  # fmt: skip
    c.basse(basse, 'R-R-5-R-').batterie(perc, plein + ' ; timbale x.......o...o.o.')
    a = m.partie(A)
    a.chant(cel, a1, 0, 90).nappe(cordes, 48, force=66).arpege(harpe, '0-1-2-3-4-3-2-1-', 41, 10).basse(basse, 'R---------------')  # fmt: skip


# De quoi donner la même force à tous les morceaux (128 : inchangé), mesuré sur ce que rend tools/ecoute.mjs.
VOLUMES = {'title': 93, 'town': 106, 'route': 96, 'bois': 118, 'port': 117, 'moulin': 106, 'franche': 93, 'cave': 95, 'digue': 93, 'soindre': 71, 'crete': 98, 'filon': 87, 'choeur': 111, 'tour': 161, 'phare': 86, 'encrier': 142, 'desert': 139, 'tentes': 89, 'palim': 128, 'marais': 141, 'englouti': 77, 'braises': 113, 'forge': 116, 'barques': 127, 'bibli': 114, 'blanc': 88, 'memoire': 67, 'jardin': 101, 'maison': 127, 'halte': 116, 'marche': 90, 'ecole': 122, 'battle': 159, 'duel': 129, 'gardien': 132, 'boss': 151, 'champ': 116, 'dernier': 122, 'win': 103, 'tension': 140, 'tendre': 116, 'eveil': 63, 'lanternes': 125, 'fin': 116}  # fmt: skip

# Quelle musique joue où. Un lieu absent d'ici garde celle de sa fiche (content.py, contenu2.py, villes.py, fin.py).
LIEUX = {
    'town': 'brumeval',
    'route': 'sentier',
    'bois': 'bois',
    'port': 'port',
    'moulin': 'moulin moulin_int',
    'franche': 'franche',
    'cave': 'grotte',
    'digue': 'digue',
    'soindre': 'soindre',
    'crete': 'crete',
    'filon': 'filon galerie',
    'choeur': 'choeur salle',
    'tour': 'tour1 tour2 tour3',
    'encrier': 'encrier',
    'desert': 'dunes',
    'tentes': 'oasis tente',
    'palim': 'palim',
    'marais': 'marais',
    'englouti': 'englouti1 englouti2',
    'braises': 'braises',
    'forge': 'forge forge_int',
    'barques': 'barques',
    'bibli': 'bibli1 bibli2 bibli3',
    'memoire': 'memoire',
    'jardin': 'jardin',
    'halte': 'halte',
    'marche': 'marche',
    'ecole': 'ecole',
    'maison': 'maison atelier tente2 ' + ' '.join(f'chaum{i}' for i in range(1, 17)),
}
MUSIQUE_DE = {carte: nom for nom, cartes in LIEUX.items() for carte in cartes.split()}

for morceau in (
    titre, brumeval, sentier, bois, port, moulin, franchecombe, grotte, digue, soindre, crete, filon, hautechoeur, tour,
    phare, encrier, dunes, tentes, palimpseste, marais, englouti, braises, forgecoeur, barques, bibliotheque, blanc,
    ville_avant, jardin, maison, halte, marche, ecole, combat, duel, gardien, miroir, champion, dernier, victoire,
    tension, tendresse, eveil, lanternes, fin,
):  # fmt: skip
    morceau()

if __name__ == '__main__':
    from partition import MORCEAUX

    tables(MORCEAUX, VOLUMES)
    for m in MORCEAUX.values():
        print(f'{m.nom:10} {m.fin // m.mesure:3} mesures {m.fin * m.tempo // 60:3} s, {len(m.notes)} notes', *m.verifie())
