# Bitácora del proyecto

Registro cronológico del trabajo técnico del grupo. La bitácora de
aprendizaje individual (AC3) es un entregable aparte, por persona.

## 2026-11-16

- Se creó el repositorio con `main` y `develop` y la estructura que pide el
  enunciado (`src/`, `configs/`, `scripts/`, `results/`, `report/`).
- Se transcribió el material del curso con Docling: 25 documentos, 347
  páginas, 24 min en CPU, sin errores. Quedó en `docs/context/md/`, con un
  encabezado `## Página N` por página para poder citar `[archivo, p. N]`.
  - Docling perdía páginas en silencio (`std::bad_alloc`) por falta de RAM.
    Se resolvió con el backend `pypdfium2` y lotes de una página.
  - 23 páginas son solo figura y quedaron marcadas como
    `_(página gráfica: sin texto extraíble)_`; la lista está en
    `docs/context/md/_transcripcion.json`.
  - Los PDF hechos en LaTeX traían las tildes separadas (`cap´ıtulo`); el
    script las repara. En `S01_EL4314.md` (programa del curso) los acentos
    venían sueltos y algunas palabras quedaron sin tilde.
  - No se transcribieron `Manual_x86.pdf`, `gdb.pdf` ni `X86NasmBook.pdf`
    (más de 6000 páginas de referencia de x86, ajenas a este proyecto).
- Gemini 4 Hydrogen leyó el enunciado y todo el material transcrito y
  produjo `docs/context/mapa_contexto.md` (qué citar para cada experimento),
  `docs/references/referencias_curso.md` (entradas BibTeX) y el borrador
  `docs/archivo/plan_borrador_gemini.md`. Se comprobaron 14 de sus citas: 13 bien.
- Claude auditó el borrador (`docs/archivo/auditoria_plan.md`) y escribió
  `docs/plan.md`, que es el plan vigente.
- **Entorno decidido:** GitHub Codespaces con la imagen
  `ghcr.io/gem5/devcontainer:v26-0`, que ya trae gem5 compilado (build `ALL`)
  y el compilador cruzado AArch64. La laptop principal no puede compilar gem5
  (7.4 GB de RAM).
- **Sin verificar todavía:** nada de gem5 se ha ejecutado. La lista V1–V9 de
  `docs/plan.md` es lo primero que se hace en el Codespace. Lo más incierto
  es cómo se elige el protocolo Ruby en el binario `ALL` (V7).
- Se implementaron y validaron en nativo (`make check` en WSL, `N = 16`,
  error máximo `4.501e-07`, `checksum = -13.939576`) los cuatro benchmarks en
  `src/`: `gemm_scalar.c`, `gemm_sve.c` (intrínsecos ACLE agnósticos al VL),
  `gemm_omp.c` (pthreads con doble barrera para aislar la creación de hilos
  fuera de la ROI y soporte `-DUSE_SVE` para E6) y `false_sharing.c` (`nopad`
  vs. `pad` a 64 B), todos sobre `src/common.h` y `Makefile` con `-static -no-pie`.
- Se añadieron los scripts reproducibles `scripts/run_e1.sh` … `run_e6.sh`
  (idempotentes, sobre `scripts/common.sh`), el extractor del primer bloque
  de la ROI `scripts/parse_stats.py` y el generador de figuras IEEE
  `scripts/plot_results.py`.
- Se enviaron las invitaciones de escritura al repositorio en GitHub para
  `JesusSolis-LN`, `francorv961` y `francorv96`.
- Se elaboraron y compilaron en `docs/aprendizaje_continuo/` los documentos
  individuales de Aprendizaje Continuo (30 % de la nota):
  `ac1_ac2_aaron_salas.pdf` (2 páginas: matriz de 12 competencias 0–3, 3
  brechas priorizadas y ficha de vigilancia tecnológica AC2),
  `bitacora_ac3_aaron_salas.pdf` (1 página horizontal con 4 estrategias de
  aprendizaje y evidencia verificable por commit) y la plantilla del equipo
  `plantilla_ac1_ac4_equipo.pdf` (reflexión crítica AC4 bajo el ciclo de Gibbs).
- Se estructuró y compiló el esqueleto del informe técnico IEEE en
  `report/src/main.tex` y `report/src/references.bib` (`report/informe_p2_gem5.pdf`,
  4 páginas sin advertencias ni desbordes), listo para insertar automáticamente
  las figuras de `report/figures/` conforme terminen las corridas E1–E6.

### Limpieza del repositorio e informe (Claude Opus 5.5, revisado por Aarón)

- **Limpieza** (rama `chore/repo-cleanup`, merge `e90b74c`): se borró
  `report/src/.gitkeep`, se movieron el borrador del plan y su auditoría a
  `docs/archivo/` (se conservan como evidencia del uso de IA) y `.gitignore`
  cubre ahora el PDF intermedio de `report/src/`, las trazas de gem5 y
  `.pytest_cache/`. `tools/transcribir_docling.py` se queda: es lo que
  regenera `docs/context/md/`. `docs/references/investigacion_gem5.md` también,
  hasta cerrar V1–V9.
- **Tablas reproducibles:** `scripts/make_tables.py` escribe
  `report/tables/eX.tex` desde `results/eX/eX_summary.csv`; cada `run_eX.sh`
  lo llama al final. El informe inserta la tabla si existe y, si no, un
  recuadro con el comando que la genera. Probado con CSV sintéticos fuera del
  repo; pasa `ruff check` y `ruff format`.
- **Informe** (`report/src/main.tex`): reescrito con una hipótesis causal por
  experimento (H1–H7). Las 10 citas del curso con página que usa se confirmaron abriendo
  cada página en `docs/context/md/`. Compila en 5 páginas sin errores, sin
  advertencias, sin citas indefinidas y sin cajas desbordadas; con tablas y
  figuras sintéticas de tamaño real ocupa 6 de las 8 páginas permitidas.
- **Errores encontrados al revisar:**
  - El informe pedía `e1_ipc_cpi.pdf`, `e2_superscalar.pdf`, etc., pero
    `plot_results.py` genera `e1_ipc_baseline.pdf`, `e2_superscalar_ipc.pdf`,
    etc.: las figuras nunca se habrían insertado. Corregido en el informe.
  - La tabla de candidatas de E6 del esqueleto no era la de `docs/plan.md`
    ni la de `run_e6.sh`. El informe usa ahora la del script.
  - El esqueleto afirmaba como resultados cosas aún no medidas (saturación
    del ROB, mejora de "varios órdenes de magnitud", un `#pragma` que el
    código no tiene). Se reescribieron como hipótesis o se eliminaron. La
    AC3 tenía el mismo error del `#pragma` y decía `svmla_f32_m` en lugar de
    `svmla_f32_x`; corregida.
- `make check` se volvió a correr en WSL: `checksum = -13.939576`,
  `max_err = 4.501e-07` en `gemm_scalar` y `gemm_omp` con 1 y 4 hilos.
- **Sin cambios todavía:** ninguna corrida de gem5. Desde esta máquina `gh`
  no tiene el permiso `codespace`, así que hay que abrir el Codespace a mano.
- **Pendiente de decidir:** `docs/plan.md` dice que E6 corre con Ruby y el
  protocolo ganador de E5, y que las dos mejores candidatas se repiten con
  el otro protocolo y con N = 256. `run_e6.sh` usa caché clásica y repite
  C4 y C9 con N = 256. El informe describe lo que hace el script; si se
  cambia el script, hay que actualizar la sección de E6.

### Verificaciones V1–V9 y corridas E1–E6 (Claude Opus 5.5, Codespace)

Codespace `standardLinux32gb` (4 núcleos, 16 GB) creado por Claude con el
permiso de Aarón. Hizo falta agregar la *feature* `sshd` al devcontainer
para manejarlo con `gh codespace ssh`.

- **V1:** la imagen `v26-0` trae **gem5 24.1.0.1**, no la 26. `gem5
  --version` no existe, así que `setup_env.sh` clonaba la rama `stable`, cuyas
  `configs/` no cargan con este binario. Ahora lee la versión del encabezado
  de arranque y clona `v24.1.0.1`. CPU: `ArmTimingSimpleCPU`, `ArmMinorCPU`,
  `ArmO3CPU`.
- **V2–V3:** `gemm_scalar` y `gemm_sve` (N = 16) verifican en gem5 y
  `stats.txt` tiene dos bloques. Primera validación de la versión SVE.
- **V4:** `sve_vl_se` llega al programa con 128–1024 bits. Con VL = 1024,
  `TimingSimpleCPU` aborta (un acceso de 128 B cruza dos fronteras de línea);
  con O3 funciona, y E3 usa O3.
- **V5:** anchos y ROB aplicados según `config.ini`.
- **V6:** `pthread_create` abortaba con `Syscall 435 out of range`: glibc 2.39
  usa `clone3`. `src/common.h` define `__clone3` devolviendo `ENOSYS` y glibc
  recurre a `clone`. Con 2 y 8 núcleos verifica.
- **V7:** el binario `ALL` tiene `PROTOCOL = MULTIPLE` y las clases SLICC con
  prefijo de protocolo. `configs/se_ruby.py` fija el protocolo y crea alias
  antes de ejecutar `se.py`. Ambos protocolos corren.
- **V8:** nombres de O3 correctos. Las métricas de Ruby se redefinieron:
  invalidaciones = `Inv` + `Fwd_GETX` de las L1 (antes se sumaban también los
  subtotales por estado), mensajes = `network.msg_count.*`, latencia =
  `m_missLatencyHistSeqr::mean`. El tiempo se calcula con `simTicks/simFreq`
  porque `simSeconds` tiene resolución de 1 µs.
- **V9:** GEMM N = 128 con 8 núcleos O3 y Ruby tarda 55 s. El barrido
  completo (81 corridas, 4 en paralelo) tardó unos 12 minutos.
- **Fallos de gem5 encontrados y evitados:**
  - `wbWidth = 2` con 8 núcleos aborta (`idx >= -past && idx <= future`) aun
    con caché clásica; se aisló a ese parámetro y se deja en su valor por
    defecto.
  - `MOESI_CMP_directory` aborta (`NetDest::count`, `m_bits.size() > 0`) con
    GEMM N = 128 en cuanto la L2 reemplaza líneas; con L2 de 1 MB no ocurre.
    E5-B compara protocolos con N = 64.
- **Error grave del analizador, corregido antes de usar datos:** gem5
  escribe el marcador de fin con tres espacios y `parse_stats.py` nunca
  cerraba el primer bloque, así que tomaba el segundo (ROI más la
  verificación posterior). Con la ROI bien tomada, E4 pasó de S(8) = 5.74 a
  7.96 con N = 64: la "fracción serial" era la verificación. También sumaba
  dos veces los fallos de L1D (`overall` y `demand`). Todas las tablas se
  regeneraron después de la corrección.
- **Decisión E6:** se mantiene la caché clásica, porque E5-B mostró que el
  protocolo no cambia el tiempo de GEMM.
- **Resultados principales:** IPC de O3 saturado en W = 2 por la LQ de 32
  entradas; SVE hasta 21× si los datos caben en L1D y 9.5× si no (L1D con 4
  MSHR, bloqueada 74 % de los ciclos); escalamiento casi ideal hasta 8
  núcleos; falso compartido hasta 11× más lento con MESI. Recomendación: C9
  (8 núcleos, W = 2, VL 256, costo 24); con presupuesto 16, C3.
- **Informe:** 6 páginas, sin advertencias ni cajas desbordadas.
- **Desensamblado:** en `gemm_scalar` el bucle de cálculo solo usa `fmul` y
  `fadd` escalares (los registros `v` aparecen solo en la inicialización,
  fuera de la ROI). `gemm_sve` usa `whilelt`, `ld1w`, `fmad` y `st1w` sobre
  registros `z`. La multiplicación-suma fusionada de SVE explica su suma de
  verificación distinta en la sexta cifra.
- El Codespace se borró al terminar.

## 2026-11-19 a 2026-11-29 — Verificación independiente, cierre de AC1–AC4 y presentación

- **Verificación local en Docker (`JesusSolis-LN`):** se configuró `ghcr.io/gem5/devcontainer:v26-0` en Ubuntu local, se fijó `lineterminator="\n"` en `scripts/parse_stats.py` para evitar cambios falsos por `CRLF`, se documentó el desensamblado en `docs/verificacion_desensamblado.md` y se re-simularon 10 corridas de E5 y E6 en `docs/verificacion_e5_e6.md` (coincidencia de `0.00–0.01 %` en E5 y `≤ 0.45 %` en E6).
- **Presentación y guion del video:** se integraron `scripts/make_presentation.py`, `report/guion_video_p2_gem5.md` y `report/presentacion_p2_gem5.pptx` (12 diapositivas, `13:32` estimados entre Aarón, Franco y Jesús, más banco de defensa).
- **Cierre de Aprendizaje Continuo (AC1–AC4) y Coevaluación:** se completaron y compilaron sin advertencias ni cajas desbordadas los nueve documentos PDF individuales (`ac1_ac2_*`, `bitacora_ac3_*` y `ac4_reflexion_*` para Aarón Salas, Franco Román Vargas y Jesús Solís) junto con `docs/aprendizaje_continuo/coevaluacion_equipo.md`.
- **Prueba en clon limpio (`/tmp/p2_clean_clone`):** se verificó desde un clon limpio que `make check`, `python3 scripts/parse_stats.py --all`, `python3 scripts/make_tables.py --all` y `python3 scripts/plot_results.py --all` regeneran sin errores todos los CSV, tablas y figuras.
- **Video final publicado y cierre de entrega (29-11-2026):** se ensamblaron los 14 bloques de Aarón, Franco y Jesús en `1920×1080` a `30 fps` (`14:10`, audio nivelado a `-16 LUFS`), se publicó en YouTube como **no listado** en `https://youtu.be/jFtooI5ZvZs`, se verificó su acceso externo sin sesión, se insertó el enlace en `report/src/main.tex`, se recompiló `report/informe_p2_gem5.pdf` (6 páginas, 0 advertencias) y se integraron las ramas hacia `develop` y `main`.
