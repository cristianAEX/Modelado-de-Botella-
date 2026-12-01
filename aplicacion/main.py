"""Procesa los argumentos y elige entre captura PNG y ventana interactiva."""
import argparse
import math
import os
from graficacion import config as cfg
from graficacion.cargar_obj import cargar_obj
from graficacion.framebuffer import Framebuffer
from graficacion.renderizar import renderizar
from .bucle_interactivo import bucle_interactivo
from .estado_inicial import estado_inicial

RUTA_DEFECTO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "botella.obj")


def main():
    ap = argparse.ArgumentParser(description="Render 3D de una botella (pipeline propio)")
    ap.add_argument("--obj", default=RUTA_DEFECTO, help="archivo .obj a cargar")
    ap.add_argument("--modo", choices=cfg.MODOS, default="gouraud")
    ap.add_argument("--ancho", type=int, default=320, help="ancho del render en píxeles")
    ap.add_argument("--alto", type=int, default=240, help="alto del render en píxeles")
    ap.add_argument("--zoom", type=int, default=2, help="factor de ampliación de la ventana")
    ap.add_argument("--guardar", metavar="PNG", help="renderiza un cuadro a PNG sin abrir ventana")
    ap.add_argument("--angulo", type=float, default=30.0, help="giro en Y (grados) para --guardar")
    ap.add_argument("--inclinacion", type=float, default=10.0, help="giro en X (grados) para --guardar")
    args = ap.parse_args()

    modelo = cargar_obj(args.obj)
    if args.guardar:
        est = estado_inicial(args.modo)
        est["ang_y"] = math.radians(args.angulo)
        est["ang_x"] = math.radians(args.inclinacion)
        fb = Framebuffer(args.ancho, args.alto)
        renderizar(modelo, est, fb)
        fb.guardar_png(args.guardar)
        print("Guardado", args.guardar)
    else:
        bucle_interactivo(modelo, args)
