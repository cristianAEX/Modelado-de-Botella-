# Guía del código y de la revisión oral

El punto de entrada es `main.py`, que llama a `aplicacion/main.py`. Se carga el OBJ una vez y se elige ventana, captura o secuencia. El bucle recibe eventos, modifica el estado, selecciona la muestra de animación y llama a `renderizar`.

## Orden de cálculo

1. `cargar_obj` lee vértices y caras, triangula y calcula normales y centro del modelo.
2. `matriz_modelo` construye T(pos) T(pivote) Rz Ry Rx S T(-pivote). `a_mundo` transforma puntos; `normales_a_mundo` transforma y renormaliza direcciones con w=0.
3. `matriz_vista` y `a_camara` expresan los vértices desde la cámara.
4. `matriz_proyeccion` y `a_clip` producen coordenadas homogéneas de cuatro componentes.
5. `recortar_poligono` corta contra los seis planos, interpolando todos los atributos; `triangular_poligono` produce los triángulos resultantes.
6. `clip_a_ndc` divide XYZ entre w; `ndc_a_pantalla` transforma NDC a píxeles.
7. El modo decide entre aristas, iluminación ambiental, plano, Gouraud o evaluación por píxel de Phong/Blinn-Phong.
8. `rasterizar_triangulo` calcula baricéntricas, profundidad y pesos corregidos por perspectiva; pinta los fragmentos visibles.
9. `presentar_cuadro` ajusta la imagen sin distorsión y dibuja los controles de interfaz. Pygame presenta los píxeles terminados.

## Funciones independientes

Cada función de producción y de prueba está definida en su archivo. Los módulos de compatibilidad solo reúnen importaciones. Los cuatro métodos de `Framebuffer` se asignan desde funciones importadas, de modo que Python enlaza el objeto al argumento self y conserva la llamada `fb.limpiar(...)`.

La tabla enumera todas las funciones de producción y sus argumentos. Las funciones que modifican estado o búfer actúan sobre los datos recibidos; las transformaciones devuelven valores nuevos. El mapa de los requisitos y las ecuaciones están en [requisitos-adicionales.md](requisitos-adicionales.md).

## graficacion

| Función y argumentos | Archivo | Tarea |
|---|---|---|
| `a_camara(puntos_mundo, V)` | [graficacion/a_camara.py](../graficacion/a_camara.py) | Función a_camara. |
| `a_clip(puntos_camara, P)` | [graficacion/a_clip.py](../graficacion/a_clip.py) | Cámara -> coordenadas homogéneas de recorte, antes de dividir entre w. |
| `a_mundo(vertices, M)` | [graficacion/a_mundo.py](../graficacion/a_mundo.py) | Aplica M a cada vértice (x, y, z, 1). |
| `a_pantalla(puntos_camara, P, ancho, alto, cerca)` | [graficacion/a_pantalla.py](../graficacion/a_pantalla.py) | Adaptador para proyectar puntos; el renderizador recorta polígonos por separado. |
| `calcular_normales(vertices, caras)` | [graficacion/calcular_normales.py](../graficacion/calcular_normales.py) | Normal suave por vértice: promedio de las normales de las caras que lo comparten. |
| `cargar_obj(ruta)` | [graficacion/cargar_obj.py](../graficacion/cargar_obj.py) | Lee v / o / g / f de un .obj. Triangula las caras de más de 3 lados. |
| `centro_modelo(vertices)` | [graficacion/centro_modelo.py](../graficacion/centro_modelo.py) | Centro de la caja del modelo para girar sin desplazarlo fuera de cámara. |
| `chunk_png(tipo, datos)` | [graficacion/chunk_png.py](../graficacion/chunk_png.py) | Codifica un bloque PNG con su longitud y CRC. |
| `clip_a_ndc(clip)` | [graficacion/clip_a_ndc.py](../graficacion/clip_a_ndc.py) | División de perspectiva: (x, y, z, w) -> (x/w, y/w, z/w). |
| `color_con_luz(color_base, normal, posicion, cfg, pos_camara, modelo='blinn-phong')` | [graficacion/color_con_luz.py](../graficacion/color_con_luz.py) | Ambiental + difusa + especular evaluadas en un punto con su normal. |
| `color_plano(color_base, normal_cara, centro, cfg, pos_camara)` | [graficacion/color_plano.py](../graficacion/color_plano.py) | Función color_plano. |
| `color_de_grupo(nombre)` | [graficacion/config.py](../graficacion/config.py) | Parámetros de escena, cámara e iluminación. |
| `cruz(a, b)` | [graficacion/cruz.py](../graficacion/cruz.py) | Producto cruz. |
| `distancia_plano(clip, plano)` | [graficacion/distancia_plano.py](../graficacion/distancia_plano.py) | Evalúa el semiespacio de un plano homogéneo; dentro si el resultado es >= 0. |
| `escala(sx, sy, sz)` | [graficacion/escala.py](../graficacion/escala.py) | Función escala. |
| `escalar(v, k)` | [graficacion/escalar.py](../graficacion/escalar.py) | Función escalar. |
| `guardar_png(self, ruta)` | [graficacion/guardar_png.py](../graficacion/guardar_png.py) | Escribe un PNG sin usar librerías externas (zlib + struct). |
| `identidad()` | [graficacion/identidad.py](../graficacion/identidad.py) | Función identidad. |
| `iluminar_fragmento(atributos, material)` | [graficacion/iluminar_fragmento.py](../graficacion/iluminar_fragmento.py) | Renormaliza la normal interpolada y evalúa la luz en el píxel visible. |
| `inicializar_framebuffer(self, ancho, alto)` | [graficacion/inicializar_framebuffer.py](../graficacion/inicializar_framebuffer.py) | Operación del búfer: inicializar_framebuffer. |
| `interpolar_atributos(vertices, pesos)` | [graficacion/interpolar_atributos.py](../graficacion/interpolar_atributos.py) | Interpola posición y normal con pesos previamente corregidos por perspectiva. |
| `interpolar_vertice(a, b, t)` | [graficacion/interpolar_vertice.py](../graficacion/interpolar_vertice.py) | Interpola posición de recorte, posición mundial, normal y color en una arista. |
| `limpiar_framebuffer(self, color)` | [graficacion/limpiar_framebuffer.py](../graficacion/limpiar_framebuffer.py) | Operación del búfer: limpiar_framebuffer. |
| `linea_bresenham(fb, x0, y0, x1, y1, color)` | [graficacion/linea_bresenham.py](../graficacion/linea_bresenham.py) | Rasterizado de líneas (algoritmo de Bresenham) para la vista de rejilla/wireframe. |
| `longitud(v)` | [graficacion/longitud.py](../graficacion/longitud.py) | Función longitud. |
| `luz_ambiental(ka)` | [graficacion/luz_ambiental.py](../graficacion/luz_ambiental.py) | Luz ambiental: intensidad constante, sin depender de la geometría. |
| `luz_difusa(normal, dir_luz, kd)` | [graficacion/luz_difusa.py](../graficacion/luz_difusa.py) | Luz difusa (Lambert): depende del ángulo entre la normal y la dirección a la luz. |
| `luz_especular(normal, dir_luz, dir_vista, ks, brillo)` | [graficacion/luz_especular.py](../graficacion/luz_especular.py) | Brillo especular (Blinn-Phong) usando el vector medio entre luz y vista. |
| `luz_especular_phong(normal, dir_luz, dir_vista, ks, brillo)` | [graficacion/luz_especular_phong.py](../graficacion/luz_especular_phong.py) | Phong: reflexión R = 2(N.L)N - L, seguida de ks * max(0, R.V)^brillo. |
| `matriz_modelo(esc, ang_x, ang_y, pos, ang_z=0.0, pivote=(0.0, 0.0, 0.0))` | [graficacion/matriz_modelo.py](../graficacion/matriz_modelo.py) | M = T(pos) T(pivote) Rz Ry Rx S T(-pivote); conserva el origen del OBJ. |
| `matriz_proyeccion(fov_grados, aspecto, cerca, lejos)` | [graficacion/matriz_proyeccion.py](../graficacion/matriz_proyeccion.py) | Proyección en perspectiva (el w resultante es -z de la cámara). |
| `matriz_vista(ojo, objetivo, arriba=(0.0, 1.0, 0.0))` | [graficacion/matriz_vista.py](../graficacion/matriz_vista.py) | Cámara en 'ojo' mirando a 'objetivo'. En el espacio de vista la cámara mira hacia -Z. |
| `mult_mat_vec(m, v)` | [graficacion/mult_mat_vec.py](../graficacion/mult_mat_vec.py) | Multiplica una matriz 4x4 por un vector homogéneo (x, y, z, w). |
| `multiplicar(a, b)` | [graficacion/multiplicar.py](../graficacion/multiplicar.py) | Devuelve A * B (se aplica primero B y luego A sobre un vector columna). |
| `ndc_a_pantalla(ndc, ancho, alto)` | [graficacion/ndc_a_pantalla.py](../graficacion/ndc_a_pantalla.py) | Viewport: coordenadas normalizadas -> píxeles y profundidad. |
| `normales_a_mundo(normales, M)` | [graficacion/normales_a_mundo.py](../graficacion/normales_a_mundo.py) | Transforma con w = 0 y renormaliza; admite rotación y escala uniforme positiva. |
| `normalizar(v)` | [graficacion/normalizar.py](../graficacion/normalizar.py) | Función normalizar. |
| `poner_pixel(self, x, y, color)` | [graficacion/poner_pixel.py](../graficacion/poner_pixel.py) | Operación del búfer: poner_pixel. |
| `punto(a, b)` | [graficacion/punto.py](../graficacion/punto.py) | Producto punto. |
| `rasterizar_triangulo(fb, p0, p1, p2, c0, c1, c2, atributos=None, material=None)` | [graficacion/rasterizar_triangulo.py](../graficacion/rasterizar_triangulo.py) | Phong/Blinn-Phong interpolan N y posición y evalúan luz en cada píxel visible. |
| `recortar_poligono(vertices)` | [graficacion/recortar_poligono.py](../graficacion/recortar_poligono.py) | Sutherland-Hodgman en clip space: -w <= x,y,z <= w, antes de dividir. |
| `renderizar(modelo, estado, fb)` | [graficacion/renderizar.py](../graficacion/renderizar.py) | Dibuja un cuadro en CPU; conserva w hasta terminar el recorte homogéneo. |
| `restar(a, b)` | [graficacion/restar.py](../graficacion/restar.py) | Función restar. |
| `rotacion_x(ang)` | [graficacion/rotacion_x.py](../graficacion/rotacion_x.py) | Función rotacion_x. |
| `rotacion_y(ang)` | [graficacion/rotacion_y.py](../graficacion/rotacion_y.py) | Función rotacion_y. |
| `rotacion_z(ang)` | [graficacion/rotacion_z.py](../graficacion/rotacion_z.py) | Función rotacion_z. |
| `colores_gouraud(color_base, normales_vertice, posiciones, cfg, pos_camara)` | [graficacion/sombreado_gouraud.py](../graficacion/sombreado_gouraud.py) | Sombreado de GOURAUD: se ilumina en cada vértice y el color se interpola en el triángulo. |
| `sumar(a, b)` | [graficacion/sumar.py](../graficacion/sumar.py) | Función sumar. |
| `traslacion(tx, ty, tz)` | [graficacion/traslacion.py](../graficacion/traslacion.py) | Función traslacion. |
| `triangular_poligono(vertices)` | [graficacion/triangular_poligono.py](../graficacion/triangular_poligono.py) | Triangula en abanico el polígono convexo producido por el recorte. |

## aplicacion

| Función y argumentos | Archivo | Tarea |
|---|---|---|
| `abrir_ventana(pygame, args, tamano=None)` | [aplicacion/abrir_ventana.py](../aplicacion/abrir_ventana.py) | Ventana redimensionable en escritorio y tamaño nativo en Android/Pydroid. |
| `actualizar_animacion(estado, dt)` | [aplicacion/actualizar_animacion.py](../aplicacion/actualizar_animacion.py) | Selecciona el cuadro por tiempo real; el ciclo dura 120/24 = 5 segundos. |
| `actualizar_teclado(pygame, teclas, estado, dt)` | [aplicacion/actualizar_teclado.py](../aplicacion/actualizar_teclado.py) | Movimiento y giro continuo por teclado, independientes de la velocidad de cuadros. |
| `ajustar_imagen(ancho, alto, vista)` | [aplicacion/ajustar_imagen.py](../aplicacion/ajustar_imagen.py) | Ajuste proporcional con márgenes; evita estirar la botella al redimensionar. |
| `angulos_animacion(cuadro, ejes=(True, True, True))` | [aplicacion/angulos_animacion.py](../aplicacion/angulos_animacion.py) | 120 muestras de una vuelta completa en los ejes seleccionados; 120 equivale a 0. |
| `aplicar_accion(estado, accion)` | [aplicacion/aplicar_accion.py](../aplicacion/aplicar_accion.py) | Acciones compartidas por controles gráficos y atajos de teclado. |
| `boton_en_posicion(disposicion, x, y)` | [aplicacion/boton_en_posicion.py](../aplicacion/boton_en_posicion.py) | Devuelve la acción del botón presionado o None si no hay ninguno. |
| `bucle_interactivo(modelo, args)` | [aplicacion/bucle_interactivo.py](../aplicacion/bucle_interactivo.py) | Eventos de teclado, mouse y dedos; animación de 120 cuadros y presentación. |
| `disposicion_interfaz(ancho, alto)` | [aplicacion/disposicion_interfaz.py](../aplicacion/disposicion_interfaz.py) | Distribución adaptable de vista, estado y botones de mouse/táctiles. |
| `estado_inicial(modo)` | [aplicacion/estado_inicial.py](../aplicacion/estado_inicial.py) | Estado compartido por teclado, controles en pantalla y animación determinista. |
| `exportar_animacion(modelo, carpeta, ancho, alto, modo, ejes=(True, True, True), iluminacion=True)` | [aplicacion/exportar_animacion.py](../aplicacion/exportar_animacion.py) | Exporta los 120 cuadros y un manifiesto a 24 fps, con loop de cinco segundos. |
| `main()` | [aplicacion/main.py](../aplicacion/main.py) | Argumentos para ventana, captura o exportación de 120 cuadros. |
| `presentar_cuadro(pygame, pantalla, fb, estado, disposicion, fuente, fps)` | [aplicacion/presentar_cuadro.py](../aplicacion/presentar_cuadro.py) | Presenta el búfer terminado y los controles; la geometría se calcula aparte. |
| `rotar_arrastre(estado, dx, dy)` | [aplicacion/rotar_arrastre.py](../aplicacion/rotar_arrastre.py) | Giro manual con mouse o dedo; pausa la animación al tomar el objeto. |

## herramientas

| Función y argumentos | Archivo | Tarea |
|---|---|---|
| `main()` | [herramientas/generar_botella_obj.py](../herramientas/generar_botella_obj.py) | Genera assets/botella.obj con un sólido de revolución (mismo método que el Screw de Blender). |
| `revolucionar(perfil, segmentos, vertices, caras)` | [herramientas/revolucionar.py](../herramientas/revolucionar.py) | Agrega a 'vertices' y 'caras' la superficie de revolución del perfil (eje Y). |

## Preguntas para la revisión oral

1. **¿Qué produce Blender?** La geometría de vértices y caras exportada a OBJ; el visor calcula la imagen.
2. **¿Qué significa una función por archivo?** Cada definición está separada; import conecta las operaciones y las pruebas AST verifican su organización.
3. **¿Para qué sirve w?** Permite representar puntos y direcciones y realizar la proyección homogénea. Los puntos parten con w=1 y las direcciones con w=0.
4. **¿Por qué se recorta antes de dividir?** Para cortar en los planos homogéneos, preservar las intersecciones y evitar proyectar geometría detrás de la cámara.
5. **¿Qué cambia entre mundo, cámara, clip y NDC?** Mundo coloca el objeto; cámara expresa el punto respecto al observador; clip conserva XYZ y w; NDC divide entre w.
6. **¿Qué hace el pivote?** Trasladamos el centro al origen, escalamos y giramos, y lo devolvemos a su lugar. Así el centro permanece fijo.
7. **¿Cómo se obtiene una normal?** Con el producto cruz de dos aristas. Para vértices suaves se acumulan las normales no normalizadas de caras incidentes y se normaliza.
8. **¿Por qué se renormaliza después de interpolar?** La mezcla de normales unitarias generalmente deja de tener longitud uno; la iluminación necesita direcciones normalizadas.
9. **¿Qué es el z-buffer?** La profundidad más cercana por píxel; impide que una superficie lejana reemplace una cercana.
10. **¿Qué interpola Gouraud?** Colores calculados en los vértices.
11. **¿Qué interpolan Phong y Blinn-Phong por píxel?** Posición y normal, con corrección de perspectiva; después calculan la iluminación.
12. **¿Qué distingue sus brillos?** Phong compara la reflexión R con la vista V; Blinn-Phong compara la normal N con el vector medio H.
13. **¿Qué corrige usar 1/w?** Compensa la distorsión de la perspectiva al interpolar atributos con pesos de pantalla.
14. **¿Por qué 120 cuadros son cinco segundos?** 120/24=5. Las muestras son 0–119 y la siguiente es otra vez 0.
15. **¿Por qué el loop es exacto?** El índice se reduce módulo 120 antes de calcular ángulos; 0 y 120 generan exactamente los mismos valores y píxeles.
16. **¿Qué sucede si el CPU no alcanza 24 fps?** La reproducción sigue el tiempo y puede saltar muestras; la exportación calcula las 120 completas.
17. **¿Qué hace pygame?** Ventana, eventos, texto, controles y presentación/ampliación del búfer; el cálculo de la botella está en las funciones propias.
18. **¿Cómo se desactiva la iluminación?** El estado cambia a False y el renderizador usa directamente los colores base conservando geometría y profundidad.

## Alcance

Las normales se transforman correctamente para la rotación y escala uniforme positiva usadas por el visor. Una escala no uniforme requeriría la inversa transpuesta. La prueba de eventos usa SDL sin pantalla; la ejecución real en Pydroid depende del dispositivo. La aceptación de pygame como interfaz queda pendiente de confirmación con el profesor.
