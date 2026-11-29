#!/usr/bin/env bash
# run_e5.sh - Experimento E5: protocolos de coherencia Ruby y falso compartido.
#
# Parte A (12 corridas): false_sharing (nopad vs. pad) × cores ∈ {2, 4, 8}
#   × protocolo ∈ {MESI_Two_Level, MOESI_CMP_directory} en TimingSimpleCPU.
# Parte B (9 corridas): gemm_omp × cores ∈ {2, 4, 8} en O3CPU (W = 2): con
#   N = 64 en ambos protocolos y con N = 128 solo en MESI_Two_Level (ver abajo).
#
# El gem5 de la imagen (build ALL) trae ambos protocolos compilados; el
# protocolo se elige al ejecutar con el envoltorio configs/se_ruby.py.
#
# Uso: bash scripts/run_e5.sh
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

ensure_ready
CPU_TIMING="$(cpu_model_name TimingSimpleCPU)"
CPU_O3="$(cpu_model_name O3CPU)"
FS_ITERS="${FS_ITERS:-50000}"

# Lanza una corrida Ruby con el protocolo indicado.
run_ruby_sim() {
    local proto="$1"
    local out_dir="$2"
    shift 2

    SIM_CONFIG=("$ROOT_DIR/configs/se_ruby.py" --protocol "$proto" --se-py "$SE_PY")
    launch_sim "$out_dir" \
        --ruby \
        "${BASE_CLOCK_FLAGS[@]}" \
        --l1i_size=32kB \
        --l1d_size=32kB \
        --l2_size=256kB \
        --cacheline_size=64 \
        "$@"
    SIM_CONFIG=()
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

    # Parte B: GEMM multihilo bajo Ruby.
    # MOESI_CMP_directory con N = 128 se omite: en gem5 24.1 (build ALL) aborta
    # con "Assertion `m_bits.size() > 0' failed" en NetDest::count() en cuanto
    # la L2 de 256 kB tiene que reemplazar líneas (con 2, 4 y 8 núcleos; con
    # L2 de 1 MB no ocurre). La comparación entre protocolos se hace con N = 64.
    for n in 64 128; do
        if [ "$proto" = "MOESI_CMP_directory" ] && [ "$n" = 128 ]; then
            continue
        fi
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
