from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from graficacion import config as cfg
from graficacion.cargar_obj import cargar_obj
from graficacion.framebuffer import Framebuffer
from graficacion.renderizar import renderizar
from aplicacion.estado_inicial import estado_inicial

class TestSombreados(unittest.TestCase):
    def test_seis_modos_y_luz_desactivada(self):
        modelo=cargar_obj(Path(__file__).resolve().parents[1]/'assets/botella.obj')
        imagenes={}
        apagadas=[]
        for modo in cfg.MODOS:
            est=estado_inicial(modo)
            est['ang_y']=.3
            fb=Framebuffer(96,72)
            renderizar(modelo,est,fb)
            imagenes[modo]=bytes(fb.datos)
            if modo!='alambre':
                est['iluminacion']=False
                renderizar(modelo,est,fb)
                apagadas.append(bytes(fb.datos))
        self.assertNotEqual(imagenes['phong'],imagenes['gouraud'])
        self.assertNotEqual(imagenes['blinn-phong'],imagenes['gouraud'])
        self.assertNotEqual(imagenes['phong'],imagenes['blinn-phong'])
        self.assertTrue(all(imagen==apagadas[0] for imagen in apagadas))
