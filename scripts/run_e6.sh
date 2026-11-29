#!/usr/bin/env bash
# run_e6.sh - Experimento E6: exploración de diseño bajo restricción de costo ≤ 32.
#
# Evalúa las 10 arquitecturas candidatas C1..C10 de docs/plan.md (§6, Tabla E6)
# sobre GEMM con N = 128 usando gemm_omp_sve (multihilo + SVE), y verifica que
# ninguna supere el presupuesto:
#   Costo = N_núcleos × (W_issue / 2 + VL / 128) ≤ 32
# Además ejecuta las corridas de sensibilidad para N = 256 en C4 y C9.
#
# Uso: bash scripts/run_e6.sh
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

ensure_ready
CPU_O3="$(cpu_model_name O3CPU)"

# Candidatas: "ID CORES WIDTH VL_BITS"
CANDIDATES=(
    "C1 1 8 1024"
    "C2 2 8 1024"
    "C3 4 4 256"
    "C4 4 4 512"
    "C5 4 8 512"
    "C6 8 1 128"
    "C7 8 1 256"
    "C8 8 2 128"
    "C9 8 2 256"
    "C10 8 4 256"
)

run_candidate() {
    local cid="$1"
    local cores="$2"
    local w="$3"
    local vl="$4"
    local n="$5"

    # Verificación aritmética del costo en mitades de unidad (2 * Costo <= 64)
    local cost_x2=$(( cores * (w + 2 * (vl / 128)) ))
    if [ "$cost_x2" -gt 64 ]; then
        echo "ERROR: $cid excede el presupuesto de costo 32 (2*costo=$cost_x2)" >&2
        exit 1
    fi

    local out_dir="$ROOT_DIR/results/e6/${cid,,}_c${cores}_w${w}_vl${vl}_n${n}"
    local params
    params="$(o3_params "$w" 192);$(sve_param "$vl")"

    launch_sim "$out_dir" \
        --cpu-type="$CPU_O3" \
        -n "$cores" \
        "${BASE_CLOCK_FLAGS[@]}" \
        "${BASE_CACHE_FLAGS[@]}" \
        --param "$params" \
        -c "$ROOT_DIR/bin/gemm_omp_sve" \
        -o "$n $cores"
}

for spec in "${CANDIDATES[@]}"; do
    read -r cid cores w vl <<<"$spec"
    run_candidate "$cid" "$cores" "$w" "$vl" 128
done

# Análisis de sensibilidad de tamaño (N = 256, fuera de L2 de 256 kB)
run_candidate "C4" 4 4 512 256
run_candidate "C9" 8 2 256 256

wait_all
python3 "$ROOT_DIR/scripts/parse_stats.py" --exp e6
python3 "$ROOT_DIR/scripts/plot_results.py" --exp e6
python3 "$ROOT_DIR/scripts/make_tables.py" --exp e6
