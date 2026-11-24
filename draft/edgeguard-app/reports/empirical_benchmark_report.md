# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- Model Size Reduction: 50.69% | Latency Impact: 1.82x slower
- Prediction Agreement: 99.60% | Iterations: 1000 runs (Interleaved: True)

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | 31.66 KB | 15.61 KB | -50.69% |
| Raw Inference Mean Latency | 7.01 us | 12.75 us | 1.82x slower |
| Median Latency (P50) | 6.67 us | 12.46 us | - |
| P90 Latency | 6.96 us | 12.88 us | - |
| P95 Latency | 7.12 us | 13.17 us | - |
| P99 Latency | 10.50 us | 18.17 us | - |
| Raw Inference Peak Throughput | 142,653.4 fps | 78,431.4 fps | -64,222.0 fps |
| Pipeline Throughput | 46,882.3 fps | 34,734.3 fps | -12,148.0 fps |
| Dynamic RAM Delta | 6.16 MB | 6.50 MB | Delta: -0.34 MB |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): Verified (INT8 mean 0.013 ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): Verified (INT8 Dynamic RSS 6.50 MB, Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).

## 4. High-Load Stress Profiling (5,000 - 10,000 pkts/s)
- Target Ingestion Rate: 10,000 pkts/s | Achieved: 9,992.9 pkts/s
- Queue Stability: 20,000 processed, 0 dropped (0.00% drop rate)
- Normal Background CPU: 0.00% (Verified < 1.5% SLA)
- Peak Stress CPU: 1.90% (Verified <= 25.0% SLA)
- Dynamic RAM Delta Under Stress: 0.00 MB (Verified <= 10.0 MB SLA)
