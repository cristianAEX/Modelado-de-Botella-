"""Devuelve (x, y, z) en píxeles por vértice, o None si queda detrás del plano cercano."""
from .mult_mat_vec import mult_mat_vec


def a_pantalla(puntos_camara, P, ancho, alto, cerca):
    """Devuelve (x, y, z) en píxeles por vértice, o None si queda detrás del plano cercano."""
    res = []
    for x, y, z in puntos_camara:
        cx, cy, cz, cw = mult_mat_vec(P, (x, y, z, 1.0))
        if cw <= cerca:
            res.append(None)
            continue
        nx, ny, nz = cx / cw, cy / cw, cz / cw          # división de perspectiva -> NDC [-1, 1]
        res.append(((nx + 1.0) * 0.5 * ancho,           # transformación de viewport
                    (1.0 - ny) * 0.5 * alto,            # el eje Y de pantalla crece hacia abajo
                    nz))
    return res
