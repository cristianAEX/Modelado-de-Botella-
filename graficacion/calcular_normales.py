"""Normal suave por vértice: promedio de las normales de las caras que lo comparten."""
from .restar import restar
from .cruz import cruz
from .sumar import sumar
from .normalizar import normalizar


def calcular_normales(vertices, caras):
    """Normal suave por vértice: promedio de las normales de las caras que lo comparten."""
    acum = [(0.0, 0.0, 0.0)] * len(vertices)
    for i0, i1, i2 in caras:
        n = cruz(restar(vertices[i1], vertices[i0]), restar(vertices[i2], vertices[i0]))
        for i in (i0, i1, i2):
            acum[i] = sumar(acum[i], n)
    return [normalizar(n) for n in acum]
