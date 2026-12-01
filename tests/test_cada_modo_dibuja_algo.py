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


class TestRender(unittest.TestCase):
    def test_cada_modo_dibuja_algo(self):
        m = cargar_obj(OBJ)
        for modo in cfg.MODOS:
            fb = Framebuffer(120, 90)
            est = {"modo": modo, "esc": 1.0, "ang_x": 0.0, "ang_y": 0.5, "pos": [0.0, 0.0, 0.0]}
            renderizar(m, est, fb)
            fondo = bytes(cfg.COLOR_FONDO) * (fb.ancho * fb.alto)
            self.assertNotEqual(bytes(fb.datos), fondo, modo)
