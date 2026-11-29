# Guion del video — Proyecto 2 (EL4314, II-2026)

Video de conclusiones para YouTube (no listado), apoyado en
`report/presentacion_p2_gem5.pptx` (12 diapositivas 16:9). Las notas del
orador del `.pptx` se generan desde este archivo con
`python3 scripts/make_presentation.py`: el texto entre los marcadores
`<!-- notas:N -->` y `<!-- /notas -->` se copia a la diapositiva N sin las
indicaciones entre corchetes.

- **Enlace publicado (YouTube, no listado, 14:10):** https://youtu.be/jFtooI5ZvZs
- **Duración objetivo:** 13 min 30 s (rango del enunciado: 12–15 min; duración real: 14 min 10 s).
- **Ritmo de cálculo:** 135 palabras por minuto, más 1.5 s por cada `[PAUSA]`.
- **Marcadores:** `[PAUSA]` = respirar y dejar leer la gráfica;
  `[SEÑALAR ...]` = mover el puntero o el cursor a ese elemento.
- **Cifras:** todas salen de `results/e*/e*_summary.csv` y de
  `report/informe_p2_gem5.pdf`.

## Tabla cronometrada

| # | Diapositiva | Expositor | Palabras | Tiempo |
|---:|---|---|---:|---:|
| 1 | Portada | Aarón | 74 | 0:34 |
| 2 | El reto y la metodología | Aarón | 149 | 1:08 |
| 3 | E1: fuera de orden y capacidad de L1 | Aarón | 144 | 1:06 |
| 4 | E2: más carriles no dan más velocidad | Aarón | 134 | 1:03 |
| 5 | E3: vectores SVE y el techo de la caché | Franco | 145 | 1:06 |
| 6 | E4: ocho núcleos y Amdahl | Franco | 140 | 1:04 |
| 7 | E5: el costo del falso compartido | Jesús | 164 | 1:16 |
| 8 | E5: el protocolo sin falso compartido | Jesús | 147 | 1:07 |
| 9 | E6: frontera de Pareto y C9 | Franco | 145 | 1:06 |
| 10 | Sensibilidad | Franco | 91 | 0:40 |
| 11 | Aprendizaje continuo | Los tres | 248 | 1:53 |
| 12 | Conclusiones | Jesús | 196 | 1:30 |
| | **Total** | | **1 777** | **13:32** |

| Expositor | Diapositivas | Palabras | Tiempo |
|---|---|---:|---:|
| Aarón Salas | 1, 2, 3, 4 y su parte de la 11 (0:34) | 575 | 4:25 |
| Franco Román Vargas | 5, 6, 9, 10 y su parte de la 11 (0:38) | 603 | 4:34 |
| Jesús Solís | 7, 8, 12 y su parte de la 11 (0:41) | 599 | 4:34 |

Las cifras de estas dos tablas las calcula
`python3 scripts/make_presentation.py --timing` desde los bloques de abajo.
Si se edita el guion, conviene volver a correrlo y actualizar las tablas.

---

## Guion completo

### Diapositiva 1 · Portada — Aarón

<!-- notas:1 -->
**Aarón:** Buenas. Somos Aarón Salas, Franco Román Vargas y Jesús Solís, y este es nuestro Proyecto 2 de Arquitectura de Computadores. [PAUSA] Nos pusimos en el papel del equipo que diseña un procesador para inferencia en el borde. La pregunta es concreta: con un presupuesto de 32 unidades de costo, ¿qué combinación de núcleos, ancho de emisión y vectores multiplica matrices más rápido? Todo lo medimos en gem5, simulando un procesador ARM con extensión vectorial SVE.
<!-- /notas -->

### Diapositiva 2 · El reto y la metodología — Aarón

<!-- notas:2 -->
**Aarón:** El costo de un diseño es el número de núcleos por la suma del ancho entre dos y la longitud vectorial entre 128. [SEÑALAR la fórmula] Eso obliga a repartir el presupuesto entre los tres tipos de paralelismo del curso: entre instrucciones, con núcleos superescalares; de datos, con vectores; y de hilos, con varios núcleos. [PAUSA] Antes de simular cuidamos dos cosas de software. Primero, el orden de los bucles. En el laboratorio de caché de la semana 6, la multiplicación en orden ijk recorría B por columnas y fallaba casi en cada acceso. Nosotros usamos ikj: el bucle interno avanza por filas, de un elemento en uno, y cada línea de 64 bytes se aprovecha completa. [SEÑALAR la tarjeta de la región de interés] Segundo, medimos solo la multiplicación. La inicialización y la verificación quedan fuera de la región de interés, que delimitamos con barreras. Esa disciplina nos salvó de un error que Franco les va a contar al final.
<!-- /notas -->

### Diapositiva 3 · E1: fuera de orden y capacidad de L1 — Aarón

<!-- notas:3 -->
**Aarón:** Primer hallazgo: con el mismo binario, la microarquitectura cambia el tiempo casi tres veces. [SEÑALAR las barras de N = 128] Corrimos el mismo programa en tres núcleos: TimingSimple, Minor, que ejecuta en orden, y O3, fuera de orden. Con N igual a 128, O3 logra un IPC de 1.37 contra 0.50 de Minor, y termina 2.7 veces antes. ¿Por qué? Cuando una carga espera a memoria, O3 adelanta las multiplicaciones independientes, y el renombrado de registros elimina las dependencias falsas. [PAUSA] El segundo dato es de caché. Con N igual a 64, la matriz B ocupa 16 kilobytes y cabe en la L1 de datos de 32: casi no hay fallos. Con N igual a 128, B ocupa 64 kilobytes, ya no cabe, y los fallos de la L1 de datos se multiplican por casi 270. Son fallos de capacidad, una de las tres C que vimos en la semana 4.
<!-- /notas -->

### Diapositiva 4 · E2: más carriles no dan más velocidad — Aarón

<!-- notas:4 -->
**Aarón:** Si O3 es tan bueno, lo natural sería hacerlo más ancho. No funciona. [SEÑALAR el salto de W = 1 a W = 2] El IPC sube de 0.84 a 1.36 al pasar de una a dos vías, y después se queda plano en 1.37 con cuatro u ocho. [PAUSA] Con un ROB de 32 entradas, la curva roja, el límite es el ROB: se llena millones de veces. Con 192 entradas, la curva azul, el ROB ya no se llena, pero aparece otro tope: la cola de cargas, de 32 entradas, se llena 6.1 millones de veces con ocho vías. Como el 27 % de las instrucciones son lecturas, esas 32 entradas limitan la ventana a unas 120 instrucciones. [PAUSA] Conclusión de diseño: dos vías bastan. Pagar cuatro u ocho cuesta área y no da velocidad. Franco, ¿y si en lugar de más carriles usamos vectores?
<!-- /notas -->

### Diapositiva 5 · E3: vectores SVE y el techo de la caché — Franco

<!-- notas:5 -->
**Franco:** Exacto, Aarón. Los vectores sí cambian el juego, hasta que chocan con la memoria. [SEÑALAR la curva de N = 64] Con SVE, una sola instrucción opera de 4 a 32 números a la vez. Es la misma idea de AVX2 del Proyecto 1, pero con un binario que funciona con cualquier longitud vectorial. Con N igual a 64, todo cabe en la L1 de datos y la aceleración llega a 21.1 veces con 1024 bits. Es más que la reducción de instrucciones, porque además se descongestiona la cola de cargas que frenaba al escalar. [PAUSA] [SEÑALAR la curva de N = 128] Con N igual a 128 la curva se aplana en 9.5. Desde 512 bits, cada carga vectorial ya ocupa una línea completa de 64 bytes. La L1 tiene que traer las mismas 133 mil líneas con cualquier longitud, y solo atiende cuatro fallos a la vez: pasa el 74 % de los ciclos esperando a la memoria.
<!-- /notas -->

### Diapositiva 6 · E4: ocho núcleos y la ley de Amdahl — Franco

<!-- notas:6 -->
**Franco:** El tercer eje son los núcleos, y aquí el resultado fue mejor de lo que esperábamos. [SEÑALAR la curva medida sobre la ideal] Repartimos las filas de C entre 1, 2, 4 y 8 núcleos de dos vías. Con ocho núcleos, el speedup es 7.97 con N igual a 128: una eficiencia del 99.6 %. Si despejamos la ley de Amdahl, la fracción serial es 0.0006, prácticamente cero. Con N igual a 64 el resultado es casi idéntico: 7.96. [PAUSA] La explicación está en las tres causas de pérdida que vimos en clase, y aquí ninguna actúa. No hay desbalance, porque ocho divide a 128. No hay comunicación de datos modificados, porque cada núcleo escribe solo sus filas. Y la única sincronización son dos barreras. Nuestra hipótesis decía que el speedup se alejaría del ideal, y los datos la refutaron. Jesús, ¿qué pasa cuando los núcleos sí comparten?
<!-- /notas -->

### Diapositiva 7 · E5: el costo real del falso compartido — Jesús

<!-- notas:7 -->
**Jesús:** Pasa esto, Franco: el programa puede ir once veces más lento sin compartir un solo dato. [PAUSA] Ocho núcleos incrementan, cada uno, su propio contador. Lógicamente son independientes, pero si los ocho contadores de 8 bytes quedan juntos en la misma línea de 64 bytes, la coherencia trata la línea como compartida. El protocolo no sabe qué bytes usa cada núcleo: solo ve líneas completas. [SEÑALAR el esquema de la línea] Cada escritura invalida la copia de los otros siete, y la línea viaja de caché en caché. [SEÑALAR la curva roja] Con MESI y ocho núcleos el programa tarda 11 veces más, con unas 400 mil invalidaciones: una por incremento. Es el mismo efecto del laboratorio 12, donde la versión paralela salía más lenta que la secuencial. [PAUSA] [SEÑALAR las líneas punteadas] La solución es de software: separar cada contador en su propia línea con relleno. El tiempo baja a 0.40 milisegundos, igual con dos que con ocho núcleos, y las invalidaciones prácticamente desaparecen. El problema no estaba en el hardware, sino en cómo acomodamos los datos en memoria.
<!-- /notas -->

### Diapositiva 8 · E5: el protocolo sin falso compartido — Jesús

<!-- notas:8 -->
**Jesús:** ¿Y el protocolo? Ayuda poco, y solo donde hay falso compartido. [SEÑALAR las barras de la izquierda] Con MOESI el castigo baja de 11 a 8.8 veces, un 20 % menos. Pero no es por el estado Owned: MOESI retiene la línea unos ciclos antes de cederla, y en ese intervalo el núcleo encadena varios incrementos. Cada fallo tarda más, pero hay muchos menos: con ocho núcleos, cada fallo espera 437 ciclos en lugar de 161, pero el total de fallos baja a menos de un tercio. Aun así, solo el relleno elimina el problema. [PAUSA] [SEÑALAR las barras de la derecha] En GEMM la historia es otra. Cada hilo escribe sus propias filas de C, así que no hay escrituras compartidas en una misma línea. MESI y MOESI empatan en 0.069 milisegundos con ocho núcleos. Por eso, en la exploración final usamos la caché más simple: el protocolo no cambia el tiempo de GEMM. Franco, te paso la propuesta.
<!-- /notas -->

### Diapositiva 9 · E6: frontera de Pareto y arquitectura recomendada — Franco

<!-- notas:9 -->
**Franco:** Con esas lecciones armamos diez candidatas, todas con costo de 32 o menos. [SEÑALAR la frontera de Pareto] El eje horizontal es el costo y el vertical, el tiempo. La frontera de Pareto la forman C6, C3, C9 y C10. La más rápida es C10: ocho núcleos de cuatro vías con vectores de 256 bits, costo 32 y 0.150 milisegundos. [PAUSA] Recomendamos C9: ocho núcleos, dos vías y vectores de 256 bits. Cuesta 24 y tarda 0.151 milisegundos: apenas 0.5 % más que C10, con un 25 % menos de presupuesto. C9 junta las tres lecciones: de E2, que dos vías bastan; de E3, que 256 bits acelera sin ahogar a la L1; y de E4, que ocho núcleos escalan casi linealmente. [SEÑALAR C1 y C2] Las que gastaron el presupuesto en pocos núcleos enormes, C1 y C2, quedaron dominadas: su presupuesto se fue en ancho y vector que la memoria no alcanza a alimentar.
<!-- /notas -->

### Diapositiva 10 · Sensibilidad — Franco

<!-- notas:10 -->
**Franco:** ¿Qué tan robusta es la recomendación? [SEÑALAR la columna izquierda] Si el presupuesto baja a 16, gana C3: cuatro núcleos, cuatro vías y 256 bits, con 0.191 milisegundos y el mejor rendimiento por costo de las diez. Con menos dinero conviene recortar núcleos antes que vector. [SEÑALAR la columna derecha] Si la matriz crece a 256, ocupa 768 kilobytes y desborda la L2 de 256. C9 sigue ganando: es 22 % más rápida que C4. Con 1024, que no simulamos, serían 12 megabytes, y ahí el siguiente paso no es otro procesador, sino bloqueo de caché en el software.
<!-- /notas -->

### Diapositiva 11 · Aprendizaje continuo — los tres

<!-- notas:11 -->
**Aarón:** Mi brecha inicial era SVE: nunca había escrito código vectorial de longitud variable. Estudié la especificación de ARM y prototipé el kernel paso a paso, validando cada versión con make check contra una referencia en doble precisión. Usé la IA como apoyo, pero ninguna sugerencia entró al código sin compilarla y probarla. Un error real: el programa con hilos fallaba al enlazarse de forma estática, y solo lo resolvimos después de reproducirlo y aislarlo. [PAUSA]

**Franco:** Mi brecha era medir bien: la región de interés y la lectura de estadísticas. Y ahí encontramos el error más grave del proyecto. El analizador tomaba el bloque equivocado de estadísticas, que incluía la verificación posterior. Con ese error, ocho núcleos daban un speedup de 5.74 y una fracción serial de 0.055. Al corregirlo, el speedup subió a 7.96. La lección: la fracción serial es del programa que se mide, no del hardware. Regeneramos todas las tablas antes de congelar los datos. [PAUSA]

**Jesús:** Mi brecha era la coherencia en Ruby, el modelo detallado de memoria de gem5. Primero logramos que el simulador eligiera MESI o MOESI desde la misma compilación. Después descubrimos que contábamos mal las invalidaciones, porque sumábamos subtotales repetidos. Y MOESI fallaba con GEMM de 128 al reemplazar líneas de la L2, así que comparamos los protocolos con N igual a 64 y lo documentamos. Aprendí a desconfiar de cada número hasta entender de dónde sale. Por eso cada cifra de esta presentación se regenera con un comando por experimento desde el repositorio.
<!-- /notas -->

### Diapositiva 12 · Conclusiones y recomendación final — Jesús

<!-- notas:12 -->
**Jesús:** Cerramos con cuatro lecciones de arquitectura. [PAUSA] Uno: la ejecución fuera de orden casi triplica el IPC, pero el techo no lo pone el ancho, sino la cola de cargas. Dos vías bastan. Dos: los vectores son la palanca más barata mientras los datos caben en la L1; cuando no caben, la memoria fija un piso, y más de 512 bits ya no aporta. Tres: GEMM escala casi idealmente hasta ocho núcleos, porque la fracción serial depende del programa, no del número de núcleos. Cuatro: el falso compartido puede hacer un programa once veces más lento; el protocolo lo atenúa, pero solo separar los datos lo elimina. [PAUSA] [SEÑALAR la ficha de C9] Nuestra recomendación es C9: ocho núcleos de dos vías con vectores de 256 bits, costo 24 de 32 y 0.151 milisegundos con N igual a 128, en la frontera de Pareto y con un cuarto del presupuesto libre. Con presupuesto 16, C3. Y para matrices que no caben en la L2, el siguiente paso es el bloqueo de caché. En resumen: primero se ordena el software, y después se reparte el presupuesto. Gracias por su atención. Las preguntas que dejen en los comentarios las respondemos por escrito en tres días.
<!-- /notas -->

---

## Banco de defensa

Preguntas probables del profesor o de los compañeros en los comentarios de
YouTube, con la respuesta escrita y la cifra que la respalda.

**1. ¿Por qué O3 tiene más fallos de L1D que Minor (9.9 % frente a 3.1 % con N = 128) si es más rápido?**
No falla más: pide antes. De sus 419 722 fallos, 286 473 son accesos a una
línea que ya estaba pedida y espera en un MSHR. Sus fallos reales (133 249)
son prácticamente los mismos que los de Minor (133 251). La ejecución fuera
de orden adelanta las cargas, así que varias caen sobre la misma línea en
tránsito.

**2. Si la cola de cargas limita a O3, ¿por qué no recomiendan agrandarla en vez de quedarse en W = 2?**
El modelo de costo solo cobra núcleos, ancho y VL; la LQ no es un parámetro
del espacio de diseño del enunciado. Dentro de ese espacio, W > 2 no aporta
(IPC 1.36 con W = 2 y 1.37–1.38 con W = 4 u 8, ROB 192). Agrandar la LQ es
una mejora razonable fuera del presupuesto y la dejamos como trabajo
futuro.

**3. ¿Por qué el *speedup* SVE con N = 64 (21.1×) supera la reducción de instrucciones (12.4×)?**
Porque las cargas vectoriales también descongestionan la cola de cargas que
limitaba al escalar en E2: con VL = 1024 el IPC sube a 2.45 mientras que el
escalar se quedaba en 1.40. Con N = 128 ocurre lo contrario: la L1D, con 4
MSHR, queda bloqueada el 74 % de los ciclos y el IPC cae a 0.91.

**4. ¿Cómo saben que la ROI no incluye la inicialización ni la verificación?**
Los hilos se crean antes de la ROI y esperan en una barrera; el hilo 0 hace
`m5_reset_stats`, una segunda barrera libera el cálculo, y tras la barrera
de salida el hilo 0 hace `m5_dump_stats`. `scripts/parse_stats.py` lee solo
el primer bloque de `stats.txt`, y las 81 corridas tienen exactamente dos
bloques. Cuando el analizador leía el bloque equivocado, S(8) daba 5.74 con
N = 64; corregido, 7.96.

**5. ¿Por qué MOESI es 20 % más rápido en falso compartido si cada fallo tarda más?**
Por la retención de la línea, no por el estado *Owned*: tras obtenerla, la
L1 la conserva un tiempo antes de atender peticiones ajenas, y el núcleo
encadena incrementos con aciertos. MOESI tiene 3.5 veces menos fallos y un
tercio de los mensajes, aunque cada fallo tarda más (437 frente a 161
ciclos con 8 núcleos). El resultado neto es 8.8× en lugar de 11.0×.

**6. ¿Por qué C9 y no C10, que es la más rápida? ¿Y qué pasa con N = 1024?**
El criterio fijado antes de ver los datos fue: si otra candidata tarda menos
de 5 % más y cuesta menos, se prefiere. C9 tarda 0.151 ms frente a 0.150 ms
de C10 (0.5 % más) con costo 24 en lugar de 32. Con N = 256 (768 kB, más que
la L2 de 256 kB) C9 es 22 % más rápida que C4. N = 1024 no se simuló (512
veces más operaciones que N = 128): las matrices ocuparían 12 MB, 48 veces la
L2, y la mejora útil sería el bloqueo de caché (*tiling*), no otra
candidata.
