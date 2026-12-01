"""Multiplica una matriz 4x4 por un vector homogéneo (x, y, z, w)."""



def mult_mat_vec(m, v):
    """Multiplica una matriz 4x4 por un vector homogéneo (x, y, z, w)."""
    return tuple(sum(m[i][k] * v[k] for k in range(4)) for i in range(4))
