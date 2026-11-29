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

## Estado

Experimentos E1–E6 completos (81 corridas en `results/`, figuras y tablas en
`report/`), informe IEEE en
[report/informe_p2_gem5.pdf](report/informe_p2_gem5.pdf), entregables AC1–AC4
en [docs/aprendizaje_continuo/](docs/aprendizaje_continuo/README.md), paquete
listo para entrega en [entrega_tec_digital/](entrega_tec_digital/README.md) y
video de conclusiones (14:10, no listado) en
[https://youtu.be/jFtooI5ZvZs](https://youtu.be/jFtooI5ZvZs). Recomendación:
8 núcleos, `W = 2`, VL de 256 bits (costo 24).

## Integrantes

| Nombre | GitHub |
|---|---|
| Aarón Salas | `aasalas` |
| Franco Román Vargas | `francorv961` |
| Jesús Solís | `JesusSolis-LN` |

## Por dónde empezar

| Documento | Para qué |
|---|---|
| [docs/enunciado.md](docs/enunciado.md) | Requisitos, experimentos E1–E6, entregables y rúbrica |
| [docs/plan.md](docs/plan.md) | Plan vigente: decisiones, corridas, cronograma y riesgos |
| [docs/bitacora.md](docs/bitacora.md) | Qué se hizo, qué falló y qué falta |
| [docs/archivo/](docs/archivo/README.md) | Borrador del plan y su auditoría (evidencia del uso de IA) |
| [docs/context/mapa_contexto.md](docs/context/mapa_contexto.md) | Qué material del curso citar en cada experimento |
| [docs/references/referencias_curso.md](docs/references/referencias_curso.md) | Entradas BibTeX del material del curso |
| [docs/aprendizaje_continuo/README.md](docs/aprendizaje_continuo/README.md) | Entregables individuales AC1–AC4 (30 % de la nota) y plantillas del equipo |
| [report/src/main.tex](report/src/main.tex) | Informe técnico grupal en formato IEEE (`IEEEtran`) y base `references.bib` |
| [CLAUDE.md](CLAUDE.md) | Reglas para los LLM que trabajen en el repo |

## Entorno

No hay que compilar gem5. El repo trae un `.devcontainer` con la imagen
oficial `ghcr.io/gem5/devcontainer:v26-0`, que incluye el simulador
(`/usr/local/bin/gem5`, build `ALL`) y el compilador cruzado
`aarch64-linux-gnu-gcc`.

1. En GitHub: **Code → Codespaces → Create codespace on develop**, con una
   máquina de 4 núcleos y 16 GB.
2. Al crearse corre `scripts/setup_env.sh`, que clona las fuentes de gem5 en
   `gem5/` (solo para `configs/` y `util/m5`), compila `libm5.a` e instala
   `matplotlib`.
3. Versión comprobada: la imagen `v26-0` trae **gem5 24.1.0.1** (no la 26);
   `setup_env.sh` la lee del encabezado de arranque, porque gem5 no tiene
   `--version`, y clona la etiqueta `v24.1.0.1`.

Particularidades de gem5 24.1 que el repo ya resuelve (detalle en
[docs/bitacora.md](docs/bitacora.md)): `src/common.h` evita la llamada
`clone3`, que gem5 no implementa; `configs/se_ruby.py` elige el protocolo
Ruby en el binario `ALL`; `wbWidth` queda en su valor por defecto; y
`MOESI_CMP_directory` no se corre con GEMM `N = 128`.

La cuota gratuita es de 120 core-horas al mes por cuenta (180 con el Student
Pack). Borrar el Codespace al terminar: detenido también consume
almacenamiento.

También funciona en cualquier máquina con Docker y la extensión Dev
Containers de VS Code.

## Estructura

```
src/       benchmarks en C (gemm_scalar, gemm_sve, gemm_omp, false_sharing)
configs/   configuración de gem5
scripts/   setup_env.sh, run_e1.sh … run_e6.sh, parse_stats.py, gráficos y tablas
results/   una carpeta por corrida (stats.txt, config.ini) y los CSV
report/    informe IEEE (LaTeX) y figuras
tools/     utilidades ajenas a los experimentos (transcripción con Docling)
docs/      enunciado, plan, bitácora, contexto del curso, referencias,
           aprendizaje continuo (AC1–AC4) y archivo de borradores
```

## Reproducción de experimentos

Dentro del Codespace (o contenedor `ghcr.io/gem5/devcontainer:v26-0`):

```bash
# 1. Preparar fuentes de gem5 y libm5.a (idempotente) y compilar binarios AArch64
bash scripts/setup_env.sh
make check && make all

# 2. Ejecutar cada experimento (un comando regenera corridas, CSV, figuras y tablas)
bash scripts/run_e1.sh   # E1: TimingSimple, Minor, O3 (N = 64, 128)
bash scripts/run_e2.sh   # E2: ancho superescalar W ∈ {1,2,4,8} × ROB ∈ {32,64,192}
bash scripts/run_e3.sh   # E3: escalar vs. SVE con VL ∈ {128,256,512,1024}
bash scripts/run_e4.sh   # E4: multiprocesador 1, 2, 4, 8 núcleos
bash scripts/run_e5.sh   # E5: coherencia Ruby (MESI vs. MOESI, false sharing y GEMM)
bash scripts/run_e6.sh   # E6: candidatas C1..C10 con costo ≤ 32 y frontera de Pareto
```

## Flujo de trabajo con git

- `main` guarda las versiones entregables; `develop` es la rama de integración.
- Cada tarea nace en su propia rama desde `develop`: `feat/`, `fix/`,
  `docs/`, `chore/` o `refactor/`.
- Commits atómicos con Conventional Commits en inglés:
  `tipo(alcance): descripción corta`.
- La rama se integra a `develop` con un merge commit (`--no-ff`) y se borra.
