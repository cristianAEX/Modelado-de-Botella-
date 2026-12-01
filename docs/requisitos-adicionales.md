# Cuatro requisitos adicionales recibidos

Esta correspondencia se basa en los cuatro puntos de la captura compartida por el equipo. El PDF completo no está incluido en el repositorio.

| Punto recibido | Implementación | Comprobación |
|---|---|---|
| Phong y Blinn-Phong como sombreado por píxel | `iluminar_fragmento`, `interpolar_atributos`, `luz_especular_phong`, `luz_especular` y la rama por fragmento de `rasterizar_triangulo` | Pruebas de reflexión con valores conocidos, normalización, perspectiva e imágenes distintas de Gouraud |
| Espacio de recorte explícito | `a_clip`, `recortar_poligono`, `clip_a_ndc`, `ndc_a_pantalla` | Seis planos, intersecciones que conservan atributos y proyección numérica conocida |
| 120 cuadros, cinco segundos a 24 fps, tres ejes y loop | `angulos_animacion`, `actualizar_animacion`, `exportar_animacion`; matrices Rz Ry Rx | Cuadro 0 = cuadro 120; 120 pasos de 1/24 s; exportación de todos los PNG y manifiesto |
| Controles gráficos para luz y animación | Botones y sus estados SI/NO, entrada mouse/FINGER, selección de modos y ejes | Geometría de controles en vertical/horizontal, acciones y eventos sintéticos con pygame |

## Diferencia entre Gouraud y los modos nuevos

Gouraud evalúa la iluminación antes de rasterizar y después interpola RGB. Phong y Blinn-Phong interpolan la posición y la normal para cada fragmento visible, normalizan la normal resultante y entonces evalúan la luz.

Con pesos baricéntricos b y coordenadas homogéneas w, los pesos corregidos son `(b_i / w_i) / sum(b_j / w_j)`. Se aplican a posición, normal y color. La profundidad NDC se interpola linealmente en pantalla y se compara con el z-buffer.

La componente especular de Phong usa `R = 2(N·L)N - L` y `max(0,R·V)^n`. La de Blinn-Phong usa `H = normalizar(L+V)` y `max(0,N·H)^n`. Una superficie orientada en sentido opuesto a la luz no recibe componente especular.

## Clip, NDC y pantalla

La multiplicación por P devuelve cuatro componentes `(x_c,y_c,z_c,w_c)`. Se recorta antes de dividir, conservando los puntos que satisfacen los seis semiespacios `w±x`, `w±y`, `w±z >= 0`. Cada intersección genera atributos interpolados. Después se divide XYZ entre w y se aplica el viewport.

La versión anterior ya calculaba clip y dividía entre w dentro de `a_pantalla`; ahora son etapas visibles e independientes y se agregó el recorte geométrico completo del frustum.

## Animación y centro de giro

La secuencia tiene muestras 0–119. La siguiente muestra es 0: no se duplica un cuadro final y el ángulo avanza uniformemente. Cada eje activo usa una vuelta de 2π por ciclo. El número de muestra depende del tiempo, mientras que la exportación visita exactamente las 120 muestras.

El centro de la caja del modelo es el pivote. La matriz es `T(pos) T(pivote) Rz Ry Rx S T(-pivote)`. El archivo original de Blender/OBJ conserva su origen; este pivote se utiliza en la transformación del visor para mantener visible el objeto al dar vueltas completas.

## Demostración

1. Cambiar entre Gouraud, Phong y Blinn-Phong con los botones o teclas 4–6.
2. Desactivar y activar Luz para mostrar color base e iluminación.
3. Pausar y reanudar Animar; seleccionar X/Y/Z y observar la muestra 1–120.
4. Arrastrar el objeto para girarlo manualmente; utilizar los botones de desplazamiento.
5. Reproducir `animacion_120.mp4` y revisar `animacion.json` para la secuencia completa.
6. Ejecutar `python -m unittest discover -s tests -v`.

## Referencias técnicas

- James F. Blinn (1977), [Models of Light Reflection for Computer Synthesized Pictures](https://www.microsoft.com/en-us/research/wp-content/uploads/1977/01/p192-blinn.pdf).
- Khronos, [especificación del pipeline, recorte y división de perspectiva](https://registry.khronos.org/OpenGL/specs/gl/glspec13.pdf). Se utiliza como referencia matemática; el programa no importa ni llama a OpenGL.
- Pygame: [eventos y entrada táctil](https://www.pygame.org/docs/ref/event.html) y [modos de ventana](https://www.pygame.org/docs/ref/display.html).
