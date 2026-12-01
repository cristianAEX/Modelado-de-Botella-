"""Giro manual con mouse o dedo; pausa la animación al tomar el objeto."""


def rotar_arrastre(estado, dx, dy):
    estado['auto'] = False
    estado['ang_y'] += dx*0.01
    estado['ang_x'] += dy*0.01
    return estado
