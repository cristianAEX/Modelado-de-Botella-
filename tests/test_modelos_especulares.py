from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

import math
from types import SimpleNamespace
from graficacion.luz_especular import luz_especular
from graficacion.luz_especular_phong import luz_especular_phong
from graficacion.iluminar_fragmento import iluminar_fragmento

class TestEspecular(unittest.TestCase):
    def test_phong_blinn_y_normal_interpolada(self):
        n=(0,0,1)
        l=(math.sqrt(.5),0,math.sqrt(.5))
        v=(0,0,1)
        self.assertAlmostEqual(luz_especular_phong(n,l,v,1,4),.25)
        self.assertAlmostEqual(luz_especular(n,l,v,1,4),(math.cos(math.pi/8))**4)
        self.assertEqual(luz_especular(n,(0,0,-1),v,1,4),0)
        cfg=SimpleNamespace(KA=0,KD=0,KS=1,BRILLO=4,DIR_LUZ=l)
        fragmento={'normal':(0,0,2),'mundo':(0,0,0)}
        material={'base':(0,0,0),'cfg':cfg,'camara':(0,0,5),'modo':'phong'}
        self.assertEqual(iluminar_fragmento(fragmento,material),(63,63,63))
        material['modo']='blinn-phong'
        self.assertEqual(iluminar_fragmento(fragmento,material),(185,185,185))
