"""Función rotacion_z."""
import math


def rotacion_z(ang):
    c, s = math.cos(ang), math.sin(ang)
    return [[c, -s, 0.0, 0.0],
            [s, c, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0]]
