from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

import tempfile
import json
from aplicacion.exportar_animacion import exportar_animacion
from graficacion.cargar_obj import cargar_obj

class TestExportacion(unittest.TestCase):
    def test_secuencia_completa_y_manifiesto(self):
        modelo=cargar_obj(Path(__file__).resolve().parents[1]/'assets/botella.obj')
        with tempfile.TemporaryDirectory() as carpeta:
            exportar_animacion(modelo,carpeta,32,24,'ambiental')
            salida=Path(carpeta)
            m=json.loads((salida/'animacion.json').read_text())
            self.assertEqual((m['total_cuadros'],m['fps'],m['duracion_segundos']),(120,24,5))
            self.assertTrue(m['loop'])
            self.assertEqual(m['ejes'],[True,True,True])
            self.assertEqual(len(list(salida.glob('cuadro_*.png'))),120)
            self.assertEqual([c['cuadro'] for c in m['cuadros']],list(range(120)))
            self.assertAlmostEqual(m['cuadros'][-1]['segundos'],119/24)
            self.assertTrue((salida/'cuadro_119.png').read_bytes().startswith(b'\x89PNG'))
