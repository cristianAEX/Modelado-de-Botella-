"""Brillo especular (Blinn-Phong) usando el vector medio entre luz y vista."""
from .punto import punto
from .sumar import sumar
from .normalizar import normalizar


def luz_especular(normal, dir_luz, dir_vista, ks, brillo):
    if punto(normal, dir_luz) <= 0:
        return 0.0
    medio = normalizar(sumar(dir_luz, dir_vista))
    return ks * max(0.0, punto(normal, medio)) ** brillo
