# Verificación independiente de E5 (Ruby) y muestra de E6

- **Responsable:** Jesús Solís (`JesusSolis-LN`)
- **Fecha de ejecución:** 19-11-2026
- **Entorno:** Contenedor `ghcr.io/gem5/devcontainer:v26-0` (`gem5 24.1.0.1` build `ALL`), ejecutado localmente en `/tmp/jesus_verify` con `MAX_JOBS=2` (`56.2 s` de tiempo total de pared para 10 simulaciones).
- **Captura de consola:** ![Verificación E5 y E6](evidencias/verificacion_e5_e6_consola.png)

## 1. Resumen de corridas verificadas (ROI = bloque 1 de 2 en `stats.txt`)

| Exp. | Corrida | Nuevo (ms) | Repo (ms) | Dif. (%) | Inval. (Nuevo/Repo) | Latencia media (Nuevo/Repo) | Observación Ruby (`Use_Timeout`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| E5 | `fs_mesi_nopad_c4` | 2.200 | 2.200 | 0.00 % | `200024 / 200021` | `73.0 / 73.0` | — |
| E5 | `fs_mesi_pad_c4` | 0.400 | 0.400 | 0.00 % | `27 / 24` | `34.7 / 37.0` | — |
| E5 | `fs_moesi_nopad_c4` | 1.758 | 1.758 | 0.00 % | `142892 / 142880` | `190.9 / 190.9` | `Use_Timeout = 57159` |
| E5 | `fs_moesi_pad_c4` | 0.401 | 0.401 | 0.01 % | `35 / 22` | `52.1 / 63.9` | `Use_Timeout = 19` |
| E5 | `fs_mesi_nopad_c8` | 4.401 | 4.400 | 0.00 % | `400057 / 400052` | `161.0 / 161.0` | — |
| E5 | `fs_moesi_nopad_c8` | 3.515 | 3.515 | 0.00 % | `285812 / 285762` | `436.8 / 436.8` | `Use_Timeout = 114322` |
| E5 | `gemm_mesi_c4_n64` | 0.136 | 0.136 | 0.00 % | `154 / 154` | `25.0 / 25.0` | — |
| E5 | `gemm_moesi_c4_n64` | 0.137 | 0.137 | 0.00 % | `28 / 28` | `35.4 / 35.3` | `Use_Timeout = 740` |
| E6 | `c3_c4_w4_vl256_n128` | 0.190 | 0.191 | 0.45 % | `0 / 0` | `0.0 / 0.0` | Caché clásica (ROI 2 bloques) |
| E6 | `c9_c8_w2_vl256_n128` | 0.151 | 0.151 | 0.03 % | `0 / 0` | `0.0 / 0.0` | Caché clásica (ROI 2 bloques) |

## 2. Hallazgos confirmados empíricamente

1. **Reproducibilidad de la tendencia y de las cifras:** las 8 corridas de E5 coinciden con el repositorio entre `0.00 %` y `0.01 %` en tiempo de ROI (`simTicks / simFreq`), y las candidatas `C3` y `C9` de E6 coinciden dentro de `0.45 %` y `0.03 %`.
2. **Causa de la micro-variación (`< 0.5 %`):** en modo SE (`syscall emulation`), `gem5` coloca en la pila inicial del proceso la ruta completa del ejecutable (`argv[0]`). La diferencia de longitud entre `/workspaces/p2-arqui-gem5/...` (Codespaces) y `/home/lain/Escritorio/Proyecto 2Arqui/p2-arqui-gem5/...` (local) desplaza ligeramente las direcciones iniciales de pila entre hilos y barreras sin alterar las conclusiones arquitectónicas.
3. **Mecanismo real de `MOESI_CMP_directory` frente a `MESI_Two_Level` en *false sharing*:** en `fs_moesi_nopad_c4` y `fs_moesi_nopad_c8` se verifica en `stats.txt` la activación masiva de `system.ruby.L1Cache_Controller.Use_Timeout::total` (`57159` y `114322` eventos), confirmando que MOESI retiene temporalmente la línea en L1 tras escribir, reduciendo invalidaciones (`142892` vs. `200024` en 4 núcleos) y mensajes totales a costa de mayor latencia media por fallo (`190.9` vs. `73.0` ciclos). Con relleno de `64 B` (`pad`), las invalidaciones caen prácticamente a cero en ambos protocolos (`0.400–0.401 ms`).
