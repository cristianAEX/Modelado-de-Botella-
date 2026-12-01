"""Crea el estado inicial del visor."""


def estado_inicial(modo):
    return {"modo": modo, "esc": 1.0, "ang_x": 0.0, "ang_y": 0.0, "pos": [0.0, 0.0, 0.0], "auto": True}
