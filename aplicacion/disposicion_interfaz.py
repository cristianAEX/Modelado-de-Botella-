"""Distribución adaptable de vista, estado y botones de mouse/táctiles."""


def disposicion_interfaz(ancho, alto):
    columnas = 6 if ancho >= alto else 3
    margen, espacio = 6, 6
    alto_boton = max(24, min(48, alto//14))
    acciones = [('modo:alambre','Alambre'),('modo:ambiental','Ambiental'),('modo:plano','Plano'),
                ('modo:gouraud','Gouraud'),('modo:phong','Phong'),('modo:blinn-phong','Blinn-Phong'),
                ('luz','Luz'),('animar','Animar'),('reiniciar','Reiniciar'),
                ('eje:0','Eje X'),('eje:1','Eje Y'),('eje:2','Eje Z'),
                ('izquierda','Izquierda'),('derecha','Derecha'),('arriba','Arriba'),
                ('abajo','Abajo'),('acercar','Acercar'),('alejar','Alejar')]
    filas = (len(acciones)+columnas-1)//columnas
    alto_panel = filas*(alto_boton+espacio)+margen+36
    inicio = max(1, alto-alto_panel)
    ancho_boton = max(1, (ancho-2*margen-(columnas-1)*espacio)//columnas)
    botones = []
    for i,(accion,texto) in enumerate(acciones):
        fila,columna = divmod(i,columnas)
        rect = (margen+columna*(ancho_boton+espacio), inicio+36+fila*(alto_boton+espacio),
                ancho_boton,alto_boton)
        botones.append({'accion':accion,'texto':texto,'rect':rect})
    return {'vista':(0,0,ancho,inicio),'panel':(0,inicio,ancho,alto-inicio),
            'columnas':columnas,'botones':botones}
