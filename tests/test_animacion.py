from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

import math
from aplicacion.angulos_animacion import angulos_animacion
from aplicacion.actualizar_animacion import actualizar_animacion
from aplicacion.estado_inicial import estado_inicial
from graficacion.cargar_obj import cargar_obj
from graficacion.framebuffer import Framebuffer
from graficacion.renderizar import renderizar

class TestAnimacion(unittest.TestCase):
    def test_120_cuadros_cinco_segundos_loop_y_pausa(self):
        self.assertEqual(angulos_animacion(0),angulos_animacion(120))
        self.assertNotEqual(angulos_animacion(119),angulos_animacion(0))
        for eje in range(3):
            self.assertAlmostEqual(angulos_animacion(30)[eje],math.pi/2)
        self.assertEqual(angulos_animacion(30,(False,True,False)),(0,math.pi/2,0))
        estado=estado_inicial('phong')
        for i in range(120):
            actualizar_animacion(estado,1/24)
        self.assertEqual(estado['cuadro_animacion'],0)
        self.assertEqual((estado['ang_x'],estado['ang_y'],estado['ang_z']),(0,0,0))
        estado['auto']=False
        tiempo=estado['tiempo_animacion']
        actualizar_animacion(estado,2)
        self.assertEqual(estado['tiempo_animacion'],tiempo)
        modelo=cargar_obj(Path(__file__).resolve().parents[1]/'assets/botella.obj')
        imagenes=[]
        for cuadro in (0,120):
            estado['ang_x'],estado['ang_y'],estado['ang_z']=angulos_animacion(cuadro)
            fb=Framebuffer(80,60)
            renderizar(modelo,estado,fb)
            imagenes.append(bytes(fb.datos))
        self.assertEqual(imagenes[0],imagenes[1])
