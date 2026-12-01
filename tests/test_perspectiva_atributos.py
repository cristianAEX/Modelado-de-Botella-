from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from graficacion.framebuffer import Framebuffer
from graficacion.rasterizar_triangulo import rasterizar_triangulo

class TestPerspectiva(unittest.TestCase):
    def test_color_corregido_por_w(self):
        fb=Framebuffer(3,3)
        fb.limpiar((0,0,0))
        atributos=[{'clip':(0,0,0,w)} for w in (1,2,4)]
        rasterizar_triangulo(fb,(0,0,0),(3,0,0),(0,3,0),
                             (255,0,0),(0,255,0),(0,0,255),atributos)
        # Centro del primer píxel: pesos 2/3,1/6,1/6; corregidos: 16/19,2/19,1/19.
        self.assertEqual(tuple(fb.datos[:3]),(214,26,13))
