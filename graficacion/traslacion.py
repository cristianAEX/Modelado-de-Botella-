"""Función traslacion."""
from .identidad import identidad


def traslacion(tx, ty, tz):
    m = identidad()
    m[0][3], m[1][3], m[2][3] = tx, ty, tz
    return m
