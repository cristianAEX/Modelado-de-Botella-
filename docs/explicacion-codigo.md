# Guía para explicar el renderizador

## Recorrido de un cuadro

1. `main.py` llama a `aplicacion/main.py`. Allí se leen los argumentos y se carga `assets/botella.obj` una sola vez.
2. `cargar_obj` lee vértices y caras, convierte los índices a base cero y triangula los polígonos en abanico. `calcular_normales` suma los productos cruz de las caras incidentes y normaliza el resultado; las caras más grandes aportan más peso.
3. `estado_inicial` contiene modo, escala, giros, posición y giro automático. El bucle cambia ese estado mediante el teclado y llama a `renderizar` para cada cuadro.
4. `matriz_modelo` construye `M = T · Ry · Rx · S`. Con vectores columna se aplica primero S, después Rx, Ry y finalmente T. `a_mundo` transforma cada punto como `(x, y, z, 1)`.
5. `matriz_vista` construye una base ortonormal a partir de ojo, objetivo y arriba. `a_camara` transforma el mundo a una cámara que mira hacia −Z.
6. `matriz_proyeccion` aplica perspectiva. `a_pantalla` divide las coordenadas de recorte entre `w`, obtiene NDC y las transforma a píxeles. Invierte Y porque la pantalla crece hacia abajo.
7. `renderizar` descarta caras cuya normal apunta en sentido contrario a la cámara. Según el modo, calcula colores o dibuja las aristas con Bresenham.
8. `rasterizar_triangulo` recorre la caja del triángulo, usa pesos baricéntricos para decidir si un píxel está dentro e interpola profundidad y color. El z-buffer conserva la profundidad más cercana.
9. El búfer RGB terminado se entrega a `pygame.image.frombuffer`. `pygame` abre la ventana, recibe eventos, amplía la imagen y presenta los píxeles; no calcula las transformaciones ni el sombreado de la botella.

## Una función por archivo

Hay 44 funciones de producción, cada una definida en un archivo distinto. Las pruebas también tienen una sola función por archivo. Los módulos de compatibilidad solo importan las funciones individuales.

`Framebuffer` contiene los datos RGB y de profundidad. Su clase asigna funciones importadas a `__init__`, `limpiar`, `poner_pixel` y `guardar_png`. En Python, una función asignada a una clase se enlaza al objeto al llamarla como método; ese objeto se recibe en `self`. Así se conserva `fb.limpiar(color)` y cada implementación permanece en su archivo.

`guardar_png` usa `chunk_png`, también independiente. Esta función agrega longitud, tipo, datos y CRC a cada bloque del PNG. La compresión usa `zlib` de la biblioteca estándar.

El punto de entrada `main.py` no define funciones: importa y ejecuta la de `aplicacion/main.py`. El generador de respaldo tiene su propio `main` y llama al archivo separado `revolucionar.py`.

## Mapa de funciones

Los argumentos indican qué recibe cada función. Los puntos y vectores 3D son tuplas; las matrices son listas de listas 4 × 4. Los ángulos de rotación se expresan en radianes y el campo de visión en grados.

### Cálculo y dibujo

| Función y argumentos | Archivo | Resultado o efecto |
|---|---|---|
| `a_camara(puntos_mundo, V)` | [graficacion/a_camara.py](../graficacion/a_camara.py) | Lista de vértices en el espacio de cámara. |
| `a_mundo(vertices, M)` | [graficacion/a_mundo.py](../graficacion/a_mundo.py) | Lista de vértices transformados al mundo. |
| `a_pantalla(puntos_camara, P, ancho, alto, cerca)` | [graficacion/a_pantalla.py](../graficacion/a_pantalla.py) | Lista de (x, y, z) en pantalla; None para vértices antes del plano cercano. |
| `calcular_normales(vertices, caras)` | [graficacion/calcular_normales.py](../graficacion/calcular_normales.py) | Lista de normales suaves unitarias por vértice. |
| `cargar_obj(ruta)` | [graficacion/cargar_obj.py](../graficacion/cargar_obj.py) | Diccionario con vertices, normales, caras trianguladas y grupos. |
| `chunk_png(tipo, datos)` | [graficacion/chunk_png.py](../graficacion/chunk_png.py) | Bytes de un bloque PNG con longitud y CRC. |
| `color_con_luz(color_base, normal, posicion, cfg, pos_camara)` | [graficacion/color_con_luz.py](../graficacion/color_con_luz.py) | RGB: color base por ambiental y difusa, más brillo blanco. |
| `color_plano(color_base, normal_cara, centro, cfg, pos_camara)` | [graficacion/color_plano.py](../graficacion/color_plano.py) | Un RGB por cara, calculado con su normal y centro. |
| `color_de_grupo(nombre)` | [graficacion/config.py](../graficacion/config.py) | RGB base de un grupo: tapa roja o color predeterminado. |
| `cruz(a, b)` | [graficacion/cruz.py](../graficacion/cruz.py) | Vector perpendicular; se usa en normales y base de cámara. |
| `escala(sx, sy, sz)` | [graficacion/escala.py](../graficacion/escala.py) | Matriz de escala en X, Y y Z. |
| `escalar(v, k)` | [graficacion/escalar.py](../graficacion/escalar.py) | Vector multiplicado por un escalar. |
| `guardar_png(self, ruta)` | [graficacion/guardar_png.py](../graficacion/guardar_png.py) | Escribe a disco un PNG del búfer; no necesita pygame. |
| `identidad()` | [graficacion/identidad.py](../graficacion/identidad.py) | Matriz identidad 4 × 4. |
| `inicializar_framebuffer(self, ancho, alto)` | [graficacion/inicializar_framebuffer.py](../graficacion/inicializar_framebuffer.py) | Inicializa ancho, alto, bytearray RGB y profundidades infinitas. |
| `limpiar_framebuffer(self, color)` | [graficacion/limpiar_framebuffer.py](../graficacion/limpiar_framebuffer.py) | Rellena el fondo y reinicia la profundidad a infinito. |
| `linea_bresenham(fb, x0, y0, x1, y1, color)` | [graficacion/linea_bresenham.py](../graficacion/linea_bresenham.py) | Modifica los píxeles del búfer para dibujar una arista. |
| `longitud(v)` | [graficacion/longitud.py](../graficacion/longitud.py) | Número: magnitud del vector. |
| `luz_ambiental(ka)` | [graficacion/luz_ambiental.py](../graficacion/luz_ambiental.py) | Intensidad ambiental constante ka. |
| `luz_difusa(normal, dir_luz, kd)` | [graficacion/luz_difusa.py](../graficacion/luz_difusa.py) | Intensidad kd · max(0, N · L). |
| `luz_especular(normal, dir_luz, dir_vista, ks, brillo)` | [graficacion/luz_especular.py](../graficacion/luz_especular.py) | Intensidad ks · max(0, N · H)^brillo, con H normalizado. |
| `matriz_modelo(esc, ang_x, ang_y, pos)` | [graficacion/matriz_modelo.py](../graficacion/matriz_modelo.py) | Matriz T · Ry · Rx · S para objeto → mundo. |
| `matriz_proyeccion(fov_grados, aspecto, cerca, lejos)` | [graficacion/matriz_proyeccion.py](../graficacion/matriz_proyeccion.py) | Matriz de perspectiva con FOV, aspecto, cerca y lejos. |
| `matriz_vista(ojo, objetivo, arriba=(0.0, 1.0, 0.0))` | [graficacion/matriz_vista.py](../graficacion/matriz_vista.py) | Matriz look-at de mundo → cámara. |
| `mult_mat_vec(m, v)` | [graficacion/mult_mat_vec.py](../graficacion/mult_mat_vec.py) | Vector homogéneo de cuatro componentes. |
| `multiplicar(a, b)` | [graficacion/multiplicar.py](../graficacion/multiplicar.py) | Matriz A · B; el orden importa. |
| `normales_a_mundo(normales, M)` | [graficacion/normales_a_mundo.py](../graficacion/normales_a_mundo.py) | Normales renormalizadas en el mundo; se usa escala uniforme positiva. |
| `normalizar(v)` | [graficacion/normalizar.py](../graficacion/normalizar.py) | Vector unitario; devuelve cero si el vector tiene longitud cero. |
| `poner_pixel(self, x, y, color)` | [graficacion/poner_pixel.py](../graficacion/poner_pixel.py) | Escribe un RGB si las coordenadas están dentro del búfer. |
| `punto(a, b)` | [graficacion/punto.py](../graficacion/punto.py) | Número: producto punto, usado para ángulos y proyecciones. |
| `rasterizar_triangulo(fb, p0, p1, p2, c0, c1, c2)` | [graficacion/rasterizar_triangulo.py](../graficacion/rasterizar_triangulo.py) | Modifica píxeles y z-buffer si el triángulo está más cerca. |
| `renderizar(modelo, estado, fb)` | [graficacion/renderizar.py](../graficacion/renderizar.py) | No devuelve una imagen nueva: dibuja el cuadro en el búfer recibido. |
| `restar(a, b)` | [graficacion/restar.py](../graficacion/restar.py) | Vector diferencia; permite construir direcciones entre puntos. |
| `rotacion_x(ang)` | [graficacion/rotacion_x.py](../graficacion/rotacion_x.py) | Matriz de rotación alrededor de X. |
| `rotacion_y(ang)` | [graficacion/rotacion_y.py](../graficacion/rotacion_y.py) | Matriz de rotación alrededor de Y. |
| `rotacion_z(ang)` | [graficacion/rotacion_z.py](../graficacion/rotacion_z.py) | Matriz de rotación alrededor de Z. |
| `colores_gouraud(color_base, normales_vertice, posiciones, cfg, pos_camara)` | [graficacion/sombreado_gouraud.py](../graficacion/sombreado_gouraud.py) | Tres colores, uno por vértice, que después interpola el rasterizador. |
| `sumar(a, b)` | [graficacion/sumar.py](../graficacion/sumar.py) | Vector suma componente a componente. |
| `traslacion(tx, ty, tz)` | [graficacion/traslacion.py](../graficacion/traslacion.py) | Matriz de desplazamiento. |

### Aplicación

| Función y argumentos | Archivo | Resultado o efecto |
|---|---|---|
| `bucle_interactivo(modelo, args)` | [aplicacion/bucle_interactivo.py](../aplicacion/bucle_interactivo.py) | Procesa eventos y teclas, dibuja cuadros y presenta la ventana hasta salir. |
| `estado_inicial(modo)` | [aplicacion/estado_inicial.py](../aplicacion/estado_inicial.py) | Diccionario de modo, escala, rotaciones, posición y giro automático. |
| `main()` | [aplicacion/main.py](../aplicacion/main.py) | Lee argumentos y ejecuta captura o ventana. |

### Generador de respaldo

| Función y argumentos | Archivo | Resultado o efecto |
|---|---|---|
| `main()` | [herramientas/generar_botella_obj.py](../herramientas/generar_botella_obj.py) | Genera el OBJ de respaldo; sobrescribe assets/botella.obj. |
| `revolucionar(perfil, segmentos, vertices, caras)` | [herramientas/revolucionar.py](../herramientas/revolucionar.py) | Agrega vértices y caras a las listas recibidas; solo para el modelo de respaldo. |

## Iluminación y sombreado

- Ambiental: el color base se multiplica por `KA`; no depende de la orientación de la superficie.
- Difusa de Lambert: `KD * max(0, N · L)`. Normal y dirección de luz deben ser unitarias. Una superficie que apunta en dirección opuesta a la luz no recibe contribución difusa.
- Especular de Blinn-Phong: se calcula `H = normalizar(L + V)` y después `KS * max(0, N · H)^BRILLO`. V apunta del punto hacia la cámara. Este brillo es una contribución de iluminación; no significa que se esté haciendo sombreado Phong por píxel.
- Plano: un color para todo el triángulo, usando su normal de cara y su centro.
- Gouraud: la iluminación se evalúa en los tres vértices con sus normales suaves. El rasterizador interpola esos colores en pantalla.

El alambre dibuja aristas de caras orientadas hacia la cámara. El z-buffer se aplica a los triángulos rellenos; las líneas usan directamente `poner_pixel`.

## Controles y demostración

1. Ejecutar `python main.py` y comprobar que se vean cuerpo y tapa.
2. Pulsar `1`, `2`, `3` y `4` para mostrar alambre, ambiental, plano y Gouraud.
3. Pulsar Espacio para pausar el giro automático y usar las flechas para rotar.
4. Mover con WASD y acercar/alejar con QE.
5. Pulsar R: restablece posición y rotaciones, conserva el modo y activa el giro automático.
6. Salir con Esc. Ejecutar `python main.py --guardar foto.png` para comprobar la captura sin ventana.

## Preguntas para la revisión oral

1. **¿Qué hace Blender y qué hace nuestro programa?** Blender crea la geometría y exporta el OBJ. Python carga esa geometría, transforma sus vértices, calcula la luz y rasteriza los píxeles.
2. **¿Por qué usamos coordenadas homogéneas?** Una matriz 4 × 4 permite combinar escala, rotación y traslación. Los puntos usan w = 1 y las direcciones w = 0 para evitar que la traslación las desplace.
3. **¿En qué orden se aplican T · Ry · Rx · S?** De derecha a izquierda sobre un vector columna: escala, rotación X, rotación Y y traslación.
4. **¿Cómo se obtienen las normales?** Con el producto cruz de dos aristas de cada triángulo. Para Gouraud se acumulan las contribuciones de las caras en cada vértice y se normalizan.
5. **¿Qué hace look-at?** Construye los ejes derecha, arriba y frente de la cámara a partir de ojo y objetivo, y expresa los puntos del mundo en esa base.
6. **¿Por qué se divide entre w?** Para pasar de las coordenadas de recorte a NDC y producir la disminución de tamaño aparente con la distancia. Después el viewport convierte NDC a píxeles.
7. **¿Cómo se diferencia una cara trasera de geometría detrás de la cámara?** La cara trasera se detecta con la normal y la dirección hacia la cámara. La posición respecto al plano cercano se verifica en el espacio de cámara/proyección. Son comprobaciones distintas.
8. **¿Qué son las baricéntricas?** Pesos de los tres vértices que suman uno. Indican si el centro del píxel está dentro del triángulo y permiten interpolar color y profundidad.
9. **¿Para qué sirve el z-buffer?** Guarda la profundidad más cercana por píxel. Un fragmento más lejano no reemplaza al que ya está visible.
10. **¿En qué se diferencian plano y Gouraud?** Plano calcula un color por cara; Gouraud calcula colores en los vértices y los interpola.
11. **¿Por qué se limita N · L con max(0, ...)?** Para que la contribución difusa no sea negativa cuando la normal apunta en sentido opuesto a la luz.
12. **¿Qué hace realmente pygame?** Ventana, teclado/eventos, ampliación del búfer y presentación, incluido el texto de modo y FPS. El cálculo del objeto se hace antes de entregarle la imagen.
13. **¿Por qué hay módulos como vectores.py si ya hay una función por archivo?** Son importaciones de compatibilidad. La definición de cada operación está en su archivo y se comprueba mediante una prueba AST.
14. **¿Por qué Framebuffer asigna funciones a sus atributos de clase?** Para conservar la llamada como método y mantener cada implementación en un archivo independiente. Python enlaza el objeto al primer argumento self.

## Alcance y límites del código

- Las normales se transforman con w = 0 y se renormalizan. Es válido para las rotaciones y la escala uniforme positiva usadas aquí. Una escala no uniforme requeriría la inversa transpuesta de la parte lineal de M.
- Si un vértice no supera el plano cercano, se descarta el triángulo completo. No se implementa el recorte geométrico completo contra el volumen de visión; al acercar demasiado la botella pueden desaparecer caras.
- Los colores de Gouraud se interpolan linealmente en pantalla. No se aplica corrección de perspectiva al color.

## Comprobaciones antes de presentar

```bash
python -m unittest discover -s tests -v
python main.py
```

La suite comprueba matrices, lectura del OBJ, dibujo de los cuatro modos, una función por archivo, escritura PNG y uso desde otra carpeta. También debe probarse la ventana en el Ubuntu donde se hará la demostración. La aceptación de pygame como ventana/entrada queda sujeta a la confirmación del profesor.
