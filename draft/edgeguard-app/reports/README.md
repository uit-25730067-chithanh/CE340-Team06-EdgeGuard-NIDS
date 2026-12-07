# Báo Cáo Thực Nghiệm & Biểu Đồ Đánh Giá (EdgeGuard NIDS)

Thư mục lưu trữ toàn bộ số liệu đo đạc thực nghiệm, kết quả nghiên cứu loại trừ đặc trưng (Ablation Study), kiểm thử E2E, quét `nmap` thật qua Wi-Fi và biểu đồ 300 DPI phục vụ báo cáo đồ án CE340.

---

## 1. Dữ Liệu Định Lượng & Báo Cáo Thực Nghiệm (JSON / CSV / Markdown)

- **Chọn lọc đặc trưng & Tiền xử lý (Phase 02):**
  - [`phase02_feature_ablation.md`](./phase02_feature_ablation.md), [`ablation_study_feature_selection.csv`](./ablation_study_feature_selection.csv), [`ablation_tcp_flag_stress_test.csv`](./ablation_tcp_flag_stress_test.csv), [`feature_importance_full78.csv`](./feature_importance_full78.csv).
- **Huấn luyện & Lượng tử hóa (Phase 03 - 04):**
  - [`phase03_baseline_fp32_metrics.json`](./phase03_baseline_fp32_metrics.json), [`phase03_feature_set_comparison.json`](./phase03_feature_set_comparison.json).
  - [`phase04_int8_quantization.json`](./phase04_int8_quantization.json): sinh bởi `scripts/quantize_int8.py`, chứa số đo FP32 và 3 phương án INT8 (dynamic `QUInt8`, static QOperator, static QDQ) trên holdout 400 mẫu và 108,611 luồng CIC-IDS2017 mở rộng.
- **Đo đạc thực nghiệm trên thiết bị thật (Phase 07):**
  - [`empirical_benchmark_metrics.json`](./empirical_benchmark_metrics.json) & [`empirical_benchmark_report.md`](./empirical_benchmark_report.md): benchmark 1,000 vòng xen kẽ trên máy 2 (macOS M1 Pro: FP32 10.96 us / INT8 20.37 us, raw throughput 49,091.8 fps, pipeline throughput 36,390.1 fps, INT8 RAM delta 6.50 MB, stress test 7,329.0 pkts/s).
  - [`phase07_extended_evaluation.json`](./phase07_extended_evaluation.json): đánh giá trên 400 mẫu holdout và 108,611 luồng mở rộng kèm khoảng tin cậy Wilson 95% và kiểm định McNemar.
  - [`phase07_latency_memory.json`](./phase07_latency_memory.json): 5 đợt x 2,000 lượt đo độ trễ và RAM delta trên máy 1 (Windows 11, Notebook 05).
  - [`phase07_live_cpu.json`](./phase07_live_cpu.json): đo CPU thực tế của tiến trình `main.py --cli --simulate --mode int8` trên máy 1 (2.35% của 1 lõi / 0.20% toàn máy 12 luồng, RSS 86.32 MB).
  - [`phase07_battery_drain.json`](./phase07_battery_drain.json): đo mức xả pin 4 lượt x 44 phút trên máy 1 (`+94.2` đến `+387.6` mW trên nền ~8 W).
- **Kiểm thử luồng E2E, RTT & Quét Wi-Fi thật:**
  - [`flow_classification_e2e.json`](./flow_classification_e2e.json) & [`flow_classification_e2e_before_fix.json`](./flow_classification_e2e_before_fix.json): kiểm thử E2E trước và sau khi sửa thời điểm phân loại luồng.
  - [`rtt_augmentation_experiment.json`](./rtt_augmentation_experiment.json) & [`scan_open_ports_rtt.json`](./scan_open_ports_rtt.json): thí nghiệm bổ sung RTT (5 seed) và quét cổng mở theo RTT.
  - [`real_nmap_test_macos.json`](./real_nmap_test_macos.json): log kiểm thử quét `nmap` thật qua Wi-Fi từ Windows 11 (`192.168.1.132`) sang macOS (`192.168.1.164`, `en0`, 137 luồng PortScan, 24/24 cổng, 10 cảnh báo). Trường `summary.portscan_flows_from_attacker` ghi 147 vì mỗi cảnh báo được ghi thêm 1 mục nhật ký (`src_port` 0, không có khóa `outbound`; xem `_on_tray_alert` trong `src/ui/gui/app_controller.py`); 137 là số mục có `outbound = false`, tức luồng thật.
- **Kịch bản & Hướng dẫn quay Demo:**
  - [`demo_script_5min.md`](./demo_script_5min.md) và [`video/README.md`](./video/README.md).

---

## 2. Biểu Đồ & Sơ Đồ Minh Họa (`figures/`)

- **Chọn đặc trưng & Huấn luyện:**
  - [`figures/feature_importance_top15.png`](./figures/feature_importance_top15.png)
  - [`figures/phase02_ablation_f1.png`](./figures/phase02_ablation_f1.png)
  - [`figures/phase02_input_dim_cost.png`](./figures/phase02_input_dim_cost.png)
  - [`figures/phase03_training_and_confusion.png`](./figures/phase03_training_and_confusion.png)
- **Đánh giá hiệu năng & Giới hạn mô hình:**
  - [`figures/phase07_extended_accuracy_ci.png`](./figures/phase07_extended_accuracy_ci.png)
  - [`figures/phase07_latency_distribution.png`](./figures/phase07_latency_distribution.png)
  - [`figures/report_model_size.png`](./figures/report_model_size.png)
  - [`figures/report_embedded_budget.png`](./figures/report_embedded_budget.png)
  - [`figures/report_false_alerts.png`](./figures/report_false_alerts.png)
  - [`figures/report_rtt_sweep.png`](./figures/report_rtt_sweep.png)
- **Sơ đồ kiến trúc & Lưu đồ hệ thống:**
  - [`figures/report_architecture.png`](./figures/report_architecture.png)
  - [`figures/report_hardware_path.png`](./figures/report_hardware_path.png)
  - [`figures/report_flow_decision.png`](./figures/report_flow_decision.png)
