"""Phong: reflexión R = 2(N.L)N - L, seguida de ks * max(0, R.V)^brillo."""
from .punto import punto


def luz_especular_phong(normal, dir_luz, dir_vista, ks, brillo):
    nl = punto(normal, dir_luz)
    if nl <= 0:
        return 0.0
    reflejo = tuple(2 * nl * n - l for n, l in zip(normal, dir_luz))
    return ks * max(0.0, punto(reflejo, dir_vista)) ** brillo
