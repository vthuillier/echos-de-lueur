"""L'icône du jeu dans le menu de la 3DS : Claude dans sa lanterne, sur un ciel de nuit. 48 pixels de côté.

python3 tools/icone.py icone.png
"""

import sys

import creatures
import numpy as np
from pix import png

art = creatures.PEOPLE[0]()
image = np.asarray(art.render())
couleurs = np.array([tuple(c) for c in art.pal], np.uint8)
y = np.linspace(0, 1, 48)[:, None, None]
fond = np.broadcast_to((1 - y) * (24, 28, 72) + y * (92, 60, 120), (48, 48, 3)).astype(np.uint8).copy()
ys, xs = np.nonzero(image)
cy, cx = (ys.min() + ys.max()) // 2, (xs.min() + xs.max()) // 2
for v in range(48):
    for u in range(48):
        b, a = cy - 24 + v, cx - 24 + u
        if 0 <= b < 64 and 0 <= a < 64 and image[b, a]:
            fond[v, u] = couleurs[image[b, a]]
png(sys.argv[1], fond)
