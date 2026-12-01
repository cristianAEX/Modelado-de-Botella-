"""Evalúa el semiespacio de un plano homogéneo; dentro si el resultado es >= 0."""


def distancia_plano(clip, plano):
    return sum(c * p for c, p in zip(clip, plano))
