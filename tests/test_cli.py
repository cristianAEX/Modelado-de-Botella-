"""Comprueba la ruta del modelo por defecto al ejecutar desde otra carpeta."""
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest


class TestCli(unittest.TestCase):
    def test_captura_desde_otra_carpeta(self):
        entrada = Path(__file__).resolve().parents[1] / "main.py"
        with tempfile.TemporaryDirectory() as carpeta:
            resultado = subprocess.run(
                [sys.executable, str(entrada), "--guardar", "foto.png", "--modo", "gouraud",
                 "--ancho", "96", "--alto", "72"],
                cwd=carpeta, capture_output=True, text=True, timeout=20)
            self.assertEqual(resultado.returncode, 0, resultado.stderr)
            png = (Path(carpeta) / "foto.png").read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack_from(">II", png, 16), (96, 72))
