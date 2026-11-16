#!/usr/bin/env bash
# run_e2.sh - Experimento E2: exploración superescalar en O3CPU (ancho W × ROB).
#
# Barrido: W ∈ {1, 2, 4, 8} × ROB ∈ {32, 64, 192} × N ∈ {64, 128} = 24 corridas.
# Los 8 anchos de etapa de O3CPU se escalan juntos a W.
#
# Uso: bash scripts/run_e2.sh
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

ensure_ready
CPU_O3="$(cpu_model_name O3CPU)"

for n in 64 128; do
    for w in 1 2 4 8; do
        for rob in 32 64 192; do
            out_dir="$ROOT_DIR/results/e2/w${w}_rob${rob}_n${n}"
            launch_sim "$out_dir" \
                --cpu-type="$CPU_O3" \
                -n 1 \
                "${BASE_CLOCK_FLAGS[@]}" \
                "${BASE_CACHE_FLAGS[@]}" \
                --param "$(o3_params "$w" "$rob")" \
                -c "$ROOT_DIR/bin/gemm_scalar" \
                -o "$n"
        done
    done
done

wait_all
python3 "$ROOT_DIR/scripts/parse_stats.py" --exp e2
python3 "$ROOT_DIR/scripts/plot_results.py" --exp e2
python3 "$ROOT_DIR/scripts/make_tables.py" --exp e2
