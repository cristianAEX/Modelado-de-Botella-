"""Aplica M a cada vértice (x, y, z, 1)."""
from .mult_mat_vec import mult_mat_vec


def a_mundo(vertices, M):
    """Aplica M a cada vértice (x, y, z, 1)."""
    return [mult_mat_vec(M, (x, y, z, 1.0))[:3] for x, y, z in vertices]
