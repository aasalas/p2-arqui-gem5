/**
 * @file false_sharing.c
 * @brief Cache-coherence microbenchmark comparing false sharing vs. padding.
 *
 * Usage:
 *   ./false_sharing <threads> <nopad|pad> [iters]
 *
 * Each thread repeatedly increments its own volatile 64-bit counter:
 *   - "nopad": all counters are packed contiguously inside a single 64-byte
 *     cache line, forcing invalidation ping-pong across L1D caches under
 *     MESI_Two_Level and MOESI_CMP_directory (Experiment E5).
 *   - "pad":   each counter occupies its own 64-byte cache line, eliminating
 *     false sharing while performing the exact same instruction stream.
 */
#define _POSIX_C_SOURCE 200112L
#include <pthread.h>
#include "common.h"

#define MAX_THREADS 8
#define DEFAULT_ITERS 100000

/** @brief Packed counters sharing a single 64-byte cache line (false sharing). */
typedef struct {
    volatile uint64_t c[MAX_THREADS];
} __attribute__((aligned(CACHE_LINE))) packed_counters_t;

/** @brief Padded counter isolated on its own 64-byte cache line. */
typedef struct {
    volatile uint64_t v;
    uint8_t pad[CACHE_LINE - sizeof(uint64_t)];
} __attribute__((aligned(CACHE_LINE))) padded_counter_t;

typedef struct {
    volatile uint64_t *slot;
    int iters;
    pthread_barrier_t *bar_ready;
    pthread_barrier_t *bar_start;
    pthread_barrier_t *bar_done;
} fs_arg_t;

static packed_counters_t g_nopad;
static padded_counter_t g_pad[MAX_THREADS];

static void *fs_worker(void *raw)
{
    fs_arg_t *a = (fs_arg_t *)raw;
    volatile uint64_t *p = a->slot;
    const int n = a->iters;

    pthread_barrier_wait(a->bar_ready);
    pthread_barrier_wait(a->bar_start);
    for (int i = 0; i < n; i++)
        (*p)++;
    pthread_barrier_wait(a->bar_done);
    return NULL;
}

int main(int argc, char **argv)
{
    if (argc < 3) {
        fprintf(stderr, "usage: %s <threads> <nopad|pad> [iters]\n", argv[0]);
        return 2;
    }
    const int threads = parse_positive(argv[1], "threads");
    if (threads > MAX_THREADS) {
        fprintf(stderr, "threads (%d) exceeds MAX_THREADS (%d)\n", threads, MAX_THREADS);
        return 2;
    }
    const int padded = strcmp(argv[2], "pad") == 0;
    if (!padded && strcmp(argv[2], "nopad") != 0) {
        fprintf(stderr, "mode must be 'pad' or 'nopad' (got '%s')\n", argv[2]);
        return 2;
    }
    const int iters = argc > 3 ? parse_positive(argv[3], "iters") : DEFAULT_ITERS;

    pthread_barrier_t bar_ready, bar_start, bar_done;
    pthread_barrier_init(&bar_ready, NULL, (unsigned)threads);
    pthread_barrier_init(&bar_start, NULL, (unsigned)threads);
    pthread_barrier_init(&bar_done, NULL, (unsigned)threads);

    pthread_t tids[MAX_THREADS];
    fs_arg_t args[MAX_THREADS];

    for (int t = 0; t < threads; t++) {
        args[t].slot = padded ? &g_pad[t].v : &g_nopad.c[t];
        *args[t].slot = 0;
        args[t].iters = iters;
        args[t].bar_ready = &bar_ready;
        args[t].bar_start = &bar_start;
        args[t].bar_done = &bar_done;
        if (t > 0 && pthread_create(&tids[t], NULL, fs_worker, &args[t]) != 0) {
            fprintf(stderr, "pthread_create failed on thread %d\n", t);
            return 1;
        }
    }

    pthread_barrier_wait(&bar_ready);
    ROI_BEGIN();
    pthread_barrier_wait(&bar_start);
    volatile uint64_t *p0 = args[0].slot;
    for (int i = 0; i < iters; i++)
        (*p0)++;
    pthread_barrier_wait(&bar_done);
    ROI_END();

    for (int t = 1; t < threads; t++)
        pthread_join(tids[t], NULL);

    uint64_t total = 0;
    for (int t = 0; t < threads; t++)
        total += *args[t].slot;

    pthread_barrier_destroy(&bar_ready);
    pthread_barrier_destroy(&bar_start);
    pthread_barrier_destroy(&bar_done);

    const uint64_t expected = (uint64_t)threads * (uint64_t)iters;
    printf("false_sharing mode=%s threads=%d iters=%d total=%llu %s\n",
           padded ? "pad" : "nopad", threads, iters,
           (unsigned long long)total, total == expected ? "OK" : "FAIL");
    return total == expected ? 0 : 1;
}
