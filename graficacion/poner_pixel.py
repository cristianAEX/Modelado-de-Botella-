"""Operación del búfer: poner_pixel."""


def poner_pixel(self, x, y, color):
    if 0 <= x < self.ancho and 0 <= y < self.alto:
        i = (y * self.ancho + x) * 3
        self.datos[i:i + 3] = bytes(color)
