"""Devuelve la acción del botón presionado o None si no hay ninguno."""


def boton_en_posicion(disposicion, x, y):
    for boton in disposicion['botones']:
        bx,by,w,h = boton['rect']
        if bx <= x < bx+w and by <= y < by+h:
            return boton['accion']
    return None
