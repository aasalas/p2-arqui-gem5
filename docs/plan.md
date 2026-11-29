# Plan de ejecución

Versión auditada del 16-11-2026. Parte de `docs/archivo/plan_borrador_gemini.md`; los
cambios están justificados en `docs/archivo/auditoria_plan.md`. El enunciado
(`docs/enunciado.md`) manda sobre este documento.

- **Entrega:** lunes 30-11-2026. Quedan dos semanas, no las cuatro del enunciado.
- **Grupo:** tres personas, no cuatro.
- **Atrasado:** plan de aprendizaje y ficha de vigilancia (semana 1) y avance
  con el profesor (semana 2). Ver la sección 9.

Todo nombre de parámetro, ruta o estadística de gem5 que aparece aquí viene de
documentación o de búsqueda web y **no se ha ejecutado todavía**. La sección 3
es la lista de lo que se comprueba antes de lanzar cualquier barrido.

## 1. Pregunta y criterio de éxito

Con un presupuesto de 32 unidades, ¿qué combinación de núcleos, ancho
superescalar, longitud vectorial y protocolo de coherencia minimiza el tiempo
de GEMM con N = 128?

```
Costo = N_núcleos × (W_issue / 2 + VL / 128)
```

La nota técnica (70 %) se reparte así, y el plan se ordena según ese peso:

| Criterio | Peso | Qué exige |
|---|---|---|
| Simulaciones E1–E5 | 20 % | Barridos completos, ROI bien delimitada, resultados validados |
| Análisis y contraste | 20 % | Cada tendencia explicada con un concepto de arquitectura |
| Propuesta E6 | 15 % | Justificada con datos, dentro del costo, con sensibilidad |
| Video | 10 % | 12–15 min, todos exponen, gráficos legibles |
| Reproducibilidad | 5 % | Un comando por experimento regenera CSV y gráficos |

El 30 % restante es aprendizaje continuo, individual (sección 9).

## 2. Entorno

- **Dónde se simula:** GitHub Codespaces, máquina de 4 núcleos y 16 GB, con la
  imagen `ghcr.io/gem5/devcontainer:v26-0` declarada en `.devcontainer/`. La
  imagen trae `/usr/local/bin/gem5` (build `ALL/gem5.opt`) y
  `aarch64-linux-gnu-gcc`. Nadie compila gem5.
- **Por qué no en local:** la laptop principal tiene 7.4 GB de RAM y 11 GB de
  disco libres; compilar gem5 no cabe y solo podría correr una simulación a
  la vez.
- **Lo que la imagen no trae:** el árbol de fuentes de gem5. Hace falta para
  `configs/deprecated/example/se.py`, para `include/gem5/m5ops.h` y para
  compilar `libm5.a`. `scripts/setup_env.sh` lo clona en la etiqueta que
  coincida con `gem5 --version` (sin compilar el simulador) y construye
  `libm5.a` para AArch64. El clon no se versiona.
- **Cuota:** 120 core-horas gratis al mes por cuenta (180 con el Student
  Pack): 30 a 45 horas de máquina de 4 núcleos. Un Codespace detenido sigue
  ocupando almacenamiento; se borra al terminar.
- **Paralelismo:** gem5 usa un solo hilo del anfitrión. En la máquina de 4
  núcleos se lanzan hasta 3 simulaciones a la vez.

## 3. Verificaciones previas

Ninguna corrida de experimento se lanza hasta cerrar esta lista. Cada
resultado se anota en `docs/bitacora.md` y, si contradice este plan, el plan
se corrige.

| # | Qué se comprueba | Cómo | Si falla |
|---|---|---|---|
| V1 | Versión exacta de gem5 y nombres de CPU | `gem5 --version`; `se.py --list-cpu-types` | Usar los nombres que liste (`ArmO3CPU` u `O3CPU`) |
| V2 | "Hola mundo" AArch64 estático en modo SE | `se.py -c hola` genera `m5out/stats.txt` | Revisar la ruta de `se.py` en esa versión |
| V3 | `libm5.a` compila y la ROI produce un bloque limpio | `scons -C util/m5 build/arm64/out/libm5.a`; contar los bloques de `stats.txt` | Emitir la instrucción m5 a mano (`.inst 0xff000110 \| (func << 16)`) |
| V4 | El VL configurado llega al programa | Imprimir `svcntb() * 8` con `sve_vl_se` = 1, 2, 4, 8 | Buscar el parámetro vigente en `ArmISA.py` |
| V5 | Los anchos y el ROB se aplican | Leer `m5out/config.ini` tras pasar `--param` | Fijarlos en un script de configuración propio |
| V6 | Hilos en modo SE con 2 y 8 núcleos | Corrida corta de `gemm_omp` y de `gemm_pthread`, N = 16 | Si OpenMP falla o infla instrucciones, usar pthreads |
| V7 | **Selección del protocolo Ruby en el binario `ALL`** | Correr `se.py --ruby` con cada protocolo y leer `config.ini` | Ver el riesgo R1 |
| V8 | Estadísticas de E2 y E5 existen con esos nombres | `grep` en un `stats.txt` real | Ajustar `scripts/parse_stats.py` |
| V9 | Tiempo y memoria de la corrida más cara | GEMM N = 128, 8 núcleos O3 con Ruby | Dimensionar E5 y E6 con ese dato |

## 4. Benchmarks

Cuatro programas, los que nombra el enunciado, sobre un núcleo de cómputo
común para que las comparaciones midan la arquitectura y no diferencias de
código.

- **`src/common.h`:** reserva alineada a 64 bytes, inicialización determinista
  (LCG), suma de verificación en `double` y macros `ROI_BEGIN` / `ROI_END`
  que envuelven `m5_reset_stats(0, 0)` y `m5_dump_stats(0, 0)`.
- **Orden de bucles `ikj`:** `C[i][j] += A[i][k] * B[k][j]` con `j` en el
  bucle interno. Las tres matrices se recorren por filas (zancada 1), que es
  lo que permite vectorizar. El `ijk` de la práctica de la semana 6 recorre
  `B` por columnas y quedaría dominado por fallos de caché.
- **Validación:** N = 16 en nativo (con `qemu-aarch64` o compilando para
  x86) y en gem5, contra la suma de verificación de una versión de
  referencia `ijk`. La verificación y el `printf` van fuera de la ROI.

| Programa | Qué es | Compilación |
|---|---|---|
| `gemm_scalar` | Núcleo escalar | `-O3 -march=armv8-a -fno-tree-vectorize -fno-tree-slp-vectorize` |
| `gemm_sve` | Mismo bucle con intrínsecos ACLE agnósticos al VL (`svwhilelt_b32`, `svld1`, `svmla`, `svst1`) | `-O3 -march=armv8-a+sve` |
| `gemm_omp` | Reparto de filas contiguas entre hilos; con `-DUSE_SVE` usa el núcleo SVE | `-O3 -fopenmp` (o `-pthread`, según V6) |
| `false_sharing` | T hilos, cada uno incrementa su contador `volatile`; `nopad` los pone en una línea y `pad` los separa 64 bytes | `-O2 -pthread` |

Todos con `-static` y enlazados con `libm5.a`. Se confirma en el
desensamblado que `gemm_scalar` no usa instrucciones vectoriales y que
`gemm_sve` usa `whilelo`, `ld1w` y `fmla` sobre registros `z`. Como contraste
se guarda la salida de `-fopt-info-vec` del mismo bucle autovectorizado.

**Hilos y ROI.** Los hilos se crean antes de la ROI y esperan en una barrera.
Solo el hilo principal llama a las operaciones m5, que son globales. El
número de hilos es siempre igual al de núcleos simulados: en modo SE no hay
planificador y un hilo de más hace fallar `pthread_create`.

## 5. Sistema simulado

Se fija una sola configuración base y cada experimento cambia únicamente su
variable.

| Elemento | Valor base |
|---|---|
| Script | `configs/deprecated/example/se.py` del clon de gem5, llamado desde `scripts/` |
| Reloj | 2 GHz |
| L1I y L1D | 32 kB por núcleo |
| L2 | 256 kB, compartida |
| Línea de caché | 64 bytes |
| O3 base | Valores por defecto de gem5: ancho 8, ROB 192, IQ 64, LQ y SQ 32 |

Con estas cachés, N = 64 deja `B` (16 kB) dentro de L1D y N = 128 no (64 kB):
el contraste entre los dos tamaños sale de la capacidad de L1D, y las tres
matrices de N = 128 (192 kB) todavía caben en L2.

## 6. Experimentos

86 corridas en total. Cada una escribe en `results/eX/<configuración>/`.

### E1. Línea base (6 corridas)

- **Barrido:** `TimingSimple`, `Minor` y `O3` × N ∈ {64, 128}; 1 núcleo,
  `gemm_scalar`.
- **Métricas:** ciclos, instrucciones, IPC, CPI, fallos y tasa de fallos de
  L1D y L2.
- **Se espera:** IPC creciente de `TimingSimple` a `Minor` a `O3`. Las
  iteraciones del bucle interno son independientes entre sí, así que el
  núcleo fuera de orden puede solapar varias mientras espera una carga
  [S08_Paralelismo_instrucciones_lectura, p. 9–13]. Más fallos de L1D con
  N = 128 por capacidad [S04_Presentacion_Cache, p. 10].

### E2. Superescalar (24 corridas)

- **Barrido:** W ∈ {1, 2, 4, 8} × ROB ∈ {32, 64, 192} × N ∈ {64, 128}. Los
  ocho anchos de `O3CPU` (`fetch`, `decode`, `rename`, `dispatch`, `issue`,
  `wb`, `commit`, `squash`) se fijan en W. IQ, LQ y SQ no se tocan.
- **Métricas:** IPC; eventos de ROB, IQ, LQ, SQ y registros físicos llenos;
  fallos de predicción de saltos.
- **Se espera:** el IPC crece hasta W = 4 y se aplana. El recurso que lo
  frena es lo que hay que identificar: con ROB = 32, la ventana; con
  ROB = 192, probablemente la cola de emisión o las cargas a memoria
  [S08_Paralelismo_instrucciones_lectura, p. 4–6].
- **Límite:** `MaxWidth` es 8 en tiempo de compilación; no se puede barrer
  más allá.

### E3. Vectorial (10 corridas)

- **Barrido:** `gemm_scalar` y `gemm_sve` con VL ∈ {128, 256, 512, 1024}
  (`sve_vl_se` = 1, 2, 4, 8) × N ∈ {64, 128}; 1 núcleo O3 base.
- **Métricas:** instrucciones, ciclos, *speedup* sobre la versión escalar.
- **Se espera:** las instrucciones bajan casi en proporción a VL, pero los
  ciclos no: a partir de 512 bits cada carga ocupa una línea de caché
  completa y a 1024, dos, de modo que el límite pasa a ser la memoria. Con
  N = 64 una fila son solo dos vectores de 1024 bits. El curso cubre SIMD
  solo en la taxonomía de Flynn [S08_Presentacion_Capitulo7_ILP, p. 2]; el
  resto se apoya en Stephens et al. (2017).

### E4. Multiprocesador (8 corridas)

- **Barrido:** 1, 2, 4 y 8 núcleos O3 de ancho 2 × N ∈ {64, 128}; cachés
  clásicas; hilos = núcleos.
- **Métricas:** tiempo de la ROI, *speedup*, eficiencia, fallos de L2 y
  fracción serial despejada de Amdahl: `s = (1/S − 1/n) / (1 − 1/n)`.
- **Se espera:** *speedup* casi lineal hasta 4 núcleos y menor con 8, más
  marcado con N = 64, donde la sincronización pesa más frente al cómputo
  [S13_Miltiprocesadores, p. 2–3]. Puede aparecer *speedup* superlineal si
  la porción de cada hilo cabe mejor en su L1D [S13_Miltiprocesadores, p. 4].

### E5. Coherencia (24 corridas)

- **Barrido A:** `false_sharing` con `pad` y `nopad` × 2, 4 y 8 núcleos ×
  `MESI_Two_Level` y `MOESI_CMP_directory`; `TimingSimpleCPU` (12 corridas).
- **Barrido B:** `gemm_omp` × N ∈ {64, 128} × 2, 4 y 8 núcleos × los dos
  protocolos; O3 de ancho 2, como E4 (12 corridas).
- **Métricas:** invalidaciones, mensajes de coherencia por tipo, latencia
  media de fallo, tiempo de la ROI.
- **Se espera:** en `nopad` cada escritura invalida la línea en los demás
  núcleos y esta rebota entre cachés; en `pad` el tráfico casi desaparece.
  En el laboratorio 12 del curso el mismo efecto volvió el programa 2.4
  veces más lento que el secuencial [S12_lab12_multiprocesadores, §5.4]. En
  GEMM los hilos escriben filas disjuntas y la diferencia entre protocolos
  debería ser pequeña; el estado *Owned* de MOESI ayuda cuando se comparten
  datos modificados [S13_Presentacion_Multiprocesadores_Capitulo_12, p. 13].
- **El barrido B con cachés clásicas ya existe en E4:** comparar ambos da el
  costo de modelar la coherencia en detalle.

### E6. Propuesta (14 corridas)

- **Candidatas:** las diez de la tabla, GEMM con N = 128, O3 con Ruby y el
  protocolo que gane en E5. Las dos mejores se repiten con el otro protocolo
  (2 corridas) y con N = 256 (2 corridas).

| ID | Núcleos | W | VL | Costo | Por qué se prueba |
|---|---|---|---|---|---|
| C1 | 1 | 8 | 1024 | 12 | Extremo: un solo núcleo máximo |
| C2 | 2 | 8 | 1024 | 24 | Pocos núcleos muy anchos |
| C3 | 4 | 4 | 256 | 16 | Equilibrio con presupuesto 16 |
| C4 | 4 | 4 | 512 | 24 | Equilibrio; VL igual a una línea de caché |
| C5 | 4 | 8 | 512 | 32 | ¿Aporta algo W = 8 junto a SVE? |
| C6 | 8 | 1 | 128 | 12 | Extremo: muchos núcleos mínimos |
| C7 | 8 | 1 | 256 | 20 | Sacrificar ancho por vector |
| C8 | 8 | 2 | 128 | 16 | Muchos núcleos simples, presupuesto 16 |
| C9 | 8 | 2 | 256 | 24 | Muchos núcleos con vector doble |
| C10 | 8 | 4 | 256 | 32 | Tope del presupuesto |

- **Reglas:** cada candidata se justifica con un resultado de E2 a E5. Si
  esos resultados contradicen la tabla, la tabla cambia antes de correr.
- **Tabla final:** configuración, costo, tiempo y rendimiento/costo, más la
  frontera de Pareto.
- **Sensibilidad:** con presupuesto 16 compiten C1, C3, C6 y C8, ya medidas.
  N = 1024 no se simula (unas 500 veces más iteraciones que N = 128): se
  argumenta con N = 256, donde las matrices (768 kB) ya no caben en L2, y
  con el tamaño de N = 1024 (12 MB) frente a las cachés.

## 7. Automatización y reproducibilidad

- `scripts/setup_env.sh`: clona gem5 en la etiqueta correcta y compila
  `libm5.a`.
- `Makefile`: compila los benchmarks en `bin/`.
- `scripts/run_e1.sh` … `run_e6.sh`: un comando por experimento. Cada corrida
  va a su carpeta, se salta si ya terminó y deja `stats.txt` y `config.ini`.
- `scripts/parse_stats.py`: toma **solo el primer bloque** de `stats.txt`,
  que es la ROI, y escribe una fila de CSV por corrida.
- `scripts/plot_eX.py`: lee el CSV y genera las figuras en `report/figures/`.
- El README documenta la versión de gem5 y los comandos de reproducción.

## 8. Informe y video

**Informe IEEE, 8 páginas como máximo:** introducción y modelo de costo
(0.6), metodología (1), resultados E1–E5 con una figura y su explicación
causal cada uno (3.6), propuesta E6 con sensibilidad (1.5), conclusiones,
enlace al video y referencias (1.3). Las citas del curso salen de
`docs/references/referencias_curso.md`; cada una se confirma abriendo la
página antes de usarla.

**Video, 12–15 minutos, tres personas:**

| Bloque | Duración | Quién |
|---|---|---|
| Problema, metodología y modelo de costo | 2:00 | A |
| E1 y E2 | 2:30 | A |
| E3 y E4 | 2:30 | B |
| E5 | 2:00 | C |
| Propuesta E6 y sensibilidad | 2:30 | B |
| Aprendizaje continuo | 2:00 | Los tres, 40 s cada uno |
| Conclusiones y recomendación | 1:00 | C |

## 9. Aprendizaje continuo (30 %, individual)

Lo escribe cada persona. La IA puede dar una plantilla, no el contenido: la
rúbrica pide evidencia verificable y el enunciado exige declarar todo uso de
IA en la bitácora.

| Objetivo | Entregable | Fecha interna |
|---|---|---|
| AC1 | Matriz de 10–12 competencias (0–3, justificada) y 3 brechas con meta y fecha | mié 18-11 |
| AC2 | Ficha con 2 o más tecnologías emergentes y 1 recurso, con fuentes | mié 18-11 |
| AC3 | Bitácora: acción, necesidad, tiempo, resultado, evidencia; 3 o más tipos de estrategia | dom 22-11 y dom 29-11 |
| AC4 | Reflexión de 1 página y 40 s en el video | sáb 28-11 |

- **Hoy:** escribirle al profesor por las dos entregas atrasadas y pedir
  fecha para el avance de 10 minutos.
- **La bitácora empieza hoy** y no se reconstruyen semanas que no se
  trabajaron. La evidencia son commits, corridas y capturas reales.
- **Confirmar con el profesor** que tres personas pueden repartirse los
  cuatro liderazgos y los bloques del video.

## 10. Cronograma

Reparto de experimentos: A lleva E2 (y E1), B lleva E3 y E4, C lleva E5; E6
es de los tres. Falta decidir quién es A, B y C.

| Fecha | Trabajo | Hito |
|---|---|---|
| lun 16 – mar 17 | Entorno en Codespaces, verificaciones V1–V9, benchmarks validados, `parse_stats.py` | Entorno y benchmarks listos |
| mié 18 | E1 completo. AC1 y AC2 entregados | Primer CSV y primera figura |
| jue 19 – vie 20 | E2 y E3 corriendo desatendidos (Aarón tiene examen el jueves y dos entregas el viernes) | CSV de E2 y E3 |
| sáb 21 – dom 22 | E4 y E5. Figuras de E1 a E4. Bitácora de la semana | Avance con el profesor, si da cita |
| lun 23 – mar 24 | E6 y sensibilidad. Redacción de metodología y resultados | Candidata ganadora |
| mié 25 | Repetir corridas dudosas. **Se congelan los datos** | Todos los CSV se regeneran con un comando |
| jue 26 – vie 27 | Informe completo y guion del video | Informe ≤ 8 páginas |
| sáb 28 | Grabación. Reflexión individual (AC4) | Material grabado |
| dom 29 | Edición y subida como no listado. Prueba de reproducción desde un clon limpio. Merge a `main` | Enlace probado desde otra cuenta |
| lun 30 | Entrega y coevaluación | — |

## 11. Riesgos

| # | Riesgo | Señal | Respuesta |
|---|---|---|---|
| R1 | `se.py --ruby` no permite elegir protocolo en el binario `ALL` | V7 falla | Buscar la opción en `configs/ruby/Ruby.py`; si no existe, configurar Ruby con un script propio; último recurso, compilar un segundo binario en un Codespace de 8 núcleos (más de una hora) |
| R2 | OpenMP se bloquea o infla las instrucciones en modo SE | V6 | pthreads, que el enunciado permite |
| R3 | Las corridas de 8 núcleos con Ruby tardan demasiado | V9 supera 40 min | Reducir las iteraciones de `false_sharing`; en E5-B dejar solo N = 128; lanzar de noche |
| R4 | Se agota la cuota de Codespaces | Más de 25 h de máquina usadas | Repartir las corridas entre las tres cuentas; borrar Codespaces detenidos |
| R5 | El compilador vectoriza la versión escalar o elimina el contador | Desensamblado | Las opciones de la sección 4; revisar el ensamblador antes de cada barrido |
| R6 | La semana del 16 al 20 rinde poco por exámenes | Hito del miércoles 18 sin cumplir | Las corridas son desatendidas; si hay que recortar, se reduce N = 64 en E2 y E5-B, nunca E6 ni el informe |
| R7 | Una cita del curso es incorrecta | — | Confirmar página por página al redactar; 1 de 14 revisadas estaba mal |
