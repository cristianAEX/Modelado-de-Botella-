"""Renormaliza la normal interpolada y evalúa la luz en el píxel visible."""
from .normalizar import normalizar
from .color_con_luz import color_con_luz


def iluminar_fragmento(atributos, material):
    return color_con_luz(material["base"], normalizar(atributos["normal"]),
                         atributos["mundo"], material["cfg"], material["camara"],
                         material["modo"])
