"""Écrit tous les Échos dans build/echos.bin, puis en fait une planche avec tools/apercu.c."""

import time

import bestiaire
import creatures
from echos3d import echo
from ecrit3d import ecrit

t = time.time()
volumes = [echo(f()) for f in creatures.SPECIES + bestiaire.ARTS]
n = ecrit('build/echos.bin', volumes)
print(len(volumes), 'Échos', n // 1024, 'Ko', round(time.time() - t, 1), 's, sommets au plus', max(v.nb for v in volumes))
