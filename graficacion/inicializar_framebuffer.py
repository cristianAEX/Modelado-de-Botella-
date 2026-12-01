"""Operación del búfer: inicializar_framebuffer."""


def inicializar_framebuffer(self, ancho, alto):
    self.ancho = ancho
    self.alto = alto
    self.datos = bytearray(ancho * alto * 3)
    self.zbuf = [float("inf")] * (ancho * alto)
