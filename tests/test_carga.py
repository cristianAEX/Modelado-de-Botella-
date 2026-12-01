import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from graficacion import config as cfg
from graficacion.cargar_obj import cargar_obj
from graficacion.framebuffer import Framebuffer
from graficacion.traslacion import traslacion
from graficacion.rotacion_y import rotacion_y
from graficacion.mult_mat_vec import mult_mat_vec
from graficacion.renderizar import renderizar

OBJ = os.path.join(os.path.dirname(__file__), "..", "assets", "botella.obj")


class TestObj(unittest.TestCase):
    def test_carga(self):
        m = cargar_obj(OBJ)
        self.assertGreater(len(m["vertices"]), 0)
        self.assertEqual(len(m["caras"]), len(m["grupos"]))
        self.assertEqual(set(m["grupos"]), {"Botella", "Tapa"})
        for i0, i1, i2 in m["caras"]:
            self.assertTrue(all(0 <= i < len(m["vertices"]) for i in (i0, i1, i2)))
