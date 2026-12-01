"""Argumentos para ventana, captura o exportación de 120 cuadros."""
import argparse
import math
from pathlib import Path
from graficacion import config as cfg
from graficacion.cargar_obj import cargar_obj
from graficacion.framebuffer import Framebuffer
from graficacion.renderizar import renderizar
from .bucle_interactivo import bucle_interactivo
from .estado_inicial import estado_inicial
from .angulos_animacion import angulos_animacion
from .exportar_animacion import exportar_animacion

RUTA_DEFECTO = Path(__file__).resolve().parents[1]/'assets'/'botella.obj'


def main():
    ap = argparse.ArgumentParser(description='Botella: pipeline manual y sombreado por píxel')
    ap.add_argument('--obj',default=str(RUTA_DEFECTO))
    ap.add_argument('--modo',choices=cfg.MODOS,default='gouraud')
    ap.add_argument('--ancho',type=int,default=320)
    ap.add_argument('--alto',type=int,default=240)
    ap.add_argument('--zoom',type=int,default=2)
    salida = ap.add_mutually_exclusive_group()
    salida.add_argument('--guardar',metavar='PNG')
    salida.add_argument('--exportar-animacion',metavar='CARPETA')
    ap.add_argument('--angulo',type=float,default=30.0,help='Giro Y en grados para captura')
    ap.add_argument('--inclinacion',type=float,default=10.0,help='Giro X en grados para captura')
    ap.add_argument('--giro-z',type=float,default=0.0,help='Giro Z en grados para captura')
    ap.add_argument('--cuadro',type=int,help='Muestra de animación; 120 equivale exactamente a 0')
    ap.add_argument('--ejes',choices=('x','y','z','xy','xz','yz','xyz'),default='xyz')
    ap.add_argument('--sin-iluminacion',action='store_true')
    args = ap.parse_args()
    if min(args.ancho,args.alto,args.zoom) <= 0:
        ap.error('ancho, alto y zoom deben ser positivos')
    modelo = cargar_obj(args.obj)
    ejes = tuple(e in args.ejes for e in 'xyz')
    if args.exportar_animacion:
        exportar_animacion(modelo,args.exportar_animacion,args.ancho,args.alto,args.modo,ejes,
                           not args.sin_iluminacion)
        print('Exportados 120 cuadros: 24 fps, 5 segundos, loop; carpeta',args.exportar_animacion)
    elif args.guardar:
        est = estado_inicial(args.modo)
        est['iluminacion'] = not args.sin_iluminacion
        angulos = (angulos_animacion(args.cuadro,ejes) if args.cuadro is not None else
                   tuple(math.radians(a) for a in (args.inclinacion,args.angulo,args.giro_z)))
        est['ang_x'],est['ang_y'],est['ang_z'] = angulos
        fb = Framebuffer(args.ancho,args.alto)
        renderizar(modelo,est,fb)
        fb.guardar_png(args.guardar)
        print('Guardado',args.guardar)
    else:
        bucle_interactivo(modelo,args)
