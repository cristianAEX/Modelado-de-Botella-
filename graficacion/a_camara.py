"""Función a_camara."""
from .mult_mat_vec import mult_mat_vec


def a_camara(puntos_mundo, V):
    return [mult_mat_vec(V, (x, y, z, 1.0))[:3] for x, y, z in puntos_mundo]
