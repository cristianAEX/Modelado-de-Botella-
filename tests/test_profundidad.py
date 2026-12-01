from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from graficacion.framebuffer import Framebuffer
from graficacion.rasterizar_triangulo import rasterizar_triangulo

class TestProfundidad(unittest.TestCase):
    def test_superficie_cercana_gana_en_ambos_ordenes(self):
        for capas in (((.8,(0,0,255)),(.2,(255,0,0))),((.2,(255,0,0)),(.8,(0,0,255)))):
            fb=Framebuffer(4,4)
            fb.limpiar((0,0,0))
            for z,color in capas:
                rasterizar_triangulo(fb,(0,0,z),(4,0,z),(0,4,z),color,color,color)
            self.assertEqual(tuple(fb.datos[:3]),(255,0,0))
            self.assertAlmostEqual(fb.zbuf[0],.2)
