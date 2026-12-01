"""Interpola posición de recorte, posición mundial, normal y color en una arista."""


def interpolar_vertice(a, b, t):
    return {clave: tuple(x + t * (y - x) for x, y in zip(a[clave], b[clave]))
            for clave in ("clip", "mundo", "normal", "color")}
