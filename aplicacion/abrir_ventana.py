"""Ventana redimensionable en escritorio y tamaño nativo en Android/Pydroid."""
import os
import sys


def abrir_ventana(pygame, args, tamano=None):
    android = sys.platform == 'android' or 'ANDROID_ROOT' in os.environ or 'ANDROID_ARGUMENT' in os.environ
    if android:
        return pygame.display.set_mode((0,0),pygame.FULLSCREEN)
    if tamano is None:
        tamano = (max(720,args.ancho*args.zoom),max(600,args.alto*args.zoom+180))
    return pygame.display.set_mode(tamano,pygame.RESIZABLE)
