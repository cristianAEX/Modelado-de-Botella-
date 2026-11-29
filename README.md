# Render 3D de una botella (python)

Proyecto de graficación: una botella de agua con tapa, modelada en Blender (`.obj`) y dibujada por un
pipeline de renderizado programado **desde cero**, sin OpenGL ni librerías de graficación.
`pygame` solo se usa para abrir la ventana y mostrar el búfer de píxeles ya calculado.

| Alambre | Ambiental | Plano | Gouraud |
|---|---|---|---|
| ![](docs/alambre.png) | ![](docs/ambiental.png) | ![](docs/plano.png) | ![](docs/gouraud.png) |

## Uso

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py                       # ventana interactiva
python main.py --guardar foto.png    # un cuadro a PNG, sin ventana ni pygame
python main.py --obj assets/botella.obj --ancho 480 --alto 360 --zoom 2
```

| Tecla | Acción |
|---|---|
| `1` `2` `3` `4` | alambre, ambiental, plano, Gouraud |
| Flechas | rotar la botella |
| `W A S D` / `Q E` | mover en pantalla / acercar y alejar |
| `Espacio` | activar o pausar la rotación automática |
| `R` / `Esc` | reiniciar / salir |

El render es en Python puro, así que se mantiene a baja resolución (320x240 ampliado x2). Si va lento, baja `--ancho` y `--alto`.

## Pipeline

```
.obj ──► coordenadas del OBJETO ──(matriz de modelo)──► MUNDO ──(look-at)──► CÁMARA
     ──(perspectiva + división entre w + viewport)──► PANTALLA ──► rasterizado + iluminación
```

| Etapa | Archivo (`graficacion/`) |
|---|---|
| Lectura del .obj y normales por vértice | `cargar_obj.py` |
| Objeto → mundo (`T·Ry·Rx·S`) | `coordenadas_mundo.py`, `matrices.py` |
| Mundo → cámara (look-at) | `coordenadas_camara.py` |
| Cámara → pantalla | `coordenadas_pantalla.py` |
| Líneas (Bresenham) | `linea_bresenham.py` |
| Triángulos (baricéntricas + z-buffer) | `rasterizar_triangulo.py`, `framebuffer.py` |
| Iluminación | `luz_ambiental.py`, `luz_difusa.py`, `luz_especular.py` |
| Sombreado | `sombreado_plano.py`, `sombreado_gouraud.py` |
| Orquestación del cuadro | `renderizar.py` |
| Parámetros (cámara, luz, colores) | `config.py` |

## Modelos de iluminación

- **Ambiental:** intensidad constante `ka`; se ve la silueta sin relieve.
- **Plano:** una sola iluminación por triángulo con la normal de la cara (ambiental + Lambert + brillo).
- **Gouraud:** se ilumina en cada vértice con su normal suave y el color se interpola dentro del triángulo con coordenadas baricéntricas.

## Modelo 3D (Blender)

El modelo exportado desde Blender está integrado en `assets/botella.obj`.
El archivo editable está en `assets/botella.blend`.

- `Botella`: perfil de 25 puntos, origen en la base y modificador *Screw*
  alrededor de Z, con ángulo de 360°, desplazamiento cero y 32 segmentos.
  La unión de los vértices del eje y la inversión de normales están activadas.
- `Tapa`: objeto independiente, modelado a partir de un cilindro con bordes biselados.
- Exportación: eje vertical Y, *Forward: -Z, Up: Y*, modificadores aplicados
  al exportar y caras trianguladas.
- Malla exportada: 930 vértices y 1852 triángulos. La altura total es 4.02 unidades.

Para editar el perfil, abre `assets/botella.blend` en Blender, selecciona
`Botella` y entra al modo Edición con Tab. El modificador de revolución
permanece editable. Al exportar los cambios, guarda el OBJ en
`assets/botella.obj` para que el visor los cargue por defecto.

El cargador lee `v`, `o`/`g` y `f` y calcula sus propias normales.
Los nombres que contienen «tapa» reciben el color rojo configurado en `config.py`.

`herramientas/generar_botella_obj.py` conserva el generador del modelo de
prueba inicial; ejecutarlo sustituye el OBJ actual por esa geometría de respaldo.

![Modelo de Blender en los cuatro modos del renderizador](docs/vista_previa_botella.png)

## Pruebas

```bash
python -m unittest discover -s tests -v
```

## Autores

Nombres del equipo: Aguilar Chavez Cristian Michael
García Riba Emilio
