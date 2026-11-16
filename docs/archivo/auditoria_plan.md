# Auditoría del borrador de plan

Revisión de `docs/archivo/plan_borrador_gemini.md` hecha por Claude (Fable 5.2) el
16-11-2026. El resultado es `docs/plan.md`.

## Veredicto

El borrador sirve de base: cubre los seis experimentos, calcula bien el costo
de las ocho candidatas de E6 y relaciona cada hipótesis con el material del
curso. Se corrigen 4 errores, se cambian 5 decisiones y se rehace el
cronograma, que no era realista.

## Cómo se revisó

- **Citas del curso:** se comprobaron 14 contra `docs/context/md/`. 13
  coinciden con la página o sección citada. Una está mal:
  `[S03_Presentacion_Memoria_Capitulo_8, p. 10]` no habla de localidad
  espacial (esa presentación no usa el término). El dato de que el falso
  compartido volvió el programa "2.4 veces más lento que el secuencial" sí
  está en `S12_lab12_multiprocesadores.md`. Las secciones "§C ej. 27" de la
  práctica integral existen como ejercicios numerados, pero el archivo no
  tiene secciones con letra: se citan por número de ejercicio.
- **Costos de E6:** se recalcularon los ocho; todos son correctos y ≤ 32.
- **Hechos de gem5:** se contrastaron con `docs/references/investigacion_gem5.md`
  (búsqueda web sin verificar) y con lo que se pudo comprobar en el registro
  de imágenes. Nada de gem5 se ha ejecutado todavía, así que todo nombre de
  parámetro o estadística sigue pendiente de verificación.

## Errores corregidos

| # | En el borrador | Problema | En el plan |
|---|---|---|---|
| 1 | `-mno-sve` para compilar la versión escalar | Esa opción no existe en GCC; el comando falla | `-march=armv8-a` (que no incluye SVE) con `-fno-tree-vectorize -fno-tree-slp-vectorize` |
| 2 | Escalar con `-O2` y SVE con `-O3` | La comparación de E3 mezclaría el efecto de SVE con el del nivel de optimización | Ambas con `-O3`; solo cambia la vectorización |
| 3 | Contadores de `false_sharing` con `__atomic_fetch_add` | En AArch64 sin LSE genera bucles `ldxr`/`stxr` que reintentan bajo contención: mide el costo del candado, no el de la coherencia, y puede alargar mucho la simulación | Contador `volatile` con carga, suma y almacenamiento simples. Cada hilo escribe solo su contador, así que no hay carrera, y `TimingSimpleCPU` no tiene *store buffer* que oculte el tráfico |
| 4 | Cronograma con los tres integrantes a tiempo completo desde el lunes 16 | Aarón tiene examen de Arquitectura el jueves 19 y dos entregas el viernes 20 | La infraestructura y las corridas se automatizan primero; el trabajo que exige a las personas se concentra en la segunda semana |

## Decisiones cambiadas

1. **OpenMP no es la opción principal.** El borrador lo ponía primero y dejaba
   pthreads de respaldo. La investigación indica que `libgomp` hace espera
   activa (millones de instrucciones de sondeo que inflan las métricas) y que
   su *pool* usa operaciones de futex que pueden bloquear el modo SE. Se
   escriben las dos versiones sobre el mismo núcleo de cómputo, se prueba
   OpenMP el primer día con una corrida corta y, si no pasa la validación, E4
   a E6 usan pthreads. El enunciado lo permite de forma expresa.
2. **Los hilos se crean fuera de la ROI.** El borrador lo dejaba abierto. La
   rúbrica castiga las "métricas con inicialización", así que los hilos se
   crean antes de `m5_reset_stats` y esperan en una barrera. La ROI contiene
   la apertura de la barrera, el cómputo y la espera final, que son la parte
   serial y de sincronización que Amdahl debe estimar.
3. **Un solo núcleo de cómputo compartido.** El borrador proponía cuatro
   programas independientes. Si cada archivo reimplementa el triple bucle,
   cualquier diferencia entre ellos contamina las comparaciones. Los cuatro
   archivos que pide el enunciado se conservan, pero la inicialización, la
   verificación y las macros de la ROI viven en `src/common.h`, y la versión
   paralela con SVE sale de `gemm_omp.c` con `-DUSE_SVE`.
4. **E3 usa el mismo núcleo O3 que E1.** El borrador decía "W = 2 o 4". Se fija
   el O3 por defecto de gem5 (ancho 8, ROB 192), que es la línea base de E1,
   para que el *speedup* de SVE se lea contra un número ya medido.
5. **E6 gana dos candidatas extremas.** Faltaban los dos extremos del espacio
   de diseño: un único núcleo máximo (1 núcleo, W = 8, VL = 1024, costo 12) y
   muchos núcleos mínimos (8 núcleos, W = 1, VL = 128, costo 12). Sin ellos no
   se puede mostrar que el óptimo está en el medio.

## Lo que el borrador no decía

- **E5 es el experimento con más riesgo.** El enunciado supone dos binarios de
  gem5, uno por protocolo. La imagen trae un solo binario `ALL` con todos los
  protocolos, y no se sabe todavía cómo elige `se.py --ruby` entre ellos. Es
  lo primero que se prueba, antes de escribir ningún barrido.
- **`se.py` deja varios anchos en 8.** El enunciado lista cinco anchos, pero
  `O3CPU` tiene ocho (`dispatchWidth`, `wbWidth` y `squashWidth` también). En
  E2 se fijan todos al mismo valor, y se anota que el límite de compilación
  `MaxWidth` es 8.
- **El ROB no es el único recurso que se llena.** Con ROB = 192 e IQ = 64, la
  cola de emisión puede saturarse antes. E2 registra también los eventos de
  IQ, LQ, SQ y registros físicos llenos, que es lo que pide la lista de
  verificación ("identificado el recurso que satura el IPC").
- **N = 1024 no se puede simular.** Son unas 500 veces más iteraciones que
  N = 128: días de simulación por corrida. La sensibilidad se argumenta con
  N = 256 simulado y el tamaño de las matrices frente a las cachés.
- **Entregas atrasadas.** El plan de aprendizaje, la ficha de vigilancia y el
  avance con el profesor no se han entregado. Hay que escribirle al profesor
  hoy y no reconstruir bitácoras de semanas que no se trabajaron: la rúbrica
  de AC3 pide evidencia verificable.
- **Grupo de 3.** El enunciado reparte E2 a E5 entre cuatro líderes y exige
  que los cuatro hablen en el video. Conviene confirmar con el profesor que
  el reparto entre tres es aceptable.
