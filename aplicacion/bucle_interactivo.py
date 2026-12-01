"""Eventos, teclado y presentación del búfer con pygame."""
import sys
from graficacion import config as cfg
from graficacion.framebuffer import Framebuffer
from graficacion.renderizar import renderizar
from .estado_inicial import estado_inicial


def bucle_interactivo(modelo, args):
    try:
        import pygame
    except ImportError:
        sys.exit("Falta pygame para la ventana: pip install -r requirements.txt\n"
                 "(o usa --guardar archivo.png para renderizar sin ventana)")

    pygame.init()
    fb = Framebuffer(args.ancho, args.alto)
    pantalla = pygame.display.set_mode((args.ancho * args.zoom, args.alto * args.zoom))
    reloj = pygame.time.Clock()
    fuente = pygame.font.SysFont("monospace", 16)
    est = estado_inicial(args.modo)

    ejecutando = True
    while ejecutando:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                ejecutando = False
            elif ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    ejecutando = False
                elif ev.key in (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4):
                    est["modo"] = cfg.MODOS[ev.key - pygame.K_1]
                elif ev.key == pygame.K_SPACE:
                    est["auto"] = not est["auto"]
                elif ev.key == pygame.K_r:
                    est = estado_inicial(est["modo"])

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            est["ang_y"] -= 0.06
        if teclas[pygame.K_RIGHT]:
            est["ang_y"] += 0.06
        if teclas[pygame.K_UP]:
            est["ang_x"] -= 0.04
        if teclas[pygame.K_DOWN]:
            est["ang_x"] += 0.04
        if teclas[pygame.K_a]:
            est["pos"][0] -= 0.1
        if teclas[pygame.K_d]:
            est["pos"][0] += 0.1
        if teclas[pygame.K_w]:
            est["pos"][1] += 0.1
        if teclas[pygame.K_s]:
            est["pos"][1] -= 0.1
        if teclas[pygame.K_q]:
            est["pos"][2] += 0.1
        if teclas[pygame.K_e]:
            est["pos"][2] -= 0.1
        if est["auto"]:
            est["ang_y"] += 0.03

        renderizar(modelo, est, fb)
        img = pygame.image.frombuffer(bytes(fb.datos), (fb.ancho, fb.alto), "RGB")
        pantalla.blit(pygame.transform.scale(img, pantalla.get_size()), (0, 0))
        texto = f"{est['modo']}  {reloj.get_fps():.0f} fps"
        pantalla.blit(fuente.render(texto, True, (255, 255, 255)), (8, 6))
        pygame.display.flip()
        reloj.tick(30)
    pygame.quit()
