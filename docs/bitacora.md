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
  `docs/plan_borrador_gemini.md`. Se comprobaron 14 de sus citas: 13 bien.
- Claude auditó el borrador (`docs/auditoria_plan.md`) y escribió
  `docs/plan.md`, que es el plan vigente.
- **Entorno decidido:** GitHub Codespaces con la imagen
  `ghcr.io/gem5/devcontainer:v26-0`, que ya trae gem5 compilado (build `ALL`)
  y el compilador cruzado AArch64. La laptop principal no puede compilar gem5
  (7.4 GB de RAM).
- **Sin verificar todavía:** nada de gem5 se ha ejecutado. La lista V1–V9 de
  `docs/plan.md` es lo primero que se hace en el Codespace. Lo más incierto
  es cómo se elige el protocolo Ruby en el binario `ALL` (V7).
