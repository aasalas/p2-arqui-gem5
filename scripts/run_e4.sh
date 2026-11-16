#!/usr/bin/env bash
# run_e4.sh - Experimento E4: escalamiento multiprocesador (1, 2, 4, 8 núcleos).
#
# Barrido: cores ∈ {1, 2, 4, 8} × N ∈ {64, 128} = 8 corridas.
# Cada núcleo es un O3CPU de ancho W = 2 con jerarquía clásica de cachés,
# ejecutando gemm_omp con número de hilos igual al número de núcleos.
#
# Uso: bash scripts/run_e4.sh
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

ensure_ready
CPU_O3="$(cpu_model_name O3CPU)"

for n in 64 128; do
    for cores in 1 2 4 8; do
        out_dir="$ROOT_DIR/results/e4/c${cores}_n${n}"
        launch_sim "$out_dir" \
            --cpu-type="$CPU_O3" \
            -n "$cores" \
            "${BASE_CLOCK_FLAGS[@]}" \
            "${BASE_CACHE_FLAGS[@]}" \
            --param "$(o3_params 2 192)" \
            -c "$ROOT_DIR/bin/gemm_omp" \
            -o "$n $cores"
    done
done

wait_all
python3 "$ROOT_DIR/scripts/parse_stats.py" --exp e4
python3 "$ROOT_DIR/scripts/plot_results.py" --exp e4
python3 "$ROOT_DIR/scripts/make_tables.py" --exp e4
