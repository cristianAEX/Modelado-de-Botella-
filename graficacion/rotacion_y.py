"""Función rotacion_y."""
import math


def rotacion_y(ang):
    c, s = math.cos(ang), math.sin(ang)
    return [[c, 0.0, s, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [-s, 0.0, c, 0.0],
            [0.0, 0.0, 0.0, 1.0]]
