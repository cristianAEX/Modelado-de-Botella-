from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from graficacion.matriz_modelo import matriz_modelo
from graficacion.mult_mat_vec import mult_mat_vec

class TestPivote(unittest.TestCase):
    def test_centro_fijo_y_rotacion_z(self):
        p=(0,2,0)
        M=matriz_modelo(1,.4,.8,(0,0,0),1.2,p)
        resultado=mult_mat_vec(M,(*p,1))
        for a,b in zip(resultado,(*p,1)):
            self.assertAlmostEqual(a,b)
        M=matriz_modelo(1,0,0,(0,0,0),1.5707963267948966)
        x,y,z,w=mult_mat_vec(M,(1,0,0,1))
        self.assertAlmostEqual(x,0)
        self.assertAlmostEqual(y,1)
