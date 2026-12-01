"""Triangula en abanico el polígono convexo producido por el recorte."""


def triangular_poligono(vertices):
    return [(vertices[0], vertices[i], vertices[i + 1]) for i in range(1, len(vertices) - 1)]
