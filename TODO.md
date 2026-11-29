# Pendientes del Proyecto 2

Entrega: lunes 30-11-2026. Estado al 16-11-2026: E1–E6 simulados (81
corridas) e informe con resultados listo; falta el video. Detalle en
`docs/bitacora.md` y `docs/plan.md`.

## 1. Desbloquear el entorno

- [x] Dar a `gh` el permiso de Codespaces: `gh auth refresh -h github.com -s codespace` (Aarón, en el navegador)
- [x] Crear el Codespace en `develop` (4 núcleos, 16 GB) y correr `bash scripts/setup_env.sh`
- [x] Anotar en el README la versión que imprime `gem5 --version`

## 2. Verificaciones previas (V1–V9 de `docs/plan.md`)

- [x] V1 Nombres de CPU con `--list-cpu-types`
- [x] V2 "Hola mundo" AArch64 en modo SE
- [x] V3 `libm5.a` compila y `stats.txt` tiene dos bloques (ROI limpia)
- [x] V4 `sve_vl_se` llega al programa (`svcntb() * 8` con 1, 2, 4, 8)
- [x] V5 Anchos y ROB aplicados (leer `config.ini`)
- [x] V6 `gemm_omp` con 2 y 8 núcleos, N = 16, verifica bien en gem5
- [x] V7 Cómo se elige el protocolo Ruby en el binario `ALL`
- [x] V8 Nombres de estadísticas de E2 y E5 en un `stats.txt` real; ajustar `scripts/parse_stats.py` si cambian
- [x] V9 Tiempo y memoria de la corrida más cara (GEMM N = 128, 8 núcleos O3 con Ruby)
- [x] Confirmar en el desensamblado (`make disasm`) que `gemm_scalar` no usa SIMD y `gemm_sve` usa `whilelo`, `ld1w`, `fmla`

## 3. Decisión pendiente

- [x] E6: ¿Ruby con el protocolo ganador de E5 (como dice `docs/plan.md`) o caché clásica (como hace hoy `scripts/run_e6.sh`)? Si se cambia el script, actualizar la sección E6 del informe

## 4. Corridas (81 en total; una por comando)

- [x] `bash scripts/run_e1.sh` (6 corridas)
- [x] `bash scripts/run_e2.sh` (24)
- [x] `bash scripts/run_e3.sh` (10)
- [x] `bash scripts/run_e4.sh` (8)
- [x] `bash scripts/run_e5.sh` (21; se omiten 3 corridas MOESI N=128 por assert en gem5 24.1)
- [x] `bash scripts/run_e6.sh` (12)
- [x] Revisar que ningún `sim.log` tenga errores y que `parse_stats.py` no avise de bloques faltantes
- [x] Repetir corridas dudosas y **congelar los datos** (verificadas E5 y E6 en contenedor local con coincidencia ≤ 0.45 %)
- [x] Versionar `results/` (stats.txt, config.ini, CSV), `report/figures/` y `report/tables/`
- [x] Borrar el Codespace al terminar (detenido también gasta cuota)

## 5. Informe (`report/src/main.tex`)

- [x] Por cada experimento, escribir si su hipótesis (H1–H7) se cumplió, con los números de su tabla
- [x] E6: recomendación final con el criterio del informe, frontera de Pareto y sensibilidad (presupuesto 16 y N = 256)
- [x] Reescribir el resumen y las conclusiones con los resultados
- [x] Compilar (`pdflatex`, `bibtex`, `pdflatex` ×2): 0 errores, 0 citas indefinidas, 0 `Overfull`, ≤ 8 páginas
- [x] Copiar a `report/informe_p2_gem5.pdf`
- [x] Insertar el enlace del video (`https://youtu.be/jFtooI5ZvZs`)

## 6. Video (12–15 min, YouTube no listado)

- [x] Decidir quién es A, B y C (`Aarón`: intro y E1–E2; `Franco`: E3–E4 y E6; `Jesús`: E5 y conclusiones)
- [x] Guion con tiempos por bloque (`report/guion_video_p2_gem5.md` y `report/presentacion_p2_gem5.pptx`)
- [x] Grabación con los tres, edición en 1080p (`14:10`) y subida en modo no listado (`https://youtu.be/jFtooI5ZvZs`)
- [x] Probar el enlace sin sesión autenticada y dejarlo listo para entrega en la plataforma

## 7. Aprendizaje continuo (individual)

- [x] Aarón: anotar las horas de la fila del 16-11 en la AC3 (`docs/aprendizaje_continuo/bitacora_ac3_aaron_salas.tex` y `.md`) y recompilar
- [x] Entradas de AC3 de las semanas 2–4, con commits como evidencia
- [x] Reflexión AC4 de 1 página por persona (`ac4_reflexion_aaron_salas.pdf`, `ac4_reflexion_franco_roman.pdf`, `ac4_reflexion_jesus_solis.pdf`)
- [x] Franco y Jesús: AC1–AC4 propios (`docs/aprendizaje_continuo/`)

## 8. Cierre

- [x] Prueba de reproducción desde un clon limpio (`/tmp/p2_clean_clone`: `make check`, `parse_stats.py --all`, `make_tables.py --all`, `plot_results.py --all`)
- [x] Merge de `develop` a `main`
- [ ] Coevaluación (lunes 30-11; guía equitativa lista en `docs/aprendizaje_continuo/coevaluacion_equipo.md`)
