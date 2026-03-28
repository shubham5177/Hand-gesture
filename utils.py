import numpy as np
from math import hypot

def findDistance(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return hypot(x2 - x1, y2 - y1)

def mapVolume(length, minVol, maxVol):
    return np.interp(length, [30, 200], [minVol, maxVol])

def mapBar(length):
    return np.interp(length, [30, 200], [400, 150])

def mapPercent(length):
    return np.interp(length, [30, 200], [0, 100])