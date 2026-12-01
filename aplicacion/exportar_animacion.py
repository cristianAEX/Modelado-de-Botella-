"""Exporta los 120 cuadros y un manifiesto a 24 fps, con loop de cinco segundos."""
import json
from pathlib import Path
from graficacion import config as cfg
from graficacion.framebuffer import Framebuffer
from graficacion.renderizar import renderizar
from .estado_inicial import estado_inicial
from .angulos_animacion import angulos_animacion


def exportar_animacion(modelo, carpeta, ancho, alto, modo, ejes=(True,True,True), iluminacion=True):
    salida = Path(carpeta)
    salida.mkdir(parents=True, exist_ok=True)
    est = estado_inicial(modo)
    est['auto'] = False
    est['iluminacion'] = iluminacion
    fb = Framebuffer(ancho, alto)
    cuadros = []
    for numero in range(cfg.ANIMACION_CUADROS):
        est['ang_x'], est['ang_y'], est['ang_z'] = angulos_animacion(numero, ejes)
        nombre = f'cuadro_{numero:03d}.png'
        renderizar(modelo, est, fb)
        fb.guardar_png(salida/nombre)
        cuadros.append({'archivo':nombre, 'cuadro':numero, 'segundos':numero/cfg.ANIMACION_FPS,
                        'angulos':[est['ang_x'],est['ang_y'],est['ang_z']]})
    manifiesto = {'fps':cfg.ANIMACION_FPS,'total_cuadros':cfg.ANIMACION_CUADROS,
                  'duracion_segundos':cfg.ANIMACION_DURACION,'loop':True,'ejes':list(ejes),
                  'ancho':ancho,'alto':alto,'modo':modo,'iluminacion':iluminacion,'cuadros':cuadros}
    (salida/'animacion.json').write_text(json.dumps(manifiesto,indent=2),encoding='utf-8')
    return manifiesto
