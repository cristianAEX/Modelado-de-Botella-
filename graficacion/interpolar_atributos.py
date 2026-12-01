"""Interpola posición y normal con pesos previamente corregidos por perspectiva."""


def interpolar_atributos(vertices, pesos):
    return {clave: tuple(sum(pesos[i] * vertices[i][clave][j] for i in range(3))
                         for j in range(3)) for clave in ("mundo", "normal")}
