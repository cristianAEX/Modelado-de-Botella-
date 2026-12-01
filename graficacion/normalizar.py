"""Función normalizar."""
from .longitud import longitud


def normalizar(v):
    n = longitud(v)
    if n == 0:
        return (0.0, 0.0, 0.0)
    return (v[0] / n, v[1] / n, v[2] / n)
