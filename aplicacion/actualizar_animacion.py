"""Selecciona el cuadro por tiempo real; el ciclo dura 120/24 = 5 segundos."""
import math
from graficacion import config as cfg
from .angulos_animacion import angulos_animacion


def actualizar_animacion(estado, dt):
    if estado['auto']:
        t = (estado['tiempo_animacion'] + max(0.0, dt)) % cfg.ANIMACION_DURACION
        cuadro = math.floor(t*cfg.ANIMACION_FPS + 1e-9) % cfg.ANIMACION_CUADROS
        estado['tiempo_animacion'] = t
        estado['cuadro_animacion'] = cuadro
        estado['ang_x'], estado['ang_y'], estado['ang_z'] = angulos_animacion(cuadro, estado['ejes'])
    return estado
