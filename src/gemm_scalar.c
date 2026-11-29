/**
 * @file gemm_scalar.c
 * @brief Single-thread dense matrix multiplication C = A * B (float32).
 *
 * Usage:
 *   ./gemm_scalar <N> [verify]
 *
 * Compiled with -fno-tree-vectorize, this binary serves as the scalar baseline
 * for E1 (pipeline comparison), E2 (superscalar width x ROB sweep), and E3
 * (baseline against SVE). When included by gemm_sve.c with -DUSE_SVE, the same
 * driver runs the SVE ACLE kernel from common.h.
 */
#include "common.h"

#ifndef BENCH_NAME
#define BENCH_NAME "gemm_scalar"
#endif

int main(int argc, char **argv)
{
    if (argc < 2) {
        fprintf(stderr, "usage: %s <N> [verify]\n", argv[0]);
        return 2;
    }
    const int n = parse_positive(argv[1], "N");
    const int verify = argc > 2 && strcmp(argv[2], "verify") == 0;

    float *A = alloc_matrix(n);
    float *B = alloc_matrix(n);
    float *C = alloc_matrix(n);
    init_matrix(A, n, 1u);
    init_matrix(B, n, 2u);
    memset(C, 0, (size_t)n * n * sizeof(float));

    ROI_BEGIN();
    gemm_rows(A, B, C, n, 0, n);
    ROI_END();

    const int rc = report(BENCH_NAME, n, 1, A, B, C, verify);
    free(A);
    free(B);
    free(C);
    return rc;
}
