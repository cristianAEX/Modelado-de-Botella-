"""Proyección en perspectiva (el w resultante es -z de la cámara)."""
import math


def matriz_proyeccion(fov_grados, aspecto, cerca, lejos):
    """Proyección en perspectiva (el w resultante es -z de la cámara)."""
    f = 1.0 / math.tan(math.radians(fov_grados) / 2.0)
    return [[f / aspecto, 0.0, 0.0, 0.0],
            [0.0, f, 0.0, 0.0],
            [0.0, 0.0, (lejos + cerca) / (cerca - lejos), 2.0 * lejos * cerca / (cerca - lejos)],
            [0.0, 0.0, -1.0, 0.0]]
