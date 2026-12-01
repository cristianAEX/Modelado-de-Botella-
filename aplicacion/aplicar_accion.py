"""Acciones compartidas por controles gráficos y atajos de teclado."""
from .estado_inicial import estado_inicial


def aplicar_accion(estado, accion):
    if accion.startswith('modo:'):
        estado['modo'] = accion.split(':',1)[1]
    elif accion == 'luz':
        estado['iluminacion'] = not estado['iluminacion']
    elif accion == 'animar':
        estado['auto'] = not estado['auto']
    elif accion == 'reiniciar':
        return estado_inicial(estado['modo'])
    elif accion.startswith('eje:'):
        indice = int(accion[-1])
        estado['ejes'][indice] = not estado['ejes'][indice]
    else:
        movimientos = {'izquierda':(0,-0.25),'derecha':(0,0.25),'arriba':(1,0.25),
                       'abajo':(1,-0.25),'acercar':(2,0.3),'alejar':(2,-0.3)}
        if accion in movimientos:
            eje,paso = movimientos[accion]
            estado['pos'][eje] += paso
    return estado
