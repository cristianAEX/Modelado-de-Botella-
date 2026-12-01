"""Importaciones de compatibilidad; las funciones se definen en módulos individuales."""
from .identidad import identidad
from .multiplicar import multiplicar
from .mult_mat_vec import mult_mat_vec
from .traslacion import traslacion
from .escala import escala
from .rotacion_x import rotacion_x
from .rotacion_y import rotacion_y
from .rotacion_z import rotacion_z

__all__ = ['identidad', 'multiplicar', 'mult_mat_vec', 'traslacion', 'escala', 'rotacion_x', 'rotacion_y', 'rotacion_z']
