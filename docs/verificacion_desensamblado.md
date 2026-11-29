# Verificación de compilación y desensamblado AArch64 (`gemm_scalar` vs. `gemm_sve`)

Registro de verificación independiente ejecutado mediante `make all` y `make disasm` con `aarch64-linux-gnu-gcc 13.3.0` (imagen `ghcr.io/gem5/devcontainer:v26-0`).

## 1. Vectorización explícita vs. ausencia de SIMD en el núcleo escalar

- En `Makefile`, `bin/gemm_scalar` se compila con `-O3 -march=armv8-a -fno-tree-vectorize -fno-tree-slp-vectorize`.
- `bin/gemm_sve` reutiliza exactamente el mismo controlador (`src/gemm_sve.c` incluye `src/gemm_scalar.c`) con `-O3 -march=armv8-a+sve -DUSE_SVE`, implementando el bucle interno en `src/common.h` con intrínsecos ACLE agnósticos a la longitud vectorial (`svwhilelt_b32_s32`, `svld1_f32`, `svmla_f32_x`, `svst1_f32`).
- Al compilar `src/gemm_sve.c` con `-fopt-info-vec`, GCC no reporta mensajes de autovectorización de bucles escalares porque el bucle interno ya está expresado directamente mediante intrínsecos SVE explícitos en `<arm_sve.h>`, por lo que la verificación definitiva se realiza inspeccionando el desensamblado en `bin/gemm_scalar.s` y `bin/gemm_sve.s`.

## 2. Contraste de instrucciones dentro de la Región de Interés (ROI)

### `bin/gemm_scalar.s` (ROI entre `0x400760` y `0x400868`)

Entre la llamada `bl 400cd4 <m5_reset_stats>` (`0x400760`) y `bl 400cdc <m5_dump_stats>` (`0x400868`), el bucle interno (`0x4007b0`–`0x4007d8` y resto `0x400800`–`0x40081c`) opera únicamente sobre registros escalares de 32 bits (`s0`–`s4`):

```asm
  4007b0: bc607840   ldr   s0, [x2, x0, lsl #2]
  4007b4: bc607822   ldr   s2, [x1, x0, lsl #2]
  4007b8: bc6078a1   ldr   s1, [x5, x0, lsl #2]
  4007bc: 1e200880   fmul  s0, s4, s0
  4007c0: 1e210861   fmul  s1, s3, s1
  4007c4: 1e222800   fadd  s0, s0, s2
  4007c8: 1e212800   fadd  s0, s0, s1
  4007cc: bc207820   str   s0, [x1, x0, lsl #2]
```

*(Nota: los registros `v0`/`v2` observados en `0x400698`–`0x400730` corresponden a `init_matrix` antes de `m5_reset_stats`, fuera de la ROI).*

### `bin/gemm_sve.s` (ROI entre `0x400760` y `0x400804`)

Entre `bl 400c94 <m5_reset_stats>` (`0x400760`) y `bl 400c9c <m5_dump_stats>` (`0x400804`), el núcleo utiliza el incremento dinámico de palabras vectoriales `cntw x5`, broadcast escalar `ld1rw {z2.s}` y bucle predicado sobre registros `z` de longitud variable:

```asm
  40076c: 04a0e3e5   cntw     x5
  400798: 8540c4e2   ld1rw    {z2.s}, p1/z, [x7]
  4007a0: 25b30420   whilelt  p0.s, w1, w19
  4007a4: 0b050021   add      w1, w1, w5
  4007a8: a540a001   ld1w     {z1.s}, p0/z, [x0]
  4007ac: a540a040   ld1w     {z0.s}, p0/z, [x2]
  4007b0: 65a18040   fmad     z0.s, p0/m, z2.s, z1.s
  4007b4: e540e000   st1w     {z0.s}, p0, [x0]
```

Esto confirma que el mismo binario ejecuta aritmética estrictamente escalar en `gemm_scalar` y multiplicación-suma fusionada predicada (`fmad`) agnóstica a la longitud vectorial (`VL = 128..1024` bits) en `gemm_sve`.
