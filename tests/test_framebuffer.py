"""Verifica que los métodos separados conserven los píxeles y produzcan un PNG válido."""
from pathlib import Path
import struct
import sys
import tempfile
import unittest
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from graficacion.framebuffer import Framebuffer


class TestFramebuffer(unittest.TestCase):
    def test_pixeles_y_png(self):
        fb = Framebuffer(2, 2)
        fb.limpiar((10, 20, 30))
        fb.poner_pixel(1, 0, (200, 100, 50))
        fb.poner_pixel(-1, 0, (255, 255, 255))
        esperado = bytes((10, 20, 30, 200, 100, 50, 10, 20, 30, 10, 20, 30))
        self.assertEqual(bytes(fb.datos), esperado)
        self.assertTrue(all(z == float("inf") for z in fb.zbuf))
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "imagen.png"
            fb.guardar_png(ruta)
            png = ruta.read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        pos, comprimido, tipos = 8, bytearray(), []
        while pos < len(png):
            largo = struct.unpack_from(">I", png, pos)[0]
            tipo = png[pos + 4:pos + 8]
            datos = png[pos + 8:pos + 8 + largo]
            crc = struct.unpack_from(">I", png, pos + 8 + largo)[0]
            self.assertEqual(crc, zlib.crc32(tipo + datos) & 0xFFFFFFFF)
            tipos.append(tipo)
            if tipo == b"IHDR":
                self.assertEqual(struct.unpack(">IIBBBBB", datos), (2, 2, 8, 2, 0, 0, 0))
            elif tipo == b"IDAT":
                comprimido.extend(datos)
            pos += 12 + largo
        self.assertEqual(tipos, [b"IHDR", b"IDAT", b"IEND"])
        self.assertEqual(zlib.decompress(comprimido), b"\x00" + esperado[:6] + b"\x00" + esperado[6:])
