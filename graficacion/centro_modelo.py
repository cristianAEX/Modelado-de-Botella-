"""Centro de la caja del modelo para girar sin desplazarlo fuera de cámara."""


def centro_modelo(vertices):
    if not vertices:
        return (0.0, 0.0, 0.0)
    return tuple((min(v[i] for v in vertices) + max(v[i] for v in vertices)) * 0.5
                 for i in range(3))
