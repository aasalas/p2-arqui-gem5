#!/usr/bin/env bash
# run_e5.sh - Experimento E5: protocolos de coherencia Ruby y falso compartido.
#
# Parte A (12 corridas): false_sharing (nopad vs. pad) × cores ∈ {2, 4, 8}
#   × protocolo ∈ {MESI_Two_Level, MOESI_CMP_directory} en TimingSimpleCPU.
# Parte B (12 corridas): gemm_omp × N ∈ {64, 128} × cores ∈ {2, 4, 8}
#   × protocolo ∈ {MESI_Two_Level, MOESI_CMP_directory} en O3CPU (W = 2).
#
# Si existen binarios separados por protocolo (GEM5_MESI / GEM5_MOESI), los
# utiliza; de lo contrario usa GEM5_BIN con --ruby.
#
# Uso: bash scripts/run_e5.sh
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

ensure_ready
CPU_TIMING="$(cpu_model_name TimingSimpleCPU)"
CPU_O3="$(cpu_model_name O3CPU)"
FS_ITERS="${FS_ITERS:-50000}"

# Selecciona el binario o flag correspondiente al protocolo Ruby solicitado.
run_ruby_sim() {
    local proto="$1"
    local out_dir="$2"
    shift 2

    local saved_bin="$GEM5_BIN"
    if [ "$proto" = "MESI_Two_Level" ] && [ -n "${GEM5_MESI:-}" ]; then
        GEM5_BIN="$GEM5_MESI"
    elif [ "$proto" = "MOESI_CMP_directory" ] && [ -n "${GEM5_MOESI:-}" ]; then
        GEM5_BIN="$GEM5_MOESI"
    fi

    launch_sim "$out_dir" \
        --ruby \
        "${BASE_CLOCK_FLAGS[@]}" \
        --l1i_size=32kB \
        --l1d_size=32kB \
        --l2_size=256kB \
        --cacheline_size=64 \
        "$@"

    GEM5_BIN="$saved_bin"
}

for proto in MESI_Two_Level MOESI_CMP_directory; do
    ptag="mesi"
    [ "$proto" = "MOESI_CMP_directory" ] && ptag="moesi"

    # Parte A: microbenchmark false_sharing (nopad vs. pad)
    for mode in nopad pad; do
        for cores in 2 4 8; do
            out_dir="$ROOT_DIR/results/e5/fs_${ptag}_${mode}_c${cores}"
            run_ruby_sim "$proto" "$out_dir" \
                --cpu-type="$CPU_TIMING" \
                -n "$cores" \
                -c "$ROOT_DIR/bin/false_sharing" \
                -o "$cores $mode $FS_ITERS"
        done
    done

    # Parte B: GEMM multihilo bajo Ruby
    for n in 64 128; do
        for cores in 2 4 8; do
            out_dir="$ROOT_DIR/results/e5/gemm_${ptag}_c${cores}_n${n}"
            run_ruby_sim "$proto" "$out_dir" \
                --cpu-type="$CPU_O3" \
                -n "$cores" \
                --param "$(o3_params 2 192)" \
                -c "$ROOT_DIR/bin/gemm_omp" \
                -o "$n $cores"
        done
    done
done

wait_all
python3 "$ROOT_DIR/scripts/parse_stats.py" --exp e5
python3 "$ROOT_DIR/scripts/plot_results.py" --exp e5
python3 "$ROOT_DIR/scripts/make_tables.py" --exp e5
