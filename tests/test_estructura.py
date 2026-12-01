"""Comprueba el requisito de una función por archivo, incluidos métodos y auxiliares."""
import ast
from pathlib import Path
import unittest


class TestEstructura(unittest.TestCase):
    def test_una_funcion_por_archivo(self):
        raiz = Path(__file__).resolve().parents[1]
        archivos = [raiz / "main.py"]
        for carpeta in ("graficacion", "aplicacion", "herramientas", "tests"):
            archivos.extend((raiz / carpeta).rglob("*.py"))
        for archivo in archivos:
            with self.subTest(archivo=str(archivo.relative_to(raiz))):
                arbol = ast.parse(archivo.read_text(encoding="utf-8"))
                funciones = [n for n in ast.walk(arbol)
                             if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda))]
                self.assertLessEqual(len(funciones), 1,
                                     "Cada función debe definirse en un archivo independiente")
