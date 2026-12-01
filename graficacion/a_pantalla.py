"""Adaptador para proyectar puntos; el renderizador recorta polígonos por separado."""
from .a_clip import a_clip
from .clip_a_ndc import clip_a_ndc
from .ndc_a_pantalla import ndc_a_pantalla


def a_pantalla(puntos_camara, P, ancho, alto, cerca):
    res = []
    for clip in a_clip(puntos_camara, P):
        ndc = clip_a_ndc(clip) if clip[3] > cerca else None
        res.append(ndc_a_pantalla(ndc, ancho, alto) if ndc is not None else None)
    return res
