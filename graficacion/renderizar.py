"""Objeto -> mundo -> cámara -> clip -> recorte -> NDC -> viewport -> píxeles."""
from . import config as cfg
from .matriz_modelo import matriz_modelo
from .a_mundo import a_mundo
from .normales_a_mundo import normales_a_mundo
from .matriz_vista import matriz_vista
from .a_camara import a_camara
from .matriz_proyeccion import matriz_proyeccion
from .a_clip import a_clip
from .recortar_poligono import recortar_poligono
from .triangular_poligono import triangular_poligono
from .clip_a_ndc import clip_a_ndc
from .ndc_a_pantalla import ndc_a_pantalla
from .linea_bresenham import linea_bresenham
from .rasterizar_triangulo import rasterizar_triangulo
from .luz_ambiental import luz_ambiental
from .color_plano import color_plano
from .sombreado_gouraud import colores_gouraud
from .restar import restar
from .cruz import cruz
from .normalizar import normalizar
from .punto import punto


def renderizar(modelo, estado, fb):
    """Dibuja un cuadro en CPU; conserva w hasta terminar el recorte homogéneo."""
    fb.limpiar(cfg.COLOR_FONDO)
    M = matriz_modelo(estado['esc'], estado['ang_x'], estado['ang_y'], estado['pos'],
                      estado.get('ang_z', 0.0), modelo.get('centro', (0.0, 0.0, 0.0)))
    mundo = a_mundo(modelo['vertices'], M)
    normales = normales_a_mundo(modelo['normales'], M)
    V = matriz_vista(cfg.CAMARA_POS, cfg.CAMARA_OBJETIVO)
    camara = a_camara(mundo, V)
    P = matriz_proyeccion(cfg.FOV, fb.ancho / fb.alto, cfg.CERCA, cfg.LEJOS)
    clip = a_clip(camara, P)
    modo = estado['modo']
    luz = estado.get('iluminacion', True)
    for indices, grupo in zip(modelo['caras'], modelo['grupos']):
        puntos = [mundo[i] for i in indices]
        n = normalizar(cruz(restar(puntos[1], puntos[0]), restar(puntos[2], puntos[0])))
        centro = tuple(sum(p[j] for p in puntos) / 3 for j in range(3))
        if punto(n, restar(cfg.CAMARA_POS, centro)) <= 0:
            continue
        base = cfg.color_de_grupo(grupo)
        material = None
        colores = [base, base, base]
        if luz and modo == 'ambiental':
            color = tuple(int(v * luz_ambiental(cfg.KA)) for v in base)
            colores = [color, color, color]
        elif luz and modo == 'plano':
            color = color_plano(base, n, centro, cfg, cfg.CAMARA_POS)
            colores = [color, color, color]
        elif luz and modo == 'gouraud':
            colores = colores_gouraud(base, [normales[i] for i in indices], puntos, cfg, cfg.CAMARA_POS)
        elif luz and modo in ('phong', 'blinn-phong'):
            material = {'base':base, 'cfg':cfg, 'camara':cfg.CAMARA_POS, 'modo':modo}
        vertices = [{'clip':clip[i], 'mundo':mundo[i], 'normal':normales[i], 'color':colores[k]}
                    for k, i in enumerate(indices)]
        poligono = recortar_poligono(vertices)
        if len(poligono) < 3:
            continue
        ndc = [clip_a_ndc(v['clip']) for v in poligono]
        if any(p is None for p in ndc):
            continue
        pantalla = [ndc_a_pantalla(p, fb.ancho, fb.alto) for p in ndc]
        if modo == 'alambre':
            color = tuple(min(255, int(v * 1.1)) for v in base)
            for i, a in enumerate(pantalla):
                b = pantalla[(i + 1) % len(pantalla)]
                linea_bresenham(fb, a[0], a[1], b[0], b[1], color)
        else:
            for triangulo in triangular_poligono(poligono):
                ps = [ndc_a_pantalla(clip_a_ndc(v['clip']), fb.ancho, fb.alto) for v in triangulo]
                rasterizar_triangulo(fb, *ps, *(v['color'] for v in triangulo),
                                     atributos=triangulo, material=material)
