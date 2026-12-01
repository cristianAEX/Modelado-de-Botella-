"""Función rotacion_x."""
import math


def rotacion_x(ang):
    c, s = math.cos(ang), math.sin(ang)
    return [[1.0, 0.0, 0.0, 0.0],
            [0.0, c, -s, 0.0],
            [0.0, s, c, 0.0],
            [0.0, 0.0, 0.0, 1.0]]
