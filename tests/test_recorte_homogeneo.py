from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from graficacion.recortar_poligono import recortar_poligono, PLANOS
from graficacion.distancia_plano import distancia_plano
from graficacion.triangular_poligono import triangular_poligono

class TestRecorte(unittest.TestCase):
    def test_intersecciones_y_seis_planos(self):
        puntos=[(-.5,-.5,-2.,1.),(.5,-.5,0.,1.),(0.,.5,0.,1.)]
        vertices=[{'clip':p,'mundo':p[:3],'normal':(0.,0.,1.),'color':c}
                  for p,c in zip(puntos,[(255,0,0),(0,255,0),(0,0,255)])]
        recortado=recortar_poligono(vertices)
        self.assertEqual(len(recortado),4)
        self.assertEqual(len(triangular_poligono(recortado)),2)
        intersecciones=[v for v in recortado if abs(v['clip'][2]+1)<1e-9]
        self.assertEqual(len(intersecciones),2)
        self.assertEqual({v['clip'] for v in intersecciones},{(-.25,0.,-1.,1.),(0.,-.5,-1.,1.)})
        self.assertEqual(intersecciones[0]['color'],(127.5,0.,127.5))
        for v in recortado:
            self.assertTrue(all(distancia_plano(v['clip'],plano)>=-1e-9 for plano in PLANOS))
        for clip in [(0,0,2,1),(2,0,0,1),(-2,0,0,1),(0,2,0,1),(0,-2,0,1),(0,0,-2,1),(0,0,0,-1)]:
            fuera=[dict(v,clip=clip) for v in vertices]
            self.assertEqual(recortar_poligono(fuera),[])
