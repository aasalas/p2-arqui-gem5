/**
 * @file common.h
 * @brief Shared kernel, memory helpers, and ROI markers for GEMM benchmarks.
 *
 * All GEMM benchmarks (scalar, SVE, and multithreaded) share this header so
 * that performance differences across gem5 runs reflect only the simulated
 * microarchitecture (pipeline, vector width, core count, and coherence
 * protocol) rather than differences in memory layout, initialisation, or
 * loop order.
 */
#ifndef COMMON_H
#define COMMON_H

#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef USE_M5
#if defined(HAVE_LIBM5)
#include <gem5/m5ops.h>
#define ROI_BEGIN() m5_reset_stats(0, 0)
#define ROI_END() m5_dump_stats(0, 0)
#elif defined(__aarch64__)
/**
 * @brief Emit AArch64 m5 pseudo-instruction (.inst 0xFF000110 | (func << 16)).
 *
 * Func 0x40 = m5_reset_stats(delay=0, period=0);
 * Func 0x41 = m5_dump_stats(delay=0, period=0).
 */
static inline void m5_reset_stats_inline(void)
{
    register uint64_t x0 __asm__("x0") = 0;
    register uint64_t x1 __asm__("x1") = 0;
    __asm__ __volatile__(".inst 0xFF000110 | (0x40 << 16)"
                         :
                         : "r"(x0), "r"(x1)
                         : "memory");
}

static inline void m5_dump_stats_inline(void)
{
    register uint64_t x0 __asm__("x0") = 0;
    register uint64_t x1 __asm__("x1") = 0;
    __asm__ __volatile__(".inst 0xFF000110 | (0x41 << 16)"
                         :
                         : "r"(x0), "r"(x1)
                         : "memory");
}
#define ROI_BEGIN() m5_reset_stats_inline()
#define ROI_END() m5_dump_stats_inline()
#else
#define ROI_BEGIN() ((void)0)
#define ROI_END() ((void)0)
#endif
#else
#define ROI_BEGIN() ((void)0)
#define ROI_END() ((void)0)
#endif

#ifdef USE_SVE
#include <arm_sve.h>
#endif

#if defined(USE_M5) && defined(__aarch64__) && defined(__linux__)
#include <errno.h>
#include <stddef.h>
/**
 * @brief Make glibc fall back from clone3 to clone under gem5 SE mode.
 *
 * glibc >= 2.34 creates threads with the clone3 syscall (435), which gem5
 * 24.1 does not implement in SE mode: it aborts with "Syscall 435 out of
 * range" instead of returning ENOSYS. Defining __clone3 here keeps the
 * static linker from pulling glibc's clone3.o, and returning ENOSYS makes
 * pthread_create use the classic clone syscall, which gem5 supports.
 */
int __clone3(void *cl_args, size_t size, int (*func)(void *), void *arg);
int __clone3(void *cl_args, size_t size, int (*func)(void *), void *arg)
{
    (void)cl_args;
    (void)size;
    (void)func;
    (void)arg;
    errno = ENOSYS;
    return -1;
}
#endif

/** @brief L1D/L2 cache line size in bytes (used for aligned allocation). */
#define CACHE_LINE 64

/**
 * @brief Allocate an N x N single-precision matrix aligned to a 64-byte line.
 * @param n Matrix dimension (number of rows and columns).
 * @return Pointer to aligned buffer of at least n * n floats.
 */
static inline float *alloc_matrix(int n)
{
    size_t bytes = (size_t)n * (size_t)n * sizeof(float);
    bytes = (bytes + CACHE_LINE - 1) / CACHE_LINE * CACHE_LINE;
    float *m = (float *)aligned_alloc(CACHE_LINE, bytes);
    if (!m) {
        fprintf(stderr, "out of memory (n=%d)\n", n);
        exit(1);
    }
    return m;
}

/**
 * @brief Deterministically fill an N x N matrix with values in [-1.0, 1.0).
 *
 * Uses a 32-bit linear congruential generator (LCG) so native verification
 * and gem5 simulations operate on identical inputs regardless of libc rand().
 *
 * @param m    Target matrix buffer of length n * n.
 * @param n    Matrix dimension.
 * @param seed Non-zero LCG seed.
 */
static inline void init_matrix(float *m, int n, uint32_t seed)
{
    uint32_t s = seed;
    for (int i = 0; i < n * n; i++) {
        s = s * 1664525u + 1013904223u;
        m[i] = (float)(s >> 8) * (2.0f / 16777216.0f) - 1.0f;
    }
}

/**
 * @brief Compute rows [i0, i1) of C += A * B using the cache-friendly ikj order.
 *
 * In the ikj loop order, the inner j-loop traverses both B[k][0..n-1] and
 * C[i][0..n-1] with unit stride (spatial locality) while A[i][k] remains
 * invariant in a scalar/vector register. When compiled with USE_SVE, the inner
 * loop uses Arm ACLE vector-length agnostic (VLA) intrinsics so the same binary
 * executes at any hardware vector length (128 to 1024 bits).
 *
 * @param A  Left input matrix (n x n, row-major).
 * @param B  Right input matrix (n x n, row-major).
 * @param C  Output matrix (n x n, row-major, zero-initialised before ROI).
 * @param n  Matrix dimension.
 * @param i0 First row index (inclusive).
 * @param i1 Last row index (exclusive).
 */
static inline void gemm_rows(const float *restrict A, const float *restrict B,
                             float *restrict C, int n, int i0, int i1)
{
    for (int i = i0; i < i1; i++) {
        float *restrict c = C + (size_t)i * n;
        for (int k = 0; k < n; k++) {
            const float a = A[(size_t)i * n + k];
            const float *restrict b = B + (size_t)k * n;
#ifdef USE_SVE
            const svfloat32_t va = svdup_n_f32(a);
            for (int j = 0; j < n; j += (int)svcntw()) {
                const svbool_t pg = svwhilelt_b32_s32(j, n);
                svfloat32_t vc = svld1_f32(pg, c + j);
                const svfloat32_t vb = svld1_f32(pg, b + j);
                vc = svmla_f32_x(pg, vc, va, vb);
                svst1_f32(pg, c + j, vc);
            }
#else
            for (int j = 0; j < n; j++)
                c[j] += a * b[j];
#endif
        }
    }
}

/**
 * @brief Sum all elements of an N x N matrix in double precision.
 * @param m Matrix buffer.
 * @param n Matrix dimension.
 * @return Sum of all elements.
 */
static inline double checksum(const float *m, int n)
{
    double s = 0.0;
    for (int i = 0; i < n * n; i++)
        s += (double)m[i];
    return s;
}

/**
 * @brief Verify C against a reference ijk multiplication in double precision.
 *
 * Runs outside the ROI only when the user passes "verify" on the command line.
 *
 * @param A Left input matrix.
 * @param B Right input matrix.
 * @param C Computed output matrix.
 * @param n Matrix dimension.
 * @return Maximum absolute element-wise error |C_ref[i,j] - C[i,j]|.
 */
static inline double verify_against_reference(const float *A, const float *B,
                                              const float *C, int n)
{
    double worst = 0.0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            double ref = 0.0;
            for (int k = 0; k < n; k++)
                ref += (double)A[(size_t)i * n + k] * (double)B[(size_t)k * n + j];
            const double err = fabs(ref - (double)C[(size_t)i * n + j]);
            if (err > worst)
                worst = err;
        }
    }
    return worst;
}

/**
 * @brief Query the active SVE vector length in bits (0 for scalar builds).
 * @return Active vector length in bits (128..2048) or 0.
 */
static inline int vector_bits(void)
{
#ifdef USE_SVE
    return (int)svcntb() * 8;
#else
    return 0;
#endif
}

/**
 * @brief Print a single-line summary and optionally run numerical verification.
 * @return 0 on success (or verification pass), 1 on verification failure.
 */
static inline int report(const char *name, int n, int threads, const float *A,
                         const float *B, const float *C, int verify)
{
    printf("%s N=%d threads=%d vl_bits=%d checksum=%.6f", name, n, threads,
           vector_bits(), checksum(C, n));
    if (verify) {
        const double tol = 1e-4 * n;
        const double err = verify_against_reference(A, B, C, n);
        printf(" max_err=%.3e %s\n", err, err <= tol ? "OK" : "FAIL");
        return err <= tol ? 0 : 1;
    }
    printf("\n");
    return 0;
}

/**
 * @brief Parse a strictly positive integer from a CLI argument.
 */
static inline int parse_positive(const char *text, const char *what)
{
    const int v = atoi(text);
    if (v <= 0) {
        fprintf(stderr, "invalid %s: %s\n", what, text);
        exit(2);
    }
    return v;
}

#endif /* COMMON_H */
