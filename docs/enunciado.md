# Arquitecturas paralelas para la multiplicación de matrices en gem5

> Transcripción fiel de `docs/context/enunciado.html` ("Proyecto gem5 GEMM",
> Arquitectura de Computadoras, proyecto de grupo; descargado del TEC Digital
> el 14-11-2026). Si algo aquí contradice al HTML, manda el HTML.

Cada grupo actúa como el equipo de arquitectura de un procesador para
inferencia en el borde. Con gem5 evaluarán núcleos superescalares,
extensiones vectoriales, multiprocesadores y protocolos de coherencia, y
recomendarán un diseño con evidencia.

- **Grupos:** 4 personas
- **Plazo:** 4 semanas (3 de trabajo + 1 de holgura)
- **Herramienta:** gem5, modo SE, ARMv8 + SVE
- **Entrega final:** video de conclusiones en YouTube
- **Atributo evaluado:** Aprendizaje continuo (AC1–AC4)

## 1. Problema a resolver

**Acelerar la multiplicación de matrices densas C = A × B** en precisión
simple, el núcleo tipo GEMM que concentra más del 80 % del cómputo de una
capa totalmente conectada. Un microbenchmark de contadores compartidos
complementa el estudio de la coherencia.

**Pregunta que debe responder el grupo.** Con un presupuesto de 32 unidades
de costo, ¿qué combinación de núcleos, ancho superescalar, longitud vectorial
y protocolo de coherencia minimiza el tiempo de ejecución de GEMM?

```
Costo = N_núcleos × ( W_issue / 2 + VL / 128 )
```

- `W_issue`: ancho de emisión del núcleo O3 (1, 2, 4 u 8).
- `VL`: longitud vectorial SVE en bits (128 a 1024).

El HTML incluye una calculadora de costo para planear E6, con las opciones:
núcleos 1, 2, 4, 8; ancho de emisión 1, 2, 4, 8; VL 128, 256, 512, 1024.

**Alcance:** simulación en modo SE, núcleos TimingSimple, Minor (en orden) y
O3 (fuera de orden), jerarquía de caché clásica y Ruby.

## 2. Objetivos de aprendizaje técnicos

1. Configurar y ejecutar simulaciones en gem5 y extraer métricas de
   `stats.txt` solo para la región de interés.
2. Explicar cómo el ancho de emisión, el ROB y la cola de instrucciones
   limitan el ILP en un núcleo superescalar.
3. Cuantificar la ganancia de SVE frente al código escalar y su dependencia
   de la longitud vectorial.
4. Medir *speedup* y eficiencia en un multiprocesador de memoria compartida
   y relacionarlos con la ley de Amdahl.
5. Comparar protocolos de coherencia (MESI vs. MOESI) y diagnosticar el
   falso compartido.
6. Integrar los resultados para proponer y defender una arquitectura óptima
   bajo una restricción de costo.

## 3. Organización y cronograma

Cada uno de los 4 integrantes lidera uno de los experimentos E2–E5; E1 y E6
se hacen entre todos. Todos deben poder explicar cualquier resultado, y cada
integrante expone una parte en el video.

| Semana | Actividades técnicas | Aprendizaje continuo | Entregable |
|---|---|---|---|
| 1 | Entorno gem5 (ARM + SVE), benchmarks validados, E1 | Diagnóstico (AC1) y vigilancia tecnológica (AC2) | Plan de aprendizaje individual + resultados de E1 |
| 2 | E2 superescalar y E3 vectorial | Bitácora (AC3) | Avance de 10 min con gráficos de E1–E3 |
| 3 | E4 multiprocesador, E5 coherencia, E6 exploración | Bitácora (AC3) | Datos crudos y scripts en el repositorio |
| 4 | Holgura, análisis final, informe, guion, grabación y edición del video | Reflexión crítica (AC4) | Informe, repositorio, bitácora, reflexión, enlace del video y coevaluación |

**Recomendación:** preparar en la semana 1 un contenedor Docker con gem5 ya
compilado para ARM (una versión con el protocolo MESI_Two_Level y otra con
MOESI_CMP_directory). Compilar gem5 puede tomar más de una hora.

## 4. Experimentos obligatorios

Todos usan los mismos programas en C compilados de forma estática para
AArch64, con la región de interés delimitada por `m5_reset_stats()` y
`m5_dump_stats()`. Tamaños: **N = 64 y N = 128**.

| Exp. | Tema | Variables a barrer | Métricas mínimas | Pregunta guía |
|---|---|---|---|---|
| E1 | Línea base | TimingSimple, Minor, O3 (1 núcleo, escalar) | Ciclos, IPC, CPI, fallos L1D/L2 | ¿Cuánto gana un núcleo fuera de orden? |
| E2 | Superescalar | Ancho 1, 2, 4, 8; ROB 32, 64, 192 | IPC, ocupación IQ/ROB, fallos de predicción | ¿Dónde se satura el IPC y por qué? |
| E3 | Vectorial | Escalar vs. SVE; VL 128–1024 | Instrucciones, ciclos, *speedup* | ¿La ganancia escala con VL? |
| E4 | Multiprocesador | 1, 2, 4, 8 núcleos (O3 ancho 2) | *Speedup*, eficiencia, fallos L2 | ¿Qué fracción serial estima Amdahl? |
| E5 | Coherencia | MESI_Two_Level vs. MOESI_CMP_directory; con y sin relleno | Invalidaciones, mensajes, latencia de fallo | ¿Cuánto cuesta el falso compartido? |
| E6 | Integración | ≥ 6 configuraciones con costo ≤ 32 | Tiempo GEMM N = 128, costo, rendimiento/costo | ¿Cuál es la mejor arquitectura? |

## 5. Entregables

| Entregable | Formato | Fecha |
|---|---|---|
| Plan de aprendizaje y ficha de vigilancia tecnológica | PDF de 1–2 páginas por persona | Fin de semana 1 |
| Avance | Reunión de 10 min con gráficos E1–E3 | Fin de semana 2 |
| Repositorio | Git con código, scripts, CSV y README de reproducción | Fin de semana 4 |
| Informe técnico | Formato IEEE, máximo 8 páginas | Fin de semana 4 |
| Bitácora de aprendizaje | Entradas semanales por persona | Fin de semana 4 |
| Reflexión crítica individual | 1 página por persona | Fin de semana 4 |
| Video de conclusiones | YouTube en modo **no listado**, 12–15 min, con los 4 integrantes; enlace en el informe y en la plataforma del curso | Fin de semana 4 |
| Coevaluación | Formulario individual sobre el aporte de cada integrante | Fin de semana 4 |

## 6. Aprendizaje continuo (individual)

El proyecto exige herramientas que casi nadie domina al inicio. Cada
estudiante documenta cómo detecta su brecha, cómo la cierra y si su
estrategia funcionó.

| Objetivo | Actividad | Evidencia | Momento |
|---|---|---|---|
| AC1 | Autoevaluación con matriz de 10–12 competencias (nivel 0–3, justificado) y priorización de 3 brechas | Plan de aprendizaje individual | Semana 1 |
| AC2 | Ficha de vigilancia con 2+ tecnologías emergentes y 1+ recurso de aprendizaje | Ficha con fuentes citadas | Semana 1 |
| AC3 | Bitácora semanal: acción, necesidad, tiempo, resultado, evidencia; 3+ tipos de estrategia | Bitácora semanas 1–4 | Semanas 1–4 |
| AC4 | Comparar diagnóstico inicial y final, juzgar la eficacia de cada estrategia y proponer mejoras | Reflexión de 1 página + 2 min en el video | Semana 4 |

**IA generativa:** se permite y puede formar parte de AC2 y AC3, pero todo
resultado obtenido con su ayuda se verifica con una simulación propia y se
declara en la bitácora.

## 7. Evaluación

70 % técnico (grupal, con ajuste individual según la participación en el
video y la coevaluación) y 30 % aprendizaje continuo (individual).

### Estructura del video

| Bloque del video | Duración | Quién |
|---|---|---|
| Problema, metodología y modelo de costo | 2 min | Integrante 1 |
| Resultados E1–E5 (cada líder presenta su experimento) | 6–7 min | Los 4 |
| Propuesta E6 y su justificación | 3 min | Integrante 2 |
| Aprendizaje continuo: qué necesitábamos, qué hicimos, qué funcionó | 2 min | Integrante 3 |
| Conclusiones y recomendación final | 1–2 min | Integrante 4 |

Requisitos: los 4 integrantes aparecen y hablan, gráficos legibles en
pantalla, audio claro, duración entre 12 y 15 min. El profesor y los
compañeros pueden dejar preguntas en los comentarios del video o en la
plataforma del curso, y el grupo las responde por escrito en un plazo de
3 días.

### Rúbrica técnica (70 %)

| Criterio | Peso | Excelente | Insuficiente |
|---|---|---|---|
| Simulaciones E1–E5 | 20 % | Barridos completos, ROI bien delimitada, resultados validados | Experimentos faltantes o métricas con inicialización |
| Análisis y contraste | 20 % | Explica cada tendencia con conceptos de arquitectura | Describe números sin causas |
| Propuesta E6 | 15 % | Justificada con datos, respeta el costo, discute sensibilidad | Sin evidencia o viola el presupuesto |
| Reproducibilidad | 5 % | Un comando por experimento regenera CSV y gráficos | No reproducible |
| Video de conclusiones | 10 % | Claro, 12–15 min, los 4 exponen con dominio, gráficos legibles, buen audio; responde las preguntas escritas | Fuera de tiempo, integrantes ausentes, gráficos ilegibles o sin conclusiones |

### Rúbrica de aprendizaje continuo (30 %; 7,5 % cada objetivo)

| Obj. | Excelente (4) | Satisfactorio (3) | En desarrollo (2) | Insuficiente (1) |
|---|---|---|---|---|
| AC1 | Brechas específicas, priorizadas, con evidencia y ligadas al cambio tecnológico | Brechas pertinentes, justificación parcial | Brechas genéricas sin priorizar | No identifica |
| AC2 | 2+ tecnologías emergentes con fuentes confiables y aporte preciso a su aprendizaje | Tecnologías pertinentes, relación general | Las menciona sin relacionarlas | No identifica |
| AC3 | 3+ estrategias variadas, sostenidas 4 semanas, con evidencia verificable | Estrategias con evidencia la mayoría de semanas | Aisladas o sin evidencia | No implementa |
| AC4 | Contrasta inicio y fin con evidencia, juzga cada estrategia, propone mejoras transferibles | Evalúa con alguna evidencia | Descriptiva, sin juicio crítico | No evalúa |

## 8. Guía paso a paso para el grupo

Sigan los pasos en orden; cada uno indica la semana, qué entregar, una lista
de verificación y referencias para resolverlo. (En el HTML son 41 tareas con
casillas que se guardan en el navegador.)

### Semana 1 · Arranque y línea base

#### Paso 1. Organizar el grupo y el repositorio

*Semana 1, días 1–2 · AC3*

Definan quién lidera cada experimento, creen el repositorio con su
estructura de carpetas y un tablero de tareas con las 4 semanas.

- [ ] Roles: un líder para cada uno de E2, E3, E4 y E5 (todos participan en E1 y E6)
- [ ] Responsable de integración: repositorio, scripts comunes y calendario (rol rotativo por semana)
- [ ] Repositorio con `src/`, `configs/`, `scripts/`, `results/`, `report/`
- [ ] Tablero con tareas y fechas, revisado 2 veces por semana

```
proyecto-gem5/
├─ src/        # gemm_scalar.c, gemm_sve.c, gemm_omp.c, false_sharing.c
├─ configs/    # scripts de configuración de gem5
├─ scripts/    # run_e1.sh … run_e6.sh, parse_stats.py
├─ results/    # m5out por corrida + CSV
└─ report/
```

Referencias:
- [Pro Git (en español)](https://git-scm.com/book/es/v2): ramas, commits y trabajo en equipo.
- [GitHub Projects](https://docs.github.com/es/issues/planning-and-tracking-with-projects): tablero de tareas ligado al repositorio.

#### Paso 2. Diagnosticar necesidades y vigilar tecnologías

*Semana 1 · AC1, AC2*

Cada persona completa la matriz de competencias, prioriza 3 brechas con
metas medibles y busca al menos 2 tecnologías emergentes relacionadas con el
proyecto.

- [ ] Matriz 0–3 con un ejemplo que justifique cada nivel
- [ ] 3 brechas prioritarias con meta y fecha (p. ej., "escribir un bucle SVE con ACLE antes del día 9")
- [ ] Ficha AC2: qué es la tecnología, por qué importa, cómo contribuye a mi aprendizaje, fuentes
- [ ] Bitácora creada con la primera entrada

Referencias:
- [Blog y notas de versión de gem5](https://www.gem5.org/blog/): qué cambia en el simulador.
- [Especificación RISC-V Vector (RVV)](https://github.com/riscv/riscv-v-spec): extensión vectorial abierta alternativa a SVE.
- [Arm SVE / SVE2 / SME](https://developer.arm.com/Architectures/Scalable%20Vector%20Extensions): evolución de las extensiones de Arm.
- [arXiv cs.AR](https://arxiv.org/list/cs.AR/recent): artículos recientes de arquitectura.

#### Paso 3. Preparar el entorno de gem5

*Semana 1*

Usen el contenedor del curso o compilen gem5 para ARM. Instalen el
compilador cruzado AArch64 y ejecuten un "hola mundo" en modo SE antes de
seguir.

```bash
# Compilar gem5 (una vez por protocolo Ruby)
scons build/ARM_MESI/gem5.opt -j$(nproc) \
  --default=ARM PROTOCOL=MESI_Two_Level

# Compilador cruzado
aarch64-linux-gnu-gcc -O2 -static hola.c -o hola

# Prueba
build/ARM_MESI/gem5.opt \
  configs/deprecated/example/se.py -c ./hola
```

- [ ] gem5 ejecuta "hola" y genera `m5out/stats.txt`
- [ ] Anotado el commit/versión de gem5 en el README
- [ ] Verificados los nombres de CPU con `--list-cpu-types`

Referencias:
- [Compilar gem5](https://www.gem5.org/documentation/general_docs/building): dependencias, scons y Docker.
- [Learning gem5](https://www.gem5.org/documentation/learning_gem5/introduction/): tutorial oficial, parte I.
- [gem5 bootcamp](https://bootcamp.gem5.org/): videos y ejercicios guiados.
- [Arm GNU Toolchain](https://developer.arm.com/downloads/-/arm-gnu-toolchain-downloads): compilador cruzado AArch64.

> La ruta de `se.py` y los nombres de CPU cambian entre versiones; confirmen
> en la suya.

#### Paso 4. Escribir y validar los benchmarks

*Semana 1*

Escriban los cuatro programas, verifiquen el resultado de GEMM contra una
versión de referencia y marquen la región de interés.

```c
#include <gem5/m5ops.h>
init(A, B, N);
m5_reset_stats(0, 0);    // inicio ROI
gemm(A, B, C, N);
m5_dump_stats(0, 0);     // fin ROI
check(C, N);             // fuera de la ROI
```

- [ ] Resultados correctos con N = 16 en nativo y en gem5
- [ ] Enlazado con `libm5.a` para AArch64
- [ ] `false_sharing.c` con y sin relleno a 64 bytes

Referencias:
- [m5ops](https://www.gem5.org/documentation/general_docs/m5ops/): instrucciones mágicas y compilación de libm5.
- [Goto y van de Geijn (2008), *Anatomy of High-Performance Matrix Multiplication*](https://doi.org/10.1145/1356052.1356053): por qué importa el orden de los bucles y el bloqueo.
- [Drepper, *What Every Programmer Should Know About Memory*](https://people.freebsd.org/~lstewart/articles/cpumemory.pdf): cachés, líneas y falso compartido.

#### Paso 5. Automatizar corridas y extracción de métricas

*Semana 1 · AC3*

Antes de barrer parámetros, escriban un script que lance una corrida por
configuración en su propia carpeta y otro que convierta `stats.txt` en una
fila de CSV.

```bash
for w in 1 2 4 8; do
  out=results/e2/w$w
  build/ARM_MESI/gem5.opt -d $out \
    configs/deprecated/example/se.py \
    --cpu-type=O3CPU --caches --l2cache \
    --param "system.cpu[0].issueWidth=$w" \
    -c src/gemm_scalar -o 128 &
done; wait
python3 scripts/parse_stats.py results/e2 > e2.csv
```

- [ ] Un script por experimento, ejecutable con un solo comando
- [ ] El parser toma solo el bloque de estadísticas de la ROI

Referencias:
- [Entender las estadísticas de gem5](https://www.gem5.org/documentation/learning_gem5/part1/gem5_stats/): qué significa cada métrica de `stats.txt`.
- [Guía de pandas](https://pandas.pydata.org/docs/user_guide/index.html): unir y resumir CSV.
- [Tutoriales de Matplotlib](https://matplotlib.org/stable/tutorials/index.html): gráficos para el informe.

#### Paso 6. E1: línea base de un núcleo

*Semana 1*

Corran GEMM escalar con TimingSimple, Minor y O3 para N = 64 y 128. Comparen
ciclos, IPC y tasas de fallo, y expliquen la diferencia entre ejecución en
orden y fuera de orden.

- [ ] 6 corridas (3 CPU × 2 tamaños) en CSV
- [ ] Gráfico de IPC por CPU y explicación en 3–5 oraciones

Referencias:
- [Modelo O3CPU](https://www.gem5.org/documentation/general_docs/cpu_models/O3CPU): etapas y parámetros del núcleo fuera de orden.
- [Modelo MinorCPU](https://www.gem5.org/documentation/general_docs/cpu_models/minor_cpu): pipeline en orden de 4 etapas.
- Hennessy y Patterson, *Computer Architecture: A Quantitative Approach*, cap. 3: ILP y planificación dinámica.

### Semana 2 · Paralelismo dentro del núcleo

#### Paso 7. E2: arquitectura superescalar

*Semana 2*

Barran el ancho (1, 2, 4, 8) y el tamaño del ROB (32, 64, 192). Ajusten de
forma coherente `fetchWidth`, `decodeWidth`, `renameWidth`, `issueWidth`,
`commitWidth` y `numROBEntries`.

- [ ] 12 configuraciones en CSV
- [ ] Identificado el recurso que satura el IPC (ROB lleno, IQ lleno, dependencias, memoria)

Referencias:
- [Smith y Sohi (1995), *The Microarchitecture of Superscalar Processors*](https://doi.org/10.1109/5.476078): lectura clásica sobre límites del ILP.
- [Parámetros de O3CPU](https://www.gem5.org/documentation/general_docs/cpu_models/O3CPU): nombres exactos de anchos y colas.

#### Paso 8. E3: extensiones vectoriales SVE

*Semana 2*

Compilen la versión SVE, confirmen que el compilador vectorizó el bucle y
barran VL = 128 a 1024. Comparen instrucciones ejecutadas y ciclos contra la
versión escalar.

```bash
aarch64-linux-gnu-gcc -O3 -march=armv8-a+sve \
  -fopt-info-vec -static gemm_sve.c -o gemm_sve

# VL en múltiplos de 128 bits (2 = 256 bits)
--param "system.cpu[:].isa[:].sve_vl_se=2"
```

- [ ] Confirmada la vectorización (`-fopt-info-vec` o desensamblado)
- [ ] Verificado el nombre del parámetro de VL en su versión
- [ ] Gráfico de *speedup* vs. VL con explicación del límite

Referencias:
- [Stephens et al. (2017), *The ARM Scalable Vector Extension*](https://doi.org/10.1109/MM.2017.35): diseño agnóstico a la longitud vectorial.
- [Arm C Language Extensions (ACLE)](https://github.com/ARM-software/acle): intrínsecos SVE para C.
- [Autovectorización en GCC](https://gcc.gnu.org/projects/tree-ssa/vectorization.html): por qué un bucle se vectoriza o no.
- Hennessy y Patterson, cap. 4: arquitecturas vectoriales y SIMD.

#### Paso 9. Avance con el profesor

*Fin de semana 2 · AC3, AC4*

Presenten en 10 minutos los gráficos de E1–E3 y lo que no han logrado. Usen
la retroalimentación para ajustar el plan y registren en la bitácora qué
estrategias funcionan y cuáles no.

- [ ] Gráficos E1–E3 con ejes y unidades
- [ ] Lista de bloqueos y plan para la semana 3

**Aprendizaje continuo:** comparen su avance con las metas del paso 2. Si
una estrategia no funcionó (p. ej., ver videos sin practicar), cámbienla y
anótenlo; ese cambio es evidencia para AC4.

### Semana 3 · Paralelismo entre núcleos e integración

#### Paso 10. E4: multiprocesador

*Semana 3*

Paralelicen GEMM por filas y midan con 1, 2, 4 y 8 núcleos O3 de ancho 2.
Calculen *speedup* y eficiencia y estimen la fracción serial con la ley de
Amdahl.

```bash
build/ARM_MESI/gem5.opt -d results/e4/n4 \
  configs/deprecated/example/se.py -n 4 \
  --cpu-type=O3CPU --caches --l2cache \
  -c src/gemm_omp -o "128 4"
```

- [ ] Número de hilos igual al de núcleos simulados
- [ ] Curva de *speedup* contra la ideal y fracción serial estimada

> Si OpenMP falla en modo SE, usen pthreads con enlace estático.

Referencias:
- [Tutoriales de OpenMP](https://www.openmp.org/resources/tutorials-articles/): paralelizar bucles con pragmas.
- [Hill y Marty (2008), *Amdahl's Law in the Multicore Era*](https://doi.org/10.1109/MC.2008.209): núcleos simples vs. complejos bajo un presupuesto, clave para E6.
- Hennessy y Patterson, cap. 5: multiprocesadores de memoria compartida.

#### Paso 11. E5: coherencia de memoria

*Semana 3*

Con Ruby, corran `false_sharing.c` con y sin relleno y GEMM paralelo en
MESI_Two_Level y MOESI_CMP_directory, con 2 a 8 núcleos. Midan
invalidaciones, mensajes y latencia de fallos.

```bash
build/ARM_MOESI/gem5.opt -d results/e5/moesi_n4 \
  configs/deprecated/example/se.py -n 4 --ruby \
  --cpu-type=TimingSimpleCPU \
  -c src/false_sharing -o "4 nopad"
```

- [ ] Matriz protocolo × relleno × núcleos completa
- [ ] Explicado qué estado del protocolo genera el tráfico extra

Referencias:
- [Ruby en gem5](https://www.gem5.org/documentation/general_docs/ruby/): protocolos disponibles y su configuración.
- [Learning gem5, parte III](https://www.gem5.org/documentation/learning_gem5/part3/MSIintro/): cómo se describe un protocolo en SLICC.
- [Nagarajan, Sorin, Hill y Wood (2020), *A Primer on Memory Consistency and Cache Coherence*](https://doi.org/10.1007/978-3-031-01764-3): referencia completa de MESI, MOESI y directorios.

#### Paso 12. E6: exploración bajo presupuesto y propuesta

*Semana 3*

Usen lo aprendido en E2–E5 para escoger al menos 6 configuraciones con costo
≤ 32 (la calculadora de la sección 1 ayuda). Midan GEMM con N = 128 y elijan
la mejor por tiempo y por rendimiento/costo.

- [ ] Cada configuración justificada por un resultado previo
- [ ] Tabla final: configuración, costo, tiempo, rendimiento/costo
- [ ] Análisis de sensibilidad: ¿qué cambia con N = 1024 o presupuesto de 16?

Referencias:
- Jain (1991), *The Art of Computer Systems Performance Analysis*: diseño de experimentos y comparación de sistemas.
- Hennessy y Patterson, cap. 1: principios cuantitativos y costo-rendimiento.

### Semana 4 · Cierre

#### Paso 13. Informe, repositorio y video

*Semana 4*

Usen la holgura para repetir corridas fallidas, escribir el informe IEEE y
producir el video: guion, grabación, edición y publicación en YouTube como
no listado.

- [ ] README que regenera todos los CSV y gráficos
- [ ] Informe ≤ 8 páginas con propuesta y alternativas
- [ ] Guion con tiempos por bloque y responsable de cada parte
- [ ] Grabación con los 4 integrantes y gráficos legibles en pantalla
- [ ] Video de 12–15 min subido como no listado, con subtítulos revisados
- [ ] Enlace probado desde otra cuenta y entregado en la plataforma

Referencias:
- [Plantillas IEEE](https://www.ieee.org/conferences/publishing/templates.html): LaTeX y Word.
- [Rougier et al. (2014), *Ten Simple Rules for Better Figures*](https://doi.org/10.1371/journal.pcbi.1003833): gráficos claros para el informe y el video.
- [OBS Studio](https://obsproject.com/): grabar pantalla y cámara, gratuito.
- [Shotcut](https://shotcut.org/): editor de video libre.
- [Subir videos a YouTube](https://support.google.com/youtube/answer/57407?hl=es): ayuda oficial de YouTube.
- [Configuración de privacidad](https://support.google.com/youtube/answer/157177?hl=es): diferencia entre público, no listado y privado.

#### Paso 14. Reflexión crítica individual

*Semana 4 · AC4*

Repitan la matriz de competencias del paso 2, compárenla con la inicial y
evalúen cada estrategia con evidencia de la bitácora. Cierren con qué harían
distinto ante la próxima tecnología nueva.

- [ ] Matriz final y diferencia con la inicial
- [ ] Cada estrategia juzgada como eficaz o no, con evidencia
- [ ] Aporte individual a los 2 minutos de aprendizaje continuo del video

Referencias:
- Gibbs (1988), ciclo reflexivo: descripción, sentimientos, evaluación, análisis, conclusión, plan.
- Su propia bitácora: la principal evidencia para AC4.

---

Referencias consultadas al 22 de octubre de 2026. Las rutas y parámetros de
gem5 cambian entre versiones; verifiquen con la documentación de la versión
que usen.
