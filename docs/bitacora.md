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
