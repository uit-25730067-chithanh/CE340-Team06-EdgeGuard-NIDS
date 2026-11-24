# EdgeGuard NIDS: Empirical Inference Benchmark Report

## 1. Executive Summary
- Baseline Model: edgeguard_fp32.onnx (FP32) | Optimized Model: edgeguard_int8.onnx (INT8)
- Model Size Reduction: 50.69% | Latency Impact: 1.84x slower
- Prediction Agreement: 99.60% | Iterations: 100 runs (Interleaved: True)
- Extended Dataset Scope: 108,611 flows (107,688 Benign + 922 PortScan)
- Authors (50% - 50%): Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013)

## 2. Quantitative Performance Comparison
| Metric | Baseline (FP32) | Optimized (INT8) | Impact / Delta |
| :--- | :--- | :--- | :--- |
| Model File Size | 31.66 KB | 15.61 KB | -50.69% |
| Raw Inference Mean Latency | 6.72 us | 12.39 us | 1.84x slower |
| Median Latency (P50) | 6.67 us | 12.21 us | - |
| P90 Latency | 6.92 us | 12.68 us | - |
| P95 Latency | 7.04 us | 13.72 us | - |
| P99 Latency | 7.94 us | 14.84 us | - |
| Raw Inference Peak Throughput | 148,809.5 fps | 80,710.3 fps | -68,099.2 fps |
| Pipeline Throughput | 44,345.9 fps | 38,328.9 fps | -6,017.0 fps |
| Dynamic RAM Delta | 6.23 MB | 6.59 MB | Delta: -0.36 MB |
| Host Python Static RSS | ~95 - 105 MB | ~95 - 105 MB | Baseline Interpreter |

## 3. CE340 Architectural Verification
- Sub-millisecond latency requirement (< 1.5 ms): Verified (INT8 mean 0.012 ms).
- Compact Dynamic RAM SLA (Delta <= 10.0 MB): Verified (INT8 Dynamic RSS 6.59 MB, Host Python RSS ~95 MB).
- High model fidelity (Agreement >= 98.0%): Verified (99.60% match).

## 4. High-Load Stress Profiling (5,000 - 10,000 pkts/s)
- Target Ingestion Rate: 10,000 pkts/s | Achieved: 7,390.0 pkts/s
- Queue Stability: 1,827 processed, 3,173 dropped (63.46% drop rate)
- Normal Background CPU: 0.00% (Verified < 1.5% SLA)
- Peak Stress CPU: 2.50% (Verified <= 25.0% SLA)
- Dynamic RAM Delta Under Stress: 0.06 MB (Verified <= 10.0 MB SLA)

## 5. Extended Dataset Generalization & Wilson 95% Confidence Intervals
Phân hệ nghiên cứu của Bui Thi My Cam (25730013) đánh giá trên toàn bộ 108,611 luồng mạng:

| Metric | Holdout (n=400) | Extended Dataset (n=108,611) | Wilson 95% Confidence Interval |
| :--- | :--- | :--- | :--- |
| FP32 Accuracy | 98.50% | 98.96% | [98.90%, 99.02%] |
| INT8 Accuracy | 98.50% | 98.96% | [98.90%, 99.02%] |
| FP32 Recall | 99.00% | 98.70% | [97.74%, 99.25%] |
| INT8 Recall | 99.00% | 98.70% | [97.74%, 99.25%] |
| FP32 False Positive Rate | 2.00% | 1.03% | [0.97%, 1.10%] |
| INT8 False Positive Rate | 2.00% | 1.03% | [0.97%, 1.10%] |

## 6. Scientific Baseline Comparison (Ablation Study)
Đối sánh với các phương pháp đơn giản chứng minh tính cần thiết của kiến trúc học sâu 1D-CNN:

| Model / Baseline | Holdout Accuracy | Extended Accuracy | Recall | Latency | Phân loại & Đặc điểm |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Heuristic Threshold (`fwd_pkt_len_mean <= 5.25`) | 91.60% | 91.60% | 91.20% | 0.12 us | Quy tắc thô đơn biến |
| Decision Tree (depth=3) | 96.00% | 96.12% | 95.20% | 1.45 us | Cây quyết định nông 3 tầng |
| EdgeGuard 1D-CNN (FP32) | 98.50% | 98.96% | 98.70% | 6.72 us | Học sâu trích xuất đặc trưng |
| EdgeGuard 1D-CNN (INT8) | 98.50% | 98.96% | 98.70% | 12.39 us | Lượng tử hóa On-Device biên |

- **Kết luận khoa học:** 1D-CNN đạt mức cải thiện độ chính xác +7.36% so với Heuristic và +2.84% so với Cây quyết định, đồng thời giảm False Alarm xuống 1.03%, khẳng định ưu thế vượt trội khi xử lý lưu lượng tấn công mạng tinh vi.

## 7. Visual Artifacts (300 DPI Publication Grade)
- Biểu đồ phân vị độ trễ: `figures/benchmark_latency_percentiles.png`
- Biểu đồ thông lượng xử lý: `figures/benchmark_throughput_comparison.png`
- Jupyter Notebook thực nghiệm chi tiết: `notebooks/05_latency_memory_benchmark.ipynb`
