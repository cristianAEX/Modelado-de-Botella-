"""Operación del búfer: guardar_png."""
import struct
import zlib
from .chunk_png import chunk_png


def guardar_png(self, ruta):
    """Escribe un PNG sin usar librerías externas (zlib + struct)."""
    filas = b"".join(b"\x00" + bytes(self.datos[y * self.ancho * 3:(y + 1) * self.ancho * 3])
                     for y in range(self.alto))


    png = (b"\x89PNG\r\n\x1a\n"
           + chunk_png(b"IHDR", struct.pack(">IIBBBBB", self.ancho, self.alto, 8, 2, 0, 0, 0))
           + chunk_png(b"IDAT", zlib.compress(filas, 9))
           + chunk_png(b"IEND", b""))
    with open(ruta, "wb") as f:
        f.write(png)
