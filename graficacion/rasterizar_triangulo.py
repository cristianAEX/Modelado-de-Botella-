"""Baricéntricas, z-buffer e interpolación de atributos corregida por perspectiva."""
import math
from .interpolar_atributos import interpolar_atributos
from .iluminar_fragmento import iluminar_fragmento


def rasterizar_triangulo(fb, p0, p1, p2, c0, c1, c2, atributos=None, material=None):
    """Phong/Blinn-Phong interpolan N y posición y evalúan luz en cada píxel visible."""
    if material is not None and atributos is None:
        raise ValueError('El sombreado por píxel requiere atributos de los vértices')
    x0, y0, z0 = p0
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    area = (x1-x0)*(y2-y0) - (x2-x0)*(y1-y0)
    if abs(area) <= 1e-12:
        return
    inv = 1.0 / area
    min_x, max_x = max(0, math.floor(min(x0,x1,x2))), min(fb.ancho-1, math.ceil(max(x0,x1,x2)))
    min_y, max_y = max(0, math.floor(min(y0,y1,y2))), min(fb.alto-1, math.ceil(max(y0,y1,y2)))
    q0, q1, q2 = (tuple(1.0/v['clip'][3] for v in atributos) if atributos is not None else (1.,1.,1.))
    zbuf, datos, ancho = fb.zbuf, fb.datos, fb.ancho
    for y in range(min_y, max_y+1):
        py = y + 0.5
        for x in range(min_x, max_x+1):
            px = x + 0.5
            b0 = ((x1-px)*(y2-py) - (x2-px)*(y1-py))*inv
            b1 = ((x2-px)*(y0-py) - (x0-px)*(y2-py))*inv
            b2 = 1.0-b0-b1
            if min(b0,b1,b2) < -1e-9:
                continue
            z = b0*z0+b1*z1+b2*z2
            i = y*ancho+x
            if z >= zbuf[i]:
                continue
            divisor = b0*q0+b1*q1+b2*q2
            if divisor <= 1e-12:
                continue
            k0, k1, k2 = b0*q0/divisor, b1*q1/divisor, b2*q2/divisor
            if material is not None:
                fragmento = interpolar_atributos(atributos, (k0,k1,k2))
                color = iluminar_fragmento(fragmento, material)
            else:
                color = tuple(k0*c0[j]+k1*c1[j]+k2*c2[j] for j in range(3))
            zbuf[i] = z
            j = i*3
            datos[j:j+3] = bytes(max(0,min(255,int(c))) for c in color)
