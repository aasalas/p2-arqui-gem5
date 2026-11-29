# Referencias Citables del Curso (`referencias_curso.md`)

> Generado por Gemini 4 Hydrogen el 16-11-2026 a partir de `docs/enunciado.md` y de
> todo `docs/context/md/`. Las citas se revisaron por muestreo (13 de 14 correctas):
> antes de usar una cita en el informe, abrir el archivo y confirmar la página.

Catálogo de claves cortas y entradas BibTeX `@misc` listas para el informe IEEE (`report/`), cubriendo los **25 documentos** de `docs/context/md/` y los **2 documentos** de la práctica previa de gem5 (Semana 6).

> **Regla de fidelidad bibliográfica:** No se inventan autores, años ni editoriales. Cuando un documento no declara autor o año, se usa `Curso EL4314 Arquitectura de Computadores, Instituto Tecnológico de Costa Rica, II semestre 2026` como organización (`author`/`howpublished`) y se incluye explícitamente la nota correspondiente. Si el documento declara basarse en un libro de texto, se indica la **fuente primaria sugerida** con su capítulo.

---

## Índice rápido de claves

| Clave | Semana | Tipo | Archivo `.md` |
|---|---|---|---|
| `curso:programa` | 1 | Programa | `S01_EL4314.md` |
| `curso:notas_isa` | 1 | Lectura | `S01_main.md` |
| `curso:intro` | 1 | Presentación | `S01_presentacion_intro.md` |
| `curso:asm_x86` | 2 | Laboratorio / Manual | `S02_EL4314-ManualApoyoEnsambladorX86.md` |
| `curso:gdb_cheat` | 2 | Referencia | `S02_GDB_Cheat_Sheet.md` |
| `curso:memoria_pres` | 3 | Presentación | `S03_Presentacion_Memoria_Capitulo_8.md` |
| `curso:cache_pres` | 4 | Presentación | `S04_Presentacion_Cache.md` |
| `curso:memoria_ej` | 4 | Ejercicios | `S04_Problemas_de_Memoria_Basica_consoluciones.md` |
| `curso:cache_ej` | 5 | Ejercicios | `S05_Enunciados_cache_con_solucion.md` |
| `curso:mv_lectura` | 6 | Lectura | `S06_Memoria_Virtual_Lectura_y_Ejemplos.md` |
| `curso:mv_pres` | 6 | Presentación | `S06_Presentacion_Memoria_Virtual_Capitulo_10.md` |
| `curso:gem5_manual` | 6 | Lectura / Laboratorio | `manual_conceptos_gem5.md` |
| `curso:gem5_practica` | 6 | Laboratorio | `practica_gem5_memoria_cache.md` |
| `curso:mv_ej` | 7 | Ejercicios | `S07_Practica_memoria_virtual.md` |
| `curso:ilp_lectura` | 8 | Lectura | `S08_Paralelismo_instrucciones_lectura.md` |
| `curso:ilp` | 8 | Presentación | `S08_Presentacion_Capitulo7_ILP.md` |
| `curso:ilp_ej` | 10 | Ejercicios | `S10_Ejercicios.md` |
| `curso:io_pres` | 11 | Presentación | `S11_Capitulo_11_Sistemas_de_E_S_I_O.md` |
| `curso:io_ej` | 11 | Ejercicios | `S11_ejercicios_cap11.md` |
| `curso:mp_lab` | 12 | Laboratorio | `S12_lab12_multiprocesadores.md` |
| `curso:mp_ej` | 13 | Ejercicios | `S13_ejercicios_Multiprocesadores.md` |
| `curso:mp_lectura` | 13 | Lectura | `S13_Miltiprocesadores.md` |
| `curso:mp_pres` | 13 | Presentación | `S13_Presentacion_Multiprocesadores_Capitulo_12.md` |
| `curso:proc_lectura` | 14 | Lectura | `S14_apuntes.md` |
| `curso:proc_pres` | 14 | Presentación | `S14_Gestion_de_Procesos.md` |
| `curso:proc_ej` | 14 | Ejercicios | `S14_Problemas.md` |
| `curso:practica_integral` | 15 | Ejercicios | `S15_Practica_Arquitectura_Computadoras.md` |

---

## 1. Documentos de `docs/context/md/`

### `curso:programa`
- **Título:** Programa del curso EL 4314: Arquitectura de computadoras I
- **Tipo:** Programa del curso
- **Semana:** 1
- **Archivo original:** `docs/context/presentaciones/Semana_1/EL4314.pdf`
- **Páginas:** 8
- **Nota:** Declara docente `Dr.-Ing. Ronny García Ramírez` (p. 8) y actualización `II Semestre 2026` (p. 2). Lista la bibliografía oficial del curso en p. 7.

```bibtex
@misc{curso:programa,
  author       = {Garc{\'i}a Ram{\'i}rez, Ronny},
  title        = {Programa del curso {EL 4314}: Arquitectura de computadoras {I}},
  howpublished = {Escuela de Ingenier{\'i}a Electr{\'o}nica, Instituto Tecnol{\'o}gico de Costa Rica},
  year         = {2026},
  note         = {Actualizaci{\'o}n II Semestre 2026; 8 p{\'a}ginas (EL4314.pdf)}
}
```

---

### `curso:notas_isa`
- **Título:** Arquitectura de computadoras: Notas de clase
- **Tipo:** Lectura
- **Semana:** 1
- **Archivo original:** `docs/context/presentaciones/Semana_1/main.pdf`
- **Páginas:** 21
- **Nota:** Declara autor `Ronny García Ramírez` (`Pof: Ronny García Ramírez`) y fecha `February 17, 2026` en p. 1.

```bibtex
@misc{curso:notas_isa,
  author       = {Garc{\'i}a Ram{\'i}rez, Ronny},
  title        = {Arquitectura de computadoras: Notas de clase},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica},
  month        = feb,
  year         = {2026},
  note         = {21 p{\'a}ginas (main.pdf)}
}
```

---

### `curso:intro`
- **Título:** EL4314 Arquitectura de Computadoras (Presentación introductoria)
- **Tipo:** Presentación
- **Semana:** 1
- **Archivo original:** `docs/context/presentaciones/Semana_1/presentacion_intro.pdf`
- **Páginas:** 21
- **Nota:** Declara `Dr. Ronny García Ramírez` en p. 1; año no indicado en el documento.

```bibtex
@misc{curso:intro,
  author       = {Garc{\'i}a Ram{\'i}rez, Ronny},
  title        = {{EL4314} Arquitectura de Computadoras: Introducci{\'o}n y Set de Instrucciones},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Presentaci{\'o}n de clase, 21 p{\'a}ginas (presentacion\_intro.pdf); a{\~n}o no indicado en el documento}
}
```

---

### `curso:asm_x86`
- **Título:** Guía de inicio: Lenguaje ensamblador x86\_64 para Linux. Parte 1: Ensamblado del primer programa
- **Tipo:** Laboratorio / Manual de apoyo
- **Semana:** 2
- **Archivo original:** `docs/context/presentaciones/Semana_2/X86/EL4314-ManualApoyoEnsambladorX86.pdf`
- **Páginas:** 44
- **Nota:** Autor no indicado en la portada (solo indica `Escuela de Ingeniería Electrónica`, p. 1; en un comentario de ejemplo en p. 13 aparece `2S2024-Ronny Garcia`).

```bibtex
@misc{curso:asm_x86,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Gu{\'i}a de inicio: Lenguaje ensamblador x86\_64 para {Linux}, Parte 1},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {44 p{\'a}ginas (EL4314-ManualApoyoEnsambladorX86.pdf); autor no indicado en portada (referencia interna 2S2024-Ronny Garcia en p. 13)}
}
```

---

### `curso:gdb_cheat`
- **Título:** GDB cheatsheet
- **Tipo:** Referencia / Guía rápida
- **Semana:** 2
- **Archivo original:** `docs/context/presentaciones/Semana_2/X86/GDB_Cheat_Sheet.pdf`
- **Páginas:** 2
- **Nota:** Declara explícitamente `© 2007 Marc Haisenko <marc@darkdust.net>` en p. 1.

```bibtex
@misc{curso:gdb_cheat,
  author       = {Haisenko, Marc},
  title        = {{GDB} cheatsheet},
  howpublished = {Material de apoyo, Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica},
  year         = {2007},
  note         = {2 p{\'a}ginas (GDB\_Cheat\_Sheet.pdf)}
}
```

---

### `curso:memoria_pres`
- **Título:** Sistemas de Memoria: Velocidad, Capacidad y Jerarquía
- **Tipo:** Presentación
- **Semana:** 3
- **Archivo original:** `docs/context/presentaciones/Semana_3/Presentacion_Memoria_Capitulo_8.pdf`
- **Páginas:** 12
- **Nota:** Declara `Por: Dr-Ing Ronny García R` en p. 1; año no indicado en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 8.

```bibtex
@misc{curso:memoria_pres,
  author       = {Garc{\'i}a Ram{\'i}rez, Ronny},
  title        = {Sistemas de Memoria: Velocidad, Capacidad y Jerarqu{\'i}a},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Presentaci{\'o}n basada en el Cap{\'i}tulo 8 de Schaum's Outline of Computer Architecture (N. Carter), 12 p{\'a}ginas (Presentacion\_Memoria\_Capitulo\_8.pdf); a{\~n}o no indicado en el documento}
}
```

---

### `curso:cache_pres`
- **Título:** Cachés: Acelerando el Sistema de Memoria
- **Tipo:** Presentación
- **Semana:** 4
- **Archivo original:** `docs/context/presentaciones/Semana_4/Presentacion_Cache.pdf`
- **Páginas:** 15 (p. 6, 12 y 13 gráficas sin texto extraíble)
- **Nota:** Declara `Por: Dr-Ing Ronny García Ramírez` en p. 1; año no indicado en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 9.

```bibtex
@misc{curso:cache_pres,
  author       = {Garc{\'i}a Ram{\'i}rez, Ronny},
  title        = {Cach{\'e}s: Acelerando el Sistema de Memoria},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Presentaci{\'o}n basada en el Cap{\'i}tulo 9 de Schaum's Outline of Computer Architecture (N. Carter), 15 p{\'a}ginas (Presentacion\_Cache.pdf); a{\~n}o no indicado en el documento}
}
```

---

### `curso:memoria_ej`
- **Título:** Problemas de Memoria Básica (con soluciones)
- **Tipo:** Ejercicios
- **Semana:** 4
- **Archivo original:** `docs/context/presentaciones/Semana_4/Problemas_de_Memoria_Básica_consoluciones.pdf`
- **Páginas:** 6
- **Nota:** Autor de la compilación/traducción y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 8 (declarado explícitamente en p. 1).

```bibtex
@misc{curso:memoria_ej,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Problemas de Memoria B{\'a}sica (con soluciones)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; problemas tomados del Cap{\'i}tulo 8 de Computer Architecture de Nicholas Carter, 6 p{\'a}ginas (Problemas\_de\_Memoria\_B{\'a}sica\_consoluciones.pdf)}
}
```

---

### `curso:cache_ej`
- **Título:** Enunciados y Soluciones de los Problemas (Capítulo 9)
- **Tipo:** Ejercicios
- **Semana:** 5
- **Archivo original:** `docs/context/presentaciones/Semana_5/Enunciados_cache_con_solución.pdf`
- **Páginas:** 9 (p. 9 gráfica sin texto extraíble)
- **Nota:** Autor de la traducción/compilación y año no indicados en el documento. En p. 1 dice por errata "Capítulo 8", pero los problemas 9.1–9.16 pertenecen al Capítulo 9.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 9.

```bibtex
@misc{curso:cache_ej,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Enunciados y Soluciones de los Problemas de Cach{\'e} (Cap{\'i}tulo 9)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; problemas 9.1--9.16 tomados de Computer Architecture de Nicholas Carter (cap. 9), 9 p{\'a}ginas (Enunciados\_cache\_con\_soluci{\'o}n.pdf)}
}
```

---

### `curso:mv_lectura`
- **Título:** Capítulo 10: Memoria Virtual (Lectura y Ejemplos)
- **Tipo:** Lectura
- **Semana:** 6
- **Archivo original:** `docs/context/presentaciones/Semana_6/Memoria_Virtual__Lectura_y_Ejemplos.pdf`
- **Páginas:** 19 (p. 7 gráfica sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 10.

```bibtex
@misc{curso:mv_lectura,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Cap{\'i}tulo 10: Memoria Virtual (Lectura y Ejemplos)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; traducci{\'o}n/lectura correspondiente al Cap{\'i}tulo 10 de Schaum's Outline of Computer Architecture (N. Carter), 19 p{\'a}ginas (Memoria\_Virtual\_\_Lectura\_y\_Ejemplos.pdf)}
}
```

---

### `curso:mv_pres`
- **Título:** Memoria Virtual: Almacenamiento y Protección
- **Tipo:** Presentación
- **Semana:** 6
- **Archivo original:** `docs/context/presentaciones/Semana_6/Presentacion_Memoria_Virtual_Capitulo_10.pdf`
- **Páginas:** 15 (p. 4, 9 y 11 gráficas sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 10 (declarado en p. 1).

```bibtex
@misc{curso:mv_pres,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Memoria Virtual: Almacenamiento y Protecci{\'o}n},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; presentaci{\'o}n basada en el Cap{\'i}tulo 10 de Schaum's Outline of Computer Architecture (N. Carter), 15 p{\'a}ginas (Presentacion\_Memoria\_Virtual\_Capitulo\_10.pdf)}
}
```

---

### `curso:mv_ej`
- **Título:** Práctica de Memoria Virtual
- **Tipo:** Ejercicios
- **Semana:** 7
- **Archivo original:** `docs/context/presentaciones/Semana_7/Práctica_memoria_virtual.pdf`
- **Páginas:** 6
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 10 (problemas 10.1–10.15 y preguntas 10.16–10.17).

```bibtex
@misc{curso:mv_ej,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Pr{\'a}ctica de Memoria Virtual},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; 17 preguntas con respuestas basadas en el Cap{\'i}tulo 10 de N. Carter, 6 p{\'a}ginas (Pr{\'a}ctica\_memoria\_virtual.pdf)}
}
```

---

### `curso:ilp_lectura`
- **Título:** Capítulo 7: Paralelismo a nivel de instrucción
- **Tipo:** Lectura
- **Semana:** 8
- **Archivo original:** `docs/context/presentaciones/Semana_8/Paralelismo_instrucciones_lectura.pdf`
- **Páginas:** 22 (p. 15 gráfica sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 7 (también relevante para contraste: Hennessy y Patterson, *Computer Architecture: A Quantitative Approach*, cap. 3).

```bibtex
@misc{curso:ilp_lectura,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Cap{\'i}tulo 7: Paralelismo a nivel de instrucci{\'o}n},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; lectura correspondiente al Cap{\'i}tulo 7 de Schaum's Outline of Computer Architecture (N. Carter), 22 p{\'a}ginas (Paralelismo\_instrucciones\_lectura.pdf)}
}
```

---

### `curso:ilp`
- **Título:** Una Introducción a las Arquitecturas Paralelas (Taxonomía de Flynn y Capítulo 7: ILP)
- **Tipo:** Presentación
- **Semana:** 8
- **Archivo original:** `docs/context/presentaciones/Semana_8/Presentacion_Capitulo7_ILP.pdf`
- **Páginas:** 22 (p. 3, 13, 14 y 21 gráficas sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Taxonomía de Flynn y Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 7 (declarado en p. 1).

```bibtex
@misc{curso:ilp,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Una Introducci{\'o}n a las Arquitecturas Paralelas: Taxonom{\'i}a de {Flynn} y Cap{\'i}tulo 7 ({ILP})},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; presentaci{\'o}n basada en la Taxonom{\'i}a de Flynn y el Cap{\'i}tulo 7 de Schaum's Outline of Computer Architecture (N. Carter), 22 p{\'a}ginas (Presentacion\_Capitulo7\_ILP.pdf)}
}
```

---

### `curso:ilp_ej`
- **Título:** Ejercicios del Capítulo 7: Paralelismo a Nivel de Instrucción
- **Tipo:** Ejercicios
- **Semana:** 10
- **Archivo original:** `docs/context/presentaciones/Semana_10/Ejercicios.pdf`
- **Páginas:** 14 (p. 7, 9 y 14 gráficas sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 7 (ejemplos 1–3 y problemas 7.1–7.19).

```bibtex
@misc{curso:ilp_ej,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Ejercicios de Paralelismo a Nivel de Instrucci{\'o}n (Cap{\'i}tulo 7)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; ejemplos y problemas 7.1--7.19 de Schaum's Outline of Computer Architecture (N. Carter), 14 p{\'a}ginas (Ejercicios.pdf)}
}
```

---

### `curso:io_pres`
- **Título:** Capítulo 11: Sistemas de E/S
- **Tipo:** Presentación
- **Semana:** 11
- **Archivo original:** `docs/context/presentaciones/Semana_11/Capítulo_11_Sistemas_de_E_S_(I_O).pdf`
- **Páginas:** 14 (p. 4 y 14 gráficas sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 11 (declarado en p. 1).

```bibtex
@misc{curso:io_pres,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Cap{\'i}tulo 11: Sistemas de {E/S} ({I/O})},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; presentaci{\'o}n basada en Schaum's Outline of Computer Architecture de N. Carter (cap. 11), 14 p{\'a}ginas}
}
```

---

### `curso:io_ej`
- **Título:** Ejercicios de Práctica — Capítulo 11: Sistemas de E/S
- **Tipo:** Ejercicios
- **Semana:** 11
- **Archivo original:** `docs/context/presentaciones/Semana_11/ejercicios_cap11.pdf`
- **Páginas:** 7 (p. 7 gráfica sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 11.

```bibtex
@misc{curso:io_ej,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Ejercicios de Pr{\'a}ctica — Cap{\'i}tulo 11: Sistemas de {E/S}},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; 12 ejercicios con respuestas basados en el Cap{\'i}tulo 11 de N. Carter, 7 p{\'a}ginas (ejercicios\_cap11.pdf)}
}
```

---

### `curso:mp_lab`
- **Título:** Laboratorio 12: Multiprocesadores
- **Tipo:** Laboratorio
- **Semana:** 12
- **Archivo original:** `docs/context/presentaciones/Semana_12/lab12_multiprocesadores.html`
- **Páginas:** 0 (documento HTML interactivo)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 12 (declarado en el encabezado del laboratorio).

```bibtex
@misc{curso:mp_lab,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Laboratorio 12: Multiprocesadores},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; gu{\'i}a HTML con 9 programas NASM/pthreads y problemas 12.1--12.14 basados en Schaum's Outline of Computer Architecture (cap. 12)}
}
```

---

### `curso:mp_ej`
- **Título:** Ejercicios de Multiprocesadores (Capítulo 12)
- **Tipo:** Ejercicios
- **Semana:** 13
- **Archivo original:** `docs/context/presentaciones/Semana_13/ejercicios_Multiprocesadores.pdf`
- **Páginas:** 9
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 12 (problemas 12.1–12.14).

```bibtex
@misc{curso:mp_ej,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Ejercicios de Multiprocesadores (Cap{\'i}tulo 12)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; problemas 12.1--12.14 de Schaum's Outline of Computer Architecture (N. Carter), 9 p{\'a}ginas (ejercicios\_Multiprocesadores.pdf)}
}
```

---

### `curso:mp_lectura`
- **Título:** Capítulo 12: Multiprocesadores
- **Tipo:** Lectura
- **Semana:** 13
- **Archivo original:** `docs/context/presentaciones/Semana_13/Miltiprocesadores.pdf`
- **Páginas:** 25
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 12 (también complementable con Hennessy y Patterson, cap. 5).

```bibtex
@misc{curso:mp_lectura,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Cap{\'i}tulo 12: Multiprocesadores},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; lectura correspondiente al Cap{\'i}tulo 12 de Schaum's Outline of Computer Architecture (N. Carter), 25 p{\'a}ginas (Miltiprocesadores.pdf)}
}
```

---

### `curso:mp_pres`
- **Título:** Multiprocesadores: Más Allá de un Solo Núcleo
- **Tipo:** Presentación
- **Semana:** 13
- **Archivo original:** `docs/context/presentaciones/Semana_13/Presentacion_Multiprocesadores_Capitulo_12.pdf`
- **Páginas:** 15 (p. 7 y 11 gráficas sin texto extraíble)
- **Nota:** Declara `Por: Ronny García` en p. 1; año no indicado en el documento.
- **Fuente primaria sugerida:** Nicholas P. Carter, *Schaum's Outline of Computer Architecture*, Capítulo 12 (declarado en p. 1; incluye además diapositivas sobre MESIF y MOESI).

```bibtex
@misc{curso:mp_pres,
  author       = {Garc{\'i}a Ram{\'i}rez, Ronny},
  title        = {Multiprocesadores: M{\'a}s All{\'a} de un Solo N{\'u}cleo},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Presentaci{\'o}n basada en el Cap{\'i}tulo 12 de Schaum's Outline of Computer Architecture (N. Carter), con ampliaci{\'o}n a MESIF y MOESI, 15 p{\'a}ginas; a{\~n}o no indicado en el documento}
}
```

---

### `curso:proc_lectura`
- **Título:** Capítulo 2: Gestión de Procesos (Apuntes)
- **Tipo:** Lectura
- **Semana:** 14
- **Archivo original:** `docs/context/presentaciones/Semana_14/apuntes.pdf`
- **Páginas:** 18
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** Libro de Sistemas Operativos de la serie Schaum (*Schaum's Outline of Operating Systems*), Capítulo 2 (como refiere `S15_Practica_Arquitectura_Computadoras.md`, línea 6).

```bibtex
@misc{curso:proc_lectura,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Cap{\'i}tulo 2: Gesti{\'o}n de Procesos (Apuntes)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; lectura basada en el cap. 2 de Sistemas Operativos (serie Schaum), 18 p{\'a}ginas (apuntes.pdf)}
}
```

---

### `curso:proc_pres`
- **Título:** Gestión de Procesos: Un Vistazo al Corazón del Sistema Operativo
- **Tipo:** Presentación
- **Semana:** 14
- **Archivo original:** `docs/context/presentaciones/Semana_14/Gestion_de_Procesos.pdf`
- **Páginas:** 12 (p. 9 gráfica sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** *Schaum's Outline of Operating Systems*, Capítulo 2 (por Fig. 2-1 y contenido idéntico a `apuntes.pdf`).

```bibtex
@misc{curso:proc_pres,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Gesti{\'o}n de Procesos: Un Vistazo al Coraz{\'o}n del Sistema Operativo},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; presentaci{\'o}n basada en el cap. 2 de Sistemas Operativos (serie Schaum), 12 p{\'a}ginas (Gestion\_de\_Procesos.pdf)}
}
```

---

### `curso:proc_ej`
- **Título:** Capítulo 2: Problemas y Respuestas (Gestión de Procesos)
- **Tipo:** Ejercicios
- **Semana:** 14
- **Archivo original:** `docs/context/presentaciones/Semana_14/Problemas.pdf`
- **Páginas:** 11 (p. 11 gráfica sin texto extraíble)
- **Nota:** Autor y año no indicados en el documento.
- **Fuente primaria sugerida:** *Schaum's Outline of Operating Systems*, Capítulo 2 (problemas 2.1–2.24).

```bibtex
@misc{curso:proc_ej,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Cap{\'i}tulo 2: Problemas y Respuestas (Gesti{\'o}n de Procesos)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; problemas 2.1--2.24 de Sistemas Operativos (serie Schaum), 11 p{\'a}ginas (Problemas.pdf)}
}
```

---

### `curso:practica_integral`
- **Título:** Práctica integral: del ISA a los multiprocesadores
- **Tipo:** Ejercicios
- **Semana:** 15
- **Archivo original:** `docs/context/presentaciones/Semana_15/Practica_Arquitectura_Computadoras.html`
- **Páginas:** 0 (documento HTML interactivo, 90 ejercicios)
- **Nota:** Autor y año no indicados en el documento. Declara basarse en las notas de clase (`main`), capítulos 6–12 de Carter (*Schaum's Outline of Computer Architecture*) y capítulo 2 de *Sistemas Operativos* (Schaum).

```bibtex
@misc{curso:practica_integral,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Pr{\'a}ctica integral: del {ISA} a los multiprocesadores (90 ejercicios)},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; gu{\'i}a HTML basada en las notas de clase, caps. 6--12 de Schaum's Outline of Computer Architecture (N. Carter) y cap. 2 de Sistemas Operativos (Schaum)}
}
```

---

## 2. Práctica previa de gem5 (Semana 6)

### `curso:gem5_manual`
- **Título:** Manual de Conceptos Fundamentales de gem5
- **Tipo:** Lectura / Material de apoyo de laboratorio
- **Semana:** 6
- **Archivo original:** `docs/context/presentaciones/Semana_6/Practica_cache_gem5/manual_conceptos_gem5.md`
- **Páginas:** documento Markdown (283 líneas)
- **Nota:** Autor y año no indicados en el documento (solo indica `Curso: Arquitectura de Computadoras`).
- **Fuente primaria sugerida:** N. Binkert et al. (2011), *The gem5 Simulator*, documentación oficial de gem5, y Hennessy & Patterson, *Computer Architecture: A Quantitative Approach* (declarados en §11).

```bibtex
@misc{curso:gem5_manual,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Manual de Conceptos Fundamentales de gem5},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; material de apoyo te{\'o}rico para la pr{\'a}ctica de laboratorio de cach{\'e} (manual\_conceptos\_gem5.md)}
}
```

---

### `curso:gem5_practica`
- **Título:** Práctica de Laboratorio: Arquitectura de Memoria y Caché con gem5
- **Tipo:** Laboratorio
- **Semana:** 6
- **Archivo original:** `docs/context/presentaciones/Semana_6/Practica_cache_gem5/practica_gem5_memoria_cache.md`
- **Páginas:** documento Markdown (390 líneas; acompaña a `matmul.c`)
- **Nota:** Autor y año no indicados en el documento (solo indica `Curso: Arquitectura de Computadoras`).
- **Fuente primaria sugerida:** Documentación oficial de gem5 y Hennessy & Patterson, *Computer Architecture: A Quantitative Approach* (declarados en §12).

```bibtex
@misc{curso:gem5_practica,
  author       = {{Curso EL4314 Arquitectura de Computadores}},
  title        = {Pr{\'a}ctica de Laboratorio: Arquitectura de Memoria y Cach{\'e} con gem5},
  howpublished = {Curso EL4314 Arquitectura de Computadores, Instituto Tecnol{\'o}gico de Costa Rica, II semestre 2026},
  note         = {Autor no indicado en el documento; gu{\'i}a de laboratorio con matmul.c (practica\_gem5\_memoria\_cache.md)}
}
```

---

## 3. Fuente primaria declarada en el programa del curso (`S01_EL4314.md`, p. 7)

Para citar directamente el libro base usado en las semanas 3–13 (cuyos datos bibliográficos completos constan en `S01_EL4314.md`, p. 7):

```bibtex
@book{carter2002schaum,
  author    = {Carter, Nicholas P.},
  title     = {Schaum's Outline of Computer Architecture},
  series    = {Schaum's Outline Series},
  publisher = {McGraw-Hill},
  address   = {New Delhi},
  edition   = {1st},
  year      = {2002},
  isbn      = {0070593728}
}
```
