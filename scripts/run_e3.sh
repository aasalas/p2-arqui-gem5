#!/usr/bin/env bash
# run_e3.sh - Experimento E3: escalar frente a SVE con VL ∈ {128, 256, 512, 1024}.
#
# Barrido: (escalar + 4 longitudes vectoriales SVE) × N ∈ {64, 128} = 10 corridas
# sobre 1 núcleo O3CPU base.
#
# Uso: bash scripts/run_e3.sh
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

ensure_ready
CPU_O3="$(cpu_model_name O3CPU)"

for n in 64 128; do
    # Referencia escalar (VL = 0)
    launch_sim "$ROOT_DIR/results/e3/scalar_n${n}" \
        --cpu-type="$CPU_O3" \
        -n 1 \
        "${BASE_CLOCK_FLAGS[@]}" \
        "${BASE_CACHE_FLAGS[@]}" \
        -c "$ROOT_DIR/bin/gemm_scalar" \
        -o "$n"

    # Barrido vectorial SVE (ACLE agnóstico al VL)
    for vl in 128 256 512 1024; do
        out_dir="$ROOT_DIR/results/e3/sve_vl${vl}_n${n}"
        launch_sim "$out_dir" \
            --cpu-type="$CPU_O3" \
            -n 1 \
            "${BASE_CLOCK_FLAGS[@]}" \
            "${BASE_CACHE_FLAGS[@]}" \
            --param "$(sve_param "$vl")" \
            -c "$ROOT_DIR/bin/gemm_sve" \
            -o "$n"
    done
done

wait_all
python3 "$ROOT_DIR/scripts/parse_stats.py" --exp e3
python3 "$ROOT_DIR/scripts/plot_results.py" --exp e3
python3 "$ROOT_DIR/scripts/make_tables.py" --exp e3
