"""Movimiento y giro continuo por teclado, independientes de la velocidad de cuadros."""


def actualizar_teclado(pygame, teclas, estado, dt):
    giros = ((pygame.K_LEFT,'ang_y',-1),(pygame.K_RIGHT,'ang_y',1),
             (pygame.K_UP,'ang_x',-1),(pygame.K_DOWN,'ang_x',1))
    for tecla,nombre,signo in giros:
        if teclas[tecla]:
            estado['auto'] = False
            estado[nombre] += signo*1.5*dt
    movimientos = ((pygame.K_a,0,-1),(pygame.K_d,0,1),(pygame.K_w,1,1),
                   (pygame.K_s,1,-1),(pygame.K_q,2,1),(pygame.K_e,2,-1))
    for tecla,eje,signo in movimientos:
        if teclas[tecla]:
            estado['pos'][eje] += signo*1.8*dt
    return estado
