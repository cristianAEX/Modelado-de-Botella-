# Render 3D de una botella

Proyecto de graficación en Python: botella de agua con tapa modelada en Blender y exportada a OBJ. Las transformaciones, la iluminación, el rasterizado y la profundidad se calculan manualmente.

`pygame` se usa para abrir la ventana, recibir eventos, ampliar la imagen terminada y mostrar el búfer RGB. El renderizador funciona sin `pygame` cuando se guarda una captura PNG. La aceptación de `pygame` como ventana debe confirmarse con el profesor.

| Alambre | Ambiental | Plano | Gouraud |
|---|---|---|---|
| ![](docs/alambre.png) | ![](docs/ambiental.png) | ![](docs/plano.png) | ![](docs/gouraud.png) |

## Ejecutar en Ubuntu

Desde la carpeta clonada:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python main.py
```

Guardar una captura sin abrir ventana ni importar `pygame`:

```bash
python main.py --guardar foto.png --modo gouraud
```

Opciones de tamaño y modelo:

```bash
python main.py --obj assets/botella.obj --ancho 480 --alto 360 --zoom 2
```

El tamaño predeterminado es 320 × 240 píxeles, ampliado al doble. Si el movimiento va lento, reduce `--ancho` y `--alto`.

## Controles

| Tecla | Acción |
|---|---|
| `1`, `2`, `3`, `4` | Alambre, ambiental, plano y Gouraud |
| Flechas | Rotar la botella |
| `W A S D` | Mover en pantalla |
| `Q E` | Acercar y alejar |
| `Espacio` | Pausar o activar el giro automático |
| `R` | Reiniciar posición y giro; conserva el modo y activa el giro automático |
| `Esc` | Salir |

## Una función por archivo

Las **44 funciones de producción** se definen en archivos independientes. También se separaron las pruebas: cada archivo contiene como máximo una función, contando métodos, funciones anidadas y expresiones `lambda`.

- `graficacion/`: operaciones matemáticas, transformaciones, luces, rasterización y búfer.
- `aplicacion/`: `estado_inicial.py`, `bucle_interactivo.py` y `main.py`.
- `herramientas/`: generador de respaldo y su función de revolución por separado.
- `main.py`: punto de entrada; importa y ejecuta la función de la aplicación.

Los módulos antiguos `vectores.py`, `matrices.py`, `coordenadas_*.py` y `sombreado_plano.py` conservan importaciones de compatibilidad. Las definiciones están en los archivos individuales y el pipeline los importa directamente.

`Framebuffer` reúne los datos y enlaza cuatro operaciones importadas como métodos. Sus implementaciones están en `inicializar_framebuffer.py`, `limpiar_framebuffer.py`, `poner_pixel.py` y `guardar_png.py`; el bloque PNG se construye en `chunk_png.py`.

La prueba `tests/test_estructura.py` comprueba esta organización automáticamente. El mapa completo de entradas, salidas y conexiones está en [docs/explicacion-codigo.md](docs/explicacion-codigo.md).

## Pipeline

| Etapa | Funciones principales |
|---|---|
| Leer OBJ y calcular normales | `cargar_obj`, `calcular_normales` |
| Objeto → mundo | `matriz_modelo`, `a_mundo`, `normales_a_mundo` |
| Mundo → cámara | `matriz_vista`, `a_camara` |
| Cámara → pantalla | `matriz_proyeccion`, `a_pantalla` |
| Líneas | `linea_bresenham` |
| Triángulos y profundidad | `rasterizar_triangulo`, `Framebuffer` |
| Luz y sombreado | `luz_ambiental`, `luz_difusa`, `luz_especular`, `color_plano`, `colores_gouraud` |
| Coordinar un cuadro | `renderizar` |

Ambiental usa una intensidad constante. Plano calcula un color por triángulo. Gouraud calcula colores en los vértices y los interpola con coordenadas baricéntricas. La luz difusa usa Lambert y el brillo usa Blinn-Phong.

## Modelo de Blender

- Editable: `assets/botella.blend`.
- Modelo que carga el visor: `assets/botella.obj`.
- `Botella`: perfil de 25 puntos y modificador Screw alrededor de Z, 360°, desplazamiento cero y 32 segmentos. Unión de vértices del eje e inversión de normales activadas.
- `Tapa`: cilindro independiente con bordes biselados.
- Exportación: Forward `-Z`, Up `Y`, modificadores aplicados al exportar y caras trianguladas.
- OBJ: **930 vértices, 1852 triángulos y altura de 4.02 unidades**.

Para editar, abre el `.blend`, selecciona `Botella` y pulsa Tab. Al exportar los cambios, guarda el OBJ en `assets/botella.obj`.

El cargador lee `v`, `o`/`g` y `f`, triangula y calcula sus propias normales. Los grupos cuyo nombre contiene «tapa» usan el color rojo de `graficacion/config.py`.

El generador `herramientas/generar_botella_obj.py` es opcional: **ejecutarlo sobrescribe el OBJ de Blender con la geometría de respaldo**.

![Modelo de Blender en los cuatro modos](docs/vista_previa_botella.png)

## Comprobación y revisión oral

```bash
python -m unittest discover -s tests -v
```

La suite verifica matrices, carga del OBJ, dibujo de los cuatro modos, estructura de archivos, operaciones del búfer, validez del PNG y ejecución desde otra carpeta. El bucle interactivo debe probarse también en la computadora donde se presentará.

Para la demostración: cambia entre `1`–`4`, pausa con Espacio, rota con las flechas, mueve con WASD/QE y reinicia con R. La guía contiene preguntas para preparar la explicación del código.

## Autores

- Aguilar Chavez Cristian Michael
- García Riba Emilio
