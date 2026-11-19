# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- Model Size Reduction: 50.69% | Latency Impact: 1.83x slower
- Prediction Agreement: 99.60% | Iterations: 10 runs

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | 31.66 KB | 15.61 KB | -50.69% |
| Raw Inference Mean Latency | 8.66 us | 15.84 us | 1.83x slower |
| Raw Inference Peak Throughput | 115,473.4 fps | 63,131.3 fps | -52,342.1 fps |
| Pipeline Throughput | 39,062.5 fps | 30,534.4 fps | -8,528.1 fps |
| Dynamic RAM Delta | 6.73 MB | 6.86 MB | Delta: -0.13 MB |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): Verified (INT8 mean 0.016 ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): Verified (INT8 Dynamic RSS 6.86 MB; Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).
