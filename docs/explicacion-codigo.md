# Guía para explicar el código al profesor

Este documento explica, función por función, el pipeline de renderizado 3D de la botella,
con qué recibe cada función, qué devuelve y cómo se conecta con las etapas siguientes.

## Organización del código

Cada función del pipeline vive en su propio módulo dentro de `graficacion/`:

| Función(s) | Archivo |
|---|---|
| `sumar`, `restar`, `escalar`, `punto`, `cruz`, `longitud`, `normalizar` | `graficacion/vectores.py` |
| `identidad`, `multiplicar`, `mult_mat_vec`, `traslacion`, `escala`, `rotacion_x`, `rotacion_y`, `rotacion_z` | `graficacion/matrices.py` |
| `matriz_modelo`, `a_mundo`, `normales_a_mundo` | `graficacion/coordenadas_mundo.py` |
| `matriz_vista`, `a_camara` | `graficacion/coordenadas_camara.py` |
| `matriz_proyeccion`, `a_pantalla` | `graficacion/coordenadas_pantalla.py` |
| `calcular_normales`, `cargar_obj` | `graficacion/cargar_obj.py` |
| `luz_ambiental`, `luz_difusa`, `luz_especular` | `graficacion/luz_*.py` |
| `color_con_luz`, `color_plano`, `colores_gouraud` | `graficacion/sombreado_*.py` |
| `linea_bresenham` | `graficacion/linea_bresenham.py` |
| `rasterizar_triangulo` | `graficacion/rasterizar_triangulo.py` |
| `Framebuffer` | `graficacion/framebuffer.py` |
| `renderizar` | `graficacion/renderizar.py` |
| Parámetros de escena / cámara / iluminación / colores | `graficacion/config.py` |
| `estado_inicial`, `bucle_interactivo`, `main` | `main.py` |
| `revolucionar`, `main` | `herramientas/generar_botella_obj.py` |

---

## 1. Vectores — `graficacion/vectores.py`

Operaciones básicas con triples `(x, y, z)`.

- **`sumar(a, b)`** → recibe dos vectores, devuelve su suma componente a componente.
- **`restar(a, b)`** → recibe dos vectores, devuelve la resta.
- **`escalar(v, k)`** → recibe un vector y un número, devuelve el producto.
- **`punto(a, b)`** → recibe dos vectores, devuelve el producto punto (un escalar).
- **`cruz(a, b)`** → recibe dos vectores, devuelve el vector perpendicular (producto cruz).
- **`longitud(v)`** → recibe un vector, devuelve su módulo (`sqrt`).
- **`normalizar(v)`** → recibe un vector, devuelve `v / longitud` (o `(0,0,0)` si es cero).

**Conexión:** las usan las etapas de normales, iluminación y coordenadas para calcular
ángulos, planos y direcciones.

## 2. Matrices — `graficacion/matrices.py`

Matrices 4x4 en coordenadas homogéneas (filas).

- **`identidad()`** → matriz identidad.
- **`multiplicar(a, b)`** → recibe dos matrices, devuelve `A * B` (aplica primero `B`).
- **`mult_mat_vec(m, v)`** → recibe una matriz y un vector `(x, y, z, w)`, devuelve el vector
  resultante `(x, y, z, w)`.
- **`traslacion(tx, ty, tz)`** → recibe desplazamiento, devuelve matriz de traslación.
- **`escala(sx, sy, sz)`** → recibe escala, devuelve matriz de escala.
- **`rotacion_x(ang)`**, **`rotacion_y(ang)`**, **`rotacion_z(ang)`** → reciben un ángulo y
  devuelven la matriz de rotación correspondiente.

**Conexión:** las usan las etapas de modelo, cámara y proyección para transformar puntos.

## 3. Coordenadas

### 3.1 Mundo — `graficacion/coordenadas_mundo.py`

- **`matriz_modelo(esc, ang_x, ang_y, pos)`** → recibe escala, ángulos en X/Y y posición;
  devuelve la matriz `M = T · Ry · Rx · S`.
- **`a_mundo(vertices, M)`** → recibe vértices del OBJ y la matriz `M`; devuelve los vértices
  ya transformados al mundo.
- **`normales_a_mundo(normales, M)`** → recibe normales y `M`; devuelve normales en el mundo
  (rotación, sin traslación).

**Conexión:** convierten el objeto al espacio del mundo antes de la cámara.

### 3.2 Cámara — `graficacion/coordenadas_camara.py`

- **`matriz_vista(ojo, objetivo, arriba)`** → recibe posición de la cámara y objetivo; devuelve
  la matriz look-at (base ortonormal derecha/arriba/frente).
- **`a_camara(puntos_mundo, V)`** → recibe puntos en mundo y la matriz de vista; devuelve los
  puntos en coordenadas de la cámara.

**Conexión:** transforman el mundo al espacio de la cámara (que mira hacia -Z).

### 3.3 Pantalla — `graficacion/coordenadas_pantalla.py`

- **`matriz_proyeccion(fov_grados, aspecto, cerca, lejos)`** → recibe FOV, aspecto, plano
  cercano y lejano; devuelve la matriz de proyección en perspectiva.
- **`a_pantalla(puntos_camara, P, ancho, alto, cerca)`** → recibe puntos en cámara, matriz de
  proyección, tamaño de pantalla y `cerca`; devuelve `(x, y, z)` en píxeles o `None` si queda
  detrás del plano cercano.

**Conexión:** convierten cámara → recorte → NDC → píxeles.

## 4. Carga del OBJ — `graficacion/cargar_obj.py`

- **`calcular_normales(vertices, caras)`** → recibe vértices y triángulos; devuelve la normal
  suave por vértice (promedio de las normales de las caras que comparten).
- **`cargar_obj(ruta)`** → recibe la ruta del `.obj`; devuelve un diccionario con
  `vertices`, `normales`, `caras` (trianguladas) y `grupos`.

**Conexión:** el diccionario alimenta a `renderizar`.

## 5. Iluminación — `graficacion/luz_ambiental.py`, `graficacion/luz_difusa.py`,
`graficacion/luz_especular.py`, `graficacion/sombreado_plano.py`, `graficacion/sombreado_gouraud.py`

- **`luz_ambiental(ka)`** (luz_ambiental.py) → recibe la intensidad ambiental `ka`; devuelve
  la misma (luz constante).
- **`luz_difusa(normal, dir_luz, kd)`** (luz_difusa.py) → recibe normal, dirección de la luz y
  coeficiente `kd`; devuelve `kd * max(0, N·L)`.
- **`luz_especular(normal, dir_luz, dir_vista, ks, brillo)`** (luz_especular.py) → recibe
  normal, luz, dirección a la vista, `ks` y brillo; devuelve el brillo Blinn-Phong.
- **`color_con_luz(color_base, normal, posicion, cfg, pos_camara)`** (sombreado_plano.py) →
  recibe color base, normal, punto, configuración y cámara; devuelve el color con
  ambiental + difusa + especular.
- **`color_plano(color_base, normal_cara, centro, cfg, pos_camara)`** → recibe color base, normal
  de la cara y punto; devuelve el color del sombreado plano.
- **`colores_gouraud(color_base, normales_vertice, posiciones, cfg, pos_camara)`** → recibe
  color base, normales por vértice y posiciones; devuelve la lista de 3 colores iluminados por
  vértice para Gouraud.

**Conexión:** se consumen desde `renderizar` según el modo (ambiental, plano o gouraud).

## 6. Rasterización — `graficacion/linea_bresenham.py`, `graficacion/rasterizar_triangulo.py`,
`graficacion/framebuffer.py`

- **`linea_bresenham(fb, x0, y0, x1, y1, color)`** (linea_bresenham.py) → recibe el búfer, los
  extremos y un color; dibuja la línea recorriendo píxeles con el algoritmo de Bresenham.
- **`rasterizar_triangulo(fb, p0, p1, p2, c0, c1, c2)`** (rasterizar_triangulo.py) → recibe el
  búfer, los 3 vértices con `(x, y, z)` y los 3 colores; rasteriza con coordenadas
  baricéntricas y z-buffer.
- **`Framebuffer`** (framebuffer.py): `limpiar(color)`, `poner_pixel(x, y, color)`,
  `guardar_png(ruta)`; mantiene `datos` (RGB) y `zbuf` (profundidad).

**Conexión:** `renderizar` pasa los triángulos ya convertidos a píxeles.

## 7. Renderizado completo — `graficacion/renderizar.py`

- **`renderizar(modelo, estado, fb)`** → recibe el modelo cargado, el estado de la escena y el
  búfer; devuelve `None` (modifica `fb`).

Flujo interno: objeto → mundo (`matriz_modelo`, `a_mundo`) → cámara (`matriz_vista`, `a_camara`)
→ pantalla (`matriz_proyeccion`, `a_pantalla`) → por triángulo: alambre / ambiental / plano /
Gouraud → `rasterizar_triangulo` (con z-buffer).

## 8. Programa principal — `main.py`

- **`estado_inicial(modo)`** → devuelve el diccionario inicial (`modo`, `esc`, `ang_x`, `ang_y`,
  `pos`, `auto`).
- **`bucle_interactivo(modelo, args)`** → recibe el modelo y los argumentos; inicializa pygame,
  monta el bucle de eventos/teclas y vuelve a renderizar.
- **`main()`** → parsea argumentos (`--obj`, `--modo`, `--ancho`, `--alto`, `--zoom`, `--guardar`,
  `--angulo`, `--inclinacion`) y orquesta: carga OBJ + guarda PNG o abre ventana.

## 9. Preguntas que podría hacer el profesor (con respuestas breves)

1. **¿Por qué las normales se multiplican con `w = 0` en vez de `w = 1`?**
   → Las normales son *direcciones*, no puntos. Con `w = 0` la traslación no las cambia, solo la
   rotación/ escala, que es lo que corresponde.

2. **¿Qué pasa con los triángulos que están detrás de la cámara?**
   → Se descartan si la normal no apunta hacia la cámara (`N · (cámara - centro) <= 0`) o si el
   punto queda detrás del plano cercano (`w <= cerca`).

3. **¿En qué se diferencia el sombreado plano del Gouraud?**
   → El plano calcula una sola iluminación por triángulo usando la normal de la cara; Gouraud
   calcula la iluminación en cada vértice (con normal suave) y la interpola en el triángulo.

4. **¿Qué es el z-buffer y para qué sirve?**
   → Es la profundidad por píxel. Si el z del nuevo triángulo es menor que el guardado, se pinta y
   se actualiza; así solo se ve el más cercano.

5. **¿Cómo se pasa de mundo a píxeles?**
   → Modelo → mundo → cámara (look-at) → proyección (perspectiva) → división por `w` → NDC →
   viewport → píxeles.

6. **¿Cómo funciona el algoritmo de Bresenham?**
   → Acumula un error y decide en qué eje moverse (X o Y) en cada paso, con enteros, para dibujar
   la línea más cercana a la ideal.

7. **¿Qué son las coordenadas baricéntricas?**
   → Son los pesos `(w0, w1, w2)` que indican qué tan dentro del triángulo está el píxel
   (áreas relativas). Sirven para el testeo de dentro/fuera y para interpolar colores.

8. **¿Por qué `max(0, N · L)` en la luz difusa?**
   → La luz solo incide si la normal forma ángulo agudo con la dirección a la luz; el `max(0, ·)`
   evita que la luz "empuje" desde detrás.

9. **¿Qué hace la matriz de modelo `T · Ry · Rx · S`?**
   → Primero escala, luego rota en Y y X, y al final traslada: el orden importa porque se aplica
   de derecha a izquierda.

10. **¿Por qué se usa un Framebuffer en vez de dibujar directamente en pygame?**
    → Para tener buffer de píxeles propio, z-buffer y guardado a PNG sin dependencias externas; es
    lo que permite `--guardar` y las pruebas sin ventana.

---

## 10. Resumen rápido de cada función

(Simplificado: función → archivo → qué recibe → qué devuelve.)

| Función | Archivo | Recibe | Devuelve |
|---|---|---|---|
| `sumar` / `restar` / `escalar` / `punto` / `cruz` / `longitud` / `normalizar` | `graficacion/vectores.py` | vectores / escalares | resultado |
| `identidad` / `multiplicar` / `mult_mat_vec` / `traslacion` / `escala` / `rotacion_x/y/z` | `graficacion/matrices.py` | matrices / vectores | matrices / vectores |
| `matriz_modelo` / `a_mundo` / `normales_a_mundo` | `graficacion/coordenadas_mundo.py` | escala, ángulos, posición, vértices | matriz / vértices / normales |
| `matriz_vista` / `a_camara` | `graficacion/coordenadas_camara.py` | cámara, objetivo, puntos | matriz / puntos |
| `matriz_proyeccion` / `a_pantalla` | `graficacion/coordenadas_pantalla.py` | FOV, cerca, lejos, puntos | matriz / píxeles |
| `calcular_normales` / `cargar_obj` | `graficacion/cargar_obj.py` | vértices, caras / ruta | normales / diccionario |
| `luz_ambiental` / `luz_difusa` / `luz_especular` / `color_con_luz` / `color_plano` / `colores_gouraud` | `graficacion/luz_*.py`, `graficacion/sombreado_*.py` | ... | color / colores |
| `linea_bresenham` | `graficacion/linea_bresenham.py` | fb, puntos, color | dibuja |
| `rasterizar_triangulo` | `graficacion/rasterizar_triangulo.py` | fb, triángulo, colores | dibuja + z-buffer |
| `renderizar` | `graficacion/renderizar.py` | modelo, estado, fb | dibuja el cuadro |
| `estado_inicial` / `bucle_interactivo` / `main` | `main.py` | ... | estado / None |
