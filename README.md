# Botella 3D: renderizador por software

Botella de agua con tapa modelada en Blender. Python calcula las matrices, el recorte, la rasterización, la profundidad y la iluminación desde cero. Cada función se define en un archivo independiente.

## Ejecutar

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py
```

En Android, extrae todo el repositorio y abre el `main.py` principal en Pydroid 3. Ya incluye `#Pydroid run pygame` para iniciar el modo gráfico. Los botones admiten mouse y toque; arrastrar la vista gira la botella y pausa la animación. La imagen conserva sus proporciones en vertical y horizontal.

Pygame se utiliza para ventana, eventos, texto y controles de interfaz y para presentar el búfer calculado. La geometría y el sombreado se calculan en Python, sin OpenGL. La aceptación de ese uso de pygame debe confirmarse con el profesor.

## Seis modos

| Alambre | Ambiental | Plano |
|---|---|---|
| ![](docs/alambre.png) | ![](docs/ambiental.png) | ![](docs/plano.png) |

| Gouraud | Phong por píxel | Blinn-Phong por píxel |
|---|---|---|
| ![](docs/gouraud.png) | ![](docs/phong.png) | ![](docs/blinn-phong.png) |

Gouraud ilumina los vértices e interpola colores. Phong y Blinn-Phong interpolan posición y normal, renormalizan la normal y calculan la iluminación en cada píxel visible. Phong usa el vector reflejado; Blinn-Phong usa el vector medio. Los atributos se interpolan con corrección de perspectiva.

## Controles

Los 18 botones permiten escoger modo, activar/desactivar luz y animación, seleccionar los ejes X/Y/Z, reiniciar, desplazar y acercar/alejar. Con luz apagada se muestran los colores base. El giro se realiza alrededor del centro del modelo; el OBJ conserva su origen original.

| Tecla | Acción |
|---|---|
| 1–6 | Alambre, ambiental, plano, Gouraud, Phong, Blinn-Phong |
| L | Activar/desactivar iluminación |
| Espacio | Activar/desactivar animación |
| X, Y, Z | Activar/desactivar cada eje de animación |
| Flechas | Giro manual; pausa la animación |
| WASD / QE | Traslación / acercar-alejar |
| R / Esc | Reiniciar / salir |

![Controles de luz, animación y sombreado](docs/interfaz.png)

## Pipeline y recorte explícito

Objeto → mundo → cámara → **clip (x,y,z,w)** → **recorte contra seis planos** → **división entre w (NDC)** → **viewport** → rasterizado y profundidad.

El recorte es Sutherland-Hodgman en coordenadas homogéneas: `-w <= x,y,z <= w`. Crea vértices nuevos en las intersecciones e interpola sus atributos antes de la división. Los polígonos resultantes se triangulan en abanico. Las etapas están separadas en `a_clip.py`, `recortar_poligono.py`, `clip_a_ndc.py` y `ndc_a_pantalla.py`.

## Animación: 120 cuadros, 24 fps, cinco segundos

Los ejes seleccionados recorren 360° en cada ciclo. El cuadro es `floor(t * 24) % 120`; el ángulo se obtiene de `2π * (cuadro % 120) / 120`. El cuadro 120 produce exactamente el estado del cuadro 0. El visor muestra el número de muestra y permite pausar.

El reproductor sigue el tiempo transcurrido; si el render tarda más de 1/24 s, puede saltar muestras. La exportación calcula **todos** los 120 cuadros y conserva la cadencia en el manifiesto.

```bash
python main.py --exportar-animacion salida_animacion --modo phong
python main.py --guardar inicio.png --modo phong --cuadro 0
python main.py --guardar siguiente_ciclo.png --modo phong --cuadro 120
```

La carpeta exportada contiene `cuadro_000.png` a `cuadro_119.png` y `animacion.json` con fps, duración, ejes y ángulos. `--ejes x`, `--ejes y`, `--ejes z` o `--ejes xyz` selecciona los ejes. Se entrega un [video de referencia de 120 cuadros](docs/animacion_120.mp4) y su [manifiesto](docs/animacion.json).

Para capturas o exportación no se necesita pygame:

```bash
python main.py --guardar foto.png --modo blinn-phong
python main.py --guardar sin_luz.png --modo phong --sin-iluminacion
python main.py --ancho 240 --alto 180
```

El render es por CPU. Reducir la resolución mejora la velocidad, especialmente en los dos modos por píxel.

## Carpetas y funciones

- `assets/`: `botella.blend` editable y `botella.obj` que carga el visor.
- `aplicacion/`: eventos, controles, animación, presentación y exportación.
- `graficacion/`: matemáticas, transformaciones, recorte, iluminación y rasterizado.
- `docs/`: explicación, correspondencia con los requisitos recibidos, capturas y video.
- `tests/`: comprobaciones automáticas; una función por archivo también en las pruebas.
- `herramientas/`: generador opcional de geometría de respaldo.

Hay **66 funciones de producción**. Algunos módulos antiguos conservan imports de compatibilidad; cada definición permanece en su archivo. `Framebuffer` enlaza operaciones importadas como métodos. La prueba AST comprueba que cada archivo contiene como máximo una función.

La malla de Blender tiene 930 vértices y 1852 triángulos. El cuerpo conserva el perfil de 25 puntos y Screw de 32 segmentos; la tapa es independiente. El exportado usa Forward -Z, Up Y y triángulos. Ejecutar el generador de `herramientas/` sobrescribe el OBJ actual con el modelo de respaldo.

Consulta [la explicación del código](docs/explicacion-codigo.md) y [los cuatro requisitos adicionales](docs/requisitos-adicionales.md).

## Validación

La suite comprueba matrices y pivote, OBJ, seis modos, iluminación por píxel, interpolación con perspectiva, recorte homogéneo, profundidad, PNG, estructura, botones, eventos de mouse/táctiles, ciclo de animación y exportación de los 120 cuadros. La prueba de eventos usa SDL sin pantalla; la validación visual en un teléfono se realiza en el dispositivo.

## Autores

- Aguilar Chavez Cristian Michael
- García Riba Emilio
