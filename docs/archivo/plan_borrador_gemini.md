# Borrador de plan de ejecución (Gemini)

> Borrador generado por Gemini 4 Hydrogen el 16-11-2026. Se conserva tal cual como
> registro. **No es el plan vigente:** la versión auditada y corregida es `docs/plan.md`,
> y los cambios están explicados en `docs/archivo/auditoria_plan.md`.

Proyecto 2 de Arquitectura de Computadores (EL4314, II-2026): **Arquitecturas paralelas para la multiplicación de matrices en gem5**.
- **Inicio:** lunes 16-11-2026 · **Entrega:** lunes 30-11-2026 (**14 días / 2 semanas**, no 4).
- **Equipo:** 3 integrantes reales (**Integrante A**, **Integrante B**, **Integrante C**), adaptado de los 4 asumidos en `docs/enunciado.md`.
- **Entorno base:** `ghcr.io/gem5/devcontainer:v26-0` (trae `/usr/local/bin/gem5` = `build/ALL/gem5.opt` y `gcc-aarch64-linux-gnu`), ejecutado en GitHub Codespaces (4 u 8 núcleos) y/o WSL2 local (7.4 GB RAM total / ~3.5 GB libres en WSL, sin Docker ni `sudo` sin clave).

---

## (a) Resumen del problema y pregunta a responder

Se modela el equipo de arquitectura de un procesador para **inferencia en el borde** (*edge inference*), donde la multiplicación de matrices densas en precisión simple (`C = A × B`, `float32`, $N \in \{64, 128\}$) concentra más del 80 % del cómputo de una capa totalmente conectada (`docs/enunciado.md`). Con **gem5** en modo *System-Call Emulation* (SE) e ISA **ARMv8 + SVE**, se evalúan progresivamente microarquitecturas en orden/fuera de orden (E1), ancho superescalar y ventana de instrucciones (E2), extensión vectorial SVE (E3), multiprocesamiento en memoria compartida (E4) y protocolos de coherencia Ruby más falso compartido (E5).

**Pregunta central:** Bajo un presupuesto fijo de **32 unidades de costo**, definido por:
$$\text{Costo} = N_{\text{núcleos}} \times \left(\frac{W_{\text{issue}}}{2} + \frac{VL}{128}\right) \le 32$$
con $N_{\text{núcleos}} \in \{1, 2, 4, 8\}$, $W_{\text{issue}} \in \{1, 2, 4, 8\}$ y $VL \in \{128, 256, 512, 1024\}$ bits, **¿qué combinación de núcleos, ancho superescalar, longitud vectorial y protocolo de coherencia minimiza el tiempo de ejecución de GEMM (y cuál maximiza rendimiento/costo)?**

---

## (b) Decisiones técnicas propuestas y su justificación

### 1. Diseño de los cuatro benchmarks (`src/`)

Todos los benchmarks se compilan de forma **estática** (`-static`) para **AArch64** (`aarch64-linux-gnu-gcc`), ya que en modo SE no hay kernel ni enlazador dinámico completo `[manual_conceptos_gem5, §3.1]`, `[S01_main, p. 9]`, y delimitan estrictamente el cómputo medido con:
```c
#include <gem5/m5ops.h>
// init(...) fuera de la ROI
m5_reset_stats(0, 0);   // inicio ROI
kernel(...);
m5_dump_stats(0, 0);    // fin ROI
// check(...) e impresión de checksum fuera de la ROI
```
enlazando `libm5.a` compilada para AArch64 (`VERIFICAR:` ruta de cabeceras y `libm5.a` en el contenedor).

1. **`src/gemm_scalar.c`**
   - **Tipo de dato:** `float` (`float32`), tamaño $N \in \{64, 128\}$ por `argv[1]`. Memoria total para $N=128$: $3 \times 128^2 \times 4\text{ B} = 192\text{ KB}$ (para $N=64$: $48\text{ KB}$).
   - **Orden de bucles — Decisión:** Usar **`ikj`** en la familia GEMM principal (`gemm_scalar`, `gemm_sve`, `gemm_omp`) en lugar del `ijk` ingenuo de `matmul.c` (Semana 6).
     - *Justificación:* En `ijk` (`matmul.c`), `B[k*N + j]` avanza con zancada $N$ (por columnas), destruyendo la localidad espacial `[practica_gem5_memoria_cache, §4]` y bloqueando la vectorización contigua en el bucle interno. En `ikj`, `a_ik = A[i*N + k]` es invariante en el bucle `j`, mientras `B[k*N + j]` y `C[i*N + j]` se recorren contiguamente por filas (`stride-1`), maximizando localidad espacial `[S03_Presentacion_Memoria_Capitulo_8, p. 10]`, `[S05_Enunciados_cache_con_solucion, p. 5]` y aislando limpiamente en E1–E4 los efectos microarquitectónicos (sin mezclar un algoritmo malo con la ganancia de SVE).
     - *Alineación e inicialización:* Reservar `A, B, C` con `aligned_alloc(64, ...)` (alineado a línea de caché de 64 B para evitar cruces de línea innecesarios en cargas SVE). Inicializar con un generador LCG determinista como `matmul.c` (fuera de la ROI).
     - *Compilación:* `-O2 -march=armv8-a -mno-sve -fno-tree-vectorize -static` (o `-O2` con verificación en desensamblado de que `gemm_scalar` NO use NEON SIMD, para que sea un escalar real frente a E3!).
     - *Verificación fuera de ROI:* Comparar contra un checksum de referencia precalculado o acumulado en `double` e imprimir `N=... checksum=...` fuera de `m5_dump_stats` para evitar *dead-code elimination* (`matmul.c`).
2. **`src/gemm_sve.c`**
   - **Autovectorización vs. intrínsecos ACLE — Decisión:** Implementar con **intrínsecos ACLE** (`#include <arm_sve.h>`, `svwhilelt_b32`, `svld1_f32`, `svdup_f32`, `svmla_f32_x`, `svst1_f32`, `svcntw()`), y contrastar en el análisis de compilación contra `gemm_scalar.c` compilado con `-O3 -march=armv8-a+sve -fopt-info-vec`.
     - *Justificación:* Con el bucle `ikj`, el bucle interno `j` realiza `C[i*N + j] += a_ik * B[k*N + j]`. Usando ACLE VLA (*Vector-Length Agnostic*) garantizamos 100 % que el binario generado usa instrucciones SVE puras (`whilelt`, `ld1w`, `fmla z.s`, `st1w`) válidas desde `VL = 128` hasta `1024` bits sin que GCC emita rutas NEON de 128 bits ni versiones escalares de respaldo. Se verifica obligatoriamente con `aarch64-linux-gnu-objdump -d` y leyendo `svcntw()` (fuera de la ROI) para confirmar que gem5 inyecta el `VL` configurado.
     - *Compilación:* `-O3 -march=armv8-a+sve -static`.
3. **`src/gemm_omp.c`**
   - **OpenMP vs. `pthreads` — Decisión:** Escribir `gemm_omp.c` con `#pragma omp parallel for schedule(static)` sobre el bucle externo `i` (filas de `C`) usando `-fopenmp -static`, pero tener **listo desde el día 2** un *fallback* equivalente en `pthreads` estático (`-lpthread`, con barrera simple o `pthread_create`/`pthread_join` fuera/dentro de la ROI según corresponda — ojo: incluir `pthread_create`/`join` dentro de la ROI permite medir el costo real de arranque/sincronización frente a la Ley de Amdahl en E4, o medir región paralela pura + barrera!).
     - *Justificación:* Cada fila de `C` para $N=64$ ocupa $64 \times 4 = 256\text{ B}$ (4 líneas de caché) y para $N=128$ ocupa $512\text{ B}$ (8 líneas de caché). Repartir bloques contiguos de filas entre $T$ hilos garantiza **cero falso compartido** en escrituras a `C`, a la vez que todos leen `B` (solo lectura compartida). La interfaz será `./gemm_omp <N> <T>` fijando `omp_set_num_threads(T)` (y `OMP_NUM_THREADS=T`). Para E6, compilar además una variante híbrida `gemm_omp_sve` (o bandera `-DUSE_SVE` en el mismo fuente) que combine hilos + SVE en cada núcleo.
     - *Nota ROI en E4:* Dejar la creación del pool (o la llamada paralela) clara y documentada: si el fork/join de hilos se incluye en la ROI, refleja la fracción serial $(1-f)$ de Amdahl `[S15_Practica_Arquitectura_Computadoras, §H ej. 74]`.
4. **`src/false_sharing.c`**
   - **Diseño:** Microbenchmark parametrizable `./false_sharing <T> <pad|nopad> [iters]`, inspirado en `ex07_coherencia.asm` `[S12_lab12_multiprocesadores, §5.4]`:
     - `T` hilos ($2, 4, 8$), cada uno incrementa **exclusivamente su propio contador** `K` veces (p. ej. `K = 200000` iteraciones; ajustar en prueba piloto para que dure ~2–10 min en Ruby SE mode).
     - En modo `nopad`: `struct { uint64_t val; } cnt[8]` alineado a 64 B -> los 8 contadores de 8 B caben en **una única línea de caché de 64 B**.
     - En modo `pad`: `struct { uint64_t val; char pad[56]; } __attribute__((aligned(64))) cnt[8]` -> cada contador ocupa su propia línea de 64 B.
     - *Detalle crítico de compilación:* Dentro del bucle de incremento, usar acceso `volatile` o operación atómica (`__atomic_fetch_add(&cnt[id].val, 1, __ATOMIC_RELAXED)` o `__ATOMIC_SEQ_CST`) para impedir que `-O2` mantenga el contador en un registro y evitar que el hardware oculte todo el tráfico de coherencia en *store buffers* (como demostró `ex07_coherencia` en `[S12_lab12_multiprocesadores, §5.4]`: `LOCK ADD` expuso 2.4× de degradación donde `ADD` simple casi no mostró rebote). Con `pthreads` estático (`-O2 -static -lpthread`), creando/uniendo hilos con una barrera antes de iniciar la ROI (o `m5_reset_stats` justo tras sincronizar hilos en barrera y `m5_dump_stats` antes del `join`, o rodeando el conjunto paralelo; medir cuál evita sesgar las métricas de coherencia por el `pthread_create` inicial).

---

### 2. Configuración de gem5 por experimento (`configs/`)

> **Nota crítica (`investigacion_gem5.md`):** `ghcr.io/gem5/devcontainer:v26-0` trae `/usr/local/bin/gem5` (`build/ALL/gem5.opt`), pero podría no incluir `configs/` ni `util/m5`. En el Día 1 se comprueba y, si faltan, se clona `https://github.com/gem5/gem5` en la etiqueta `v26.0` (solo árbol de fuentes/scripts, **sin compilar gem5**) para disponer de `configs/` y compilar `util/m5` para `aarch64`.

Se recomienda crear un script unificado limpio **`configs/sim_gemm.py`** (basado en `configs/deprecated/example/se.py` o en `gem5.components` — `VERIFICAR:` cuál maneja mejor `--ruby`, `MESI_Two_Level`, `MOESI_CMP_directory`, `ArmO3CPU` y `sve_vl_se` en v26.0):
- **Reloj base:** `2GHz`, memoria `DDR4_2400_8x8` o `DDR3_1600_8x8` (`512MB`–`2GB`), línea de caché `64` bytes (`cache_line_size = 64`).
- **Jerarquía clásica (E1–E4, y opcional en E6 si se compara con Ruby):**
  - L1I privada: `32kB`, 2 o 4 vías (`VERIFICAR:` latencias típicas 2 ciclos).
  - L1D privada: `32kB`, 4 u 8 vías, `mshrs = 4`–`8`.
  - L2 compartida: `256kB` (o `512kB`), 8 vías, `mshrs = 20`.
- **Subsistema Ruby (E5, y E6 para validar coherencia en el diseño ganador):**
  - Protocolos: `MESI_Two_Level` y `MOESI_CMP_directory` con `SimpleNetwork` (para evitar el costo extra 2x de Garnet en tiempos de simulación, salvo que `MOESI_CMP_directory` exija configuración específica en `v26-0`, `VERIFICAR:`).
  - L1I/L1D privadas `32kB`, L2 compartida/bancos `256kB`–`512kB` homogéneos con E1–E4.

### 3. Lista exacta de corridas y conteo (E1–E6)

| Exp. | Benchmark | CPU / Memoria | Parámetros barridos | Conteo de corridas |
|---|---|---|---|---|
| **E1** | `gemm_scalar` | Clásica L1+L2 | `CPU` $\in \{\text{TimingSimple}, \text{Minor}, \text{O3}\}$ (1 núcleo) × $N \in \{64, 128\}$ | $3 \times 2 = \mathbf{6}$ |
| **E2** | `gemm_scalar` | `O3CPU` + Clásica | `W` $\in \{1, 2, 4, 8\}$ (fijando `fetch=decode=rename=issue=commit=W`) × `ROB` $\in \{32, 64, 192\}$ × $N \in \{64, 128\}$ | $4 \times 3 \times 2 = \mathbf{24}$ *(mín. 12 en $N=128$)* |
| **E3** | `gemm_scalar` + `gemm_sve` | `O3CPU` ($W=2$ o $4$) + Clásica | `escalar` (1) + `SVE` con `sve_vl_se` $\in \{1, 2, 4, 8\}$ ($128..1024$ b) × $N \in \{64, 128\}$ | $(1 + 4) \times 2 = \mathbf{10}$ |
| **E4** | `gemm_omp` | `O3CPU` ($W=2$) + Clásica | $N_{\text{núcleos}} \in \{1, 2, 4, 8\}$ (`T = N_núcleos`) × $N \in \{64, 128\}$ | $4 \times 2 = \mathbf{8}$ |
| **E5** | `false_sharing` + `gemm_omp` | `TimingSimpleCPU` (para `false_sharing`) + `O3CPU` $W=2$ (para `gemm_omp`) + **Ruby** | 2 protocolos (`MESI_Two_Level`, `MOESI_CMP_directory`) × [`false_sharing` (`nopad`, `pad`) × $N_{\text{núcleos}} \in \{2, 4, 8\}$ + `gemm_omp` ($N=128$) × $N_{\text{núcleos}} \in \{2, 4, 8\}$] | $2 \times (6 + 3) = \mathbf{18}$ *(24 si se añade $N=64$ en `gemm_omp`)* |
| **E6** | `gemm_omp` / `gemm_sve` híbrido | `O3CPU` + Ruby (protocolo ganador en E5, + contraste del otro en top 2) | **8 candidatas** con $\text{Costo} \le 32$ en $N=128$ (+ 2 corridas de sensibilidad para presupuesto 16 y $N=256$ para validar tendencia hacia $N=1024$) | $\mathbf{10}$ *(18 si se corre $N=64$)* |
| **Total** | | | | **76 corridas** *(base completa)* |

*(En el Paso E2, `numIQEntries` se mantendrá fijo en un valor estándar, p. ej. 64, o escalado explícitamente y documentado en `config.ini` para poder observar si satura antes el ROB o la IQ).*

---

## (c) Métricas, hipótesis y justificación teórica por experimento

### E1 — Línea base de un núcleo
- **Métricas:** `simSeconds` (tiempo ROI), `system.cpu.numCycles`, `simInsts`, `IPC = simInsts / numCycles`, `CPI = 1 / IPC`, tasas de fallo `overallMissRate::total` y `overallMisses::total` de `dcache`, `icache` y `l2cache`.
- **Hipótesis y por qué:**
  - `TimingSimpleCPU` tendrá el peor IPC (< 0.4) y mayor conteo de ciclos porque ejecuta una sola instrucción a la vez sin *pipelining* y se detiene completamente en cada fallo de caché `[manual_conceptos_gem5, §4]`.
  - `MinorCPU` mejorará notablemente al solapar etapas en un *pipeline* en orden `[manual_conceptos_gem5, §4]`, `[S15_Practica_Arquitectura_Computadoras, §B ej. 13]`, pero se atascará ante dependencias verdaderas RAW de cargas/FMA (`fmla`/`fmul` + `fadd` en `ikj`) `[S08_Paralelismo_instrucciones_lectura, p. 7–8]`.
  - `O3CPU` alcanzará el mayor IPC (superando a `MinorCPU` en ~1.3×–2×) porque su ejecución fuera de orden y renombramiento de registros rompen dependencias falsas WAR/WAW y permiten adelantar instrucciones independientes (cálculo de direcciones, iteraciones siguientes) mientras espera una carga `[S08_Paralelismo_instrucciones_lectura, p. 9–13]`, `[S08_Presentacion_Capitulo7_ILP, p. 11–12]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 27]`, más Hennessy & Patterson cap. 3.
  - Con `ikj` y $N=64$ ($48\text{ KB}$ total, $A$ y $B$ activos $< 32\text{ KB}$ por bloque de filas), habrá pocos fallos de capacidad en L1D; con $N=128$ ($192\text{ KB} > 32\text{ KB}$ L1D, $< 256\text{ KB}$ L2), aumentarán los fallos de capacidad en L1D que serán capturados por L2 `[S04_Presentacion_Cache, p. 10, 14]`, `[practica_gem5_memoria_cache, §7]`.

### E2 — Arquitectura superescalar
- **Métricas:** `IPC`, `numCycles`, ocupación/atascos de ROB e IQ (`VERIFICAR:` nombres exactos en gem5 v26: `rob.reads`/`writes`, `rename.ROBFullEvents`, `rename.IQFullEvents`, `iq.fu_full`), y predicción de saltos (`branchPred.condIncorrect`, `iew.branchMispredicts`).
- **Hipótesis y por qué:**
  - El IPC crecerá con $W$ de 1 a 2 y de 2 a 4, pero se **saturará entre $W=4$ y $W=8$** debido a las limitaciones fundamentales del ILP `[S08_Paralelismo_instrucciones_lectura, p. 4–6]`, `[S08_Presentacion_Capitulo7_ILP, p. 8]`: la cadena de dependencia RAW en el acumulador o en `C[i][j] += a*B[k][j]`, los saltos de bucle cada pocas instrucciones y los límites de puertos de lectura/escritura a memoria `[S10_Ejercicios, p. 11 (ej. 7.7, 7.11)]` (Smith & Sohi 1995).
  - Un **ROB pequeño (`32`)** restringirá la ventana de instrucciones y estrangulará incluso a $W=4$ y $W=8$ (`ROBFullEvents` altos), impidiendo encontrar instrucciones independientes más allá de una o dos iteraciones; subir a `ROB=64` liberará parte del ILP y `ROB=192` solo beneficiará si la IQ (`numIQEntries`) y el ancho de memoria acompañan `[S08_Paralelismo_instrucciones_lectura, p. 6, 10]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 29]`. Con $W=8, \text{ROB}=192$, el cuello pasará de la ventana al ancho de banda de L1D o a la IQ.

### E3 — Extensiones vectoriales SVE
- **Métricas:** `simInsts`, `numCycles`, `simSeconds`, *speedup* respecto a `gemm_scalar`, tasa de fallos L1D/L2, tráfico de memoria.
- **Hipótesis y por qué:**
  - SVE (arquitectura SIMD en la taxonomía de Flynn `[S08_Presentacion_Capitulo7_ILP, p. 2]`) reducirá drásticamente el número de instrucciones dinámicas (`simInsts`) porque cada instrucción vectorial `fmla` / `ld1w` procesa $VL/32$ elementos (`4, 8, 16, 32` floats) a la vez, amortizando además la sobrecarga de control del bucle (comparaciones, incrementos y saltos) igual que ocurre con *loop unrolling* `[S08_Paralelismo_instrucciones_lectura, p. 17–18]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 32]`.
  - **¿Escala linealmente el *speedup* con VL?** No hasta 1024 bits. De `128` a `256` y `512` bits la ganancia será fuerte (con $N=128$, 16 floats por vector = 64 B = exactamente 1 línea de caché `[S04_Presentacion_Cache, p. 3]`), pero al pasar a **`VL = 1024` bits** (32 floats = 128 B = 2 líneas de caché por carga) se observará **saturación** por: (1) límite de ancho de línea de caché (64 B) y puertos/MSHRs de L1D `[manual_conceptos_gem5, §6]`, (2) ancho de emisión del núcleo (`O3CPU` tiene un ancho de unidades SIMD/FP finito), y (3) para $N=64$, un vector de 1024 bits solo hace 2 iteraciones por fila, reduciendo el margen de solapamiento de latencia (Stephens et al. 2017; Hennessy & Patterson cap. 4).

### E4 — Multiprocesador
- **Métricas:** `simSeconds` / `numCycles` (del núcleo más lento / ROI global), *speedup* $S(n) = T(1)/T(n)$, eficiencia $E(n) = S(n)/n$, fracción serial estimada $(1-f)$ vía Ley de Amdahl, fallos L1D y L2 globales (`l2cache.overallMisses::total`).
- **Hipótesis y por qué:**
  - Con 2 y 4 núcleos el *speedup* será cercano al lineal (eficiencia > 80 % en $N=128$), porque las filas de `C` son independientes y cada núcleo recibe una fracción contigua sin falso compartido `[S13_Miltiprocesadores, p. 2]`.
  - Con 8 núcleos la eficiencia caerá por: (1) **sincronización** al abrir/cerrar la región paralela y **balance de carga** si el hilo maestro asume inicialización/reducción o si la creación de hilos entra en ROI `[S13_Miltiprocesadores, p. 2–3]`, `[S12_lab12_multiprocesadores, §2.1]`; (2) **fracción serial** $(1-f)$ por Ley de Amdahl `[S15_Practica_Arquitectura_Computadoras, §H ej. 74]`, que estimaremos despejando $1-f = \frac{1/S(n) - 1/n}{1 - 1/n}$; y (3) **contención en L2 compartida y bus** cuando 8 núcleos leen `B` simultáneamente `[S13_Miltiprocesadores, p. 5–7]`, `[S15_Practica_Arquitectura_Computadoras, §H ej. 80]`. (Nota: para $N=64$, la sobrecarga de `libgomp`/pthreads será proporcionalmente mayor que en $N=128$, dando una fracción serial aparente más alta).
  - Si en $N=128$ ($192\text{ KB}$) la porción de datos activos cabe mejor al repartirse entre $n$ cachés L1D privadas de $32\text{ KB}$, podría amortiguarse la caída de fallos L1D (mecanismo de caché agregada de `[S13_Miltiprocesadores, p. 4]`, `[S12_lab12_multiprocesadores, §2.2]`).

### E5 — Coherencia de memoria
- **Métricas:** `simSeconds`, número de invalidaciones, total de mensajes/tráfico en red Ruby, latencia promedio de fallo (`miss_latency`), transiciones de estado en L1/L2 (`M`, `E`, `S`, `I`, `O` según protocolo).
- **Hipótesis y por qué:**
  - En `false_sharing` **`nopad`**, los $T$ contadores comparten la misma línea de caché de 64 B. Cada escritura de un núcleo exige permiso exclusivo (estado `M`), enviando mensajes de **invalidación** a las demás cachés y provocando un rebote continuo $M \rightarrow I \rightarrow M$ (o $M \rightarrow O/I$) `[S12_lab12_multiprocesadores, §5.4]`, `[S13_Miltiprocesadores, p. 11–13]`. Al escalar de 2 a 8 núcleos, el tráfico y la latencia promedio de fallo se dispararán (degradación severa / *speedup* < 1).
  - En `false_sharing` **`pad`** (relleno a 64 B), cada contador reside en su propia línea de caché; tras el fallo obligatorio inicial, cada línea permanece en `M` en la caché privada de su núcleo con **casi cero invalidaciones ni mensajes de coherencia** `[S12_lab12_multiprocesadores, §5.4]`, `[S04_Presentacion_Cache, p. 3]`.
  - **MESI vs. MOESI:** En `MESI_Two_Level`, cuando un núcleo lee una línea que otro núcleo tiene en estado `M`, el propietario debe escribir la línea hacia L2/memoria para pasar a `S` `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 13]`, `[S12_lab12_multiprocesadores, §8.9]`. En `MOESI_CMP_directory`, el estado **`Owned (O)`** permite servir la línea sucia **directamente caché-a-caché** sin escribirla primero a memoria principal `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 13]` (Nagarajan et al. 2020). En `gemm_omp` (poca compartición de datos modificados entre hilos, solo lectura compartida de `B` y escritura disjunta en `C`), la diferencia MESI vs. MOESI será pequeña (posiblemente ligera ventaja de MOESI tras sincronización/inicialización compartida); en patrones con alta migración lectura-escritura (y en `false_sharing` con lecturas intermedias), MOESI reducirá tráfico hacia memoria/directorio.

### E6 — Integración bajo presupuesto
- **Métricas:** Tiempo GEMM $N=128$ (`simSeconds`), `Costo`, rendimiento ($1/T$), **rendimiento/costo** ($1/(T \times \text{Costo})$), e IPC/eficiencia agregada.
- **Hipótesis y por qué:** Bajo $\text{Costo} \le 32$, las arquitecturas balanceadas con **4 u 8 núcleos moderados ($W=2$ o $4$) y SVE medio ($VL=256$ o $512$)** superarán a los extremos (1 núcleo gigante $W=8, VL=1024$ subutilizado por límites de ILP `[S08_Paralelismo_instrucciones_lectura, p. 4]` y ancho de línea de caché; u 8 núcleos $W=1$ estrangulados por falta de ILP), tal como predice el modelo multicore de Hill y Marty (2008) y las conclusiones de E2–E4.

---

## (d) Candidatas iniciales para E6 y análisis de sensibilidad

Todas cumplen $\text{Costo} = N_{\text{núcleos}} \times (W_{\text{issue}}/2 + VL/128) \le 32$ con opciones válidas de `docs/enunciado.md` ($N_{\text{núcleos}} \in \{1,2,4,8\}$, $W_{\text{issue}} \in \{1,2,4,8\}$, $VL \in \{128,256,512,1024\}$):

| ID | Perfil arquitectónico | $N_{\text{núcleos}}$ | $W_{\text{issue}}$ | $VL$ (bits) | Fórmula | **Costo** | Justificación (desde E2–E5) |
|---|---|---|---|---|---|---|---|
| **C1** | Muchos núcleos simples + SVE base | 8 | 2 | 128 | $8 \times (1 + 1)$ | **16** | Maximiza TLP y cache agregada L1; baseline de bajo costo (sirve también para sensibilidad $\le 16$). |
| **C2** | Muchos núcleos + SVE doble | 8 | 2 | 256 | $8 \times (1 + 2)$ | **24** | Combina 8 hilos con duplicación SIMD sin saturar puertos L1D. |
| **C3** | Máximo paralelo balanceado | 8 | 4 | 256 | $8 \times (2 + 2)$ | **32** | Tope de presupuesto; aprovecha salto de ILP $W=2\rightarrow 4$ (E2) + $VL=256$ (E3) + 8 núcleos (E4). |
| **C4** | Balance medio-alto (4 núcleos) | 4 | 4 | 512 | $4 \times (2 + 4)$ | **24** | Menos contención de coherencia/L2 que 8 núcleos (E4/E5) y alinea $VL=512$ con línea de 64 B. |
| **C5** | 4 núcleos anchos + SVE 512 | 4 | 8 | 512 | $4 \times (4 + 4)$ | **32** | Tope de presupuesto; prueba si $W=8$ aporta algo junto a SVE 512 o se desperdicia frente a C3/C4. |
| **C6** | Pocos núcleos muy anchos | 2 | 8 | 1024 | $2 \times (4 + 8)$ | **24** | Extremo "núcleos complejos" (Hill & Marty 2008); menor presión en L2/Ruby pero vulnerable a saturación de ILP y VL=1024. |
| **C7** | 4 núcleos moderados (ppto 16) | 4 | 4 | 256 | $4 \times (2 + 2)$ | **16** | Punto óptimo sospechado para presupuesto reducido (16) y alta eficiencia rendimiento/costo. |
| **C8** | 8 núcleos angostos + SVE 256 | 8 | 1 | 256 | $8 \times (0.5 + 2)$ | **20** | Evalúa sacrificar ancho superescalar ($W=1$) a cambio de $N=8$ y $VL=256$. |

*(Protocolo Ruby para E6: usar el ganador de E5 —esperablemente `MOESI_CMP_directory`— en todas las candidatas, y repetir las 2 mejores con `MESI_Two_Level` si el tiempo lo permite).*

### Plan de análisis de sensibilidad (requerido en E6)
1. **Sensibilidad al tamaño de matriz ($N = 1024$):**
   - Para $N=1024$, el conjunto de trabajo de 3 matrices `float32` es $3 \times 1024^2 \times 4\text{ B} = \mathbf{12\text{ MB}}$, que desborda por completo L1D ($32\text{ KB}$) y L2 ($256$–$512\text{ KB}$) `[S04_Presentacion_Cache, p. 10]`.
   - *Evaluación:* Como simular $N=1024$ completo en `O3CPU + Ruby` tomaría decenas de horas, combinar: (a) medición de una matriz intermedia ($N=256$, $768\text{ KB} > \text{L2}$) en las top 2–3 candidatas para observar el cruce de capacidad de L2, y (b) **modelo analítico de techo (*roofline* / AMAT)** usando las tasas de fallo y ancho de banda medidos en gem5 `[S03_Presentacion_Memoria_Capitulo_8, p. 7]`, `[practica_gem5_memoria_cache, §6.4]`. Se espera que para $N=1024$ el cuello pase de cómputo a **ancho de banda de DRAM y capacidad de L2**, reduciendo la ventaja de $VL=512/1024$ o $W=8$ sin *blocking/tiling* (Goto & van de Geijn 2008).
2. **Sensibilidad al presupuesto ($\text{Costo} \le 16$):**
   - Con presupuesto 16 quedan excluidas C2, C3, C4, C5, C6 y C8. Compiten directamente **C1** (`N=8, W=2, VL=128`, costo 16), **C7** (`N=4, W=4, VL=256`, costo 16) y una variante `N=4, W=2, VL=256` (costo 12) o `N=2, W=4, VL=512` (costo 12). Se comparan directamente con los datos ya simulados de C1 y C7 para decidir si bajo presupuesto estricto conviene más paralelismo de hilos (C1) o equilibrio núcleo+vector (C7).

---

## (e) Estructura del informe IEEE (máx. 8 páginas) y guion del video (12–15 min)

### Estructura del informe IEEE (`report/`, máximo 8 páginas en `IEEEtran`)
1. **Título, autores (3) y Resumen (Abstract)** (~0.3 pág.): contexto de inferencia en el borde, metodología gem5 SE ARMv8+SVE, hallazgo principal de E6.
2. **I. Introducción y modelo de costo** (~0.6 pág.): importancia de GEMM, pregunta de investigación, ecuación de costo $\le 32$.
3. **II. Metodología y entorno experimental** (~1.0 pág.): configuración de `ghcr.io/gem5/devcontainer:v26-0` (versión exacta), diseño de los 4 benchmarks (`ikj`, ACLE SVE, OpenMP/pthreads, `false_sharing`), delimitación de ROI con `m5ops`, parámetros base de cachés clásicas y Ruby.
4. **III. Resultados y análisis (E1–E5)** (~3.6 pág., ~0.7 pág. por experimento con figura + explicación causal):
   - *A. Línea base uninúcleo (E1)*: tabla/gráfico IPC y fallos L1D/L2.
   - *B. Escalado superescalar y ventana de instrucciones (E2)*: curva IPC vs. $W$ y ROB, causa de saturación.
   - *C. Vectorización SVE (E3)*: instrucciones, ciclos y *speedup* vs. VL (128–1024).
   - *D. Escalamiento multiprocesador (E4)*: *speedup*, eficiencia, fracción serial de Amdahl y fallos L2.
   - *E. Coherencia de caché y falso compartido (E5)*: `nopad` vs. `pad`, `MESI_Two_Level` vs. `MOESI_CMP_directory`.
5. **IV. Propuesta arquitectónica E6 y análisis de sensibilidad** (~1.5 pág.): tabla comparativa de las 8 candidatas (tiempo, costo, rendimiento/costo), frontera de Pareto, justificación del diseño ganador y análisis de sensibilidad ($N=1024$ y presupuesto 16).
6. **V. Conclusiones y trabajo futuro** (~0.5 pág.) + **Enlace al video en YouTube (no listado)** + **Referencias** (~0.5 pág., incluyendo bibliografía del curso y referencias del enunciado).

### Guion del video de conclusiones (12–15 min, 3 integrantes)
*(Requisito de la rúbrica: los 3 integrantes aparecen en cámara/voz y hablan; gráficos legibles; responder preguntas posteriores en 3 días).*

| Bloque | Duración | Responsable | Contenido en pantalla |
|---|---|---|---|
| **1. Problema, metodología y modelo de costo** | 2:00 min | **Integrante A** | Contexto GEMM en el borde, `Costo <= 32`, setup ARMv8+SVE en gem5, ROI con `m5ops` y `ikj`. |
| **2. Resultados E1 y E2** | 2:30 min | **Integrante A** | Gráficos de IPC (TimingSimple/Minor/O3) y saturación superescalar ($W$ vs. ROB). |
| **3. Resultados E3 (SVE) y E4 (Multicore)** | 2:30 min | **Integrante B** | Gráficos *speedup* vs. VL y curva *speedup* vs. ideal + fracción serial de Amdahl. |
| **4. Resultados E5 (Coherencia y False Sharing)** | 2:00 min | **Integrante C** | Contraste `nopad` vs. `pad` y tráfico MESI vs. MOESI (`Owned`). |
| **5. Propuesta E6, Pareto y sensibilidad** | 2:30 min | **Integrante B** | Tabla/gráfico rendimiento vs. costo, arquitectura recomendada, sensibilidad ($N=1024$, ppto 16). |
| **6. Aprendizaje continuo (AC1–AC4)** | 2:00 min | **Todos (40 s c/u)** | Qué brecha tenía cada uno, qué estrategia aplicó, qué funcionó/no funcionó y verificación de IA. |
| **7. Conclusiones y recomendación final** | 1:00 min | **Integrante C** | Respuesta directa a la pregunta del proyecto y cierre. |
| **Total** | **14:30 min** | **Los 3** | Dentro del rango obligatorio **12–15 min**. |

---

## (f) Entregables individuales de Aprendizaje Continuo (AC1–AC4) y evidencias

Como solo hay 2 semanas, AC1 y AC2 se cierran en los **primeros 3 días**, AC3 se alimenta en **ambas semanas** y AC4 en los **últimos 3 días**:

| Objetivo | Qué entregar (individual) | Plazo | Evidencia concreta a ir guardando desde el Día 1 |
|---|---|---|---|
| **AC1** (Diagnóstico) | Matriz de 10–12 competencias (nivel 0–3 con ejemplo justificativo) + 3 brechas priorizadas con meta y fecha. *PDF 1–2 pág. junto con AC2.* | **Mié 18-11** (Día 3) | Captura/ejemplo de nivel inicial (ej. "0 en SVE ACLE, 1 en Python de gem5, 1 en Ruby"). |
| **AC2** (Vigilancia tecnológica) | Ficha de 2+ tecnologías emergentes (p. ej. Arm SVE/SME, RISC-V Vector RVV, gem5 stdlib v26 / Ruby SLICC) + 1+ recurso confiable citado. | **Mié 18-11** (Día 3) | Enlaces exactos consultados (Stephens et al., docs gem5, ACLE), notas de por qué importa para el proyecto y aprendizaje propio. |
| **AC3** (Bitácora semanal) | Entradas de semanas 1 y 2 por persona: necesidad, acción, tiempo invertido, resultado, evidencia y **3+ estrategias variadas** (p. ej., leer papers/docs, experimentar en simulador/objdump, depurar con pares/profesor, **verificar outputs de IA con corrida propia**). | **S1: Dom 22-11** / **S2: Dom 29-11** | Hashes de commits Git, salidas `aarch64-linux-gnu-objdump`, capturas de `stats.txt`/`config.ini`, errores resueltos, logs de verificación cuando se usó IA. |
| **AC4** (Reflexión crítica) | PDF de **1 página** comparando matriz inicial vs. final con evidencia + evaluación crítica de cada estrategia + qué haría distinto + aporte de 40 s al bloque de 2 min en el video. | **Sáb 28-11 / Dom 29-11** | Tabla comparativa nivel inicial vs. final respaldada por artefactos del repo (`src/`, `scripts/`, `report/`). |

---

## (g) Cronograma día por día (16-11-2026 al 30-11-2026)

**Reparto de experimentos entre 3 integrantes:**
- **Integrante A:** Responsable de integración Git/entorno (Semana 1), **E1** (compartido) + **E2 (Superescalar)** + automatización base (`parse_stats.py`).
- **Integrante B:** **E3 (SVE ACLE)** + **E4 (Multiprocesador)** + **E6** (coordinación de matriz Pareto y gráficos).
- **Integrante C:** **E5 (Ruby MESI vs. MOESI y `false_sharing`)** + **E1** (apoyo) + validación de `m5ops` y edición final de video/LaTeX (Semana 2).

| Día / Fecha | Hito / Entregable | Integrante A | Integrante B | Integrante C |
|---|---|---|---|---|
| **D1 · Lun 16-11** | Arranque y verificación del contenedor | Levantar `ghcr.io/gem5/devcontainer:v26-0` (Codespaces + test WSL), verificar `configs/` y `libm5.a`, correr "hola mundo" SE (`chore/env-setup`). | Leer `S08_*`, `S03_*`, `S04_*`; definir estructura de `gemm_scalar.c` y `gemm_sve.c` (`feat/benchmarks-base`). | Leer `S12_*`, `S13_*`; compilar `libm5.a` para AArch64 si falta; probar `gemm_omp` `-fopenmp` vs. `pthreads` en SE. |
| **D2 · Mar 17-11** | Benchmarks validados (`N=16, 64` nativo y gem5) | Implementar `configs/sim_gemm.py` + `scripts/parse_stats.py` (solo ROI!) (`feat/gem5-config`). | Completar `gemm_scalar.c` y `gemm_sve.c` (ACLE), validar checksum y desensamblado SVE (`feat/gemm-sve`). | Completar `gemm_omp.c` y `false_sharing.c` (`nopad`/`pad`), validar que `nopad` comparte línea de 64 B (`feat/gemm-omp-fs`). |
| **D3 · Mié 18-11** | **Hito 1:** AC1+AC2 listos + E1 completo | Correr **E1** (6 corridas), generar CSV y gráfico E1 (`feat/e1-baseline`). Redactar AC1+AC2. | Verificar parámetro `sve_vl_se` en v26-0 con corrida piloto de E3 (`N=64`). Redactar AC1+AC2. | Verificar selección Ruby `MESI_Two_Level` y `MOESI_CMP_directory` en `ALL/gem5.opt`. Redactar AC1+AC2. |
| **D4 · Jue 19-11** | Inicio barridos E2, E3, E5 | Escribir `scripts/run_e2.sh` y lanzar mitad de **E2** ($N=64$ y $W=1,2$ de $N=128$) (`feat/e2-superscalar`). | Escribir `scripts/run_e3.sh` y correr completo **E3** (10 corridas) (`feat/e3-sve`). | Escribir `scripts/run_e5.sh` y probar `false_sharing` en Ruby (`N=64`/pocas iters) para calibrar tiempos. |
| **D5 · Vie 20-11** | E2 y E3 cerrados; E4 en marcha | Terminar **E2** ($W=4,8$, 24 corridas totales), parsear CSV y diagnosticar ROB/IQ. | Escribir `scripts/run_e4.sh` y correr **E4** (8 corridas) (`feat/e4-multicore`). | Lanzar matriz `false_sharing` de **E5** (12 corridas en MESI y MOESI). |
| **D6 · Sáb 21-11** | Gráficos E1–E4 + E5 `gemm_omp` | Generar gráficos definitivos E1 y E2 (`scripts/plot_e1_e2.py`) y validar `config.ini`. | Generar gráficos E3 y E4 + ajuste de Ley de Amdahl (`scripts/plot_e3_e4.py`). | Correr `gemm_omp` en Ruby de **E5** (6–12 corridas), vigilar RAM/cuota Codespaces. |
| **D7 · Dom 22-11** | **Hito 2 (Fin S1):** E1–E5 preliminares + Bitácora S1 (AC3) | Revisar reproducibilidad `run_e1.sh`, `run_e2.sh`; entrada AC3 S1; preparar mini-revisión interna. | Revisar `run_e3.sh`, `run_e4.sh`; entrada AC3 S1; proponer lista final de candidatas E6. | Cerrar CSV y gráficos E5 (`feat/e5-coherence`); entrada AC3 S1. |
| **D8 · Lun 23-11** | Consolidación E1–E5 y arranque E6 | Repetir cualquier corrida fallida/dudosa de E1–E2; redactar Sección II y III.A–B del informe (`docs/report-s1`). | Implementar `gemm_omp_sve` híbrido (hilos + ACLE SVE) y validar checksum (`feat/e6-exploration`). | Validar métricas de invalidación/mensajes Ruby en E5 y redactar Sección III.E. |
| **D9 · Mar 24-11** | Barrido **E6** (candidatas C1–C8) | Apoyar corridas de **E6** en Codespaces (C1–C4) y extraer métricas. | Correr **E6** (C5–C8) + sensibilidad presupuesto 16 y $N=256$. | Redactar borrador de metodología/coherencia y montar plantilla IEEE LaTeX (`report/main.tex`). |
| **D10 · Mié 25-11** | **Hito 3:** Congelar simulaciones E1–E6 | Verificar que **100 %** de CSV y figuras de E1–E6 se regeneran con un comando. | Análisis cuantitativo E6 (Pareto, rendimiento/costo, modelo analítico $N=1024$). | Redactar Sección III.C–D con Integrante B y revisar citas `[curso:...]` + externas. |
| **D11 · Jue 26-11** | Borrador completo Informe IEEE | Redactar E1–E2 + revisión técnica cruzada de todas las explicaciones causales. | Redactar Sección IV (E6 + sensibilidad) y conclusiones preliminares. | Maquetar figuras vectoriales PDF/PNG (300 dpi, estilo Rougier 2014) en `report/`. |
| **D12 · Vie 27-11** | **Hito 4:** Informe IEEE pulido ($\le 8$ pág.) + Guion video | Revisión completa del informe y verificar límite $\le 8$ páginas. Preparar su parte del guion. | Preparar láminas limpias (E3, E4, E6) con gráficos legibles para OBS. | Armar guion cronometrado (14:30 min) y verificar audio/cámara de los 3. |
| **D13 · Sáb 28-11** | Grabación del video + AC3/AC4 | Grabar bloques propios + bloque AC4; redactar Reflexión Crítica AC4 (1 pág.). | Grabar bloques propios + bloque AC4; redactar Reflexión Crítica AC4 (1 pág.). | Grabar bloques propios, editar video en Shotcut, subir como **no listado** a YouTube, revisar subtítulos. |
| **D14 · Dom 29-11** | **Hito 5:** Prueba de reproducibilidad y QA total | Clonar repo limpio / probar `run_e1..e6.sh` y `README.md` de reproducción; merge final `develop` $\rightarrow$ `main`. | Verificar enlace del video desde cuenta externa e insertarlo en `report/main.tex`; recompilar PDF final. | Cerrar bitácoras AC3 (S2) y verificar todos los PDF individuales (AC1–AC4). |
| **D15 · Lun 30-11** | **ENTREGA FINAL** | Verificación final de plataforma, informe PDF, repo GitHub y coevaluación. | Subir entregables y verificar enlace de YouTube. | Completar coevaluación individual y respaldo final en `main`. |

---

## (h) Riesgos y planes de respaldo

1. **OpenMP (`-fopenmp -static`) falla en modo SE de gem5** (syscalls no soportadas por `libgomp`, *futex* o *affinity*):
   - *Respaldo:* Conmutar de inmediato a **`pthreads` con `-lpthread -static`** (como sugiere `docs/enunciado.md` línea 392). Se decide en el Día 1–2 antes de lanzar E4/E5.
2. **La imagen `ghcr.io/gem5/devcontainer:v26-0` no incluye `configs/` ni `util/m5`** (`investigacion_gem5.md`):
   - *Respaldo:* Clonar `https://github.com/gem5/gem5` con `--depth 1 --branch v26.0` en `/tmp/gem5-src` (o en el workspace sin commitear), copiar `configs/` necesarios o escribir `configs/sim_gemm.py` puro con `m5.objects`, y compilar `util/m5` con `scons build/arm64/out/libm5.a` (`VERIFICAR:` ruta exacta de `util/m5` en v26.0).
3. **RAM limitada en la laptop principal (3.5 GB libres en WSL, sin Docker):**
   - *Respaldo:* Usar **GitHub Codespaces** (4 núcleos / 16 GB RAM o 8 núcleos / 32 GB RAM) para todas las corridas pesadas de Ruby (`O3CPU` 8 núcleos consume ~1.8–2.6 GB RSS; ver `investigacion_gem5.md`). Si se corre algo en WSL local, usar **Apptainer vía `micromamba`** (cero sobrecarga de `ptrace`) y **NUNCA ejecutar 2 instancias de gem5 en paralelo** en WSL. Vigilar la cuota mensual de Codespaces (120–180 core-hours/mes: ¡apagar/eliminar codespaces ociosos!).
4. **Tiempos de simulación altos en Ruby 8 núcleos $N=128$ (20–40 min por corrida según `investigacion_gem5.md`):**
   - *Respaldo:* (a) Calibrar iteraciones de `false_sharing` para que cada corrida tome < 5 min; (b) en GEMM, si inicializar matrices en `O3CPU + Ruby` tarda demasiado, usar **fast-forwarding** con `AtomicSimpleCPU` hasta `m5_reset_stats` o mantener la inicialización ligera en `TimingSimpleCPU` (con $N=128$ son solo $32\,768$ elementos, muy rápido); (c) en Codespaces de 8 núcleos (32 GB RAM), correr hasta 4–6 instancias en paralelo (si no son de 8 hilos de host cada una, ya que gem5 es *single-threaded*).
5. **El compilador optimiza `false_sharing` o autovectoriza `gemm_scalar`:**
   - *Respaldo:* Compilar `gemm_scalar` con `-mno-sve -fno-tree-vectorize` e inspeccionar con `aarch64-linux-gnu-objdump -d` para confirmar ausencia de instrucciones SIMD. En `false_sharing`, usar `__atomic_fetch_add` o `volatile` + `asm volatile("" ::: "memory")` y verificar en el ensamblado que hay `ldxr`/`stxr` o `str`/`ldr` en cada iteración.
6. **Retraso en el cronograma de 2 semanas con 3 personas:**
   - *Respaldo:* Priorizar $N=128$ en E2 y E6 si el tiempo apremia (manteniendo $N=64$ y $128$ completos en E1, E3 y E4), y congelar simulaciones estrictamente el **miércoles 25-11** para proteger el informe IEEE (25 %+ de evaluación indirecta), la reproducibilidad (5 %) y el video (10 %).

---

## (i) Lista de dudas que deben verificarse con una simulación real (`VERIFICAR:`)

Antes de lanzar los barridos completos, el Día 1–2 debe validar en `ghcr.io/gem5/devcontainer:v26-0`:

1. **VERIFICAR:** Contenido exacto del contenedor `ghcr.io/gem5/devcontainer:v26-0`: versión exacta reportada por `/usr/local/bin/gem5 --version`, si existen `/gem5/configs/` y `/gem5/util/m5/` o si hay que clonar el repositorio `gem5` (`v26.0`) aparte.
2. **VERIFICAR:** Cómo se compila `libm5.a` y dónde están `gem5/m5ops.h` para AArch64 (`util/m5/build/arm64/out/libm5.a` vs. `aarch64`), y confirmar con `hola_m5.c` que `m5_reset_stats(0, 0)` y `m5_dump_stats(0, 0)` generan un bloque limpio de ROI en `m5out/stats.txt` (en ocasiones genera 2 bloques —pre-ROI y ROI— o 1 bloque limpio tras reset; `parse_stats.py` debe inspeccionar cuántos bloques `Begin Simulation Statistics` produce!).
3. **VERIFICAR:** Ruta válida de script base en v26.0 (`configs/deprecated/example/se.py` vs. `gem5.components` stdlib) y la lista real de CPUs con `gem5 ... --list-cpu-types` (`TimingSimpleCPU`, `MinorCPU`, `O3CPU` / `ArmO3CPU`).
4. **VERIFICAR:** Nombres exactos de parámetros en `O3CPU` e ISA ARM en v26.0:
   - `system.cpu[:].isa[:].sve_vl_se` (confirmar con `svcntw()` dentro de gem5 para valores `1, 2, 4, 8`).
   - `fetchWidth`, `decodeWidth`, `renameWidth`, `issueWidth`, `commitWidth`, `numROBEntries`, `numIQEntries` (confirmar en `m5out/config.ini` que realmente tomaron los valores pasados).
5. **VERIFICAR:** Selección en tiempo de ejecución de **`MESI_Two_Level`** y **`MOESI_CMP_directory`** dentro de `/usr/local/bin/gem5` (`build/ALL/gem5.opt`): qué flag o clase de Ruby (`--ruby --ruby-protocol=...` en `se.py` vs. `MESI_Two_Level_CacheHierarchy` / script `configs/ruby/MOESI_CMP_directory.py`) funciona sin errores ni *deadlocks* en ARM SE mode, y si `SimpleNetwork` funciona con ambos o si `MOESI_CMP_directory` requiere algún parámetro de topología (`--num-dirs`, `--num-l2caches`).
6. **VERIFICAR:** Si `aarch64-linux-gnu-gcc -fopenmp -static` corre de forma estable con `1, 2, 4, 8` hilos en gem5 SE mode (`O3CPU` + clásicas y + Ruby), o si dispara syscalls no implementadas y debe usarse `pthreads` desde el inicio.
7. **VERIFICAR:** Nombres exactos de estadísticas en `m5out/stats.txt` de gem5 v26.0:
   - Tiempo e IPC: `simSeconds` (antes `sim_seconds`), `simInsts` (antes `sim_insts`), `system.cpu.numCycles`, `system.cpu.ipc` (en `O3CPU`, o `system.cpu0.ipc` en multinúcleo).
   - E2 (saturación ROB/IQ/saltos): nombres exactos de eventos de llenado de ROB/IQ (`rename.ROBFullEvents`, `rename.IQFullEvents`, `iq.fu_full`, `iew.branchMispredicts` / `branchPred.condIncorrect`).
   - E5 (Ruby): nombres exactos de contadores de **invalidaciones**, **mensajes de red** y **latencia promedio de fallo** en `system.ruby.*` para `MESI_Two_Level` y `MOESI_CMP_directory` (ya que varían según los archivos SLICC de cada protocolo).
8. **VERIFICAR:** Tiempo real de reloj de pared y RSS de memoria de una corrida piloto de `gemm_omp` ($N=128$, 8 núcleos `O3CPU` + Ruby) en Codespaces y en WSL local, para confirmar las estimaciones de `investigacion_gem5.md` (20–40 min) y dimensionar el número de iteraciones de `false_sharing`.
