# Mapa del Contexto del Curso (`docs/context/`)

> Generado por Gemini 4 Hydrogen el 16-11-2026 a partir de `docs/enunciado.md` y de
> todo `docs/context/md/`. Las citas se revisaron por muestreo (13 de 14 correctas):
> antes de usar una cita en el informe, abrir el archivo y confirmar la página.

Mapa de referencia rápida para personas y LLM del proyecto **p2-arqui-gem5** (EL4314 Arquitectura de Computadores, II semestre 2026). Incluye los **25 documentos** transcritos en `docs/context/md/` más los **3 archivos** de la práctica de laboratorio de gem5 de Semana 6 (`docs/context/presentaciones/Semana_6/Practica_cache_gem5/`).

> **Convención de citas:** `[<nombre_sin_extensión>, p. N]` para documentos PDF con encabezados `## Página N` (por ejemplo `[S08_Presentacion_Capitulo7_ILP, p. 10]`), o `[<nombre_sin_extensión>, §sección]` para los HTML sin paginación (`S12_lab12_multiprocesadores`, `S15_Practica_Arquitectura_Computadoras`).

---

## 1. Catálogo completo de `docs/context/md/`

### Semana 1

#### 1.1 Programa del curso EL 4314: Arquitectura de Computadoras I
- **Archivo `.md`:** `S01_EL4314.md`
- **Archivo original:** `docs/context/presentaciones/Semana_1/EL4314.pdf`
- **Páginas:** 8 (sin texto: ninguna)
- **Resumen:** Programa oficial del curso EL 4314 (VIII semestre, Plan 809, 4 créditos), actualizado al II semestre de 2026. Define la descripción general, los atributos de egreso del TEC, el objetivo general y seis objetivos específicos orientados a paralelismo a nivel de instrucción y de datos, control de flujo, interconexión y jerarquía de memoria. Detalla el temario de 8 unidades (desde introducción e ISA hasta sistemas empotrados), el cronograma por semanas, la evaluación (Proyecto 1 10 %, Proyecto 2 10 %, quices 25 %, parcial 25 %, final 30 %), la bibliografía obligatoria/complementaria y los datos del docente.
- **Conceptos clave:** Programa EL4314, objetivos específicos, temario (ISA, jerarquía de memoria, ILP, SIMD/vectorial, control de flujo, E/S, empotrados), evaluación, bibliografía (Patterson/Hennessy, Harris/Harris, Carter/Schaum).

| Concepto | Página(s) |
|---|---|
| Datos generales del curso (código, créditos, requisitos, actualización II-2026) | p. 1–2 |
| Atributos de egreso TEC y objetivos específicos (ILP, datos, flujo, memoria, coherencia) | p. 3–4 |
| Contenidos temáticos 1–3 (introducción, ISA, jerarquía de memoria y coherencia) | p. 4 |
| Contenidos temáticos 4–8 (ILP, arquitecturas vectoriales/SIMD, saltos, E/S, empotrados) | p. 5 |
| Metodología y cronograma semanal del curso | p. 6 |
| Evaluación y bibliografía obligatoria/complementaria | p. 7 |
| Datos del docente (Dr.-Ing. Ronny García Ramírez) | p. 8 |

---

#### 1.2 Arquitectura de computadoras: Notas de clase
- **Archivo `.md`:** `S01_main.md`
- **Archivo original:** `docs/context/presentaciones/Semana_1/main.pdf`
- **Páginas:** 21 (sin texto: ninguna)
- **Resumen:** Notas de clase escritas por el Prof. Ronny García Ramírez (17 de febrero de 2026) que cubren historia de la computación, la máquina de Turing, el arranque de un sistema moderno (BIOS/UEFI), funciones e interfaces del sistema operativo (API vs. ABI), ejecución de lenguajes compilados e interpretados, y la distinción entre arquitectura (ISA) y micro-arquitectura. En la segunda parte analiza CISC vs. RISC (arquitecturas carga-almacenamiento), microcódigo, clasificación de ISA (pila, acumulador, registro-memoria, carga-almacenamiento), codificación en RISC-V RV32I y modos de direccionamiento.
- **Conceptos clave:** BIOS/UEFI, ABI vs. API, etapas de compilación y enlace estático vs. dinámico, arquitectura (ISA) vs. micro-arquitectura, RISC vs. CISC, microcódigo, carga-almacenamiento (*load-store*), codificación RV32I, modos de direccionamiento.

| Concepto | Página(s) |
|---|---|
| Historia (Babbage, Hollerith, Enigma) y máquina de Turing / completitud | p. 1–4 |
| Arranque del computador (BIOS / UEFI) | p. 5 |
| Sistema operativo, funciones, ABI vs. API | p. 6–7 |
| Compilación (preprocesamiento, compilación, montaje, enlace estático/dinámico) e interpretación | p. 8–10 |
| Arquitectura (ISA) vs. micro-arquitectura / organización | p. 10 |
| RISC vs. CISC, arquitecturas *load-store*, microcódigo | p. 11–14 |
| Tipos de ISA: pila, acumulador, registro-memoria, carga-almacenamiento | p. 14–17 |
| Ensamblador, tipos de instrucciones, formatos RV32I (R, I, S, B, U, J) | p. 18–19 |
| Modos de direccionamiento (inmediato, directo, indirecto, registro, desplazamiento, pila) | p. 19–21 |

---

#### 1.3 EL4314 Arquitectura de Computadoras (Presentación introductoria)
- **Archivo `.md`:** `S01_presentacion_intro.md`
- **Archivo original:** `docs/context/presentaciones/Semana_1/presentacion_intro.pdf`
- **Páginas:** 21 (sin texto: ninguna)
- **Resumen:** Versión en diapositivas de las notas `S01_main.md` acompañada de la logística inicial del curso (contacto del profesor y tabla de evaluación). Resume visualmente la máquina de Turing, el proceso de arranque BIOS/UEFI, las interfaces ABI y API, el flujo de compilación y enlace estático/dinámico, la diferencia entre arquitectura y micro-arquitectura, CISC vs. RISC, los modelos de almacenamiento de operandos, los formatos de instrucción de RISC-V RV32I y los modos de direccionamiento.
- **Conceptos clave:** Evaluación del curso, ABI vs. API, enlace estático vs. dinámico, ISA vs. micro-arquitectura, RISC vs. CISC, carga-almacenamiento, formatos RV32I, modos de direccionamiento.

| Concepto | Página(s) |
|---|---|
| Portada, datos del profesor y tabla de evaluación | p. 1–2 |
| Historia de las computadoras y Máquina de Turing | p. 4–6 |
| Arranque BIOS/UEFI, funciones del SO, ABI vs. API | p. 7–9 |
| Etapas de compilación, *linking* estático/dinámico y lenguajes interpretados | p. 10–11 |
| Arquitectura vs. micro-arquitectura | p. 12 |
| CISC vs. RISC, microcódigo y tipos de ISA (pila, acumulador, registro) | p. 13–16 |
| Ensambladores, formatos RV32I y modos de direccionamiento | p. 17–21 |

---

### Semana 2

#### 1.4 Guía de inicio: Lenguaje ensamblador x86_64 para Linux (Parte 1)
- **Archivo `.md`:** `S02_EL4314-ManualApoyoEnsambladorX86.md`
- **Archivo original:** `docs/context/presentaciones/Semana_2/X86/EL4314-ManualApoyoEnsambladorX86.pdf`
- **Páginas:** 44 (sin texto: ninguna)
- **Resumen:** Manual práctico de apoyo para programar, ensamblar con NASM, enlazar con `ld` y depurar con GDB en Linux x86-64. Explica cómo verificar arquitectura de 64 bits en hardware/SO, instalar herramientas en Debian/Ubuntu, usar registros GPR de 64 bits y convenciones de `syscall`, manejar `sys_write`/`sys_read`/`sys_exit` evitando *segmentation faults*, inspeccionar memoria y registros en GDB, desensamblar con `objdump` y programar saltos condicionales. Incluye una tabla extensa de llamadas al sistema de Linux x86-64 (números 0–328) y macros de ejemplo.
- **Conceptos clave:** NASM, `ld`, llamadas al sistema Linux x86-64 (`sys_write`, `sys_read`, `sys_exit`, `sys_futex`, `sys_clone`, `sys_mmap`), registros x86-64, GDB (`break`, `info registers`, `x/`), `objdump`, control de flujo (`cmp`, `je`/`jne`/`jg`).

| Concepto | Página(s) |
|---|---|
| Verificación de CPU/SO de 64 bits e instalación de herramientas (NASM, nano, GDB) | p. 3–8 |
| Registros de propósito general x86-64 y estructura de programa en NASM | p. 9–11 |
| Ensamblado (`nasm -f elf64`), enlace (`ld`), ejecución y causa de *segmentation fault* | p. 11–13 |
| Depuración paso a paso con GDB (`break`, `info registers`, `print`, `x/c`) | p. 14–19 |
| Entrada por teclado (`sys_read`), `objdump` y control de flujo (`cmp`, saltos) | p. 20–24 |
| Tabla de llamadas al sistema Linux x86-64 (syscalls 0–328) | p. 25–34, 44 |
| Tutorial rápido y macros `linux64.inc` | p. 35–44 |

---

#### 1.5 GDB Cheat Sheet
- **Archivo `.md`:** `S02_GDB_Cheat_Sheet.md`
- **Archivo original:** `docs/context/presentaciones/Semana_2/X86/GDB_Cheat_Sheet.pdf`
- **Páginas:** 2 (sin texto: ninguna)
- **Resumen:** Hoja de referencia rápida de dos páginas de GDB (© 2007 Marc Haisenko). Resume los comandos esenciales para iniciar o adjuntar programas, gestionar *breakpoints* y *watchpoints* (incluyendo condiciones), inspeccionar la pila (`backtrace`, `frame`), avanzar paso a paso (`step`, `next`, `finish`, `continue`), examinar variables, memoria (`x/nfu`) y registros (`$esp`, `$ebp`, `$eip`), cambiar de hilo (`thread N`, `info threads`), desensamblar (`disassemble`) y controlar señales.
- **Conceptos clave:** `gdb`, *breakpoints*, *watchpoints*, `backtrace`, `x/nfu`, `print/format`, `thread`, `info threads`, `disassemble`, `set var`.

| Concepto | Página(s) |
|---|---|
| Ejecución, *breakpoints*, *watchpoints*, condiciones, pila, *stepping*, `print`/`x` | p. 1 |
| Formatos, expresiones, registros, hilos (`thread`, `info threads`), `disassemble`, señales | p. 2 |

---

### Semana 3

#### 1.6 Sistemas de Memoria: Velocidad, Capacidad y Jerarquía
- **Archivo `.md`:** `S03_Presentacion_Memoria_Capitulo_8.md`
- **Archivo original:** `docs/context/presentaciones/Semana_3/Presentacion_Memoria_Capitulo_8.pdf`
- **Páginas:** 12 (sin texto: ninguna)
- **Resumen:** Presentación del Prof. Ronny García basada en el Capítulo 8 de Carter (*Schaum's Outline of Computer Architecture*). Define las métricas fundamentales de memoria (latencia, *throughput* y ancho de banda) y técnicas para optimizar el desempeño (*pipelining*, precarga, sistemas replicados y bancarizados). Explica por qué la memoria se organiza en jerarquías multinivel, introduce el cálculo del tiempo de acceso promedio con un ejemplo de 3 niveles, y contrasta SRAM frente a DRAM (celdas, refresco, RAS/CAS, modo página y SDRAM).
- **Conceptos clave:** Latencia vs. *throughput* vs. ancho de banda, *pipelining* de memoria, bancos de memoria, jerarquía de memoria, *hit*/*miss*, *write-back* vs. *write-through*, tiempo de acceso promedio (AMAT), SRAM vs. DRAM, RAS/CAS y modo página.

| Concepto | Página(s) |
|---|---|
| Portada e introducción al subsistema de memoria | p. 1–2 |
| Métricas: latencia, *throughput*, ancho de banda | p. 3 |
| Técnicas de rendimiento: *pipelining*, precarga, sistemas bancarizados/replicados | p. 4 |
| Jerarquías de memoria y terminología (*hit*, *miss*, evicción, *write-back*/*write-through*) | p. 5–6 |
| Cálculo del tiempo de acceso promedio (ejemplo de 3 niveles) | p. 7 |
| SRAM vs. DRAM (tecnología, densidad, costo, velocidad, celdas) | p. 8–9 |
| Organización DRAM (RAS, CAS, modo página, SDRAM) y conclusiones | p. 10–12 |

---

### Semana 4

#### 1.7 Cachés: Acelerando el Sistema de Memoria
- **Archivo `.md`:** `S04_Presentacion_Cache.md`
- **Archivo original:** `docs/context/presentaciones/Semana_4/Presentacion_Cache.pdf`
- **Páginas:** 15 (sin texto: p. 6, 12, 13 — páginas gráficas)
- **Resumen:** Presentación del Prof. Ronny García basada en el Capítulo 9 de Carter (*Schaum's Outline of Computer Architecture*). Introduce los conceptos básicos de caché (capacidad, longitud de línea, cachés separadas de Harvard vs. unificadas) y los esquemas de mapeo (directo, completamente asociativo y asociativo por conjuntos). Describe las políticas de reemplazo (LRU, aleatoria) y de escritura (*write-back*, *write-through*), la clasificación de fallos en las 3 C (obligatorios, capacidad, conflicto), la estructura interna (*tag array*, *data array*, lógica de *hit/miss*) y las jerarquías multinivel (L1 separada, L2/L3 unificadas).
- **Conceptos clave:** Capacidad, longitud de línea, caché Harvard vs. unificada, mapeo directo, completamente asociativo, *set-associative*, LRU vs. aleatorio, *write-back* vs. *write-through*, las 3 C (obligatorio, capacidad, conflicto), *tag array* / *dirty bit*, jerarquía L1/L2/L3.

| Concepto | Página(s) |
|---|---|
| Introducción, capacidad, longitud de línea, cachés Harvard vs. unificadas | p. 1–3 |
| Mapeo y asociatividad (directo, completamente asociativo, por conjuntos) | p. 4–5, 7 (p. 6 gráfica sin texto) |
| Políticas de reemplazo (LRU, aleatoria) y de escritura (*write-back*, *write-through*) | p. 8–9 |
| Categorías de fallos: obligatorios, de capacidad y de conflicto (3 C) | p. 10 |
| Implementación (*tag array*, bit de validez, *dirty bit*, *data array*, lógica hit/miss) | p. 11 (p. 12–13 gráficas sin texto) |
| Cachés multinivel (L1 separadas, L2/L3 unificadas) y resumen | p. 14–15 |

---

#### 1.8 Problemas de Memoria Básica (Capítulo 8 con soluciones)
- **Archivo `.md`:** `S04_Problemas_de_Memoria_Basica_consoluciones.md`
- **Archivo original:** `docs/context/presentaciones/Semana_4/Problemas_de_Memoria_Básica_consoluciones.pdf`
- **Páginas:** 6 (sin texto: ninguna)
- **Resumen:** Colección de 17 problemas resueltos (8.1 a 8.17) tomados del Capítulo 8 de Nicholas Carter (*Schaum's Outline of Computer Architecture*). Cubre cálculos de latencia, precarga, *throughput* y ancho de banda pico vs. real con bancos de memoria, costos y tiempos de acceso promedio en jerarquías de 2 y 3 niveles, principio de inclusión para *write-back*, tasas de acierto locales vs. globales, comparación SRAM vs. DRAM, tiempos RAS-CAS, sobrecarga de refresco y ganancia del modo página.
- **Conceptos clave:** Ancho de banda pico vs. real, conflictos de banco, tiempo de acceso promedio, principio de inclusión en jerarquías *write-back*, tasas de fallo locales vs. globales, SRAM vs. DRAM, modo página DRAM.

| Concepto | Página(s) |
|---|---|
| Enunciados 8.1–8.17 (latencia, ancho de banda, bancos, jerarquía, inclusión, DRAM) | p. 1–2 |
| Soluciones 8.1–8.5 (latencia/precarga, bancos necesarios, ancho de banda pico vs. real) | p. 3 |
| Soluciones 8.6–8.8 (conflictos de banco, costo y tiempo promedio de jerarquía) | p. 4–5 |
| Soluciones 8.9–8.11 (tasa de acierto requerida, principio de inclusión en *write-back*) | p. 5 |
| Soluciones 8.12–8.17 (tasas locales/globales, SRAM vs. DRAM, refresco y modo página) | p. 5–6 |

---

### Semana 5

#### 1.9 Enunciados y Soluciones de los Problemas de Caché (Capítulo 9)
- **Archivo `.md`:** `S05_Enunciados_cache_con_solucion.md`
- **Archivo original:** `docs/context/presentaciones/Semana_5/Enunciados_cache_con_solución.pdf`
- **Páginas:** 9 (sin texto: p. 9 — página gráfica)
- **Resumen:** Colección de 16 problemas resueltos (9.1 a 9.16) del Capítulo 9 de Nicholas Carter (nota: el encabezado del PDF dice por error tipográfico "Capítulo 8", aunque los problemas corresponden al Capítulo 9). Incluye el efecto del tamaño, la asociatividad y la longitud de línea (localidad espacial vs. desperdicio de ancho de banda y mayor número de conflictos por menos líneas), descomposición de direcciones (tag, conjunto, byte), tamaño del *tag array* (*write-through* vs. *write-back*), tiempo crítico de acceso, equilibrio hit/miss, clasificación de fallos (3 C), tráfico de escritura y alineación de arreglos en bucles.
- **Conceptos clave:** Localidad espacial, trade-offs de longitud de línea, descomposición tag/índice/offset, tamaño de *tag array*, *write-back* vs. *write-through*, punto de equilibrio $T_{\text{miss}}$, fallos obligatorios/capacidad/conflicto, conflictos entre arreglos en caché.

| Concepto | Página(s) |
|---|---|
| Enunciados 9.1–9.16 (tamaño, asociatividad, línea, tags, tiempos, 3 C, Harvard/unificada, alineación) | p. 1–5 |
| Soluciones 9.1–9.4 (efecto de tamaño, asociatividad, longitud de línea y alineación) | p. 5 |
| Soluciones 9.5–9.10 (conteo de líneas/conjuntos, bits de tag/conjunto/byte, camino crítico) | p. 6–7 |
| Soluciones 9.11–9.12 (compromiso $T_{\text{hit}}$ vs. $T_{\text{miss}}$ y duplicación de longitud de línea) | p. 8 |
| Soluciones 9.14, 9.16 (*write-back* vs. *write-through*; alineación de 3 arreglos `a[i]=b[i]+c[i]` y caché Harvard) | p. 8 (p. 9 gráfica sin texto; nota: 9.13 y 9.15 sin solución escrita aquí) |

---

### Semana 6

#### 1.10 Capítulo 10: Memoria Virtual (Lectura y Ejemplos)
- **Archivo `.md`:** `S06_Memoria_Virtual_Lectura_y_Ejemplos.md`
- **Archivo original:** `docs/context/presentaciones/Semana_6/Memoria_Virtual__Lectura_y_Ejemplos.pdf`
- **Páginas:** 19 (sin texto: p. 7 — página gráfica)
- **Resumen:** Traducción al español del Capítulo 10 de *Schaum's Outline of Computer Architecture* (Nicholas Carter), con teoría, ejemplos y 15 problemas resueltos (10.1–10.15). Explica la motivación de la memoria virtual, páginas virtuales y marcos físicos, traducción de direcciones (VPN, PPN, *offset*), paginación por demanda frente a intercambio (*swapping*), tablas de páginas (planas, multinivel e invertidas), TLB (aciertos, fallos de TLB vs. fallos de página, organización y superpáginas), protección entre procesos e interacción entre TLB y cachés (VIVT, PIPT, VIPT).
- **Conceptos clave:** Dirección virtual vs. física, VPN/PPN/*offset*, paginación por demanda vs. *swapping*, tablas de páginas multinivel e invertidas, TLB y fallo de TLB vs. *page fault*, superpáginas, protección, cachés VIPT vs. PIPT vs. VIVT.

| Concepto | Página(s) |
|---|---|
| Objetivos, introducción, espacio virtual/físico y páginas | p. 1–2 |
| Traducción de direcciones (VPN, PPN, *offset*, *page fault*) | p. 2–5 |
| Paginación por demanda vs. intercambio (*swapping*) | p. 5–6 |
| Tablas de páginas (un nivel, multinivel, invertidas) | p. 6, 8–11 (p. 7 gráfica sin texto) |
| TLBs (fallo de TLB vs. *page fault*, organización, superpáginas) | p. 11–13 |
| Protección de memoria y PID en TLB | p. 13–14 |
| Cachés y memoria virtual (VIVT, PIPT, PIVT, VIPT) y resumen | p. 14–15 |
| Problemas resueltos 10.1–10.15 | p. 16–19 |

---

#### 1.11 Memoria Virtual: Almacenamiento y Protección (Presentación)
- **Archivo `.md`:** `S06_Presentacion_Memoria_Virtual_Capitulo_10.md`
- **Archivo original:** `docs/context/presentaciones/Semana_6/Presentacion_Memoria_Virtual_Capitulo_10.pdf`
- **Páginas:** 15 (sin texto: p. 4, 9, 11 — páginas gráficas)
- **Resumen:** Presentación de diapositivas basada en el Capítulo 10 de *Schaum's Outline of Computer Architecture*. Resume en formato visual los conceptos clave de memoria virtual: separación entre dirección virtual y física, proceso de traducción y manejo de *page faults*, paginación bajo demanda vs. *swapping*, tablas de páginas de un nivel, multinivel e invertidas, funcionamiento de los TLB, aislamiento entre espacios de direcciones de procesos y comparación entre cachés VIPT y PIPT.
- **Conceptos clave:** Dirección virtual/física, traducción de direcciones, *demand paging* vs. *swapping*, tablas de páginas, TLB, protección de memoria, VIPT vs. PIPT.

| Concepto | Página(s) |
|---|---|
| Portada, conceptos fundamentales y traducción de direcciones | p. 1–3, 5 (p. 4 gráfica sin texto) |
| *Demand paging* vs. *swapping* | p. 6 |
| Tablas de páginas (un nivel, multinivel, invertidas) | p. 7–8 (p. 9 gráfica sin texto) |
| Translation Lookaside Buffers (TLB) | p. 10 (p. 11 gráfica sin texto) |
| Protección de memoria e interacción con cachés (VIPT vs. PIPT) | p. 12–15 |

---

### Semana 7

#### 1.12 Práctica de Memoria Virtual
- **Archivo `.md`:** `S07_Practica_memoria_virtual.md`
- **Archivo original:** `docs/context/presentaciones/Semana_7/Práctica_memoria_virtual.pdf`
- **Páginas:** 6 (sin texto: ninguna)
- **Resumen:** Guía de práctica con 17 preguntas (10.1 a 10.17) y sus respuestas completas sobre memoria virtual. Retoma los 15 problemas del Capítulo 10 de Carter (bits de VPN/PPN, traducción con tabla, tamaño de tablas planas y multinivel, almacenamiento y tiempo medio con TLB, latencia de caché VIVT/VIPT/PIPT, protección, paginación por demanda y políticas *write-back* hacia disco) y añade dos preguntas conceptuales (10.16–10.17) sobre fallos de TLB vs. fallos de página y tablas invertidas.
- **Conceptos clave:** Cálculo de VPN/PPN, tablas multinivel, *overhead* de TLB, latencia de cachés VIPT vs. PIPT, fallo de TLB vs. *page fault*, tablas invertidas.

| Concepto | Página(s) |
|---|---|
| Sección 1: Preguntas 10.1–10.17 | p. 1–2 |
| Sección 2: Respuestas 10.1–10.5 (direcciones, bits VPN/PPN, tamaño de página) | p. 3 |
| Respuestas 10.6–10.15 (traducción, tablas multinivel, TLB, latencia VIPT/PIPT, *write-back*) | p. 4–5 |
| Respuestas 10.16–10.17 (fallo de TLB con página mapeada vs. no mapeada; tablas invertidas) | p. 6 |

---

### Semana 8

#### 1.13 Capítulo 7: Paralelismo a nivel de instrucción (Lectura)
- **Archivo `.md`:** `S08_Paralelismo_instrucciones_lectura.md`
- **Archivo original:** `docs/context/presentaciones/Semana_8/Paralelismo_instrucciones_lectura.pdf`
- **Páginas:** 22 (sin texto: p. 15 — página gráfica)
- **Resumen:** Traducción al español del Capítulo 7 de *Schaum's Outline of Computer Architecture* (Nicholas Carter). Analiza por qué el *pipelining* profundo tiene rendimientos decrecientes y motiva el paralelismo a nivel de instrucción (ILP). Detalla las limitaciones del ILP (dependencias verdaderas RAW, dependencias de nombre WAR/WAW, saltos y restricciones de unidades de ejecución), los procesadores superescalares, la diferencia entre ejecución en orden y fuera de orden (incluyendo ventana de instrucciones con crecimiento cuadrático de la lógica y retiro en orden para excepciones precisas), el renombramiento de registros, VLIW y técnicas de compilación (*loop unrolling* y *software pipelining*).
- **Conceptos clave:** ILP, límites de *pipelining*, dependencias RAW/WAR/WAW, saltos, procesadores superescalares, emisión en orden vs. fuera de orden, planificación codiciosa, ventana de instrucciones, retiro en orden (*ROB*), renombramiento de registros, VLIW, *loop unrolling*, *software pipelining*.

| Concepto | Página(s) |
|---|---|
| Objetivos, introducción, límites del *pipelining* y diagrama de procesador ILP | p. 1–3 |
| Qué es ILP y sus limitaciones (RAW, WAR, WAW, saltos, unidades de ejecución) | p. 3–6 |
| Procesadores superescalares y papel de la ventana de instrucciones y compilador | p. 6 |
| Ejecución en orden vs. fuera de orden y predicción de tiempos de emisión | p. 7–9 |
| Implementación OoO: tamaño de ventana (costo cuadrático) y retiro en orden | p. 10 |
| Renombramiento de registros (registros arquitectónicos vs. físicos) | p. 11–13 |
| Procesadores VLIW (funcionamiento, pros/contras, ejemplo de planificación) | p. 13–17 (p. 15 gráfica sin texto) |
| Técnicas de compilación: *loop unrolling* (par e impar) y *software pipelining* | p. 17–21 |
| Resumen del capítulo | p. 21–22 |

---

#### 1.14 Una Introducción a las Arquitecturas Paralelas (Presentación Cap. 7 ILP)
- **Archivo `.md`:** `S08_Presentacion_Capitulo7_ILP.md`
- **Archivo original:** `docs/context/presentaciones/Semana_8/Presentacion_Capitulo7_ILP.pdf`
- **Páginas:** 22 (sin texto: p. 3, 13, 14, 21 — páginas gráficas)
- **Resumen:** Presentación de diapositivas que combina la Taxonomía de Flynn (SISD, SIMD, MISD, MIMD) con los contenidos del Capítulo 7 de *Schaum's Outline of Computer Architecture* sobre ILP. Resume las limitaciones del ILP (RAW, WAR, WAW, ramas, hardware), la extracción de paralelismo por hardware en procesadores superescalares (ventana de instrucciones), la ejecución en orden vs. fuera de orden, el renombramiento de registros, la arquitectura VLIW y el *loop unrolling* como técnica de compilación.
- **Conceptos clave:** Taxonomía de Flynn (SISD, SIMD, MISD, MIMD), ILP, dependencias RAW/WAR/WAW, superescalar, ventana de instrucciones, en orden vs. fuera de orden, renombramiento de registros, VLIW, *loop unrolling*, *software pipelining*.

| Concepto | Página(s) |
|---|---|
| Portada y Taxonomía de Flynn (SISD, SIMD, MISD, MIMD) | p. 1–2 (p. 3 gráfica sin texto) |
| Concepto de ILP y sus limitaciones (RAW, WAR, WAW, saltos, unidades) | p. 4–9 |
| Procesadores superescalares y ejecución en orden vs. fuera de orden | p. 10–11 |
| Renombramiento de registros y ejemplo | p. 12, 15 (p. 13–14 gráficas sin texto) |
| Procesadores VLIW | p. 16–18 |
| *Loop unrolling*, *software pipelining* y resumen | p. 19–22 (p. 21 gráfica sin texto) |

---

### Semana 10

#### 1.15 Ejercicios Capítulo 7: Paralelismo a Nivel de Instrucción
- **Archivo `.md`:** `S10_Ejercicios.md`
- **Archivo original:** `docs/context/presentaciones/Semana_10/Ejercicios.pdf`
- **Páginas:** 14 (sin texto: p. 7, 9, 14 — páginas gráficas)
- **Resumen:** Colección de los 3 ejemplos del capítulo y 19 problemas resueltos (7.1 a 7.19) del Capítulo 7 de *Schaum's Outline of Computer Architecture*. Ejercita el cálculo de tiempos de emisión y ejecución en superescalares en orden y fuera de orden con distintos anchos (2, 4, 8), unidades funcionales restringidas (memoria vs. no-memoria), latencias de carga, conteo de registros físicos para renombramiento de registros (romper WAR/WAW), planificación en VLIW y *loop unrolling* (ej. 7.18–7.19).
- **Conceptos clave:** Tiempos de emisión en orden vs. fuera de orden, restricciones de unidades funcionales (puertos de memoria), renombramiento de registros, planificación VLIW, *loop unrolling*.

| Concepto | Página(s) |
|---|---|
| Ejemplos 1–3 y enunciados 7.1–7.19 | p. 1–6 (p. 7 gráfica sin texto) |
| Respuestas de los ejemplos 1–3 | p. 8 (p. 9 gráfica sin texto) |
| Respuestas 7.1–7.7 (cadenas de dependencia, superescalar en orden, unidades de memoria) | p. 10–11 |
| Respuestas 7.8–7.14 (fuera de orden y renombramiento de registros) | p. 11–12 |
| Respuestas 7.15–7.19 (VLIW y *loop unrolling*) | p. 12–13 (p. 14 gráfica sin texto) |

---

### Semana 11

#### 1.16 Capítulo 11: Sistemas de E/S (Presentación)
- **Archivo `.md`:** `S11_Capitulo_11_Sistemas_de_E_S_I_O.md`
- **Archivo original:** `docs/context/presentaciones/Semana_11/Capítulo_11_Sistemas_de_E_S_(I_O).pdf`
- **Páginas:** 14 (sin texto: p. 4, 14 — páginas gráficas)
- **Resumen:** Presentación basada en el Capítulo 11 de *Schaum's Outline of Computer Architecture* (N. Carter) sobre subsistemas de entrada/salida. Cubre buses de E/S y políticas de arbitraje (riesgo de inanición), interrupciones frente a sondeo (*polling*), E/S mapeada a memoria (*memory-mapped I/O*), Acceso Directo a Memoria (DMA, y su impacto en el ancho de banda compartido de memoria), categorías de dispositivos de E/S y organización/planificación de discos duros (FCFS, SSTF, LOOK).
- **Conceptos clave:** Buses de E/S, arbitraje, *starvation*, interrupciones vs. *polling*, E/S mapeada a memoria, DMA y contención de ancho de banda de memoria, planificación de discos (FCFS, SSTF, LOOK).

| Concepto | Página(s) |
|---|---|
| Portada, objetivos e introducción a E/S | p. 1–3 (p. 4 gráfica sin texto) |
| Acceso al bus de E/S, arbitraje y *starvation* | p. 5 |
| Interrupciones, vector de interrupciones, prioridades y *polling* | p. 6–7 |
| E/S mapeada a memoria y DMA | p. 8–9 |
| Categorías de dispositivos, discos duros (zonas) y planificación (FCFS, SSTF, LOOK) | p. 10–12 |
| Resumen del capítulo | p. 13 (p. 14 gráfica sin texto) |

---

#### 1.17 Ejercicios de Práctica Capítulo 11: Sistemas de E/S
- **Archivo `.md`:** `S11_ejercicios_cap11.md`
- **Archivo original:** `docs/context/presentaciones/Semana_11/ejercicios_cap11.pdf`
- **Páginas:** 7 (sin texto: p. 7 — página gráfica)
- **Resumen:** Guía de 12 ejercicios prácticos resueltos sobre el Capítulo 11 (Sistemas de E/S). Incluye cálculos de ancho de banda de bus, arbitraje de prioridad fija vs. arbitraje justo (*starvation*), comparación de sobrecarga de CPU entre *polling* e interrupciones, direccionamiento de registros en E/S mapeada a memoria, cálculo de sobrecarga de CPU con y sin DMA, y ejercicios de capacidad, latencia rotacional y planificación en discos (FCFS, SSTF, LOOK).
- **Conceptos clave:** Ancho de banda de bus, arbitraje justo vs. prioridad fija, *overhead* de *polling* vs. interrupciones, DMA, planificación de disco.

| Concepto | Página(s) |
|---|---|
| Enunciados Ejercicios 1–12 (buses, interrupciones, MMIO/DMA, discos) | p. 1–3 |
| Respuestas 1–4 (ancho de banda de bus, arbitraje fijo y justo) | p. 3 |
| Respuestas 5–7 (interrupciones, *polling*, registro MMIO) | p. 4 |
| Respuestas 8–12 (DMA vs. copia por CPU, capacidad/latencia de disco, FCFS/SSTF/LOOK) | p. 5–6 (p. 7 gráfica sin texto) |

---

### Semana 12

#### 1.18 Laboratorio 12: Multiprocesadores
- **Archivo `.md`:** `S12_lab12_multiprocesadores.md`
- **Archivo original:** `docs/context/presentaciones/Semana_12/lab12_multiprocesadores.html`
- **Páginas:** 0 (archivo HTML continuo; se cita por sección `§`)
- **Resumen:** Laboratorio práctico extenso en ensamblador x86-64 (NASM) y `libpthread` basado en el Capítulo 12 de *Schaum's Outline of Computer Architecture*. Combina teoría con 9 programas completos (`ex01_cpuid` a `ex09_barreras`) y sesiones de GDB para medir y observar en hardware real: topología de cachés privadas vs. compartidas, *speedup* sublineal (comunicación, sincronización y desbalance en reparto por bloques vs. cíclico vs. dinámico), *speedup* superlineal por caché agregada (`ex03_cache`), paso de mensajes (`fork` + `pipe`) vs. memoria compartida (`mmap` + hilos), consistencia fuerte vs. TSO (`ex06_consistencia` prueba de Dekker), coherencia MESI y falso compartido (`ex07_coherencia` con relleno de 64 B), y sincronización con candados (`test-and-test-and-set`) y barreras. Incluye soluciones completas a los problemas 12.1–12.14.
- **Conceptos clave:** *Speedup* lineal, sublineal y superlineal, balance de carga (bloques, cíclico, dinámico), memoria centralizada vs. distribuida, memoria compartida vs. paso de mensajes, consistencia fuerte vs. relajada (TSO y *store buffer* vs. ARM), protocolo MESI, **falso compartido** (*false sharing* y relleno de 64 B), *snooping*, MESIF y MOESI (mención moderna), *spin locks* y barreras.

| Concepto | Sección |
|---|---|
| Preparación del entorno, `Makefile` y `sync.inc` (`spin_lock`, `barrier_wait`) | §0 |
| Introducción y `ex01_cpuid` (cachés L1/L2 privadas vs. L3 compartida) | §1 |
| *Speedup*, limitaciones (comunicación, sincronización, balance) y `ex02_speedup` | §2, §2.1 |
| *Speedup* superlineal por mayor caché total y `ex03_cache` | §2.2 |
| Sistemas multiprocesador (memoria centralizada vs. distribuida, NUMA) | §3 |
| Paso de mensajes (`SEND`/`RECEIVE`, `ex04_msgpass`) | §4 |
| Memoria compartida (`ex05_shm`), consistencia fuerte vs. TSO y `ex06_consistencia` (Dekker) | §5, §5.1–§5.2 |
| Coherencia (invalidación vs. actualización), MESI, **falso compartido** (`ex07_coherencia`) | §5.3–§5.4 |
| Memoria compartida basada en bus (*snooping*), mención a directorios, MESIF y MOESI | §5.5 |
| Sincronización (barreras, candados *test-and-test-and-set*, `ex08_candados`, `ex09_barreras`) | §5.6 |
| Comparación paso de mensajes vs. memoria compartida, resumen y problemas 8.1–8.14 (Cap. 12) | §6–§8 |

---

### Semana 13

#### 1.19 Ejercicios de Multiprocesadores (Capítulo 12)
- **Archivo `.md`:** `S13_ejercicios_Multiprocesadores.md`
- **Archivo original:** `docs/context/presentaciones/Semana_13/ejercicios_Multiprocesadores.pdf`
- **Páginas:** 9 (sin texto: ninguna)
- **Resumen:** Enunciados y respuestas de los 14 problemas (12.1 a 12.14) del Capítulo 12 de *Schaum's Outline of Computer Architecture*. Ejercita el cálculo del impacto cuantitativo de sincronización, comunicación y desbalance de carga en el *speedup*, la explicación del *speedup* superlineal por capacidad agregada de caché (12.6), tiempos en paso de mensajes, transiciones de estados en el protocolo MESI (12.9–12.10) frente a protocolos basados en actualización (12.11–12.12), modelos de consistencia relajada vs. fuerte (12.13) y elección entre memoria compartida y paso de mensajes (12.14). (Nota: las tablas de las respuestas 12.9, 12.10 y 12.11 eran figuras en p. 6–7 y no quedaron en texto; sus tablas completas están en `S13_Miltiprocesadores`, p. 22–23 y `S12_lab12_multiprocesadores`, §8.9–8.11).
- **Conceptos clave:** Costo de sincronización y comunicación, balance de carga, *speedup* superlineal, protocolo MESI, protocolo basado en actualización, consistencia fuerte vs. relajada.

| Concepto | Página(s) |
|---|---|
| Enunciados Problemas 12.1–12.14 | p. 1–4 |
| Respuestas 12.1–12.6 (comunicación, sincronización, balance, *speedup* superlineal) | p. 4–5 |
| Respuestas 12.7–12.8 (paso de mensajes) y 12.9–12.11 (encabezados; tablas eran figuras) | p. 6–7 |
| Respuestas 12.12–12.14 (mensajes de actualización, consistencia fuerte vs. relajada, compartida vs. mensajes) | p. 8–9 |

---

#### 1.20 Capítulo 12: Multiprocesadores (Lectura)
- **Archivo `.md`:** `S13_Miltiprocesadores.md`
- **Archivo original:** `docs/context/presentaciones/Semana_13/Miltiprocesadores.pdf`
- **Páginas:** 25 (sin texto: ninguna)
- **Resumen:** Traducción al español del Capítulo 12 de *Schaum's Outline of Computer Architecture* (Nicholas Carter), incluyendo teoría y los 14 problemas resueltos (12.1 a 12.14). Desarrolla el concepto de multiprocesador frente a los rendimientos decrecientes del ILP, el *speedup* y sus limitaciones (comunicación, sincronización, balance de carga), el *speedup* superlineal (mayor caché total y mejor estructura de búsqueda), memoria centralizada vs. distribuida, paso de mensajes vs. memoria compartida, consistencia fuerte (secuencial) vs. relajada, protocolos de coherencia por invalidación (MESI) vs. actualización, *snooping* en bus y primitivas de sincronización (barreras y bloqueos).
- **Conceptos clave:** *Speedup* sublineal y superlineal, memoria centralizada vs. distribuida, paso de mensajes vs. memoria compartida, consistencia fuerte vs. relajada, coherencia por invalidación vs. actualización, protocolo MESI (estados M, E, S, I), *snooping* en bus, sincronización (barreras y bloqueos).

| Concepto | Página(s) |
|---|---|
| Objetivos, introducción, *speedup* y causas de *speedup* sublineal | p. 1–3 |
| *Speedup* superlineal (mayor caché agregada y mejor estructura) | p. 3–4 |
| Sistemas multiprocesador: memoria centralizada vs. distribuida | p. 4–7 |
| Sistemas de paso de mensajes (`SEND`/`RECEIVE`) | p. 7–8 |
| Memoria compartida, consistencia fuerte (secuencial) vs. relajada | p. 8–10 |
| Coherencia de caché: invalidación vs. actualización y protocolo MESI | p. 11–13 |
| Memoria compartida basada en bus (*snooping*) y sincronización (barreras, bloqueos) | p. 14–15 |
| Comparación paso de mensajes vs. memoria compartida y resumen | p. 15–17 |
| Problemas resueltos 12.1–12.14 (incluyendo tablas MESI en p. 22–23) | p. 18–25 |

---

#### 1.21 Multiprocesadores: Más Allá de un Solo Núcleo (Presentación Cap. 12)
- **Archivo `.md`:** `S13_Presentacion_Multiprocesadores_Capitulo_12.md`
- **Archivo original:** `docs/context/presentaciones/Semana_13/Presentacion_Multiprocesadores_Capitulo_12.pdf`
- **Páginas:** 15 (sin texto: p. 7, 11 — páginas gráficas)
- **Resumen:** Presentación del Prof. Ronny García basada en el Capítulo 12 de *Schaum's Outline of Computer Architecture*, ampliada con dos diapositivas clave sobre protocolos modernos: **MESIF** (Intel) y **MOESI** (AMD). Resume *speedup* ideal/sublineal/superlineal, memoria centralizada vs. distribuida, memoria compartida vs. paso de mensajes, coherencia basada en invalidación vs. actualización y protocolo MESI, y explica cómo MESIF añade el estado *Forward* para designar un único respondedor y cómo **MOESI** añade el estado *Owned* (O) para compartir datos modificados directamente entre cachés sin un viaje previo a memoria principal.
- **Conceptos clave:** *Speedup*, memoria centralizada vs. distribuida, memoria compartida vs. paso de mensajes, MESI, **MESIF** (estado *Forward*), **MOESI** (estado *Owned*, transición M→O y S, ahorro de *write-back* a memoria principal), barreras y bloqueos.

| Concepto | Página(s) |
|---|---|
| Portada, introducción y *speedup* (lineal, sublineal, superlineal) | p. 1–3 |
| Arquitecturas multiprocesador (centralizada vs. distribuida) y modelos de programación | p. 4–6 (p. 7 gráfica sin texto) |
| Coherencia (invalidación vs. actualización), MESI y sistema basado en bus | p. 8–10 (p. 11 gráfica sin texto) |
| Protocolo MESIF (estado *Forward* para evitar múltiples respuestas en bus) | p. 12 |
| Protocolo MOESI (estado *Owned*, compartición directa de líneas sucias sin ir a RAM) | p. 13 |
| Sincronización (barreras, bloqueos) y resumen | p. 14–15 |

---

### Semana 14

#### 1.22 Capítulo 2: Gestión de Procesos (Apuntes)
- **Archivo `.md`:** `S14_apuntes.md`
- **Archivo original:** `docs/context/presentaciones/Semana_14/apuntes.pdf`
- **Páginas:** 18 (sin texto: ninguna)
- **Resumen:** Apuntes de lectura del Capítulo 2 (Gestión de Procesos, basado en *Schaum's Outline of Operating Systems*, según indica `S15`). Define proceso, hilo (proceso ligero) y la clasificación de SO (monoproceso/multiproceso, monohilo/multihilo), explicando por qué el cambio de contexto entre hilos de un mismo proceso es más barato que entre procesos pesados. Describe los tres niveles de planificación (largo, medio y corto plazo), el modelo de siete estados del proceso, los criterios de planificación (utilización, *throughput*, retorno, espera, respuesta, equidad), los seis algoritmos clásicos (FCFS, SJF, SRT, RR, prioridad, MFQ), el PCB, `fork`/`exec`/`exit`/`wait` y problemas suplementarios 2.25–2.39.
- **Conceptos clave:** Proceso vs. hilo (*lightweight process*), cambio de contexto entre hilos vs. procesos, estados del proceso, criterios y algoritmos de planificación (FCFS, SJF, SRT, RR, prioridad, MFQ), PCB, `fork`/`exec`/`wait`.

| Concepto | Página(s) |
|---|---|
| Proceso, hilo, sistemas multiproceso/multihilo (hilo como proceso ligero) | p. 1–2 |
| Planificación a largo, medio y corto plazo (ventaja de cambiar hilos vs. procesos) | p. 2 |
| Modelo de estados del proceso (4 a 7 estados y transiciones) | p. 2–5 |
| Criterios de planificación (utilización, *throughput*, retorno, espera, respuesta, equidad) | p. 5–7 |
| Algoritmos (FCFS, SJF, SRT, Round Robin, Prioridad, MFQ) y ejemplo de cálculo | p. 7–12 |
| Atributos del proceso (PCB, gestión de memoria, cambio de contexto, señales) | p. 12–14 |
| Llamadas al supervisor (`fork`, `exec`, `exit`, `abort`, `wait`) | p. 15–16 |
| Problemas suplementarios 2.25–2.39 | p. 16–18 |

---

#### 1.23 Gestión de Procesos: Un Vistazo al Corazón del Sistema Operativo (Presentación)
- **Archivo `.md`:** `S14_Gestion_de_Procesos.md`
- **Archivo original:** `docs/context/presentaciones/Semana_14/Gestion_de_Procesos.pdf`
- **Páginas:** 12 (sin texto: p. 9 — página gráfica)
- **Resumen:** Presentación de diapositivas correspondiente al Capítulo 2 de Gestión de Procesos (`S14_apuntes.md`). Sintetiza la diferencia entre proceso e hilo (cada hilo con su propio PC, registros y pila compartiendo memoria y recursos), las tres fases de planificación, los estados básicos y de intercambio, el diagrama de transición de estados (Fig. 2-1), los criterios y algoritmos de planificación (FCFS, SJF, SRT, RR, Prioridad, MFQ), el Bloque de Control de Proceso (PCB) y la creación/terminación de procesos mediante `fork`, `exec` y `exit`.
- **Conceptos clave:** Proceso e hilo, planificación (largo/medio/corto plazo), estados de proceso, algoritmos de planificación, PCB, `fork`/`exec`/`exit`.

| Concepto | Página(s) |
|---|---|
| Portada y conceptos fundamentales (proceso, hilo, multiprocesamiento) | p. 1–2 |
| Planificación (largo, medio, corto plazo) y estados de proceso | p. 3–5 |
| Criterios y algoritmos de planificación (FCFS, SJF, SRT, RR, Prioridad, MFQ) | p. 6–8 (p. 9 gráfica sin texto) |
| PCB, llamadas al supervisor (`fork`, `exec`, `exit`) y conclusión | p. 10–12 |

---

#### 1.24 Capítulo 2: Problemas y Respuestas (Gestión de Procesos)
- **Archivo `.md`:** `S14_Problemas.md`
- **Archivo original:** `docs/context/presentaciones/Semana_14/Problemas.pdf`
- **Páginas:** 11 (sin texto: p. 11 — página gráfica)
- **Resumen:** Colección de 24 problemas resueltos (2.1 a 2.24) del Capítulo 2 (Gestión de Procesos). Incluye límites de procesos simultáneos en ejecución en un sistema de $n$ CPUs (máximo $n$), ventaja y riesgo de la multiprogramación (*thrashing*), modelo probabilístico de inactividad por espera de E/S, transiciones válidas de estado, diagramas de Gantt y cálculo de tiempos de retorno/espera/rendimiento para FCFS, SJF, SRT, Round Robin, Prioridad y MFQ, estimación exponencial de ráfaga y fórmula de eficiencia de CPU frente a sobrecarga de cambio de contexto $s$ y cuanto $q$.
- **Conceptos clave:** Límite de $n$ procesos en ejecución en $n$ CPUs, diagramas de Gantt, eficiencia de CPU con *context switch* $q/(q+s)$, promedio exponencial de ráfaga.

| Concepto | Página(s) |
|---|---|
| Problemas 2.1–2.8 ($n$ CPUs, multiprogramación, espera E/S, transiciones, RR) | p. 1–3 |
| Problemas 2.9–2.15 (Gantt, retorno, espera y *throughput* en FCFS, SJF, SRT, RR, Prioridad) | p. 3–7 |
| Problemas 2.16–2.24 (MFQ, `nice`, promedio exponencial, eficiencia $q/(q+s)$, usuario efectivo) | p. 7–10 (p. 11 gráfica sin texto) |

---

### Semana 15

#### 1.25 Práctica integral: del ISA a los multiprocesadores (90 ejercicios)
- **Archivo `.md`:** `S15_Practica_Arquitectura_Computadoras.md`
- **Archivo original:** `docs/context/presentaciones/Semana_15/Practica_Arquitectura_Computadoras.html`
- **Páginas:** 0 (archivo HTML continuo; se cita por número de ejercicio `ej. K` o sección `§A`–`§I`)
- **Resumen:** Banco interactivo de 90 ejercicios resueltos paso a paso (26 teóricos y 64 prácticos) que integra todo el curso en 9 secciones: (A) Introducción, ISA y ensambladores (`ej. 1–12`), (B) Segmentación / *pipelining* (`ej. 13–23`), (C) ILP (`ej. 24–33`), (D) Sistemas de memoria (`ej. 34–42`), (E) Memorias caché (`ej. 43–54`), (F) Memoria virtual (`ej. 55–64`), (G) Entrada/Salida (`ej. 65–72`), (H) Multiprocesadores (`ej. 73–80`, incluyendo **Ley de Amdahl** en `ej. 74` y saturación de bus vs. **directorios** en `ej. 80`), y (I) Administración de procesos (`ej. 81–90`).
- **Conceptos clave:** ISA vs. micro-arquitectura, *pipelining* y *forwarding*, ILP (en orden vs. OoO, ventana cuadrática, ROB, renombramiento, *loop unrolling*), AMAT, 3 C, LRU vs. FIFO, VIPT, *speedup* sublineal/superlineal, **Ley de Amdahl**, MESI y **coherencia basada en directorios**, hilos vs. procesos.

| Concepto | Sección / Ejercicio(s) |
|---|---|
| ISA vs. micro-arquitectura, compilación, enlace estático/dinámico, RISC/CISC, modos de direccionamiento | §A (`ej. 1–12`) |
| *Pipelining* (latencia vs. *throughput*, atascos RAW/WAR/WAW, *branch delay*, *forwarding*) | §B (`ej. 13–23`) |
| ILP: superescalar en orden vs. OoO, ventana, retiro en orden, renombramiento, *loop unrolling* | §C (`ej. 24–33`) |
| Latencia vs. ancho de banda, AMAT, localidad temporal/espacial, SRAM vs. DRAM, bancos | §D (`ej. 34–42`) |
| Cachés Harvard/unificadas, asociatividad, *tag array*, 3 C, *write-back/through*, LRU vs. FIFO, L1/L2 | §E (`ej. 43–54`) |
| Memoria virtual, tablas multinivel, TLB, protección, cachés VIPT y *aliasing* | §F (`ej. 55–64`) |
| Buses de E/S, arbitraje, interrupciones, MMIO, DMA y discos | §G (`ej. 65–72`) |
| Multiprocesadores: *speedup*, **Ley de Amdahl** (`ej. 74`), MESI (`ej. 79`), bus vs. **directorios** (`ej. 80`) | §H (`ej. 73–80`) |
| Procesos, hilos, cambio de contexto, algoritmos de planificación | §I (`ej. 81–90`) |

---

## 2. Práctica previa de gem5 del curso (Semana 6, fuera de `docs/context/md/`)

Estos tres archivos viven en `docs/context/presentaciones/Semana_6/Practica_cache_gem5/` y constituyen el puente directo entre la teoría del curso y gem5:

| Archivo | Qué contiene | Conceptos relevantes para E1–E6 |
|---|---|---|
| `manual_conceptos_gem5.md` | Manual teórico de gem5: SimObjects, eventos discretos, ticks (1 ps), SE vs. FS mode, `-static`, modelos de CPU (`AtomicSimpleCPU`, `TimingSimpleCPU`, `MinorCPU`, `O3CPU`), sistema de memoria clásico (`Cache`, `L2XBar`, `SystemXBar`, `MemCtrl`, `DDR3`), parámetros (`size`, `assoc`, `tag_latency`, `data_latency`, `response_latency`, `mshrs`, `tgts_per_mshr`, `replacement_policy`, `cache_line_size`), las 3 C, `stats.txt` (`sim_seconds`, `sim_insts`, `numCycles`, `overallMissRate`) y `config.ini`. | Base de configuración SE mode, enlace `-static`, diferencia conceptual entre `TimingSimpleCPU`, `MinorCPU` y `O3CPU`, significado de los contadores en `stats.txt` y verificación con `config.ini`. |
| `practica_gem5_memoria_cache.md` | Guía de laboratorio de caché en gem5 (compilación X86, `matmul.c` con `-O0 -static`, script Python `simple_cache_config.py`, jerarquía L1I/L1D/L2, cálculo manual de AMAT, barrido de `size`, `assoc`, `cache_line_size`, `N` y política de reemplazo `LRURP`/`RandomRP`/`FIFORP`). | Cálculo de AMAT con datos de `stats.txt`, inferencia empírica de fallos de capacidad (`size`, `N`) y de conflicto (`assoc`), y efecto de `cache_line_size` (64 B) sobre localidad espacial. |
| `matmul.c` | Código C de multiplicación `matmul_ijk` en `double` (`FP64`) con inicialización LCG determinista y `checksum` impreso para evitar *dead-code elimination*. | Plantilla estructural de `init_matrix` + `checksum`, y contraste clave del orden `ijk` (mala localidad espacial en `B` por columnas) frente a `ikj` que usará el proyecto. |

---

## 3. Material por experimento (E1–E6)

### E1 — Línea base de un núcleo (`TimingSimpleCPU`, `MinorCPU`, `O3CPU`, escalar, N = 64 y 128)
- **Conceptos necesarios y dónde están:**
  - Diferencia entre ISA (idéntico binario AArch64) y micro-arquitectura (cómo cambian ciclos e IPC sin cambiar instrucciones funcionales): `[S01_main, p. 10]`, `[S01_presentacion_intro, p. 12]`, `[S15_Practica_Arquitectura_Computadoras, §A ej. 1]`.
  - Ejecución en orden vs. fuera de orden, riesgos RAW/WAR/WAW y solapamiento de etapas (*pipelining* + *forwarding*): `[S08_Paralelismo_instrucciones_lectura, p. 1, 4, 7–9]`, `[S08_Presentacion_Capitulo7_ILP, p. 8, 11]`, `[S15_Practica_Arquitectura_Computadoras, §B ej. 13, 17–22; §C ej. 26–27]`.
  - Renombramiento de registros y retiro en orden para eliminar dependencias falsas WAR/WAW en `O3CPU`: `[S08_Paralelismo_instrucciones_lectura, p. 10–13]`, `[S08_Presentacion_Capitulo7_ILP, p. 12]`, `[S10_Ejercicios, p. 8, 12]`.
  - Modelos de CPU en gem5 (`TimingSimpleCPU` sin solapamiento de pipeline y bloqueado en memoria vs. `MinorCPU` pipeline en orden vs. `O3CPU` fuera de orden): `[manual_conceptos_gem5, §4]`.
  - Jerarquía L1D/L2, fallos obligatorios/capacidad/conflicto (N=64 vs. N=128) y cálculo de AMAT: `[S03_Presentacion_Memoria_Capitulo_8, p. 5–7]`, `[S04_Presentacion_Cache, p. 10, 14]`, `[S05_Enunciados_cache_con_solucion, p. 5]`, `[S15_Practica_Arquitectura_Computadoras, §E ej. 43, 53–54]`, `[manual_conceptos_gem5, §6.1, §7.2]`.
  - Enlace estático en modo SE y flujo de compilación: `[S01_main, p. 8–9]`, `[manual_conceptos_gem5, §3.1]`.

### E2 — Arquitectura superescalar (ancho 1, 2, 4, 8; ROB 32, 64, 192)
- **Conceptos necesarios y dónde están:**
  - Concepto de procesador superescalar, ventana de instrucciones y extracción dinámica de ILP: `[S08_Paralelismo_instrucciones_lectura, p. 2–6]`, `[S08_Presentacion_Capitulo7_ILP, p. 5, 10]`.
  - Limitaciones fundamentales del ILP: dependencias verdaderas (RAW en cadenas `sum += A*B` o incrementos), dependencias de nombre (WAR/WAW) si faltan registros físicos, saltos condicionales (fin de fila/columna, predicción de saltos) y número/tipo de unidades funcionales (riesgos estructurales, puertos de carga/almacenamiento): `[S08_Paralelismo_instrucciones_lectura, p. 3–6]`, `[S08_Presentacion_Capitulo7_ILP, p. 8]`, `[S10_Ejercicios, p. 10–12 (ej. 7.2–7.11)]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 24–25]`.
  - Saturación al aumentar el ancho (rendimientos decrecientes al pasar de 2 a 4 y 8 vías por camino crítico RAW y unidades inactivas): `[S08_Paralelismo_instrucciones_lectura, p. 4]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 25]`.
  - Papel del ROB (*retiro en orden*, tamaño de ventana para ocultar latencia de cargas/fallos L1 y su costo hardware cuadrático en lógica de emisión): `[S08_Paralelismo_instrucciones_lectura, p. 10]`, `[S08_Presentacion_Capitulo7_ILP, p. 11]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 29]`.
  - Técnicas de compilación que exponen más ILP dentro de la ventana (*loop unrolling* y *software pipelining*): `[S08_Paralelismo_instrucciones_lectura, p. 6, 17–21]`, `[S08_Presentacion_Capitulo7_ILP, p. 19–21]`, `[S10_Ejercicios, p. 13 (ej. 7.17–7.19)]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 32–33]`.

### E3 — Extensiones vectoriales SVE (escalar vs. SVE; VL 128–1024 bits)
- **Conceptos necesarios y dónde están:**
  - Taxonomía de Flynn: **SIMD** (*Single Instruction, Multiple Data*: una instrucción opera sobre múltiples flujos de datos, como procesadores vectoriales) vs. SISD: `[S08_Presentacion_Capitulo7_ILP, p. 2]`.
  - Reducción de sobrecarga de bucle (menos instrucciones de salto condicional, incremento de puntero y control de bucle por elemento, análogo al beneficio del *loop unrolling*): `[S08_Paralelismo_instrucciones_lectura, p. 17–18]`, `[S08_Presentacion_Capitulo7_ILP, p. 19]`, `[S15_Practica_Arquitectura_Computadoras, §C ej. 32]`.
  - Localidad espacial y tamaño de línea de caché (64 B = 512 bits = 16 floats) frente a ancho vectorial creciente (cuando VL = 512 o 1024 bits, una carga vectorial consume 1 o 2 líneas completas de caché, exponiendo límites de ancho de banda/puertos de memoria, MSHRs y tasas de fallo): `[S03_Presentacion_Memoria_Capitulo_8, p. 3, 7]`, `[S04_Presentacion_Cache, p. 3, 14]`, `[S05_Enunciados_cache_con_solucion, p. 5]`, `[manual_conceptos_gem5, §6]`, `[S15_Practica_Arquitectura_Computadoras, §D ej. 34, 38]`.
  - **Nota:** La arquitectura específica **ARM SVE**, la programación VLA (*Vector-Length Agnostic*) y los intrínsecos ACLE **no** están cubiertos en el curso; deben respaldarse con las referencias externas del enunciado (Stephens et al. 2017; ACLE; GCC autovectorización; Hennessy & Patterson cap. 4).

### E4 — Multiprocesador (1, 2, 4, 8 núcleos O3 ancho 2)
- **Conceptos necesarios y dónde están:**
  - Definición de *speedup* $S(n) = T(1)/T(n)$ y eficiencia $S(n)/n$: `[S13_Miltiprocesadores, p. 1]`, `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 3]`, `[S12_lab12_multiprocesadores, §2]`, `[S15_Practica_Arquitectura_Computadoras, §H ej. 73–75]`.
  - **Ley de Amdahl** ($S = 1 / [(1 - f) + f/n]$, saturación por fracción serial $(1-f)$): `[S15_Practica_Arquitectura_Computadoras, §H ej. 74]`.
  - Causas de *speedup* sublineal (comunicación entre núcleos, sincronización/barreras al final de regiones paralelas, desbalance de carga cuando $N$ no reparte igual o por esperas): `[S13_Miltiprocesadores, p. 2–3, 18–20]`, `[S13_ejercicios_Multiprocesadores, p. 1, 4–5]`, `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 3]`, `[S12_lab12_multiprocesadores, §2.1, §8.1–8.5]`.
  - Posible *speedup* superlineal o mejora de eficiencia cuando el conjunto de trabajo por núcleo cabe en las cachés L1 privadas acumuladas (mayor caché total en el chip): `[S13_Miltiprocesadores, p. 3–4, 20]`, `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 3]`, `[S12_lab12_multiprocesadores, §2.2, §8.6]`.
  - Contención en caché L2 compartida y saturación de ancho de banda del bus/memoria centralizada al crecer $N_{\text{núcleos}}$: `[S13_Miltiprocesadores, p. 5–7, 14]`, `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 4]`, `[S12_lab12_multiprocesadores, §3]`, `[S15_Practica_Arquitectura_Computadoras, §H ej. 80]`.
  - Hilos compartiendo espacio de direcciones y menor sobrecarga que procesos (gestión de hilos, `pthread_create`/`pthread_join`): `[S14_apuntes, p. 1–2]`, `[S14_Gestion_de_Procesos, p. 2]`, `[S12_lab12_multiprocesadores, §0, §2, §5]`, `[S15_Practica_Arquitectura_Computadoras, §I ej. 81–82]`.

### E5 — Coherencia de memoria (`MESI_Two_Level` vs. `MOESI_CMP_directory`; `false_sharing` con y sin relleno; GEMM paralelo)
- **Conceptos necesarios y dónde están:**
  - Problema de coherencia en memoria compartida con cachés privadas y granularidad por **línea de caché** (64 bytes): `[S13_Miltiprocesadores, p. 5–6, 11]`, `[S12_lab12_multiprocesadores, §3, §5.3]`.
  - Protocolos basados en invalidación vs. actualización: `[S13_Miltiprocesadores, p. 11–12]`, `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 8–9]`, `[S12_lab12_multiprocesadores, §5.3]`.
  - **Protocolo MESI** (estados M, E, S, I; transiciones; por qué escribir una línea en S invalida copias y al leer una línea M en otra caché en MESI clásico obliga a escribirla a memoria/L2): `[S13_Miltiprocesadores, p. 12–13, 22]`, `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 8, 13]`, `[S12_lab12_multiprocesadores, §5.4, §8.9–8.10]`, `[S15_Practica_Arquitectura_Computadoras, §H ej. 79]`.
  - **Protocolo MOESI** (estado *Owned* O: permite compartir directamente una línea modificada sin escribirla primero a memoria principal, reduciendo tráfico y latencia cuando se comparten datos modificados): `[S13_Presentacion_Multiprocesadores_Capitulo_12, p. 13]`, `[S12_lab12_multiprocesadores, §5.5]`.
  - **Falso compartido (*false sharing*) y relleno (*padding* a 64 B):** variables lógicamente independientes que caen en la misma línea de 64 B causan rebote $M \rightarrow I \rightarrow M$ e invalidaciones constantes; separar a 64 B elimina el tráfico de coherencia: `[S12_lab12_multiprocesadores, §5.4 (Ejercicio 7 ex07_coherencia)]`.
  - Consistencia de memoria (consistencia fuerte vs. relajada y barreras de memoria en arquitecturas relajadas como ARM frente a x86 TSO): `[S13_Miltiprocesadores, p. 8–10, 24]`, `[S12_lab12_multiprocesadores, §5 (Pregunta 2 ex05), §5.1–§5.2]`, `[S15_Practica_Arquitectura_Computadoras, §H ej. 78]`.
  - Necesidad de directorios frente a *snooping* por bus al escalar núcleos: `[S12_lab12_multiprocesadores, §5.5]`, `[S15_Practica_Arquitectura_Computadoras, §H ej. 80]`.

### E6 — Integración y exploración bajo presupuesto (`Costo <= 32`)
- **Conceptos necesarios y dónde están:**
  - Síntesis de rendimientos decrecientes del ILP en un núcleo vs. dividir trabajo entre múltiples núcleos y costo de silicio/área: `[S08_Paralelismo_instrucciones_lectura, p. 4]`, `[S13_Miltiprocesadores, p. 1]`, `[S12_lab12_multiprocesadores, §1]`.
  - Trade-offs de jerarquía de memoria (capacidad, ancho de banda compartido, AMAT y tamaño del conjunto de trabajo $N=128$ vs. $N=1024$): `[S03_Presentacion_Memoria_Capitulo_8, p. 5–7, 12]`, `[S04_Presentacion_Cache, p. 10, 14–15]`, `[practica_gem5_memoria_cache, §7]`.
  - Trade-offs entre memoria centralizada (contención/saturación) y coherencia al escalar núcleos: `[S13_Miltiprocesadores, p. 5–7]`, `[S15_Practica_Arquitectura_Computadoras, §H ej. 80]`.
  - **Nota:** El modelo cuantitativo de costo/área multicore (Hill & Marty 2008), el diseño sistemático de experimentos (Jain 1991) y la ecuación de presupuesto $\text{Costo} = N_{\text{núcleos}}(W_{\text{issue}}/2 + VL/128) \le 32$ son externos al material de clase y provienen de las referencias del enunciado (`docs/enunciado.md`).

---

## 4. Temas del proyecto NO cubiertos por el material del curso

Los siguientes temas son indispensables para ejecutar y explicar el proyecto, pero **no** aparecen (o solo se mencionan de pasada) en `docs/context/md/` y requieren las referencias externas indicadas en `docs/enunciado.md`:

1. **ARMv8 / AArch64 ISA y ABI:** El curso enseña RISC-V RV32I (`S01_main`) y ensamblador x86-64 NASM (`S02_*`, `S12_*`), no instrucciones AArch64, registros `x0–x30`/`z0–z31`/`p0–p15` ni el modelo de memoria relajado de ARM en detalle. Requiere manuales Arm / Arm GNU Toolchain.
2. **ARM SVE (*Scalable Vector Extension*) y programación VLA:** Aunque `[S08_Presentacion_Capitulo7_ILP, p. 2]` define SIMD en la taxonomía de Flynn y `[S01_EL4314, p. 5]` menciona arquitecturas vectoriales en el programa, no hay ningún documento de SVE, registros predicados (`p0–p15`), longitud vectorial agnóstica (*VLA*), intrínsecos ACLE (`<arm_sve.h>`) ni autovectorización en GCC (`-fopt-info-vec`). Requiere Stephens et al. (2017), ACLE, GCC tree-ssa vectorization y Hennessy & Patterson cap. 4.
3. **Subsistema Ruby de gem5 y protocolos basados en directorio (`MESI_Two_Level`, `MOESI_CMP_directory`):** El curso explica MESI por *snooping* en bus (`S13_Miltiprocesadores`, `S12_lab12_multiprocesadores`) y define el estado *Owned* de MOESI (`S13_Presentacion_Multiprocesadores_Capitulo_12, p. 13`), pero **no** cubre protocolos basados en **directorio** (salvo una breve mención en `[S12_lab12_multiprocesadores, §5.5]` y `[S15_Practica_Arquitectura_Computadoras, §H ej. 80]`), ni SLICC, redes Garnet/SimpleNetwork, ni los contadores de Ruby en gem5. Requiere Nagarajan et al. (2020), documentación de Ruby en gem5 y *Learning gem5* parte III.
4. **Detalles internos de `O3CPU` y `MinorCPU` en gem5 (`se.py`, `sve_vl_se`, `numROBEntries`, `numIQEntries`, estadísticas de saturación):** El manual de Semana 6 (`manual_conceptos_gem5.md`) se centra en `TimingSimpleCPU` y cachés clásicas; no cubre los parámetros de `O3CPU`/`MinorCPU`, la configuración de `sve_vl_se` ni las estadísticas específicas de ocupación de ROB/IQ/predicción de saltos. Requiere documentación oficial de `O3CPU`, `MinorCPU` y `gem5_stats`.
5. **Instrucciones mágicas `m5ops` y región de interés (ROI):** No aparecen en el material del curso (`m5_reset_stats`, `m5_dump_stats`, enlace con `libm5.a` para AArch64). Requiere documentación oficial de `m5ops` en gem5.
6. **OpenMP (`libgomp`) y optimización de GEMM (orden de bucles y bloqueo/tiling):** El curso usa `libpthread` en ensamblador (`S12_lab12_multiprocesadores`) y `matmul.c` usa orden `ijk` con `-O0` en `double`; no cubre pragmas OpenMP ni teoría de optimización de GEMM. Requiere OpenMP Tutorials y Goto & van de Geijn (2008), más Drepper (2007).
7. **Diseño experimental multicore bajo presupuesto y sensibilidad:** Hill & Marty (2008, *Amdahl's Law in the Multicore Era*), Jain (1991) y Hennessy & Patterson cap. 1 (costo-rendimiento).

---

## 5. Contradicciones o diferencias detectadas entre el material del curso y `docs/enunciado.md`

1. **Tamaño de grupo y plazo:** `docs/enunciado.md` asume **4 personas** y **4 semanas** (3 de trabajo + 1 de holgura). El equipo real es de **3 personas** (`README.md`, `CLAUDE.md`) y dispone de **2 semanas** (16-11-2026 al 30-11-2026).
2. **ISA, tipo de dato, compilación y modelo de CPU frente a la práctica de Semana 6:**
   - `practica_gem5_memoria_cache.md` y `matmul.c` usan **X86**, `double` (64 bits), `-O0`, orden `ijk` deliberadamente ineficiente en `B`, sin ROI (`m5ops`), y descartan `O3CPU` por lento (`manual_conceptos_gem5.md`, §4).
   - `docs/enunciado.md` exige **ARMv8 + SVE (`AArch64`)**, precisión simple (**`float32`**), optimización/vectorización (`-O2`/`-O3`), ROI delimitada con `m5_reset_stats`/`m5_dump_stats`, y compara `TimingSimpleCPU`, `MinorCPU` y `O3CPU` con cachés clásicas y Ruby.
3. **Compilación de gem5 por protocolo Ruby:** `docs/enunciado.md` (líneas 70–72 y 221–222) recomienda compilar dos binarios separados (`ARM_MESI` y `ARM_MOESI` con `PROTOCOL=...`). En el entorno real (`ghcr.io/gem5/devcontainer:v26-0`, según `investigacion_gem5.md`), `/usr/local/bin/gem5` ya viene compilado con `build/ALL/gem5.opt`, que desde gem5 24.1 incluye todos los ISAs y todos los protocolos Ruby en un solo binario (requiere verificar cómo seleccionar cada protocolo en tiempo de ejecución).
4. **Porcentaje en el programa del curso vs. rúbrica del proyecto:** `S01_EL4314.md` (p. 7) asigna 10 % de la nota del curso al Proyecto 2 y `S01_presentacion_intro.md` (p. 2) ubica el Examen Final en S18 (mientras `S01_EL4314.md` p. 7 dice S16); por su parte, `docs/enunciado.md` define la rúbrica interna del proyecto (70 % técnico + 30 % aprendizaje continuo).
5. **Errata interna en `S05_Enunciados_cache_con_solucion.md`:** En p. 1 dice "(Tomado del Capítulo 8 del libro...)", pero los problemas 9.1–9.16 pertenecen al **Capítulo 9** de Carter; además las soluciones 9.13 y 9.15 no aparecen transcritas en ese archivo. En `S13_ejercicios_Multiprocesadores.md` (p. 6–7), las tablas de las respuestas 12.9–12.11 faltan por haber sido imágenes sin texto, pero están íntegras en `S13_Miltiprocesadores.md` (p. 22–23) y `S12_lab12_multiprocesadores.md` (§8.9–8.11).
