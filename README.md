# p2-arqui-gem5 — Arquitecturas paralelas para GEMM en gem5

Proyecto 2 de Arquitectura de Computadores (EL4314), II semestre 2026.
Entrega: lunes 30-11-2026.

El grupo actúa como equipo de arquitectura de un procesador para inferencia
en el borde. Con gem5 (modo SE, ARMv8 + SVE) se evalúan núcleos
superescalares, extensiones vectoriales, multiprocesadores y protocolos de
coherencia sobre la multiplicación de matrices densas `C = A × B` (GEMM), y
se recomienda un diseño bajo un presupuesto de 32 unidades de costo:

```
Costo = N_núcleos × (W_issue / 2 + VL / 128)
```

El enunciado completo está en [docs/enunciado.md](docs/enunciado.md).

## Integrantes

- Aarón Salas
- Franco Román
- Jesús Avendaño

## Flujo de trabajo con git

- `main` guarda las versiones entregables; `develop` es la rama de integración.
- Cada tarea nace en su propia rama desde `develop`: `feat/`, `fix/`,
  `docs/`, `chore/` o `refactor/`.
- Commits atómicos con Conventional Commits en inglés:
  `tipo(alcance): descripción corta`.
- La rama se integra a `develop` con un merge commit (`--no-ff`) y se borra.
