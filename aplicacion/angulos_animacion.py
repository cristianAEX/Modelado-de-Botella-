"""120 muestras de una vuelta completa en los ejes seleccionados; 120 equivale a 0."""
import math
from graficacion import config as cfg


def angulos_animacion(cuadro, ejes=(True,True,True)):
    fase = (cuadro % cfg.ANIMACION_CUADROS) / cfg.ANIMACION_CUADROS
    return tuple(math.tau*fase if activo else 0.0 for activo in ejes)
