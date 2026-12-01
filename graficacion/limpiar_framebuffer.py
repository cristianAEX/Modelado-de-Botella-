"""Operación del búfer: limpiar_framebuffer."""


def limpiar_framebuffer(self, color):
    self.datos[:] = bytes(color) * (self.ancho * self.alto)
    self.zbuf = [float("inf")] * (self.ancho * self.alto)
