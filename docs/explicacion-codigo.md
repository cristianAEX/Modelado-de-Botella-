# Guía para explicar el código al profesor

Esta guía sirve para tener claro, función por función, cómo está montado el renderizador de la botella y cómo se fueron conectando las partes entre sí.

## Dónde están las funciones

Cada función del renderizado tiene su propio archivo dentro de `graficacion/`, y las de la aplicación en `main.py`:

| Funciones | Archivo |
|---|---|
| operaciones con vectores | `graficacion/vectores.py` |
| matrices y multiplicaciones | `graficacion/matrices.py` |
| coordenadas del mundo | `graficacion/coordenadas_mundo.py` |
| coordenadas de la cámara | `graficacion/coordenadas_camara.py` |
| coordenadas de pantalla | `graficacion/coordenadas_pantalla.py` |
| carga del OBJ | `graficacion/cargar_obj.py` |
| iluminación | `graficacion/luz_ambiental.py`, `graficacion/luz_difusa.py`, `graficacion/luz_especular.py` |
| sombreado | `graficacion/sombreado_plano.py`, `graficacion/sombreado_gouraud.py` |
| líneas | `graficacion/linea_bresenham.py` |
| triángulos | `graficacion/rasterizar_triangulo.py` |
| búfer / z-buffer | `graficacion/framebuffer.py` |
| renderizado completo | `graficacion/renderizar.py` |
| parámetros de la escena | `graficacion/config.py` |
| programa principal | `main.py` |
| generador de modelo | `herramientas/generar_botella_obj.py` |

## Funciones de vectores — `graficacion/vectores.py`

Son las operaciones básicas con puntos en 3D, que se representan como un triple `(x, y, z)`.

- `sumar(a, b)`: recibe dos vectores y devuelve la suma.
- `restar(a, b)`: recibe dos vectores y devuelve la resta.
- `escalar(v, k)`: recibe un vector y un número, y devuelve el producto.
- `punto(a, b)`: recibe dos vectores y devuelve el producto punto.
- `cruz(a, b)`: recibe dos vectores y devuelve el producto cruz.
- `longitud(v)`: recibe un vector y devuelve su longitud.
- `normalizar(v)`: recibe un vector y devuelve el mismo con longitud 1.

Todas las demás etapas las usan para calcular sumas, restas, planos o direcciones.

## Funciones de matrices — `graficacion/matrices.py`

Aquí se trabaja con matrices de 4x4 en coordenadas homogéneas.

- `identidad()`: devuelve la matriz identidad.
- `multiplicar(a, b)`: recibe dos matrices y devuelve el producto `A * B`.
- `mult_mat_vec(m, v)`: recibe una matriz y un vector `(x, y, z, w)`, y devuelve el vector resultante.
- `traslacion(tx, ty, tz)`: recibe un desplazamiento y devuelve la matriz de traslación.
- `escala(sx, sy, sz)`: recibe una escala y devuelve la matriz de escala.
- `rotacion_x(ang)`, `rotacion_y(ang)`, `rotacion_z(ang)`: reciben un ángulo y devuelven la matriz de rotación.

Se usan en las etapas de modelo, cámara y proyección para transformar puntos.

## Coordenadas

### Mundo — `graficacion/coordenadas_mundo.py`

- `matriz_modelo(esc, ang_x, ang_y, pos)`: recibe escala, ángulos en X/Y y posición, y devuelve la matriz `M = T · Ry · Rx · S`.
- `a_mundo(vertices, M)`: recibe los vértices del modelo y la matriz `M`, y devuelve los vértices ya en el mundo.
- `normales_a_mundo(normales, M)`: recibe las normales y la matriz `M`, y devuelve las normales en el mundo.

### Cámara — `graficacion/coordenadas_camara.py`

- `matriz_vista(ojo, objetivo, arriba)`: recibe la posición de la cámara y el objetivo, y devuelve la matriz de la vista (look-at).
- `a_camara(puntos_mundo, V)`: recibe los puntos en el mundo y la matriz de vista, y devuelve los puntos en el espacio de la cámara.

### Pantalla — `graficacion/coordenadas_pantalla.py`

- `matriz_proyeccion(fov_grados, aspecto, cerca, lejos)`: recibe el FOV, el aspecto, el plano cercano y el lejano, y devuelve la matriz de proyección.
- `a_pantalla(puntos_camara, P, ancho, alto, cerca)`: recibe los puntos en cámara, la proyección, el tamaño de la pantalla y el plano cercano; devuelve los puntos en píxeles, o `None` si quedan detrás del plano cercano.

## Carga del OBJ — `graficacion/cargar_obj.py`

- `calcular_normales(vertices, caras)`: recibe los vértices y las caras, y devuelve la normal por vértice, calculada como el promedio de las normales de las caras que la comparten.
- `cargar_obj(ruta)`: recibe la ruta del archivo `.obj` y devuelve el diccionario con los vértices, normales, caras (trianguladas) y grupos.

## Iluminación — `graficacion/luz_ambiental.py`, `graficacion/luz_difusa.py`, `graficacion/luz_especular.py`, `graficacion/sombreado_plano.py`, `graficacion/sombreado_gouraud.py`

- `luz_ambiental(ka)`: recibe la intensidad ambiental y devuelve esa misma intensidad.
- `luz_difusa(normal, dir_luz, kd)`: recibe la normal, la dirección de la luz y el coeficiente `kd`, y devuelve la contribución difusa.
- `luz_especular(normal, dir_luz, dir_vista, ks, brillo)`: recibe la normal, la luz, la dirección a la vista y los coeficientes, y devuelve el brillo.
- `color_con_luz(...)`: recibe el color base, la normal, el punto, la configuración y la cámara; devuelve el color ya con iluminación aplicada.
- `color_plano(...)`: recibe el color base, la normal de la cara y el punto; devuelve el color del sombreado plano.
- `colores_gouraud(...)`: recibe el color base, las normales de los vértices y las posiciones; devuelve los colores iluminados de cada vértice.

## Rasterización — `graficacion/linea_bresenham.py`, `graficacion/rasterizar_triangulo.py`, `graficacion/framebuffer.py`

- `linea_bresenham(fb, x0, y0, x1, y1, color)`: recibe el búfer, los extremos de la línea y un color; dibuja la línea.
- `rasterizar_triangulo(fb, p0, p1, p2, c0, c1, c2)`: recibe el búfer, los tres vértices con su profundidad y los tres colores; rasteriza el triángulo.
- `Framebuffer`: mantiene los píxeles (`datos`) y la profundidad (`zbuf`), y permite limpiar, poner píxeles e guardar como PNG.

## Renderizado completo — `graficacion/renderizar.py`

`renderizar(modelo, estado, fb)` recibe el modelo cargado, el estado de la escena y el búfer, y se encarga de dibujar el cuadro completo.

El orden es: modelo → mundo → cámara → pantalla → por cada triángulo se decide el color (alambre, ambiental, plano o gouraud) → se rasteriza.

## Programa principal — `main.py`

- `estado_inicial(modo)`: devuelve el estado inicial de la escena.
- `bucle_interactivo(modelo, args)`: recibe el modelo y los argumentos, y arranca la ventana.
- `main()`: recibe los argumentos de la línea de comandos y decide si guarda una imagen o abre el bucle.

## Preguntas que podría hacer el profesor

1. **¿Por qué las normales se multiplican con `w = 0` y no con `w = 1`?**
   → Las normales se tratan como direcciones, no como puntos, así que con `w = 0` la traslación no las mueve.

2. **¿Qué pasa con los triángulos que están detrás de la cámara?**
   → Se descartan cuando la normal no apunta hacia la cámara o cuando el punto queda detrás del plano cercano.

3. **¿En qué se diferencia el sombreado plano del Gouraud?**
   → El plano calcula una sola iluminación por triángulo con la normal de la cara; el Gouraud calcula la iluminación en cada vértice y la interpola.

4. **¿Qué es el z-buffer y para qué sirve?**
   → Es la profundidad que se guarda por píxel; si entra un triángulo más cerca, se pinta y se actualiza.

5. **¿Cómo se pasa de las coordenadas del mundo a los píxeles?**
   → Modelo → mundo → cámara → proyección → división por `w` → NDC → píxeles.

6. **¿Cómo funciona el algoritmo de Bresenham?**
   → Recorre los ejes moviendo uno u otro en cada paso, acumulando un error para ir pegando los puntos.

7. **¿Qué son las coordenadas baricéntricas?**
   → Son los pesos que indican en qué medida cada vértice participa del triángulo; se usan para saber si un píxel está dentro y para interpolar colores.

8. **¿Por qué en la luz difusa se usa `max(0, N · L)`?**
   → Para que la luz solo influya cuando la normal forma un ángulo válido con la dirección de la luz.

9. **¿Qué hace la matriz de modelo `T · Ry · Rx · S`?**
   → Aplica primero la escala, luego las rotaciones y al final la traslación.

10. **¿Por qué se usa un búfer de píxeles en vez de dibujar directo sobre la pantalla?**
    → Para tener el control de los píxeles, el z-buffer y el guardado en PNG, sin depender de otras librerías.

## Resumen rápido

| Función | Archivo | Recibe | Devuelve |
|---|---|---|---|
| `sumar`, `restar`, `escalar`, `punto`, `cruz`, `longitud`, `normalizar` | `graficacion/vectores.py` | vectores | resultado |
| `identidad`, `multiplicar`, `mult_mat_vec`, `traslacion`, `escala`, `rotacion_x/y/z` | `graficacion/matrices.py` | matrices / vectores | matrices / vectores |
| `matriz_modelo`, `a_mundo`, `normales_a_mundo` | `graficacion/coordenadas_mundo.py` | escala, ángulos, posición, vértices | matriz / vértices / normales |
| `matriz_vista`, `a_camara` | `graficacion/coordenadas_camara.py` | cámara, objetivo, puntos | matriz / puntos |
| `matriz_proyeccion`, `a_pantalla` | `graficacion/coordenadas_pantalla.py` | FOV, cerca, lejos, puntos | matriz / píxeles |
| `calcular_normales`, `cargar_obj` | `graficacion/cargar_obj.py` | vértices, caras / ruta | normales / diccionario |
| `luz_ambiental`, `luz_difusa`, `luz_especular`, `color_con_luz`, `color_plano`, `colores_gouraud` | `graficacion/luz_*.py`, `graficacion/sombreado_*.py` | colores, normales, puntos | color / colores |
| `linea_bresenham` | `graficacion/linea_bresenham.py` | búfer, extremos, color | dibuja |
| `rasterizar_triangulo` | `graficacion/rasterizar_triangulo.py` | búfer, triángulo, colores | dibuja + z-buffer |
| `renderizar` | `graficacion/renderizar.py` | modelo, estado, búfer | dibuja el cuadro |
| `estado_inicial`, `bucle_interactivo`, `main` | `main.py` | args / modelo / modo | estado / None |
