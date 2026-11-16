# CLAUDE.md

Guía para los LLM (Claude, Gemini) que trabajen en este repositorio.

## Qué es

Proyecto 2 de Arquitectura de Computadores (EL4314, II-2026): evaluar en
gem5 (modo SE, ARMv8 + SVE) arquitecturas paralelas para la multiplicación
de matrices GEMM y recomendar un diseño con costo ≤ 32. Entrega: lunes
30-11-2026. Grupo: Aarón Salas, Franco Román y Jesús Avendaño.

## Qué leer antes de trabajar

1. `docs/enunciado.md`: el enunciado completo (experimentos E1–E6,
   entregables y rúbrica). Es la fuente de verdad de los requisitos.
2. `docs/plan.md`: el plan auditado, con decisiones y su justificación.
3. `docs/bitacora.md`: qué se hizo, qué falló y qué quedó pendiente.
4. `docs/context/md/`: el material del curso transcrito a Markdown (una
   sección `## Página N` por diapositiva). Los originales están en
   `docs/context/presentaciones/`.

## Estructura

```
src/       benchmarks en C: gemm_scalar, gemm_sve, gemm_omp, false_sharing
configs/   scripts de configuración de gem5
scripts/   run_e1.sh … run_e6.sh, parse_stats.py, gráficos
results/   una carpeta por corrida (stats.txt, config.ini) y los CSV
report/    informe IEEE (LaTeX) y figuras
tools/     utilidades que no son parte de los experimentos
docs/      enunciado, plan, bitácora, contexto del curso y referencias
```

## Reglas

- **Git:** nunca se hace commit directo en `main` ni en `develop`. Cada
  tarea va en una rama propia desde `develop` (`feat/`, `fix/`, `docs/`,
  `chore/`, `refactor/`), con commits atómicos en Conventional Commits en
  inglés (`tipo(alcance): descripción`), y se integra con
  `git merge --no-ff`. Después la rama se borra.
- **Reproducibilidad (5 % de la nota):** un comando por experimento debe
  regenerar sus CSV y gráficos. Nada de pasos manuales sin documentar.
- **Región de interés:** toda métrica se toma entre `m5_reset_stats()` y
  `m5_dump_stats()`. Las métricas que incluyen la inicialización son un
  error grave según la rúbrica.
- **Verificación:** todo resultado obtenido con ayuda de IA se confirma con
  una simulación propia y se declara en la bitácora de aprendizaje.
- **Nombres de gem5:** las rutas de `se.py`, los nombres de CPU y los
  parámetros (por ejemplo `sve_vl_se`) cambian entre versiones. Se
  comprueban contra la versión instalada, anotada en el README.
- **Idioma:** documentación en español; código, identificadores y commits
  en inglés.
- Cada vista previa que se genere (`*_preview.png`) se abre de inmediato en
  el visor de Windows.
