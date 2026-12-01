from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

from aplicacion.estado_inicial import estado_inicial
from aplicacion.aplicar_accion import aplicar_accion
from aplicacion.rotar_arrastre import rotar_arrastre

class TestAcciones(unittest.TestCase):
    def test_interruptores_movimiento_y_reinicio(self):
        e=estado_inicial('gouraud')
        aplicar_accion(e,'luz')
        self.assertFalse(e['iluminacion'])
        aplicar_accion(e,'animar')
        self.assertFalse(e['auto'])
        aplicar_accion(e,'modo:phong')
        self.assertEqual(e['modo'],'phong')
        aplicar_accion(e,'eje:2')
        self.assertFalse(e['ejes'][2])
        aplicar_accion(e,'derecha')
        aplicar_accion(e,'arriba')
        aplicar_accion(e,'acercar')
        self.assertEqual(e['pos'],[.25,.25,.3])
        rotar_arrastre(e,10,-20)
        self.assertEqual((e['ang_x'],e['ang_y']),(-.2,.1))
        e=aplicar_accion(e,'reiniciar')
        self.assertEqual(e['pos'],[0,0,0])
        self.assertTrue(e['auto'] and e['iluminacion'])
        self.assertEqual(e['modo'],'phong')
