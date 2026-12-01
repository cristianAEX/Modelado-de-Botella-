"""Estado compartido por teclado, controles en pantalla y animación determinista."""


def estado_inicial(modo):
    return {'modo':modo, 'esc':1.0, 'ang_x':0.0, 'ang_y':0.0, 'ang_z':0.0,
            'pos':[0.0,0.0,0.0], 'auto':True, 'iluminacion':True,
            'tiempo_animacion':0.0, 'cuadro_animacion':0, 'ejes':[True,True,True]}
