"""Función escala."""
from .identidad import identidad


def escala(sx, sy, sz):
    m = identidad()
    m[0][0], m[1][1], m[2][2] = sx, sy, sz
    return m
