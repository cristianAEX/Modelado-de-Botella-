"""Eventos de teclado, mouse y dedos; animación de 120 cuadros y presentación."""
import sys
from graficacion import config as cfg
from graficacion.framebuffer import Framebuffer
from graficacion.renderizar import renderizar
from .estado_inicial import estado_inicial
from .abrir_ventana import abrir_ventana
from .disposicion_interfaz import disposicion_interfaz
from .boton_en_posicion import boton_en_posicion
from .aplicar_accion import aplicar_accion
from .rotar_arrastre import rotar_arrastre
from .actualizar_teclado import actualizar_teclado
from .actualizar_animacion import actualizar_animacion
from .presentar_cuadro import presentar_cuadro


def bucle_interactivo(modelo, args):
    try:
        import pygame
    except ImportError:
        sys.exit('Falta pygame: pip install -r requirements.txt (o usa --guardar foto.png)')
    pygame.init()
    pantalla = abrir_ventana(pygame,args)
    pygame.display.set_caption('Botella: renderizado por software')
    fb = Framebuffer(args.ancho,args.alto)
    reloj = pygame.time.Clock()
    estado = estado_inicial(args.modo)
    estado['ejes'] = [e in getattr(args,'ejes','xyz') for e in 'xyz']
    estado['iluminacion'] = not getattr(args,'sin_iluminacion',False)
    arrastre = None
    fuente = None
    tamano_fuente = None
    ejecutando = True
    try:
        while ejecutando:
            dt = reloj.tick(cfg.ANIMACION_FPS)/1000.0
            ancho,alto = pantalla.get_size()
            disposicion = disposicion_interfaz(ancho,alto)
            for ev in pygame.event.get():
                if ev.type == pygame.QUIT or (ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE):
                    ejecutando = False
                    break
                if ev.type == pygame.VIDEORESIZE:
                    pantalla = abrir_ventana(pygame,args,ev.size)
                    ancho,alto = pantalla.get_size()
                    disposicion = disposicion_interfaz(ancho,alto)
                elif ev.type == pygame.KEYDOWN:
                    accion = None
                    if pygame.K_1 <= ev.key <= pygame.K_6:
                        accion = 'modo:'+cfg.MODOS[ev.key-pygame.K_1]
                    elif ev.key == pygame.K_SPACE:
                        accion = 'animar'
                    elif ev.key == pygame.K_l:
                        accion = 'luz'
                    elif ev.key == pygame.K_r:
                        accion = 'reiniciar'
                    elif ev.key in (pygame.K_x,pygame.K_y,pygame.K_z):
                        accion = 'eje:'+str((pygame.K_x,pygame.K_y,pygame.K_z).index(ev.key))
                    if accion:
                        estado = aplicar_accion(estado,accion)
                elif ev.type in (pygame.MOUSEBUTTONDOWN,pygame.FINGERDOWN):
                    tactil = ev.type == pygame.FINGERDOWN
                    if not tactil and (getattr(ev,'touch',False) or ev.button != 1):
                        continue
                    x,y = (ev.x*ancho,ev.y*alto) if tactil else ev.pos
                    accion = boton_en_posicion(disposicion,x,y)
                    if accion:
                        estado = aplicar_accion(estado,accion)
                    elif y < disposicion['vista'][3]:
                        arrastre = {'id':ev.finger_id if tactil else None,'pos':(x,y)}
                elif ev.type in (pygame.MOUSEBUTTONUP,pygame.FINGERUP):
                    if ev.type == pygame.FINGERUP:
                        if arrastre and arrastre['id'] == ev.finger_id:
                            arrastre = None
                    elif not getattr(ev,'touch',False) and ev.button == 1:
                        arrastre = None
                elif arrastre and ev.type in (pygame.MOUSEMOTION,pygame.FINGERMOTION):
                    tactil = ev.type == pygame.FINGERMOTION
                    if tactil and arrastre['id'] != ev.finger_id:
                        continue
                    if not tactil and (getattr(ev,'touch',False) or arrastre['id'] is not None):
                        continue
                    x,y = (ev.x*ancho,ev.y*alto) if tactil else ev.pos
                    px,py = arrastre['pos']
                    estado = rotar_arrastre(estado,x-px,y-py)
                    arrastre['pos'] = (x,y)
            if not ejecutando:
                break
            estado = actualizar_teclado(pygame,pygame.key.get_pressed(),estado,dt)
            estado = actualizar_animacion(estado,dt)
            renderizar(modelo,estado,fb)
            nuevo_tamano = max(12,min(24,ancho//disposicion['columnas']//9))
            if nuevo_tamano != tamano_fuente:
                fuente = pygame.font.SysFont('sans',nuevo_tamano)
                tamano_fuente = nuevo_tamano
            presentar_cuadro(pygame,pantalla,fb,estado,disposicion,fuente,reloj.get_fps())
    finally:
        pygame.quit()
