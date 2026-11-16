#!/usr/bin/env bash
# run_e1.sh - Experimento E1: línea base de un núcleo (TimingSimple, Minor, O3).
#
# Barrido: 3 modelos de CPU × N ∈ {64, 128} = 6 corridas con gemm_scalar.
# Al finalizar extrae results/e1/e1_summary.csv y genera report/figures/e1_*.pdf.
#
# Uso: bash scripts/run_e1.sh
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

ensure_ready

for short_cpu in TimingSimpleCPU MinorCPU O3CPU; do
    cpu_type="$(cpu_model_name "$short_cpu")"
    tag="${short_cpu%CPU}"
    tag="${tag,,}"
    for n in 64 128; do
        out_dir="$ROOT_DIR/results/e1/${tag}_n${n}"
        launch_sim "$out_dir" \
            --cpu-type="$cpu_type" \
            -n 1 \
            "${BASE_CLOCK_FLAGS[@]}" \
            "${BASE_CACHE_FLAGS[@]}" \
            -c "$ROOT_DIR/bin/gemm_scalar" \
            -o "$n"
    done
done

wait_all
python3 "$ROOT_DIR/scripts/parse_stats.py" --exp e1
python3 "$ROOT_DIR/scripts/plot_results.py" --exp e1
python3 "$ROOT_DIR/scripts/make_tables.py" --exp e1
