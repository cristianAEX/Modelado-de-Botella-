from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from graficacion.a_clip import a_clip
from graficacion.clip_a_ndc import clip_a_ndc
from graficacion.ndc_a_pantalla import ndc_a_pantalla
from graficacion.matriz_proyeccion import matriz_proyeccion

class TestEtapas(unittest.TestCase):
    def test_camara_clip_ndc_pantalla(self):
        clip=a_clip([(0,0,-5)],matriz_proyeccion(45,4/3,.5,50))[0]
        self.assertEqual(clip[3],5)
        ndc=clip_a_ndc(clip)
        self.assertEqual(ndc[:2],(0,0))
        self.assertAlmostEqual(ndc[2],9/11)
        pantalla=ndc_a_pantalla(ndc,320,240)
        self.assertEqual(pantalla[:2],(160,120))
        self.assertIsNone(clip_a_ndc((0,0,0,0)))
