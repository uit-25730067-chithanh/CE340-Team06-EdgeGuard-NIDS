# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- Model Size Reduction: 50.69% | Inference Speedup: 1.08x
- Prediction Agreement: 99.60% | Iterations: 1000 runs

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | 31.66 KB | 15.61 KB | -50.69% |
| Mean Latency | 13.52 us | 12.53 us | 1.08x faster |
| Median Latency | 6.33 us | 11.71 us | - |
| P90 / P95 / P99 | 22.67 / 23.46 / 169.25 us | 12.71 / 13.46 / 25.89 us | - |
| Min / Max Latency | 5.83 / 1269.58 us | 11.42 / 196.38 us | - |
| Latency Std Dev | 58.04 us | 7.02 us | - |
| Peak Throughput | 73966.4 fps | 79785.8 fps | +5819.4 fps |
| RAM RSS Footprint | 6.56 MB | 6.62 MB | Delta: -0.06 MB |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): Verified (INT8 mean 0.013 ms).
- Compact memory footprint (< 10.0 MB): Verified (INT8 RSS 6.62 MB).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).
