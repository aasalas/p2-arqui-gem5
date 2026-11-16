# Plan de Trabajo Individual — Jesús Solís (`JesusSolis-LN`)

- **Estudiante:** Jesús Solís (Carné: `2022201966`)
- **Correo institucional:** `emavendano@estudiantec.cr`
- **GitHub:** `JesusSolis-LN` (`emanuelsolis487@gmail.com`)
- **Rama de trabajo:** `desarrollo-jesus` (creada a partir de `develop` para avanzar de forma incremental sin modificar la versión base de Aarón hasta la integración final)
- **Rol asignado en el equipo:** **Rol C — Experimento E5 (coherencia Ruby `MESI_Two_Level` vs. `MOESI_CMP_directory` y *false sharing*)**, verificación independiente en contenedor Docker/`gem5`, cierre de reproducibilidad y entregables individuales **AC1–AC4**.

---

## 1. Trabajo ya completado hoy (16-11-2026)

1. **Configuración del entorno local reproducible (`Docker` + `gem5 24.1.0.1`):**
   - Descarga de la imagen oficial `ghcr.io/gem5/devcontainer:v26-0`, ejecución de `scripts/setup_env.sh` (`gem5/` en etiqueta `v24.1.0.1` y compilación de `libm5.a`).
   - Validación de compilación nativa (`make check`), compilación cruzada estática AArch64 (`make all`), desensamblado (`make disasm`) y simulaciones de humo de los binarios (`gemm_scalar`, `gemm_sve`, `gemm_omp_sve` y `false_sharing` con Ruby `MESI_Two_Level`).
2. **Correcciones de reproducibilidad y documentación (`fix/csv-lf-and-disasm`, `fix/ac4-template-lqfull`):**
   - `scripts/parse_stats.py`: uso explícito de `lineterminator="\n"` en `csv.DictWriter` para evitar falsos cambios `CRLF` al regenerar los CSV en Linux.
   - `TODO.md`: alineación del conteo real de simulaciones (`81` corridas totales; `21` en `run_e5.sh`).
   - `docs/verificacion_desensamblado.md`: registro de verificación del desensamblado (`bin/gemm_scalar.s` vs. `bin/gemm_sve.s`) dentro de la Región de Interés (ROI).
   - `docs/aprendizaje_continuo/plantilla_ac1_ac4_equipo.tex`: corrección del cuello de botella reportado en E2 (`ROBFull/IQFull` $\to$ `ROBFull/LQFull`).
3. **Entregables iniciales personales (`docs/ac1-ac2-jesus`, `fix/jesus-email-report`):**
   - `docs/aprendizaje_continuo/ac1_ac2_jesus_solis.tex` y `.pdf` (2 páginas): matriz de 12 competencias (`0–3`), 3 brechas priorizadas (`B1` Ruby/coherencia, `B2` `gem5` SE + ROI + desensamblado, `B3` SVE ACLE y límites `MSHR`/`LQ`), ficha de vigilancia tecnológica (3 tecnologías emergentes con fuentes) y 2 recursos primarios.
   - `report/src/main.tex` y `report/informe_p2_gem5.pdf`: actualización del correo institucional (`emavendano@estudiantec.cr`) compilando en 6 páginas sin advertencias.

---

## 2. Plan de trabajo pendiente (17-11 al 30-11-2026)

Todas las tareas se trabajan creando subramas desde `desarrollo-jesus` e integrando con `git merge --no-ff` en las fechas reales de ejecución.

| Ventana | Rama sugerida | Qué voy a trabajar | Entregable / Evidencia verificable |
| :--- | :--- | :--- | :--- |
| **17–19 nov** *(Sem. 1–2)* | `docs/ac3-jesus-sem1` | Reproducir localmente en Docker+`gem5` las corridas clave de **E5** (`false_sharing` `nopad`/`pad` $\times$ 2, 4, 8 núcleos con `MESI_Two_Level` y `MOESI_CMP_directory`, y `gemm_omp` $N=64$) más una muestra de **E6** (`C3`, `C9`), verificando métricas de Ruby (`Inv`, `Fwd_GETX`, `Use_Timeout`, latencia media) en `stats.txt`. Iniciar bitácora individual **AC3** con entradas reales de la semana. | `docs/aprendizaje_continuo/bitacora_ac3_jesus_solis.md`, `.tex` y `.pdf` + registro de verificación de E5. |
| **20–23 nov** *(Sem. 2–3)* | `docs/video-script` | Redactar el guion cronometrado del video grupal (12–15 min) y preparar el material visual legible de mis bloques:<br>- **E5 (2:00):** `MESI_Two_Level` vs. `MOESI_CMP_directory`, impacto de `nopad` vs. `pad`, mensajes, latencia y efecto `Use_Timeout`.<br>- **Aprendizaje continuo (0:40):** síntesis de cierre de brechas `B1–B3`.<br>- **Conclusiones y recomendación final C9/C3 (1:00).** | `docs/guion_video.md` alineado con `report/tables/e5.tex`, `e6.tex` y `report/figures/`. |
| **24–27 nov** *(Sem. 3–4)* | `docs/ac3-jesus-sem2` | Segunda actualización semanal real de **AC3** documentando el análisis de E5/E6, las estrategias empleadas ($\ge 3$ tipos distintos: literatura primaria, experimentación diferencial en Docker+`gem5`, automatización e IA auditada empíricamente) y la evidencia de commits propios. | Actualización de `bitacora_ac3_jesus_solis.*` y compilación PDF sin desbordes. |
| **28 nov** *(Sábado)* | `docs/ac4-jesus` | **Grabación del video** con Aarón y Franco (cámara, audio claro y gráficos legibles en pantalla) y redacción de la **Reflexión Crítica Individual (AC4)** de 1 página bajo el ciclo reflexivo de Gibbs (contraste matriz inicial vs. final y mejoras transferibles). | `docs/aprendizaje_continuo/ac4_reflexion_jesus_solis.tex` y `.pdf` (1 pág.) + grabación completada. |
| **29 nov** *(Domingo)* | `chore/release-final` | Subir el video a YouTube como **no listado** (subtítulos revisados y enlace probado desde otra cuenta), insertar la URL en `report/src/main.tex`, recompilar `report/informe_p2_gem5.pdf`, probar reproducción desde un clon limpio (`make check`, `parse_stats.py --all`, `plot_results.py --all`, `make_tables.py --all`) e integrar `desarrollo-jesus` $\to$ `develop` $\to$ `main`. | `report/informe_p2_gem5.pdf` final con enlace del video, prueba limpia verificada y rama `main` actualizada. |
| **30 nov** *(Lunes)* | — | Entrega final en plataforma, formulario individual de **coevaluación** y seguimiento durante 3 días para responder preguntas escritas en YouTube o en la plataforma del curso. | Entrega y coevaluación completadas. |

---

## 3. Comandos rápidos de verificación local

```bash
# Compilar y validar benchmarks en nativo y AArch64
make check && make all && make disasm

# Regenerar CSV, figuras y tablas LaTeX sin modificar stats.txt existentes
python3 scripts/parse_stats.py --all
python3 scripts/make_tables.py --all
python3 scripts/plot_results.py --all

# Re-simular una corrida específica de E5 (borrando antes su carpeta en results/e5/ o apuntando a /tmp)
MAX_JOBS=2 bash scripts/run_e5.sh
```
