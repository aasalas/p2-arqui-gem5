# Entregables de Aprendizaje Continuo (`AC1`–`AC4`, 30 % de la nota) y Coevaluación

Esta carpeta contiene los documentos individuales completos exigidos por las secciones 5, 6 y 7 de [`docs/enunciado.md`](../enunciado.md) para los tres integrantes del grupo (**7.5 % cada objetivo: `AC1`, `AC2`, `AC3` y `AC4`**), todos con el mismo formato visual y verificados sin errores ni cajas desbordadas.

## 1. Documentos listos por integrante

| Integrante | AC1 + AC2 (Plan y Vigilancia, 2 págs.) | AC3 (Bitácora Semanal, 1 pág. horiz.) | AC4 (Reflexión Crítica, 1 pág.) |
| :--- | :--- | :--- | :--- |
| **Aarón Salas** (`2022437501`) | [`ac1_ac2_aaron_salas.pdf`](ac1_ac2_aaron_salas.pdf) ([`.tex`](ac1_ac2_aaron_salas.tex)) | [`bitacora_ac3_aaron_salas.pdf`](bitacora_ac3_aaron_salas.pdf) ([`.tex`](bitacora_ac3_aaron_salas.tex), [`.md`](bitacora_ac3_aaron_salas.md)) | [`ac4_reflexion_aaron_salas.pdf`](ac4_reflexion_aaron_salas.pdf) ([`.tex`](ac4_reflexion_aaron_salas.tex)) |
| **Franco Román Vargas** (`francorv961`) | [`ac1_ac2_franco_roman.pdf`](ac1_ac2_franco_roman.pdf) ([`.tex`](ac1_ac2_franco_roman.tex)) | [`bitacora_ac3_franco_roman.pdf`](bitacora_ac3_franco_roman.pdf) ([`.tex`](bitacora_ac3_franco_roman.tex), [`.md`](bitacora_ac3_franco_roman.md)) | [`ac4_reflexion_franco_roman.pdf`](ac4_reflexion_franco_roman.pdf) ([`.tex`](ac4_reflexion_franco_roman.tex)) |
| **Jesús Solís** (`2022201966`) | [`ac1_ac2_jesus_solis.pdf`](ac1_ac2_jesus_solis.pdf) ([`.tex`](ac1_ac2_jesus_solis.tex)) | [`bitacora_ac3_jesus_solis.pdf`](bitacora_ac3_jesus_solis.pdf) ([`.tex`](bitacora_ac3_jesus_solis.tex), [`.md`](bitacora_ac3_jesus_solis.md)) | [`ac4_reflexion_jesus_solis.pdf`](ac4_reflexion_jesus_solis.pdf) ([`.tex`](ac4_reflexion_jesus_solis.tex)) |

- **Plantilla base reutilizada:** [`plantilla_ac1_ac4_equipo.tex`](plantilla_ac1_ac4_equipo.tex) / [`plantilla_ac1_ac4_equipo.pdf`](plantilla_ac1_ac4_equipo.pdf)
- **Guía de Coevaluación Equitativa (100 % igual para los 3):** [`coevaluacion_equipo.md`](coevaluacion_equipo.md)

## 2. Cómo recompilar todos los PDF

Desde esta carpeta (`docs/aprendizaje_continuo/`):

```bash
for f in \
    ac1_ac2_aaron_salas bitacora_ac3_aaron_salas ac4_reflexion_aaron_salas \
    ac1_ac2_franco_roman bitacora_ac3_franco_roman ac4_reflexion_franco_roman \
    ac1_ac2_jesus_solis bitacora_ac3_jesus_solis ac4_reflexion_jesus_solis; do
    pdflatex -interaction=nonstopmode "$f.tex"
    pdflatex -interaction=nonstopmode "$f.tex"
done
rm -f *.aux *.log *.out
```
