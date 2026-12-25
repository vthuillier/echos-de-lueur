"""Les quelques notes que joue la bannière du jeu dans le menu de la 3DS.

python3 tools/carillon.py carillon.wav
"""

import sys
import wave

import numpy as np

CADENCE = 32000
son = np.zeros(int(CADENCE * 2.6))
for debut, note in ((0, 69), (0.16, 73), (0.32, 76), (0.48, 81), (0.8, 78), (0.96, 85)):
    t = np.arange(len(son) - int(debut * CADENCE)) / CADENCE
    f = 440 * 2 ** ((note - 69) / 12)
    timbre = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(8 * np.pi * f * t)
    son[-len(t) :] += timbre * np.exp(-t * 3.2) * np.minimum(t * 200, 1)
son *= np.minimum(np.arange(len(son))[::-1] / 6000, 1) * 0.5 / abs(son).max()
with wave.open(sys.argv[1], "wb") as f:
    f.setnchannels(2)
    f.setsampwidth(2)
    f.setframerate(CADENCE)
    f.writeframes(np.repeat((son * 32767).astype("<i2"), 2).tobytes())
