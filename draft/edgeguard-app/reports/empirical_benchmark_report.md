# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- ONNX File Size Reduction: 50.69% | Latency Impact: 1.86x slower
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
| Dynamic RAM Delta | 6.12 MB | 6.50 MB | +0.38 MB |

## 3. CE340 Architectural Verification
- Mean latency criterion (< 2.0 ms): Verified (INT8 mean 0.020 ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): Verified (INT8 Dynamic RSS 6.50 MB, measured in an isolated subprocess).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).
- Live CPU criterion (< 1.5%, mean, % of one core): Verified (main.py --cli --simulate --mode int8, 60 s, 78.1 pkts/s, 12 logical CPUs on Windows 11): mean 1.25%, median 1.60%, P95 3.10%, max 4.70%; whole machine mean 0.104%; process RSS 86.7 MB.

## 4. High-Load Stress Profiling (5,000 - 10,000 pkts/s)
- Target Ingestion Rate: 10,000 pkts/s | Achieved: 7,329.0 pkts/s
- Queue Stability: 1,873 processed, 3,127 dropped (62.54% drop rate)
- Idle CPU Sample (benchmark process sleeping 0.2 s, not the capture loop): 0.00% (Verified < 1.5%)
- Peak Stress CPU: 5.80% (Verified <= 25.0% SLA)
- Dynamic RAM Delta Under Stress: 0.08 MB (Verified <= 10.0 MB SLA)

## 5. Input Robustness & Out-of-Distribution (OOD) Defense
- Negative Value Floor: FlowExtractor.normalize_vector enforces NEGATIVE_FLOOR = -1.0 via np.maximum(arr, NEGATIVE_FLOOR, out=arr) after log1p(x >= 0) without a secondary output array allocation.
- OOD Defense Rationale: Live socket jitter or malformed CIC-IDS2017 telemetry (10 negative BENIGN anomalies down to -1.93e8 across 108,611 extended flows) is clamped safely before ONNX Runtime inference.
- Baseline Fidelity Preserved: Holdout and clean benchmark vectors remain untouched by the floor (current benchmark agreement 99.60%).

## 6. Extended Accuracy Evaluation with Wilson 95% CI
- Data: 400-row holdout and 108,611 unused CIC-IDS2017 flows (107,689 BENIGN, 922 PortScan). Baselines are fit on the 1,600 training rows only. Batch 1; intervals are Wilson 95% CIs (F1 is a point estimate).
- Decision rule (main table): argmax of softmax output (equivalent to P(PortScan) > 0.5), as in Phase 04.

| Model | Holdout Accuracy | Extended Accuracy | Extended Recall | Extended Precision | Extended FPR | Extended F1 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1D-CNN FP32 | 98.50% [96.77, 99.31] | 98.96% [98.90, 99.02] | 98.70% [97.74, 99.25] | 44.98% [42.83, 47.16] | 1.03% [0.97, 1.10] | 0.6180 |
| 1D-CNN INT8 (dynamic QUInt8) | 98.50% [96.77, 99.31] | 98.96% [98.90, 99.02] | 98.70% [97.74, 99.25] | 44.96% [42.80, 47.14] | 1.03% [0.98, 1.10] | 0.6178 |
| Decision tree, depth 3 | 97.75% [95.78, 98.81] | 96.56% [96.45, 96.67] | 97.29% [96.03, 98.16] | 19.47% [18.35, 20.64] | 3.45% [3.34, 3.56] | 0.3245 |
| Single threshold on fwd_pkt_len_mean | 91.00% [87.79, 93.43] | 89.99% [89.81, 90.17] | 94.25% [92.56, 95.58] | 7.43% [6.97, 7.92] | 10.05% [9.87, 10.23] | 0.1378 |

- Paired test on the extended set (exact McNemar): 1D-CNN FP32 alone correct on 3,224 flows, depth-3 tree alone on 614 (log10 p = -424).
- FP32 vs INT8 on the extended set: FP32 alone correct on 16 flows, INT8 alone on 15 (p = 1).

At the deployed threshold P(PortScan) >= 0.7 (InferenceEngine default in src/engine/inference_engine.py, used unchanged by TrayApp):

| Model | Holdout Accuracy | Extended Accuracy | Extended Recall | Extended Precision | Extended FPR | Extended F1 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1D-CNN FP32 | 98.75% [97.11, 99.46] | 99.15% [99.09, 99.20] | 98.59% [97.60, 99.17] | 49.95% [47.65, 52.24] | 0.85% [0.79, 0.90] | 0.6630 |
| 1D-CNN INT8 (dynamic QUInt8) | 98.50% [96.77, 99.31] | 99.14% [99.09, 99.20] | 97.83% [96.67, 98.59] | 49.72% [47.43, 52.02] | 0.85% [0.79, 0.90] | 0.6594 |

- At the deployed threshold, INT8 misses 20 of 922 extended PortScan flows versus 13 for FP32; FP32 alone correct on 24 flows, INT8 alone on 16 (p = 0.268).
- Plan reference: the 96.15% / 91.6% baseline figures in the Phase 07 plan reproduce as a 5-fold CV on all 2,000 rows (96.15%) and accuracy on all 2,000 rows (91.60%); they are not on the same rows as the 1D-CNN holdout figure.
- Limitation: the extended flows come from the same CIC-IDS2017 capture file as the training rows, so they are not fully independent; Wilson intervals assume independent flows and may understate the true uncertainty.
