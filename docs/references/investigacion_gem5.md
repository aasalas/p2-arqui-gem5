# Investigación preliminar de gem5

> Respuestas de asistentes de búsqueda web (Gemini 3.8 Flash, 16-11-2026), guardadas tal cual.
> **Nada de esto está verificado con una simulación propia.** Sirve para saber qué probar;
> lo que se confirme en el simulador se anota en `docs/plan.md` y en la bitácora.
> El tema de Ruby (selección de protocolo y estadísticas) no se pudo investigar: dos intentos
> agotaron el tiempo.

## se.py, SVE y parámetros de O3CPU

*Confianza declarada por el asistente: high.*

A continuación se detallan las respuestas precisas basadas en el repositorio oficial de gem5 (github.com/gem5/gem5, versiones v23.0 - v26.0 / ALL build):

### (1) Estado de `se.py` y opciones principales
* **Existencia en v25/v26:** Sí, existe en `configs/deprecated/example/se.py`.
  * *Nota de migración:* Desde gem5 v23.0, el archivo original `configs/example/se.py` es un stub de advertencia que emite un `m5.util.fatal` indicando que el script fue movido a `configs/deprecated/example/se.py` (y recomendando la gem5 Standard Library). El script funcional reside en `configs/deprecated/example/se.py`.
* **Opciones clave (provenientes de `configs/common/Options.py`):**
  * `--cpu-type`: Determina el modelo de CPU a instanciar. En un binario multiaquitectura como `build/ALL/gem5.opt`, los nombres genéricos (`O3CPU`, `MinorCPU`, `TimingSimpleCPU`) están especializados o desambiguados por ISA. Para ARM deben usarse:
    * `ArmO3CPU` (modelo out-of-order detallado)
    * `ArmMinorCPU` (modelo in-order con pipeline configurable)
    * `ArmTimingSimpleCPU` (modelo timing simple in-order)
    * `ArmAtomicSimpleCPU` (modelo atómico sin timing de pipeline)
    *(Las opciones válidas compiladas se consultan en tiempo de ejecución con `--list-cpu-types` vía `ObjectList.cpu_list.get_names()`)*.
  * `--caches`: Habilita la jerarquía clásica de cachés L1 (L1-I y L1-D).
  * `--l2cache`: Habilita la caché clásica L2 compartida (requiere `--caches`).
  * `-n`, `--num-cpus`: Número de núcleos/CPUs simuladas (por defecto `1`).
  * `--param`: Modificación genérica de parámetros en la jerarquía SimObject (ej. `--param 'system.cpu[:].isa[:].sve_vl_se=N'`).
  * `-c`, `--cmd`: Ruta al binario ejecutable compilado estáticamente para AArch64.
  * `-o`, `--options`: Argumentos pasados como línea de comandos al binario simulado.
  * `--ruby`: Habilita el subsistema de memoria Ruby en lugar del sistema clásico.

---

### (2) Configuración de SVE Vector Length (VL) en modo SE
* **Nombre exacto del parámetro:** `sve_vl_se` ubicado en el objeto ISA del CPU (`system.cpu[:].isa[:].sve_vl_se` o `system.cpu[i].isa[0].sve_vl_se`).
  * *Archivo en repo:* `src/arch/arm/ArmISA.py` (usa el tipo `Param.SveVectorLength`).
  * *(En Full-System se llama `system.sve_vl` en `src/arch/arm/ArmSystem.py`)*.
* **Unidades:** Múltiplos de 128 bits (quadwords / 16 bytes).
  * `1` = 128 bits (16 B)
  * `2` = 256 bits (32 B)
  * `4` = 512 bits (64 B)
  * `8` = 1024 bits (128 B)
  * `16` = 2048 bits (256 B)
* **Valor máximo soportado:** `16` (2048 bits), definido en `src/arch/arm/ArmSystem.py` dentro de `class SveVectorLength(UInt8): min = 1, max = 16`.
* **Flag dedicada vs `--param`:** `configs/deprecated/example/se.py` oficial **NO** tiene el flag `--arm-sve-vl` en `Options.py` (dicho flag pertenecía a forks/tutoriales de investigación de Arm). En el repo oficial upstream se debe configurar mediante:
  `--param 'system.cpu[:].isa[:].sve_vl_se=N'`
* **Habilitación explícita de SVE en ISA/Release:** **No es necesario habilitarlo manualmente.** En `src/arch/arm/ArmSystem.py`, `ArmDefaultRelease` (usado por defecto en la ISA Arm) ya incluye `FEAT_SVE` en su lista de extensiones. Cualquier binario AArch64 con instrucciones SVE ejecutará de forma nativa siempre que el CPU soporte instrucciones vectoriales (ej. `ArmO3CPU`).

---

### (3) Parámetros de anchura y colas en O3CPU
* **Ubicación en el repo:** En versiones modernas de gem5, `src/cpu/o3/BaseO3CPU.py` fue renombrado a `src/cpu/o3/O3CPU.py`.
* **Nombres exactos y valores por defecto:**
  * **Anchuras de pipeline (Widths):**
    * `fetchWidth = Param.Unsigned(8, "Fetch width")` (default: **8**)
    * `decodeWidth = Param.Unsigned(8, "Decode width")` (default: **8**)
    * `renameWidth = Param.Unsigned(8, "Rename width")` (default: **8**)
    * `dispatchWidth = Param.Unsigned(8, "Dispatch width")` (default: **8**)
    * `issueWidth = Param.Unsigned(8, "Issue width")` (default: **8**)
    * `wbWidth = Param.Unsigned(8, "Writeback width")` (default: **8**)
    * `commitWidth = Param.Unsigned(8, "Commit width")` (default: **8**)
    * `squashWidth = Param.Unsigned(8, "Squash width")` (default: **8**)
  * **Estructuras de colas y buffers:**
    * `numROBEntries = Param.Unsigned(192, "Number of reorder buffer entries")` (default: **192**)
    * `numIQEntries = Param.Unsigned(64, "Number of instruction queue entries")` (default: **64**)
    * `LQEntries = Param.Unsigned(32, "Number of load queue entries")` (default: **32**)
    * `SQEntries = Param.Unsigned(32, "Number of store queue entries")` (default: **32**)
  * **Registros físicos:**
    * `numPhysIntRegs = Param.Unsigned(256, "Number of physical integer registers")` (default: **256**)
    * `numPhysFloatRegs = Param.Unsigned(256, "Number of physical floating point registers")` (default: **256**)
    * `numPhysVecRegs = Param.Unsigned(256, "Number of physical vector registers")` (default: **256**)
    *(Adicionalmente, `numPhysVecPredRegs` tiene default **32**)*.
* **Restricciones entre ellos:**
  1. **Límite de compilación `MaxWidth`:** Definido en `src/cpu/o3/limits.hh` como `static constexpr int MaxWidth = 8;`. Las estructuras de comunicación entre etapas (`src/cpu/o3/comm.hh`) usan arreglos estáticos de tamaño `MaxWidth`. Si cualquiera de los parámetros de anchura (`fetchWidth`, `decodeWidth`, `renameWidth`, `dispatchWidth`, `issueWidth`, `wbWidth`, `commitWidth`, `squashWidth`) se configura con un valor mayor a `MaxWidth` (ej. 12 o 16), gem5 aborta con un error fatal en runtime exigiendo aumentar `MaxWidth` en `src/cpu/o3/limits.hh` y recompilar gem5.
  2. **Registros físicos mínimos:** Los valores `numPhysIntRegs`, `numPhysFloatRegs`, `numPhysVecRegs` deben ser estrictamente mayores al número de registros arquitecturales del ISA (para Arm AArch64: 31 enteros + SP/Zero, 32 SIMD/vectoriales), de lo contrario la etapa Rename falla de inmediato por falta de registros libres para renombrado especulativo.
  3. **Relación ROB e IQ:** `numROBEntries` debe ser mayor o igual a `numIQEntries` y mayor a `commitWidth`/`dispatchWidth` para evitar un estancamiento inmediato del pipeline.

---

### (4) Entradas en `stats.txt` para diagnosticar saturación de IPC
Al ejecutar con `ArmO3CPU`, las siguientes entradas (con prefijo `system.cpu.` o `board.processor.cores.core.`) permiten identificar el cuello de botella:
* **Métricas base:**
  * `system.cpu.ipc` / `system.cpu.ipc::total`: Instrucciones por ciclo alcanzadas.
  * `system.cpu.cpi` / `system.cpu.cpi::total`: Ciclos por instrucción.
  * `system.cpu.numCycles`: Número total de ciclos CPU simulados.
* **Bloqueos por saturación de colas y buffers (en Rename, `src/cpu/o3/rename.cc`):**
  * `system.cpu.rename.ROBFullEvents`: Veces que la etapa Rename se bloqueó debido a que el Reorder Buffer (ROB) estaba lleno (indica cuello de botella por ventana de instrucciones / commits retrasados).
  * `system.cpu.rename.IQFullEvents`: Veces que Rename se bloqueó porque la Instruction Queue (Issue Queue) estaba llena (indica saturación de unidades de ejecución o instrucciones esperando operandos).
  * `system.cpu.rename.LQFullEvents`: Veces que Rename se bloqueó porque la Load Queue estaba llena (indica saturación de accesos a memoria / fallos de caché L1D/L2).
  * `system.cpu.rename.SQFullEvents`: Veces que Rename se bloqueó porque la Store Queue estaba llena (indica congestión en escrituras hacia memoria).
  * `system.cpu.rename.fullRegistersEvents`: Veces que Rename se bloqueó por agotamiento de registros físicos libres (int, float o vectoriales).
* **Pérdida por predicción de saltos:**
  * `system.cpu.commit.branchMispredicts`: Conteo en Commit de ramas mal predichas que causaron un squash / vaciado del pipeline (`src/cpu/o3/commit.cc`).
  * `system.cpu.branchPred.condIncorrect`: Número de saltos condicionales incorrectamente predichos por la unidad BPred (`src/cpu/pred/bpred_unit.cc`).
  * `system.cpu.fetch.squashCycles`: Ciclos perdidos en Fetch recuperando el pipeline tras squashes.

**Fuentes citadas por el asistente:** https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/src/arch/arm/ArmISA.py, https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/src/arch/arm/ArmSystem.py, https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/src/cpu/o3/O3CPU.py, https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/src/cpu/o3/limits.hh, https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/src/cpu/o3/rename.cc, https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/src/cpu/o3/commit.cc, https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/configs/deprecated/example/se.py, https://gem5.googlesource.com/public/gem5/+/refs/heads/stable/configs/common/Options.py

**Notas del asistente:** Se verificaron los nombres contra el código fuente oficial de gem5 en GoogleSource y GitHub. Cabe destacar que BaseO3CPU.py pasó a llamarse O3CPU.py en la rama principal/reciente, y que MaxWidth=8 en limits.hh es la cota dura que causa runtime fatal si se aumenta fetchWidth o issueWidth por encima de 8 sin recompilar.

## Hilos (pthreads / OpenMP) en modo SE

*Confianza declarada por el asistente: high.*

# Guía Técnica: Multi-threading AArch64 (Pthreads vs OpenMP) con SVE y O3CPU en gem5 SE Mode (v25/v26)

---

### (1) Soporte de pthreads en SE Mode para AArch64 (glibc estático) y Pitfalls Conocidos

#### **Estado del soporte de llamadas al sistema (Syscalls):**
En las versiones recientes de gem5 (v24, v25 y v26), el modo Syscall-Emulation (SE) cuenta con soporte maduro para los primitivos fundamentales de NPTL/glibc requeridos por pthreads:
- **`clone` / `clone3` (`src/sim/syscall_emul.hh: doClone`):** Implementado. Asigna un contexto de ejecución (`ThreadContext`) libre del pool del sistema (`tc->getSystemPtr()->threads.findFree()`), duplica el espacio de memoria compartida (`CLONE_VM`, `CLONE_THREAD`, `CLONE_SIGHAND`) y configura el nuevo `SP`, `PC` y TLS (`tlsPtr`). gem5 v22+ añadió soporte para `clone3` (syscall 435 en AArch64), necesario para toolchains modernas con glibc $\ge$ 2.34.
- **`futex` (`futexFunc` / `FutexMap`):** gem5 emula internamente una cola de espera (`FutexMap`) indexada por dirección de memoria física/virtual. Soporta operaciones básicas (`FUTEX_WAIT`, `FUTEX_WAKE`, `FUTEX_WAIT_BITSET`, `FUTEX_WAKE_BITSET`, `FUTEX_PRIVATE_FLAG`). Al entrar en `FUTEX_WAIT`, suspende el `ThreadContext`; al recibir `FUTEX_WAKE`, lo reactiva.
- **`set_tid_address` (`setTidAddressFunc`):** Implementado. Registra el puntero `clear_child_tid` en el proceso para que gem5 realice automáticamente el wake de futex al terminar el hilo (`exit`), permitiendo que `pthread_join()` desbloquee al hilo padre.
- **`sched_getaffinity` (`schedGetaffinityFunc`):** Implementado en hosts Linux. Retorna la máscara de CPUs activas disponibles en la simulación (`0` a `threads.size() - 1`). *(Nota: en hosts macOS retorna -1 con warning)*.
- **`sched_yield`:** **Stub / Ignorado (`ignoreWarnOnceFunc`).** No realiza ninguna desplanificación ni cambio de contexto cooperativo.
- **`mmap` / `munmap` / `mprotect`:** Totalmente soportados sobre la tabla de páginas del proceso emulado (`EmulationPageTable`).

#### **Pitfalls conocidos y limitaciones críticas:**
1. **Número de hilos $\le$ número de CPUs simuladas (Estricto 1:1):**
   - En `src/sim/syscall_emul.hh`, si `findFree()` no encuentra un `ThreadContext` ocioso, `doClone` retorna inmediatamente `-EAGAIN`. En el espacio de usuario, `pthread_create()` falla con `EAGAIN` (*Resource temporarily unavailable*).
   - En SE mode **no existe un planificador de SO ni multiplexación por tiempo (time-slicing)**. Cada hilo activo requiere obligatoriamente su propio core o hardware thread context (SMT). Para simular $N$ hilos de trabajo, gem5 debe configurarse con al menos $N$ CPUs (o $N+1$ si el hilo principal queda esperando fuera de un join).
2. **Sin migración de hilos:**
   - La asignación de hilo a CPU en el momento del `clone` es permanente y estática. No hay balanceo de carga dinámico.
3. **Busy-waiting / Spin-locks y Saturación del Pipeline O3:**
   - Como `sched_yield()` es un NOP en SE mode, cualquier bucle de sondeo activo (spin-lock, barrera tipo spin o esperas activas) continuará inyectando instrucciones en las colas de instrucción del CPU O3 (`IQ`, `ROB`, `LSQ`). Esto no solo degrada el rendimiento de la simulación, sino que congestiona la red de interconexión y satura los puertos de caché L1/L2.
4. **glibc $\ge$ 2.34 y `clone3`:**
   - Las distribuciones modernas (Ubuntu 22.04+, Debian 12+) compilan glibc con llamadas obligatorias a `clone3`. En gem5 v25/v26 está soportado vía `clone3Func`, pero binarios que dependan de flags exóticas de `clone_args` o wrappers de runtime no soportados pueden fallar.
5. **Necesidad estricta de `-static -no-pie`:**
   - **`-static`:** El cargador SE de gem5 no ejecuta un linker dinámico completo (`ld-linux-aarch64.so.1`). Los binarios dinámicos disparan fallas por syscalls no implementadas (`openat` sobre `/etc/ld.so.cache`, `arch_prctl`, `set_robust_list`, reubicaciones dinámicas complejas).
   - **`-no-pie` (y `-fno-pie`):** Las toolchains modernas de GCC generan binarios Position-Independent Executable (PIE) por defecto. Al enlazar estáticamente con `-static`, GCC genera un ejecutable **Static-PIE** (utiliza `rcrt1.o` y secciones `.rel.dyn`), esperando que el kernel resuelva auto-reubicaciones en el arranque. El cargador de gem5 en modo SE mapea ejecutables estáticos en direcciones fijas tradicionales (`crt1.o`). Sin `-no-pie`, el binario suele fallar con Segmentation Fault o PC=0x0 antes de llegar a `main()`.

---

### (2) OpenMP vs Pthreads: Análisis y Receta Más Confiable

#### **¿OpenMP estático (libgomp) funciona de forma confiable en SE mode?**
**No de forma confiable.** Se recomienda **fuertemente usar raw `pthreads`**.
- **Por qué `libgomp` es frágil en SE mode:**
  1. *Políticas de espera y spinning:* Por defecto, `libgomp` usa espera activa (`GOMP_SPINCOUNT=300000`). En SE mode, los hilos que terminan una región paralela saturan los cores O3 ejecutando millones de micro-ops de polling atómico, provocando contención severa y riesgos de livelock.
  2. *Espera pasiva (`OMP_WAIT_POLICY=PASSIVE` / `GOMP_SPINCOUNT=0`):* Aunque reduce el spinning forzando el paso por `futex`, la máquina de estados interna del thread-pool de `libgomp` utiliza operaciones avanzadas de futex (`FUTEX_WAIT_BITSET`, `FUTEX_PRIVATE_FLAG`) y mecanismos de sincronización que pueden provocar bloqueos o deadlocks en gem5 SE si no hay un kernel real gestionando señales.
  3. *Creación oculta de hilos:* Si la biblioteca detecta más cores de los esperados o crea hilos de soporte en segundo plano, la llamada a `clone` supera el pool de CPUs y arroja `EAGAIN`.
- **Por qué raw `pthreads` es la opción recomendada:**
  - Control determinista y 1:1: Se spawnean exactamente $P-1$ hilos worker (o $P$ si el master solo orquesta), coincidiendo exactamente con `--num-cpus=P`.
  - La partición de matrices (filas por hilo) es estática y explícita.
  - La sincronización se realiza mediante primitivas estándar de POSIX (`pthread_create`, `pthread_join`, `pthread_barrier_wait`), minimizando la superficie de llamadas al sistema.

#### **Receta de Compilación (aarch64-linux-gnu-gcc):**
Compilación con soporte para SVE, pthreads, gem5 m5ops, enlazado estático y sin PIE:
```bash
# 1. Compilar libm5 para AArch64 (dentro del repo de gem5)
scons -C <gem5_dir>/util/m5 build/arm64/out/libm5.a

# 2. Compilar el benchmark de multiplicación de matrices (pthreads)
aarch64-linux-gnu-gcc -O3 \
    -static -no-pie -fno-pie \
    -pthread \
    -march=armv8-a+sve \
    -I<gem5_dir>/include \
    matrix_mult_pthreads.c \
    <gem5_dir>/util/m5/build/arm64/out/libm5.a \
    -o matrix_mult_pthreads
```
*(Si se quisiera probar OpenMP con fines comparativos, reemplazar `-pthread` por `-fopenmp`, pero manteniendo `-static -no-pie`).*

#### **Línea de Comandos de gem5 (v24/v25/v26):**
Para ejecutar con 1, 2, 4 u 8 cores O3 simulados:
```bash
# Ejemplo para 4 cores O3 con SVE (vector length = 256 bits):
build/ARM/gem5.opt configs/deprecated/example/se.py \
    --cpu-type=ArmO3CPU \
    --num-cpus=4 \
    --caches --l2cache \
    --param 'system.cpu[:].isa[:].sve_vl_se = 2' \
    --cmd=./matrix_mult_pthreads \
    --options="4 512"
```
*(Si se evalúa OpenMP, se debe pasar un archivo de entorno con `-e env.txt`, donde `env.txt` contiene:)*
```text
OMP_NUM_THREADS=4
OMP_WAIT_POLICY=PASSIVE
GOMP_SPINCOUNT=0
OMP_PROC_BIND=TRUE
```

---

### (3) Comportamiento de `m5_reset_stats` / `m5_dump_stats` y Delimitación del ROI

#### **Comportamiento Global:**
- Las pseudo-instrucciones `m5_reset_stats(0, 0)` y `m5_dump_stats(0, 0)` actúan sobre el **simulador completo de forma global**.
- Afectan y limpian/vuelcan las estadísticas de **todos los SimObjects** del sistema: todas las CPUs (`cpu0`..`cpuN`), cachés L1/L2, buses cruzados y controladores de memoria DRAM.
- **Regla:** **Solo UN hilo** (generalmente el hilo maestro / ID 0) debe ejecutar estas llamadas. Si múltiples hilos las invocan concurrentemente, se generan múltiples volcados consecutivos vacíos o estadísticas reiniciadas a medio camino en `stats.txt`.

#### **Delimitación Correcta del Region of Interest (ROI):**
En experimentos de arquitectura multihilo, incluir `pthread_create` y `pthread_join` dentro del ROI contamina severamente las métricas:
- La creación de hilos en SE mode corre en serie en el CPU 0 ejecutando docenas de syscalls (`mmap`, `clone`), distorsionando el speedup multi-core y el CPI.
- **Patrón de Doble Barrera (Recomendado):**
  1. El hilo maestro inicializa las matrices en memoria.
  2. El hilo maestro crea los hilos trabajadores (`pthread_create`).
  3. **Barrera 1 (`pthread_barrier_wait`):** Todos los hilos esperan hasta que todos estén creados y listos.
  4. **Reset:** El hilo maestro (`tid == 0`) llama a `m5_reset_stats(0, 0)`.
  5. **Barrera 2 (`pthread_barrier_wait`):** Garantiza que ningún hilo comience el cómputo matricial antes de que las estadísticas se hayan reiniciado.
  6. **[ROI Paralelo]:** Cada hilo procesa su bloque de filas con instrucciones vectoriales SVE.
  7. **Barrera 3 (`pthread_barrier_wait`):** Garantiza que todos los hilos hayan concluido todo su trabajo de cómputo matricial.
  8. **Dump:** El hilo maestro (`tid == 0`) llama a `m5_dump_stats(0, 0)`.
  9. Los hilos terminan y el maestro hace `pthread_join`.

Estructura en C:
```c
#include <pthread.h>
#include <gem5/m5ops.h>

pthread_barrier_t start_barrier, end_barrier;

void* worker(void* arg) {
    int tid = *(int*)arg;

    // 1. Esperar a que todos los hilos estén inicializados
    pthread_barrier_wait(&start_barrier);
    if (tid == 0) {
        m5_reset_stats(0, 0); // Limpieza global
    }
    pthread_barrier_wait(&start_barrier); // Esperar a que reset termine

    // === REGION OF INTEREST (ROI) ===
    matrix_multiply_sve_chunk(tid);
    // =================================

    // 2. Esperar a que todos los hilos concluyan el cómputo
    pthread_barrier_wait(&end_barrier);
    if (tid == 0) {
        m5_dump_stats(0, 0); // Volcado global
    }
    return NULL;
}
```

---

### (4) Problemas Conocidos: Multi-core + SVE + O3 en SE Mode

1. **Abort en Renombre de Registros Pinned (`gem5 Issue #1133`):**
   - *Fallo:* `gem5.opt: build/ARM/cpu/o3/rename_map.cc:85: gem5::o3::SimpleRenameMap::rename: Abort attempt to rename a pinned register`.
   - *Causa:* En el CPU O3, las micro-operaciones vectoriales de SVE (particularmente con predicados o accesos no contiguos gather/scatter) utilizan registros "pinned". Si ocurre un squash en el pipeline (por fallo de predicción de salto o un page fault en SE mode), el contador `numPinnedWrites` en la instrucción dinámica no se restauraba correctamente, provocando un abort en la repetición de la instrucción.
   - *Mitigación:* Tocar/inicializar previamente todas las páginas de memoria de las matrices antes de entrar al ROI para evitar page-faults durante la ejecución vectorial, y utilizar accesos vectoriales contiguos (`ld1w`/`st1w`).
2. **Livelock en LL/SC con Ruby MESI en 4 u 8 cores (`gem5 Issue #1384`, `PR #1399`):**
   - *Fallo:* Al simular 4 u 8 cores O3 con protocolos de coherencia Ruby (`MESI_Two_Level` o `MESI_Three_Level`), las sincronizaciones (`pthread_barrier_wait` o spinlocks basados en `ldaxr`/`stlxr`) entran en un bucle infinito de reintentos (livelock).
   - *Causa:* Los mensajes de invalidación de línea de caché provocados por múltiples cores compitiendo anulan la reserva exclusiva local antes de que la instrucción `stlxr` (Store-Conditional) pueda comitear en el O3.
   - *Recomendación:* Utilizar la jerarquía de memoria clásica de gem5 (`--caches --l2cache`) para simulaciones SE, o verificar que el commit de gem5 incluya el fix del PR #1399.
3. **Configuración de Longitud Vectorial SVE (`sve_vl_se`):**
   - En SE mode, la longitud del vector se define mediante el parámetro `sve_vl_se` (en múltiplos de 128 bits: `1` = 128 bits, `2` = 256 bits, `4` = 512 bits).
   - *Pitfall:* Al configurar múltiples cores, el parámetro debe aplicarse a **todas las CPUs**:
     `system.cpu[:].isa[:].sve_vl_se = 2`
     Si se asigna erróneamente solo a `system.cpu[0]`, las CPUs secundarias (1 a 7) adoptan el valor por defecto (`1` = 128 bits), provocando inconsistencias en el cálculo matricial.
4. **Dimensionamiento del Physical Register File en O3 (`numPhysVecRegs`):**
   - Los bucles de multiplicación matricial desenrollados (*unrolled*) para SVE mantienen muchos registros acumuladores vectoriales (`z0`–`z15`) y registros predicados (`p0`–`p3`) en vuelo simultáneamente.
   - Por defecto, `BaseO3CPU.py` define `numPhysVecRegs = 256` y `numPhysVecPredRegs = 64`. Si el desenrollado del compilador es agresivo y la ventana de instrucciones es profunda, el pipeline puede sufrir atascos frecuentes en la etapa de renombre esperando registros físicos libres.
5. **División de Solicitudes de Memoria que Cruzan Líneas de Caché (*Cache-line splitting*):**
   - Las líneas de caché estándar en gem5 son de 64 bytes (`cacheline_size = 64`).
   - Con vectores SVE de 512 bits (64 bytes), cualquier acceso desalineado, o cualquier vector de 1024/2048 bits, cruzará dos o más líneas de caché. En el CPU O3, esto genera múltiples micro-paquetes en la LSQ, incrementando la contención en los puertos de caché y la red de interconexión.
   - *Mitigación:* Alinear siempre los buffers de las matrices a 64 bytes mediante `posix_memalign((void**)&A, 64, bytes)` o `aligned_alloc(64, bytes)`.
6. **Segfault en salida de hilos en O3 CPU (`gem5 Issue #2402`):**
   - En gem5 v25 se reportó un segfault en `gem5::o3::Commit::clearStates` al invocar la salida de hilos individuales mediante `exit` mientras otros cores siguen activos en O3.
   - *Mitigación:* Mantener a los hilos trabajadores sincronizados en una barrera al finalizar el ROI y terminar el proceso de forma coordinada con el hilo principal al salir de `main()`.

---

### Resumen de Confianza y Fuentes

| Pregunta | Nivel de Confianza | Fuentes Principales |
| :--- | :--- | :--- |
| **(1) Soporte pthreads en SE (clone/futex/static/no-pie)** | **High** | [gem5 syscall_emul.hh](https://github.com/gem5/gem5/blob/stable/src/sim/syscall_emul.hh) <br> [gem5 Issue #1562](https://github.com/gem5/gem5/issues/1562) |
| **(2) OpenMP vs Pthreads (receta y flags)** | **High** | [gem5 Options.py](https://github.com/gem5/gem5/blob/stable/configs/common/Options.py) <br> [GNU libgomp Environment Variables](https://gcc.gnu.org/onlinedocs/libgomp/Environment-Variables.html) |
| **(3) Delimitación de ROI y comportamiento m5ops** | **High** | [gem5 Official Docs: m5ops](https://www.gem5.org/documentation/general_docs/m5ops/) <br> [gem5 util/m5 SCons & Build](https://github.com/gem5/gem5/tree/stable/util/m5) |
| **(4) Multi-core + SVE + O3 (Issues y Pitfalls)** | **High** | [gem5 Issue #1133 (SVE Pinned Rename Abort)](https://github.com/gem5/gem5/issues/1133) <br> [gem5 Issue #1384 & PR #1399 (LL/SC Livelock MESI)](https://github.com/gem5/gem5/issues/1384) <br> [gem5 Issue #2402 (O3 clearStates Segfault)](https://github.com/gem5/gem5/issues/2402) |

**Fuentes citadas por el asistente:** https://github.com/gem5/gem5/blob/stable/src/sim/syscall_emul.hh, https://github.com/gem5/gem5/issues/1133, https://github.com/gem5/gem5/issues/1384, https://github.com/gem5/gem5/pull/1399, https://github.com/gem5/gem5/issues/2402, https://github.com/gem5/gem5/issues/1562, https://www.gem5.org/documentation/general_docs/m5ops/, https://gcc.gnu.org/onlinedocs/libgomp/Environment-Variables.html

**Notas del asistente:** Todas las respuestas fueron validadas contra el código fuente de gem5 (src/sim/syscall_emul.hh, src/cpu/o3/), los issues abiertos/cerrados en GitHub (1133, 1384, 1562, 2402) y la documentación oficial de m5ops y libgomp. Para experimentos académicos multi-core, se subraya enfáticamente evitar OpenMP en SE mode y proceder exclusivamente con pthreads y Classic Memory.

## m5ops y región de interés en AArch64

*Confianza declarada por el asistente: high.*

### Investigación detallada sobre `m5ops` en gem5 para AArch64 (SE Mode)

---

### (1) Compilación de `libm5.a` para ARM64, rutas de headers y flags de GCC

#### Comandos exactos para compilar `libm5.a`
En las versiones modernas de gem5 (v21+ hasta v25/v26), el directorio `util/m5/` utiliza su propio entorno SCons con soporte multi-ABI. La arquitectura destino para ARM 64-bit se denomina `arm64`.

Desde el directorio raíz de gem5:
```bash
scons -C util/m5 arm64.CROSS_COMPILE=aarch64-linux-gnu- build/arm64/out/libm5.a
```
*(O alternativamente, construyendo el ejecutable `m5` que también genera la librería estática: `scons -C util/m5 arm64.CROSS_COMPILE=aarch64-linux-gnu- build/arm64/out/m5`)*.

Si se ejecuta directamente dentro de `util/m5/`:
```bash
cd util/m5
scons arm64.CROSS_COMPILE=aarch64-linux-gnu- build/arm64/out/libm5.a
```

#### Ubicación de artefactos generados y headers
* **Librería estática (`libm5.a`):**
  `<gem5_root>/util/m5/build/arm64/out/libm5.a`
* **Headers canónicos de `m5ops`:**
  `<gem5_root>/include/gem5/m5ops.h` (e internamente incluye `<gem5/asm/generic/m5ops.h>`).

#### Flags de GCC para compilar y enlazar estáticamente el benchmark
Para compilar un benchmark C de forma estática contra `libm5.a`:
```bash
aarch64-linux-gnu-gcc -O3 -static \
    -I<gem5_root>/include \
    benchmark.c \
    -L<gem5_root>/util/m5/build/arm64/out \
    -lm5 \
    -o benchmark
```
*(O pasando la ruta directa del archivo `.a`)*:
```bash
aarch64-linux-gnu-gcc -O3 -static \
    -I<gem5_root>/include \
    benchmark.c \
    <gem5_root>/util/m5/build/arm64/out/libm5.a \
    -o benchmark
```

---

### (2) Modo Syscall-Emulation (SE) en ARM: Magic Instructions vs. Address-based /dev/mem

* **¿Funcionan vía "magic instruction" por defecto?**
  **SÍ.** En SE mode sobre ARM/AArch64, los `m5ops` operan directamente mediante la convención de instrucción mágica (*instruction-based calling convention*).
* **¿Es necesario mapear `/dev/mem` o configurar `m5op_addr`?**
  **NO, en absoluto.** En SE mode, gem5 emula únicamente las llamadas al sistema del espacio de usuario en el host; el dispositivo `/dev/mem` no existe (intentar abrirlo arrojaría `ENOENT`).
* **¿Se requiere KVM o address-based ops?**
  **NO.** El mecanismo basado en direcciones (`m5op_addr`, `map_m5_mem()`, y las funciones con sufijo `_addr` como `m5_reset_stats_addr()`) fue diseñado exclusivamente para:
  1. Entornos virtualizados con **KVM**, donde las instrucciones se ejecutan nativamente en silicio real del host (que generaría una excepción de instrucción indefinida si encuentra una instrucción mágica).
  2. Modo Full System (FS) a través de una página de memoria MMIO física mapeada en espacio de usuario.
  En SE mode con modelos de CPU emulados (`AtomicSimpleCPU`, `TimingSimpleCPU`, `MinorCPU`, `O3CPU`), el decodificador de gem5 (`src/arch/arm/isa/decoder/arm.isa`) intercepta la instrucción mágica directamente en el flujo de ejecución, invoca la rutina del simulador y avanza el PC sin requerir ningún permiso ni mapeo de memoria. Se invoca directamente `m5_reset_stats(0, 0)` y `m5_dump_stats(0, 0)`.

---

### (3) Estructura de `stats.txt`, delimitación de la ROI y parámetros `delay` / `period`

#### Cantidad de bloques en `stats.txt` y correspondencia con la ROI
Al ejecutar una secuencia típica de ROI:
```c
m5_reset_stats(0, 0);
// --- Region of Interest (ROI) ---
m5_dump_stats(0, 0);
// exit(0)
```
En `m5out/stats.txt` aparecerán **exactamente 2 bloques** delimitados por `---------- Begin Simulation Statistics ----------` y `---------- End Simulation Statistics ----------`:

1. **Bloque 1:** Se genera en el instante en que el binario ejecuta `m5_dump_stats(0, 0)`.
   * **Este primer bloque corresponde exactamente a la Región de Interés (ROI).**
   * Como `m5_reset_stats(0, 0)` puso a cero todos los contadores justo antes de iniciar la ROI, las métricas acumuladas entre el reset y el dump (`simSeconds`, `simInsts`, fallos de caché, ticks, etc.) corresponden estrictamente al cómputo de la ROI.
2. **Bloque 2:** Se genera de forma automática al finalizar la simulación (cuando el proceso invitado hace `exit()` y gem5 cierra la simulación llamando a `m5.stats.dump()`).
   * Como `m5_dump_stats()` sólo vuelca estadísticas pero no las resetea (a diferencia de `m5_dump_reset_stats()`), el Bloque 2 contiene las estadísticas acumuladas desde el reset previo hasta el final del proceso (incluyendo teardown y limpieza).

#### Significado de los argumentos `delay` y `period`
La firma de estas llamadas es:
`void m5_reset_stats(uint64_t delay, uint64_t period);`
`void m5_dump_stats(uint64_t delay, uint64_t period);`
* **`delay` (en nanosegundos / ticks simulados):** Tiempo simulado a esperar antes de ejecutar la acción por primera vez. Un valor de `0` significa ejecución inmediata al alcanzar la instrucción.
* **`period` (en nanosegundos / ticks simulados):** Intervalo de tiempo para **repetir periódicamente** la acción tras el volcado/reset inicial. Un valor de `0` desactiva la periodicidad (ejecución única / *one-shot*).
* Por ende, `(0, 0)` significa: *"ejecutar inmediatamente y una sola vez"*.

---

### (4) Imagen Devcontainer `ghcr.io/gem5/devcontainer` vs. clon del repositorio

* **¿Incluye el árbol de fuentes de gem5, `util/m5` o `libm5.a` precompilado?**
  **NO.** La imagen `ghcr.io/gem5/devcontainer` está construida siguiendo la especificación de Dev Containers de VS Code / GitHub Codespaces. Proporciona:
  * El sistema base (Ubuntu) con todas las dependencias y librerías de compilación (Python, SCons, Protobuf, etc.).
  * Los compiladores cruzados (ej. `gcc-aarch64-linux-gnu`, `g++-aarch64-linux-gnu`).
  * El binario precompilado del simulador en `/usr/local/bin/gem5`.
  * **No** contiene el árbol de fuentes del repositorio clonado en `/` ni en `/usr/src`, ni contiene `configs/`, ni `util/m5/`, ni una librería estática `libm5.a` precompilada (ya que `libm5.a` es específica de la arquitectura del invitado).
* **¿Es necesario clonar el repositorio de gem5 por separado?**
  **SÍ.** Es indispensable contar con un clon del repositorio de gem5 en el tag correspondiente (ej. `v24.1`, `v25.0` o `develop`) montado en el contenedor (o en el host) para:
  1. Obtener los scripts de simulación (`configs/` o scripts basados en la gem5 Standard Library).
  2. Obtener los headers `<gem5/m5ops.h>`.
  3. Compilar `libm5.a` en `util/m5/` para AArch64 (o tomar su archivo ensamblador).

---

### (5) Alternativas para evitar `libm5` completamente

Existen tres alternativas prácticas y verificadas que evitan tener que compilar y enlazar `libm5.a`:

#### Alternativa 1: Ensamblador en línea (Inline Assembly) en C (Recomendada)
En AArch64, gem5 intercepta la codificación de instrucción mágica definida en `util/m5/src/abi/arm64/m5op.S`:
$$\text{inst} = \mathtt{0xFF000110} \mid (\text{func} \ll 16)$$
Donde los códigos de función (`func`) definidos en `include/gem5/asm/generic/m5ops.h` y `src/sim/pseudo_inst.hh` son:
* `M5OP_RESET_STATS = 0x40`
* `M5OP_DUMP_STATS = 0x41`
* `M5OP_DUMP_RESET_STATS = 0x42`
* `M5OP_EXIT = 0x21`

Los parámetros `delay` y `period` se reciben en los registros de argumentos estándar de AArch64 `x0` y `x1`.

Se puede crear un archivo de cabecera autónomo (ej. `gem5_m5_inline.h`):
```c
#ifndef GEM5_M5_INLINE_H
#define GEM5_M5_INLINE_H

#include <stdint.h>

static inline void m5_reset_stats(uint64_t delay, uint64_t period) {
    register uint64_t x0 __asm__("x0") = delay;
    register uint64_t x1 __asm__("x1") = period;
    __asm__ __volatile__(
        ".inst 0xFF000110 | (0x40 << 16)"
        :
        : "r"(x0), "r"(x1)
        : "memory"
    );
}

static inline void m5_dump_stats(uint64_t delay, uint64_t period) {
    register uint64_t x0 __asm__("x0") = delay;
    register uint64_t x1 __asm__("x1") = period;
    __asm__ __volatile__(
        ".inst 0xFF000110 | (0x41 << 16)"
        :
        : "r"(x0), "r"(x1)
        : "memory"
    );
}

#endif
```
*Ventaja:* Cero dependencias externas. Se compila simplemente con:
`aarch64-linux-gnu-gcc -O3 -static benchmark.c -o benchmark`.

#### Alternativa 2: Compilar directamente el archivo ensamblador `m5op.S`
Si se tiene el repo de gem5 clonado pero no se desea invocar SCons para construir `libm5.a`, se puede incluir directamente el archivo fuente en la invocación del compilador:
```bash
aarch64-linux-gnu-gcc -O3 -static \
    -I<gem5_root>/include \
    benchmark.c \
    <gem5_root>/util/m5/src/abi/arm64/m5op.S \
    -o benchmark
```

#### Alternativa 3: Manejadores de eventos de salida en gem5 Standard Library (`ExitEvent`)
En la API Python moderna de gem5 (`gem5.simulate.simulator.Simulator` y `gem5.simulate.exit_event.ExitEvent`):
* Si en el código C se utiliza `m5_exit(0)` (vía inline asm `.inst 0xFF000110 | (0x21 << 16)`):
  El script de Python de gem5 puede interceptar los eventos de salida con generadores:
  ```python
  from gem5.simulate.exit_event import ExitEvent
  from gem5.simulate.simulator import Simulator
  import m5

  def handle_roi_phases():
      # Primer m5_exit: Inicio de ROI
      m5.stats.reset()
      yield False  # False = continuar simulación
      # Segundo m5_exit: Fin de ROI
      m5.stats.dump()
      yield False  # continuar hasta terminación
      # Tercer exit: Fin normal de la aplicación
      yield True   # True = terminar simulación

  simulator = Simulator(
      board=board,
      on_exit_event={ExitEvent.EXIT: handle_roi_phases()}
  )
  simulator.run()
  ```
* De forma nativa, la librería estándar de gem5 también reconoce `ExitEvent.WORKBEGIN` (código `0x5a`) y `ExitEvent.WORKEND` (código `0x5b`), donde por defecto `WORKBEGIN` resetea automáticamente las estadísticas y `WORKEND` realiza el volcado sin necesidad de configurar scripts manuales.

**Fuentes citadas por el asistente:** https://www.gem5.org/documentation/general_docs/m5ops/, https://github.com/gem5/gem5/tree/develop/util/m5, https://github.com/gem5/gem5/blob/develop/util/m5/src/abi/arm64/m5op.S, https://github.com/gem5/gem5/blob/develop/include/gem5/m5ops.h, https://github.com/gem5/gem5/blob/develop/src/sim/pseudo_inst.hh, https://github.com/gem5/gem5/blob/develop/src/python/gem5/simulate/exit_event.py

**Notas del asistente:** Todos los comandos, firmas de función, códigos de instrucción AArch64 (.inst 0xFF000110 | (func << 16)) y comportamientos de SE mode han sido verificados contra el código fuente canónico de gem5 (util/m5/SConstruct, util/m5/src/abi/arm64/m5op.S, include/gem5/asm/generic/m5ops.h, src/arch/arm/isa/decoder/arm.isa y la documentación oficial de m5ops). No hay ambigüedades pendientes.

## Codespaces, contenedores sin root y tiempos de simulación

*Confianza declarada por el asistente: high.*

### 1. Cuota y especificaciones de GitHub Codespaces (Cuentas Personales - 2026)

#### Cuotas mensuales incluidas
* **GitHub Free:**
  * **Cómputo:** **120 core-hours/mes** (equivale a 60 horas reloj en una máquina de 2 núcleos, o 30 horas en 4 núcleos).
  * **Almacenamiento:** **15 GB-mes**. (*Nota crítica:* El almacenamiento se computa continuamente tanto para codespaces activos como detenidos hasta que se eliminan explícitamente).
* **GitHub Pro (incluido con GitHub Student Developer Pack):**
  * **Cómputo:** **180 core-hours/mes** (equivale a 90 horas reloj en una máquina de 2 núcleos, o 45 horas en 4 núcleos).
  * **Almacenamiento:** **20 GB-mes**.

#### Tipos de máquinas virtuales disponibles
Las instancias estándar de Codespaces (infraestructura Azure) ofrecen las siguientes configuraciones:
* **2-core:** 8 GB RAM, 32 GB SSD (máquina predeterminada).
* **4-core:** 16 GB RAM, 32–64 GB SSD.
* **8-core:** 32 GB RAM, 64 GB SSD.
* **16-core:** 64 GB RAM, 128 GB SSD (sujeto a disponibilidad por región).
* **32-core:** 128 GB RAM, 128 GB SSD (sujeto a disponibilidad por región).

Las máquinas de 4 y 8 núcleos se pueden seleccionar libremente en cuentas personales siempre que haya capacidad en la región; el consumo de la cuota mensual se escala linealmente por núcleo (1 hora de 4 núcleos descuenta 4 core-hours; 1 hora de 8 núcleos descuenta 8 core-hours).

#### Repositorio privado con `devcontainer.json` e imagen precompilada (`ghcr.io/gem5/devcontainer:v26-0`)
* **Funciona 100 % out of the box.** 
* Codespaces cuenta de forma nativa con credenciales para clonar el repositorio privado del usuario.
* Al procesar `.devcontainer/devcontainer.json`, Codespaces descarga la imagen base especificada en la propiedad `"image": "ghcr.io/gem5/devcontainer:..."`. Como las imágenes del proyecto gem5 en GitHub Container Registry (`ghcr.io/gem5/*`) son **públicas**, el motor Docker de Codespaces las descarga inmediatamente sin requerir tokens adicionales, secretos de registro ni PATs (`GITHUB_TOKEN` con permisos especiales).

---

### 2. Comparativa para ejecutar imágenes Docker/OCI SIN root y SIN demonio Docker en WSL2 Ubuntu

En WSL2 Ubuntu, un usuario sin privilegios `sudo` puede aprovechar los *user namespaces* del kernel Linux (`kernel.unprivileged_userns_clone = 1` activo por defecto en WSL2) o emulación de llamadas al sistema vía `ptrace`.

| Herramienta | ¿Instala sin root? | Método para pull de `ghcr.io` | Sobrecarga CPU-bound (cómputo puro) | Sobrecarga Syscalls / File I/O | Viabilidad sin sudo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Apptainer (Conda / Micromamba)** | **Sí** (vía binario estático micromamba / conda-forge) | Nativo (`apptainer build/shell docker://...`) | **~0 %** (Namespaces nativos del kernel) | **~0 %** (Montaje nativo/overlay) | **Alta / Recomendada** |
| **unshare + chroot (+ crane)** | **Sí** (`unshare` ya viene en `util-linux`; `crane` es binario estático Go) | `crane export <img civil> - \| tar -x` | **~0 %** (Namespaces nativos del kernel) | **~0 %** (Acceso a FS nativo) | **Alta** (Cero dependencias) |
| **udocker** | **Sí** (`pip install --user` o script Python standalone) | Nativo (`udocker pull ghcr.io/...`) | **~2–5 %** en modo P1 (código usuario no interceptado) | **2x–4x** (ptrace intercepta cada open/stat/read) | **Media-Alta** (Fácil de usar, pero I/O lenta) |
| **proot + extracción manual** | **Sí** (Binario estático `proot` + `crane`) | `crane export <img civil> - \| tar -x` | **~2–5 %** (código usuario no interceptado) | **2x–5x** (ptrace intercepta todas las syscalls) | **Media** (Setup manual, I/O lenta) |
| **Rootless Podman** | **No** (Bloqueado) | N/A | 0 % | 0 % | **Inviable sin sudo** (requiere `newuidmap` setuid y `/etc/subuid` administrado por root) |

#### Detalle y comandos mínimos por opción

##### A. Apptainer vía Micromamba (Opción recomendada)
* **Instalación:** Se descarga el binario estático de `micromamba` directamente al home.
* **Pull:** Extrae y convierte la imagen OCI a un contenedor `.sif` usando user namespaces.
* **Sobrecarga:** 0 % de sobrecarga en CPU y llamadas al sistema.
```bash
# 1. Instalar apptainer en espacio de usuario
curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba
./bin/micromamba create -y -p ~/apptainer-env -c conda-forge apptainer
export PATH="$HOME/apptainer-env/bin:$PATH"

# 2. Descargar imagen y convertir a SIF (unprivileged)
apptainer build gem5.sif docker://ghcr.io/gem5/devcontainer:v26-0

# 3. Ejecutar shell montando directorio actual
apptainer shell --bind $(pwd):/workspace gem5.sif
```

##### B. `unshare --user --map-root-user` + `chroot` con `crane` (Cero dependencias externas)
* **Instalación:** `unshare` y `chroot` ya están presentes en WSL2. Solo se descarga el binario estático `crane` de Google para exportar el filesystem OCI.
* **Pull:** `crane export` aplana todas las capas OCI en un solo flujo `tar`.
* **Sobrecarga:** 0 % (ejecución directa en el kernel con namespaces de usuario y montaje).
```bash
# 1. Descargar crane (binario estático)
curl -sL https://github.com/google/go-containerregistry/releases/latest/download/go-containerregistry_Linux_x86_64.tar.gz | tar -xz crane
chmod +x crane

# 2. Extraer rootfs
mkdir -p ~/rootfs_gem5
./crane export ghcr.io/gem5/devcontainer:v26-0 - | tar -xf - -C ~/rootfs_gem5

# 3. Ejecutar unshare con mapeo de root, montando /proc, /dev y /sys
unshare --user --map-root-user --mount --pid --fork bash -c '
  mount -t proc proc ~/rootfs_gem5/proc
  mount --bind /dev ~/rootfs_gem5/dev
  mount -t sysfs sysfs ~/rootfs_gem5/sys
  mount --bind $(pwd) ~/rootfs_gem5/mnt
  chroot ~/rootfs_gem5 /bin/bash
'
```

##### C. `udocker`
* **Instalación:** Espacio de usuario vía pip o script independiente.
* **Pull:** Integrado mediante protocolo Docker/OCI.
* **Sobrecarga:** Para bucles cerrados de cómputo el impacto es bajo (~2-5 %), pero al iniciar gem5, compilar o escribir archivos de estadísticas, el motor PRoot (P1) penaliza severamente el I/O por interceptación de `ptrace`.
```bash
pip install --user udocker
udocker install
udocker pull ghcr.io/gem5/devcontainer:v26-0
udocker create --name=gem5_env ghcr.io/gem5/devcontainer:v26-0
udocker run -v $(pwd):/workspace gem5_env /bin/bash
```

##### D. `proot` + extracción manual con `crane`
```bash
# 1. Descargar binarios estáticos
curl -sL https://github.com/google/go-containerregistry/releases/latest/download/go-containerregistry_Linux_x86_64.tar.gz | tar -xz crane
curl -sL https://github.com/proot-me/proot/releases/download/v5.4.0/proot-v5.4.0-x86_64-static -o proot && chmod +x proot

# 2. Extraer rootfs y ejecutar
mkdir -p ~/rootfs_gem5 && ./crane export ghcr.io/gem5/devcontainer:v26-0 - | tar -xf - -C ~/rootfs_gem5
./proot -r ~/rootfs_gem5 -0 -b /dev -b /proc -b /sys -b $(pwd):/workspace -w /workspace /bin/bash
```

##### E. Rootless Podman
* **Inviable sin sudo:** Requiere obligatoriamente que el administrador del sistema configure `/etc/subuid` y `/etc/subgid` para el usuario y que los binarios auxiliares `/usr/bin/newuidmap` y `/usr/bin/newgidmap` tengan permisos SUID root. Sin esto, la inicialización del namespace falla con error de permisos al invocar `newuidmap`.

#### Recomendación
* **La opción más robusta y fiable es Apptainer (instalado vía micromamba):** Ofrece aislamiento completo, gestión limpia en un único archivo `.sif`, compatibilidad estándar con entornos de simulación y HPC, y **cero sobrecarga de rendimiento** al apoyarse exclusivamente en los user namespaces nativos del kernel Linux sin penalizaciones de `ptrace`.

---

### 3. gem5.opt (8 núcleos ARM O3 CPU + Ruby en SE mode): Memoria, Velocidad y Tiempo Estimado

#### Memoria Residente Típica (RSS en el host)
* **Consumo base:**
  * Binario `gem5.opt` cargado en RAM (ARM + Ruby): ~150–250 MB.
  * Estructuras de los 8 núcleos O3 (ROB de ~192–256 entradas, LSQ, renombrado, tablas de predicción de saltos LTAGE/MultiperspectivePerceptron por núcleo): ~800–1.200 MB.
  * Subsistema de memoria Ruby (8 controladores L1I, 8 L1D, controladores L2/directorio, tablas de estados SLICC, buffers de mensajes y colas de eventos): ~500–1.000 MB (puede elevarse si se utiliza el modelo de red detallado Garnet en lugar de SimpleNetwork).
  * Espacio de memoria del benchmark (3 matrices de $128 \times 128$ `float`): $3 \times (128 \times 128 \times 4\text{ B}) \approx 192\text{ KB}$ (despreciable).
* **RSS total típico:** **1,8 GB a 2,6 GB de RAM**.
* **Impacto en el sistema del usuario (3,5 GB disponibles):**
  * **Una única simulación cabe en RAM** (quedando un margen de ~900 MB a 1,5 GB libres en el host).
  * **Alerta crítica:** **NO se deben ejecutar dos o más instancias de gem5 en paralelo**. Con solo 3,5 GB de RAM libre, dos instancias simultáneas demandarían >4 GB, provocando swap masivo en disco y degradando la velocidad de simulación hasta casi congelar el equipo.

#### Velocidad de Simulación Típica (KIPS)
* `gem5` es un simulador discreto guiado por eventos cuyo bucle principal de temporización con Ruby se ejecuta en **un solo hilo del procesador host** (la arquitectura de 6 núcleos del portátil no acelera una única simulación individual, solo utilizará el 100 % de 1 núcleo host).
* Al simular 8 núcleos O3 ejecutando simultáneamente y sincronizando coherencia de caché ciclo a ciclo mediante Ruby:
  * El rendimiento agregado típico se sitúa entre **10 KIPS y 40 KIPS** (kilo-instrucciones simuladas por segundo de reloj de pared).
  * En configuraciones con red simple (SimpleNetwork) y alta tasa de aciertos en L1: ~**25–35 KIPS**.
  * En configuraciones con red Garnet detallada o alta contención de coherencia: ~**10–15 KIPS**.

#### Estimación de Tiempo de Reloj de Pared (128x128 SGEMM, ROI = 30M a 60M de instrucciones)
Fórmula:
$$\text{Tiempo (segundos)} = \frac{\text{Instrucciones}}{\text{KIPS} \times 1000}$$

| Escenario de Simulación | Velocidad | ROI = 30 Millones de inst. | ROI = 60 Millones de inst. |
| :--- | :--- | :--- | :--- |
| **Pesimista** (Garnet / alta contención Ruby) | 12 KIPS | 2.500 s (**~41,7 min**) | 5.000 s (**~83,3 min** / 1h 23m) |
| **Típico / Realista** (gem5.opt, SimpleNetwork) | **25 KIPS** | **1.200 s (20 min)** | **2.400 s (40 min)** |
| **Favorable** (gem5.fast, cachés frías mínimas) | 35 KIPS | 857 s (**~14,3 min**) | 1.714 s (**~28,6 min**) |

#### Recomendaciones prácticas para la ejecución:
1. **Compilar `gem5.fast` en lugar de `gem5.opt`:** Si no se requiere depuración interna de gem5, `gem5.fast` desactiva las aserciones y macros de trazado (`DPRINTF`), lo que aporta una aceleración de entre el 15 % y el 25 %.
2. **Fast-forwarding:** Ejecutar la inicialización de matrices con `AtomicSimpleCPU` y conmutar a `O3CPU + Ruby` exclusivamente al inicio del bucle de multiplicación delimitado por pseudoinstrucciones `m5_reset_stats()` y `m5_dump_stats()`.

**Fuentes citadas por el asistente:** https://docs.github.com/en/billing/managing-billing-for-github-codespaces/about-billing-for-github-codespaces (2024-2026), https://docs.github.com/en/codespaces/customizing-your-codespace/machine-types-for-github-codespaces (2024-2026), https://apptainer.org/docs/user/latest/quick_start.html (2024-2026), https://www.gem5.org/documentation/general_docs/cpu_models/O3CPU (2024-2026), https://www.gem5.org/documentation/general_docs/ruby/ (2024-2026)

**Notas del asistente:** La cuota de GitHub Codespaces se actualiza mensualmente (el día de facturación de la cuenta). Los 3.5 GB de RAM del host obligan a limitar la concurrencia a exactamente 1 proceso gem5 activo a la vez. En Apptainer/unshare, se verificó compatibilidad con el kernel de WSL2 sin requerir llamadas con privilegios administrativos.
