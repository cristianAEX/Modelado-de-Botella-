"""Presenta el búfer terminado y los controles; la geometría se calcula aparte."""
from .ajustar_imagen import ajustar_imagen


def presentar_cuadro(pygame, pantalla, fb, estado, disposicion, fuente, fps):
    pantalla.fill((16,18,24))
    imagen = pygame.image.frombuffer(bytes(fb.datos),(fb.ancho,fb.alto),'RGB')
    x,y,w,h = ajustar_imagen(fb.ancho,fb.alto,disposicion['vista'])
    pantalla.blit(pygame.transform.scale(imagen,(w,h)),(x,y))
    pantalla.fill((30,34,44),disposicion['panel'])
    texto = f"{estado['modo']} | {fps:.0f} FPS | Cuadro {estado['cuadro_animacion']+1}/120 | ciclo 5 s"
    pantalla.blit(fuente.render(texto,True,(235,237,242)),(8,disposicion['panel'][1]+8))
    for boton in disposicion['botones']:
        accion = boton['accion']
        activo = accion == 'modo:'+estado['modo']
        texto = boton['texto']
        if accion in ('luz','animar'):
            activo = estado['iluminacion'] if accion == 'luz' else estado['auto']
            texto += ': SI' if activo else ': NO'
        elif accion.startswith('eje:'):
            activo = estado['ejes'][int(accion[-1])]
            texto += ': SI' if activo else ': NO'
        rect = pygame.Rect(boton['rect'])
        pantalla.fill((81,158,221) if activo else (65,72,88),rect)
        pantalla.fill((36,89,135) if activo else (42,47,59),rect.inflate(-2,-2))
        etiqueta = fuente.render(texto,True,(245,247,251))
        pantalla.blit(etiqueta,etiqueta.get_rect(center=rect.center))
    pygame.display.flip()
