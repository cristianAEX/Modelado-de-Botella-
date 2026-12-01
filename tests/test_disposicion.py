from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from aplicacion.disposicion_interfaz import disposicion_interfaz
from aplicacion.ajustar_imagen import ajustar_imagen
from aplicacion.boton_en_posicion import boton_en_posicion

class TestDisposicion(unittest.TestCase):
    def test_horizontal_vertical_botones_y_proporcion(self):
        for ancho,alto in ((720,660),(709,1536),(1536,709),(480,320)):
            d=disposicion_interfaz(ancho,alto)
            self.assertEqual(len(d['botones']),18)
            x,y,w,h=ajustar_imagen(320,240,d['vista'])
            self.assertLessEqual(abs(w-h*4/3),2)
            self.assertGreaterEqual(x,0)
            self.assertGreaterEqual(y,0)
            self.assertLessEqual(x+w,ancho)
            self.assertLessEqual(y+h,d['vista'][3])
            for boton in d['botones']:
                bx,by,bw,bh=boton['rect']
                self.assertTrue(0<=bx<bx+bw<=ancho and 0<=by<by+bh<=alto)
                self.assertEqual(boton_en_posicion(d,bx+bw/2,by+bh/2),boton['accion'])
