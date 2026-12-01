"""Búfer RGB y de profundidad; cada método se implementa en su propio archivo."""
from .inicializar_framebuffer import inicializar_framebuffer
from .limpiar_framebuffer import limpiar_framebuffer
from .poner_pixel import poner_pixel
from .guardar_png import guardar_png


class Framebuffer:
    """Agrupa los datos y enlaza las operaciones independientes como métodos."""

    __init__ = inicializar_framebuffer
    limpiar = limpiar_framebuffer
    poner_pixel = poner_pixel
    guardar_png = guardar_png
