"""Viewport: coordenadas normalizadas -> píxeles y profundidad."""


def ndc_a_pantalla(ndc, ancho, alto):
    x, y, z = ndc
    return (x + 1.0) * ancho * 0.5, (1.0 - y) * alto * 0.5, z
