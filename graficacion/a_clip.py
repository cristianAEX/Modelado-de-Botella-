"""Cámara -> coordenadas homogéneas de recorte, antes de dividir entre w."""
from .mult_mat_vec import mult_mat_vec


def a_clip(puntos_camara, P):
    return [mult_mat_vec(P, (*punto, 1.0)) for punto in puntos_camara]
