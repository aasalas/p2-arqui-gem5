/**
 * @file gemm_omp.c
 * @brief Multithreaded GEMM partitioning contiguous row blocks across cores.
 *
 * Usage:
 *   ./gemm_omp <N> <threads> [verify]
 *
 * Designed for gem5 Syscall Emulation (SE) mode:
 *   1. Worker threads are spawned before the Region of Interest (ROI) so that
 *      clone/mmap syscall overhead does not pollute the measured cycles.
 *   2. A two-phase POSIX barrier ensures only thread 0 invokes the global
 *      m5_reset_stats() / m5_dump_stats() instructions while all cores compute
 *      strictly inside the ROI.
 *   3. When compiled with -DUSE_SVE (target gemm_omp_sve for E6), each thread
 *      executes the SVE vector-length agnostic kernel from common.h.
 */
#define _POSIX_C_SOURCE 200112L
#include <pthread.h>
#include "common.h"

#ifndef BENCH_NAME
#ifdef USE_SVE
#define BENCH_NAME "gemm_omp_sve"
#else
#define BENCH_NAME "gemm_omp"
#endif
#endif

/** @brief Per-thread work descriptor for row-block parallel GEMM. */
typedef struct {
    const float *A;
    const float *B;
    float *C;
    int n;
    int i0;
    int i1;
    pthread_barrier_t *bar_ready;
    pthread_barrier_t *bar_start;
    pthread_barrier_t *bar_done;
} worker_arg_t;

static void *worker_fn(void *raw)
{
    worker_arg_t *w = (worker_arg_t *)raw;
    pthread_barrier_wait(w->bar_ready);
    pthread_barrier_wait(w->bar_start);
    gemm_rows(w->A, w->B, w->C, w->n, w->i0, w->i1);
    pthread_barrier_wait(w->bar_done);
    return NULL;
}

int main(int argc, char **argv)
{
    if (argc < 3) {
        fprintf(stderr, "usage: %s <N> <threads> [verify]\n", argv[0]);
        return 2;
    }
    const int n = parse_positive(argv[1], "N");
    const int threads = parse_positive(argv[2], "threads");
    const int verify = argc > 3 && strcmp(argv[3], "verify") == 0;

    float *A = alloc_matrix(n);
    float *B = alloc_matrix(n);
    float *C = alloc_matrix(n);
    init_matrix(A, n, 1u);
    init_matrix(B, n, 2u);
    memset(C, 0, (size_t)n * n * sizeof(float));

    pthread_barrier_t bar_ready, bar_start, bar_done;
    pthread_barrier_init(&bar_ready, NULL, (unsigned)threads);
    pthread_barrier_init(&bar_start, NULL, (unsigned)threads);
    pthread_barrier_init(&bar_done, NULL, (unsigned)threads);

    pthread_t *tids = (pthread_t *)calloc((size_t)threads, sizeof(pthread_t));
    worker_arg_t *args = (worker_arg_t *)calloc((size_t)threads, sizeof(worker_arg_t));

    for (int t = 0; t < threads; t++) {
        args[t].A = A;
        args[t].B = B;
        args[t].C = C;
        args[t].n = n;
        args[t].i0 = (t * n) / threads;
        args[t].i1 = ((t + 1) * n) / threads;
        args[t].bar_ready = &bar_ready;
        args[t].bar_start = &bar_start;
        args[t].bar_done = &bar_done;
        if (t > 0 && pthread_create(&tids[t], NULL, worker_fn, &args[t]) != 0) {
            fprintf(stderr, "pthread_create failed on thread %d\n", t);
            return 1;
        }
    }

    /* Wait until all worker threads are alive and parked before the ROI. */
    pthread_barrier_wait(&bar_ready);
    ROI_BEGIN();
    pthread_barrier_wait(&bar_start);
    gemm_rows(A, B, C, n, args[0].i0, args[0].i1);
    pthread_barrier_wait(&bar_done);
    ROI_END();

    for (int t = 1; t < threads; t++)
        pthread_join(tids[t], NULL);

    pthread_barrier_destroy(&bar_ready);
    pthread_barrier_destroy(&bar_start);
    pthread_barrier_destroy(&bar_done);
    free(tids);
    free(args);

    const int rc = report(BENCH_NAME, n, threads, A, B, C, verify);
    free(A);
    free(B);
    free(C);
    return rc;
}
