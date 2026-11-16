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
