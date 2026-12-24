import sys,time; sys.path.insert(0,'tools')
import numpy as np, creatures as K, bestiaire
from echos3d import echo; from ecrit3d import ecrit
t=time.time(); V=[echo(f()) for f in (K.SPECIES+bestiaire.ARTS)]
n=ecrit('build/echos.bin',V); print(len(V),n//1024,'Ko',round(time.time()-t,1),'s sommets',np.mean([v.nb for v in V]),max(v.nb for v in V),'tri',np.mean([sum(len(f) for f in v.f) for v in V]))
