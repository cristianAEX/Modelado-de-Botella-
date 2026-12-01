"""Función color_plano."""
from .color_con_luz import color_con_luz


def color_plano(color_base, normal_cara, centro, cfg, pos_camara):
    return color_con_luz(color_base, normal_cara, centro, cfg, pos_camara)
