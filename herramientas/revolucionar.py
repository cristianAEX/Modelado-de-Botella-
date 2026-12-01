"""Genera una superficie de revolución de respaldo."""
import math


def revolucionar(perfil, segmentos, vertices, caras):
    """Agrega a 'vertices' y 'caras' la superficie de revolución del perfil (eje Y)."""
    base = len(vertices)
    idx = []  # idx[i][j] = índice (base 1 de .obj) del vértice del punto i del perfil, ángulo j
    for r, y in perfil:
        if r == 0.0:                       # punto sobre el eje: un solo vértice compartido
            vertices.append((0.0, y, 0.0))
            idx.append([len(vertices)] * segmentos)
        else:
            fila = []
            for j in range(segmentos):
                t = 2 * math.pi * j / segmentos
                vertices.append((r * math.cos(t), y, r * math.sin(t)))
                fila.append(len(vertices))
            idx.append(fila)
    for i in range(len(perfil) - 1):
        for j in range(segmentos):
            k = (j + 1) % segmentos
            a, b, c, d = idx[i][j], idx[i][k], idx[i + 1][k], idx[i + 1][j]
            for tri in ((a, c, b), (a, d, c)):        # orientación antihoraria vista desde fuera
                if len(set(tri)) == 3:                # descarta triángulos degenerados (polos)
                    caras.append(tri)
