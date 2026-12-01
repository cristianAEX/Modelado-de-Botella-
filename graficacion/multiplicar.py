"""Devuelve A * B (se aplica primero B y luego A sobre un vector columna)."""



def multiplicar(a, b):
    """Devuelve A * B (se aplica primero B y luego A sobre un vector columna)."""
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)]
            for i in range(4)]
