# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- Model Size Reduction: 50.69% | Latency Impact: 1.89x slower
- Prediction Agreement: 99.60% | Iterations: 1000 runs

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | 31.66 KB | 15.61 KB | -50.69% |
| Raw Inference Mean Latency | 6.58 us | 12.45 us | 1.89x slower |
| Raw Inference Peak Throughput | 151,975.7 fps | 80,321.3 fps | -71,654.4 fps |
| Pipeline Throughput | 46,620.0 fps | 35,273.4 fps | -11,346.6 fps |
| Dynamic RAM Delta | 6.23 MB | 6.67 MB | Delta: -0.44 MB |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): Verified (INT8 mean 0.012 ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): Verified (INT8 Dynamic RSS 6.67 MB; Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).
