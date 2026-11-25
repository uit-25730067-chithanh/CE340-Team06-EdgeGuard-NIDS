# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- Model Size Reduction: 50.69% | Latency Impact: 1.86x slower
- Prediction Agreement: 99.60% | Iterations: 1000 runs (Interleaved: True)

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | 31.66 KB | 15.61 KB | -50.69% |
| Raw Inference Mean Latency | 10.96 us | 20.37 us | 1.86x slower |
| Median Latency (P50) | 10.54 us | 19.58 us | - |
| P90 Latency | 13.62 us | 25.42 us | - |
| P95 Latency | 14.09 us | 25.71 us | - |
| P99 Latency | 15.17 us | 29.42 us | - |
| Raw Inference Peak Throughput | 91,240.9 fps | 49,091.8 fps | -42,149.1 fps |
| Pipeline Throughput | 42,123.0 fps | 36,390.1 fps | -5,732.9 fps |
| Dynamic RAM Delta | 6.12 MB | 6.50 MB | Delta: -0.38 MB |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): Verified (INT8 mean 0.020 ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): Verified (INT8 Dynamic RSS 6.50 MB, Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).

## 4. High-Load Stress Profiling (5,000 - 10,000 pkts/s)
- Target Ingestion Rate: 10,000 pkts/s | Achieved: 7,329.0 pkts/s
- Queue Stability: 1,873 processed, 3,127 dropped (62.54% drop rate)
- Normal Background CPU: 0.00% (Verified < 1.5% SLA)
- Peak Stress CPU: 5.80% (Verified <= 25.0% SLA)
- Dynamic RAM Delta Under Stress: 0.08 MB (Verified <= 10.0 MB SLA)

## 5. Input Robustness & Out-of-Distribution (OOD) Defense
- Negative Value Floor: FlowExtractor.normalize_vector enforces NEGATIVE_FLOOR = -1.0 via np.maximum(arr, NEGATIVE_FLOOR, out=arr) after log1p(x >= 0) without a secondary output array allocation.
- OOD Defense Rationale: Live socket jitter or malformed CIC-IDS2017 telemetry (10 negative BENIGN anomalies down to -1.93e8 across 108,611 extended flows) is clamped safely before ONNX Runtime inference.
- Baseline Fidelity Preserved: Holdout and clean benchmark vectors remain untouched by the floor (current benchmark agreement 99.60%).
