# Entregables de Aprendizaje Continuo (`AC1`–`AC4`, 30 % de la nota)

Esta carpeta contiene los documentos individuales exigidos por las secciones 5, 6 y 7 de [`docs/enunciado.md`](../enunciado.md) para evaluar el atributo de acreditación de **Aprendizaje Continuo** (7.5 % cada objetivo: `AC1`, `AC2`, `AC3` y `AC4`).

## Archivos en esta carpeta

| Archivo | Objetivo cubierto | Estado | Descripción |
| :--- | :---: | :---: | :--- |
| [`ac1_ac2_aaron_salas.tex`](ac1_ac2_aaron_salas.tex) / [`ac1_ac2_aaron_salas.pdf`](ac1_ac2_aaron_salas.pdf) | **AC1 + AC2** (15 %) | **Listo (2 páginas)** | Diagnóstico inicial de 12 competencias (escala 0–3 con evidencia verificable), priorización de 3 brechas (`B1` ARM SVE ACLE, `B2` ROI `m5ops` y `pthreads` estático en `gem5` SE, `B3` coherencia Ruby `MESI` vs. `MOESI` y *false sharing*) y ficha de vigilancia tecnológica (Arm SVE2/SME, RISC-V RVV 1.0, coherencia por directorio MOESI/AMBA CHI + recursos primarios). |
| [`ac1_ac2_jesus_solis.tex`](ac1_ac2_jesus_solis.tex) / [`ac1_ac2_jesus_solis.pdf`](ac1_ac2_jesus_solis.pdf) | **AC1 + AC2** (15 %) | **Listo (2 páginas)** | Diagnóstico inicial de 12 competencias de Jesús Solís (Rol C: coherencia Ruby E5 y verificación reproducible), priorización de 3 brechas (`B1` Ruby `MESI`/`MOESI` y *false sharing*, `B2` `gem5` SE en Docker y desensamblado AArch64, `B3` SVE ACLE y límites de memoria) y ficha de vigilancia tecnológica (coherencia por directorio/CHI/CXL.cache, SVE/SME vs. RVV 1.0 y build unificado `ALL` de `gem5`). |
| [`bitacora_ac3_aaron_salas.tex`](bitacora_ac3_aaron_salas.tex) / [`bitacora_ac3_aaron_salas.pdf`](bitacora_ac3_aaron_salas.pdf) / [`bitacora_ac3_aaron_salas.md`](bitacora_ac3_aaron_salas.md) | **AC3** (7.5 %) | **En curso (1 página)** | Bitácora semanal individual de Aarón Salas con 4 estrategias de aprendizaje distintas (`[E1]` especificaciones, `[E2]` prototipado/microbenchmarking, `[E3]` IA generativa auditada, `[E4]` automatización de regresión), entradas verificadas con commits reales de la Semana 1 y programación de las Semanas 2–4. |
| [`bitacora_ac3_jesus_solis.tex`](bitacora_ac3_jesus_solis.tex) / [`bitacora_ac3_jesus_solis.pdf`](bitacora_ac3_jesus_solis.pdf) / [`bitacora_ac3_jesus_solis.md`](bitacora_ac3_jesus_solis.md) | **AC3** (7.5 %) | **En curso (1 página)** | Bitácora semanal individual de Jesús Solís con 4 estrategias (`[E1]`–`[E4]`), entradas verificadas del 16-11 y 19-11 (entorno Docker+`gem5`, auditoría `parse_stats.py`/`make disasm` y verificación independiente de E5/E6 con captura de consola) y programación hasta el 29-11. |
| [`plantilla_ac1_ac4_equipo.tex`](plantilla_ac1_ac4_equipo.tex) / [`plantilla_ac1_ac4_equipo.pdf`](plantilla_ac1_ac4_equipo.pdf) | **AC4** (7.5 %) + Plantilla para Franco y Jesús | **Plantilla lista (1 página)** |Estructura lista para la reflexión crítica final de 1 página bajo el ciclo reflexivo de Gibbs (contraste de matriz inicial vs. final, evaluación crítica de estrategias con evidencia de la bitácora y síntesis de 40 s para el video), reutilizable por **Franco Román Vargas** y **Jesús Solís**. |

## Cómo compilar los documentos PDF

Desde esta carpeta (`docs/aprendizaje_continuo/`):

```bash
pdflatex -interaction=nonstopmode ac1_ac2_aaron_salas.tex
pdflatex -interaction=nonstopmode bitacora_ac3_aaron_salas.tex
pdflatex -interaction=nonstopmode plantilla_ac1_ac4_equipo.tex
```
