"""Matriz de modelo con tres giros, escala uniforme y pivote configurable."""
from .multiplicar import multiplicar
from .traslacion import traslacion
from .escala import escala
from .rotacion_x import rotacion_x
from .rotacion_y import rotacion_y
from .rotacion_z import rotacion_z


def matriz_modelo(esc, ang_x, ang_y, pos, ang_z=0.0, pivote=(0.0, 0.0, 0.0)):
    """M = T(pos) T(pivote) Rz Ry Rx S T(-pivote); conserva el origen del OBJ."""
    S = escala(esc, esc, esc)
    R = multiplicar(rotacion_z(ang_z), multiplicar(rotacion_y(ang_y), rotacion_x(ang_x)))
    T = traslacion(*pos)
    local = multiplicar(multiplicar(R, S), traslacion(*(-v for v in pivote)))
    return multiplicar(T, multiplicar(traslacion(*pivote), local))
