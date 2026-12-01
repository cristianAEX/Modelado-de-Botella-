"""Transforma con w = 0 y renormaliza; admite rotación y escala uniforme positiva."""
from .mult_mat_vec import mult_mat_vec
from .normalizar import normalizar


def normales_a_mundo(normales, M):
    """Transforma con w = 0 y renormaliza; admite rotación y escala uniforme positiva."""
    return [normalizar(mult_mat_vec(M, (x, y, z, 0.0))[:3]) for x, y, z in normales]
