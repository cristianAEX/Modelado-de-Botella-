"""Función longitud."""
import math
from .punto import punto


def longitud(v):
    return math.sqrt(punto(v, v))
