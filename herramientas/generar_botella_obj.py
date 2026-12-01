"""Genera assets/botella.obj con un sólido de revolución (mismo método que el Screw de Blender).

Sirve como botella de respaldo para probar el renderizador. Para la entrega final
reemplaza assets/botella.obj por el modelo exportado desde Blender.

Uso:  python herramientas/generar_botella_obj.py [segmentos]
"""
import os
import sys

if __package__:
    from .revolucionar import revolucionar
else:
    from revolucionar import revolucionar

# Perfiles (radio, altura) con el origen en la base de la botella
PERFIL_BOTELLA = [(0.0, 0.0), (0.85, 0.0), (1.0, 0.12), (1.06, 0.45), (1.06, 2.15),
                  (1.0, 2.55), (0.78, 2.95), (0.52, 3.2), (0.42, 3.35), (0.42, 3.55)]
PERFIL_TAPA = [(0.0, 3.50), (0.52, 3.50), (0.52, 3.95), (0.46, 4.02), (0.0, 4.02)]




def main():
    segmentos = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    salida = os.path.join(os.path.dirname(__file__), "..", "assets", "botella.obj")
    with open(salida, "w", encoding="utf-8") as f:
        f.write("# Botella generada por herramientas/generar_botella_obj.py\n")
        base = 0
        for nombre, perfil in (("Botella", PERFIL_BOTELLA), ("Tapa", PERFIL_TAPA)):
            vertices, caras = [], []
            revolucionar(perfil, segmentos, vertices, caras)
            f.write(f"o {nombre}\n")
            for x, y, z in vertices:
                f.write(f"v {x:.5f} {y:.5f} {z:.5f}\n")
            for a, b, c in caras:
                f.write(f"f {a + base} {b + base} {c + base}\n")
            base += len(vertices)
    print("Generado", os.path.abspath(salida))


if __name__ == "__main__":
    main()
