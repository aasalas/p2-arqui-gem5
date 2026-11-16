/**
 * @file gemm_sve.c
 * @brief Single-thread GEMM using Arm SVE vector-length agnostic intrinsics.
 *
 * Usage:
 *   ./gemm_sve <N> [verify]
 *
 * Reuses the driver in gemm_scalar.c with USE_SVE enabled so that only the
 * inner loop in common.h changes. Prints vl_bits (reported by svcntb() * 8)
 * to confirm that gem5 applied the requested sve_vl_se parameter.
 */
#ifndef USE_SVE
#define USE_SVE 1
#endif
#define BENCH_NAME "gemm_sve"
#include "gemm_scalar.c"
