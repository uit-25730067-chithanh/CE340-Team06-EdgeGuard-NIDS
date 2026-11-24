# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- Model Size Reduction: 50.69% | Latency Impact: 1.89x slower
- Prediction Agreement: 99.60% | Iterations: 1000 runs (Interleaved: True)

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | 31.66 KB | 15.61 KB | -50.69% |
| Raw Inference Mean Latency | 7.04 us | 13.30 us | 1.89x slower |
| Median Latency (P50) | 6.75 us | 12.69 us | - |
| P90 Latency | 7.21 us | 13.50 us | - |
| P95 Latency | 7.46 us | 14.21 us | - |
| P99 Latency | 10.88 us | 30.18 us | - |
| Raw Inference Peak Throughput | 142,045.5 fps | 75,188.0 fps | -66,857.5 fps |
| Pipeline Throughput | 46,772.7 fps | 35,285.8 fps | -11,486.9 fps |
| Dynamic RAM Delta | 6.19 MB | 6.48 MB | Delta: -0.29 MB |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): Verified (INT8 mean 0.013 ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): Verified (INT8 Dynamic RSS 6.48 MB, Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).

## 4. High-Load Stress Profiling (5,000 - 10,000 pkts/s)
- Target Ingestion Rate: 10,000 pkts/s | Achieved: 9,988.8 pkts/s
- Queue Stability: 20,000 processed, 0 dropped (0.00% drop rate)
- Normal Background CPU: 0.00% (Verified < 1.5% SLA)
- Peak Stress CPU: 2.30% (Verified <= 25.0% SLA)
- Dynamic RAM Delta Under Stress: 0.08 MB (Verified <= 10.0 MB SLA)
