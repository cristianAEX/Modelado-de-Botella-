"""M = T * Ry * Rx * S  (primero escala, luego rota, al final traslada)."""
from .multiplicar import multiplicar
from .traslacion import traslacion
from .escala import escala
from .rotacion_x import rotacion_x
from .rotacion_y import rotacion_y


def matriz_modelo(esc, ang_x, ang_y, pos):
    """M = T * Ry * Rx * S  (primero escala, luego rota, al final traslada)."""
    S = escala(esc, esc, esc)
    R = multiplicar(rotacion_y(ang_y), rotacion_x(ang_x))
    T = traslacion(*pos)
    return multiplicar(T, multiplicar(R, S))
