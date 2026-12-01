"""Sutherland-Hodgman en clip space: -w <= x,y,z <= w, antes de dividir."""
from .distancia_plano import distancia_plano
from .interpolar_vertice import interpolar_vertice

PLANOS = ((1, 0, 0, 1), (-1, 0, 0, 1), (0, 1, 0, 1),
          (0, -1, 0, 1), (0, 0, 1, 1), (0, 0, -1, 1))


def recortar_poligono(vertices):
    poligono = list(vertices)
    for plano in PLANOS:
        if not poligono:
            break
        salida = []
        anterior = poligono[-1]
        da = distancia_plano(anterior["clip"], plano)
        for actual in poligono:
            db = distancia_plano(actual["clip"], plano)
            if (da >= 0) != (db >= 0):
                salida.append(interpolar_vertice(anterior, actual, da / (da - db)))
            if db >= 0:
                salida.append(actual)
            anterior, da = actual, db
        poligono = salida
    return poligono
