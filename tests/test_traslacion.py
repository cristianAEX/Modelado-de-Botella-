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


class TestMatrices(unittest.TestCase):
    def test_traslacion(self):
        self.assertEqual(mult_mat_vec(traslacion(1, 2, 3), (0, 0, 0, 1))[:3], (1, 2, 3))
