# Makefile - Build AArch64 static binaries for gem5 SE mode and native binaries
# for local correctness checks.
#
# Targets:
#   make all      Build AArch64 static binaries in bin/ (requires aarch64-linux-gnu-gcc and libm5.a)
#   make native   Build host binaries without m5ops/SVE in bin/native/
#   make check    Run native correctness checks (N=16 verify + false_sharing)
#   make clean    Remove compiled binaries

CROSS_CC ?= aarch64-linux-gnu-gcc
HOST_CC  ?= gcc

GEM5_DIR ?= gem5
M5_LIB_PATH := $(GEM5_DIR)/util/m5/build/arm64/out/libm5.a
ifneq ($(wildcard $(M5_LIB_PATH)),)
M5_FLAGS := -DUSE_M5 -DHAVE_LIBM5 -I$(GEM5_DIR)/include
M5_LIBS  := $(M5_LIB_PATH)
else
M5_FLAGS := -DUSE_M5
M5_LIBS  :=
endif

COMMON_WARN := -Wall -Wextra -std=c11
STATIC_FLAGS := -static -no-pie -fno-pie
SCALAR_NO_VEC := -fno-tree-vectorize -fno-tree-slp-vectorize

AARCH64_BINS := \
	bin/gemm_scalar \
	bin/gemm_sve \
	bin/gemm_omp \
	bin/gemm_omp_sve \
	bin/false_sharing

NATIVE_BINS := \
	bin/native/gemm_scalar \
	bin/native/gemm_omp \
	bin/native/false_sharing

.PHONY: all native check disasm clean

all: $(AARCH64_BINS)

bin/gemm_scalar: src/gemm_scalar.c src/common.h
	@mkdir -p bin
	$(CROSS_CC) $(COMMON_WARN) -O3 -march=armv8-a $(SCALAR_NO_VEC) $(STATIC_FLAGS) \
		$(M5_FLAGS) $< $(M5_LIBS) -lm -o $@

bin/gemm_sve: src/gemm_sve.c src/gemm_scalar.c src/common.h
	@mkdir -p bin
	$(CROSS_CC) $(COMMON_WARN) -O3 -march=armv8-a+sve -DUSE_SVE $(STATIC_FLAGS) \
		$(M5_FLAGS) $< $(M5_LIBS) -lm -o $@

bin/gemm_omp: src/gemm_omp.c src/common.h
	@mkdir -p bin
	$(CROSS_CC) $(COMMON_WARN) -O3 -march=armv8-a $(SCALAR_NO_VEC) $(STATIC_FLAGS) -pthread \
		$(M5_FLAGS) $< $(M5_LIBS) -lm -o $@

bin/gemm_omp_sve: src/gemm_omp.c src/common.h
	@mkdir -p bin
	$(CROSS_CC) $(COMMON_WARN) -O3 -march=armv8-a+sve -DUSE_SVE $(STATIC_FLAGS) -pthread \
		$(M5_FLAGS) $< $(M5_LIBS) -lm -o $@

bin/false_sharing: src/false_sharing.c src/common.h
	@mkdir -p bin
	$(CROSS_CC) $(COMMON_WARN) -O2 -march=armv8-a $(STATIC_FLAGS) -pthread \
		$(M5_FLAGS) $< $(M5_LIBS) -lm -o $@

native: $(NATIVE_BINS)

bin/native/gemm_scalar: src/gemm_scalar.c src/common.h
	@mkdir -p bin/native
	$(HOST_CC) $(COMMON_WARN) -O3 $(SCALAR_NO_VEC) $< -lm -o $@

bin/native/gemm_omp: src/gemm_omp.c src/common.h
	@mkdir -p bin/native
	$(HOST_CC) $(COMMON_WARN) -O3 $(SCALAR_NO_VEC) -pthread $< -lm -o $@

bin/native/false_sharing: src/false_sharing.c src/common.h
	@mkdir -p bin/native
	$(HOST_CC) $(COMMON_WARN) -O2 -pthread $< -lm -o $@

check: native
	./bin/native/gemm_scalar 16 verify
	./bin/native/gemm_omp 16 1 verify
	./bin/native/gemm_omp 16 4 verify
	./bin/native/false_sharing 4 nopad 10000
	./bin/native/false_sharing 4 pad 10000

disasm: $(AARCH64_BINS)
	aarch64-linux-gnu-objdump -d bin/gemm_scalar > bin/gemm_scalar.s
	aarch64-linux-gnu-objdump -d bin/gemm_sve > bin/gemm_sve.s

clean:
	rm -rf bin
