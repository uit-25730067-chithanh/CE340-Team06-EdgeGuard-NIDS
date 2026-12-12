# 🗺️ Master Plans Router: Đồ Án Cuối Kỳ CE340

> **Đề tài:** EdgeGuard NIDS - AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ (CE340.G12)  
> **Nhóm thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)  
> **Kế hoạch thực thi chính (SSOT):** 👉 [plans/edgeguard-nids-full-submit/plan.md](./edgeguard-nids-full-submit/plan.md)

---

## 🧭 Điều Hướng Kế Hoạch & Tiến Độ (Implementation Roadmap)

Toàn bộ 12 phase triển khai, tiêu chí nghiệm thu (Gate), phân công chi tiết và trạng thái thực thi được quản lý tập trung tại nguồn chân lý duy nhất (Single Source of Truth):

- 📋 **Kế hoạch chi tiết 12 Phase (SSOT):** [edgeguard-nids-full-submit/plan.md](./edgeguard-nids-full-submit/plan.md)
  - **Sprint 1 (21/10 - 04/11 | Tuần 1-2):** Setup môi trường biên ONNX/Scapy & Khảo sát dữ liệu CIC-IDS2017 ([Phase 00](./edgeguard-nids-full-submit/phase-00-env-and-repo-scaffold.md) - [Phase 01](./edgeguard-nids-full-submit/phase-01-dataset-acquisition-and-profiling.md))
  - **Sprint 2 (05/11 - 18/11 | Tuần 3-4):** Kỹ nghệ 15 đặc trưng luồng (Phase 02 Passed ✅) & Huấn luyện 1D-CNN Baseline FP32 (Phase 03 Passed ✅) ([Phase 02](./edgeguard-nids-full-submit/phase-02-feature-engineering-and-pipeline.md) - [Phase 03](./edgeguard-nids-full-submit/phase-03-baseline-model-training-fp32.md))
  - **Sprint 3 (19/11 - 01/12 | Tuần 5-6):** Lượng tử hóa INT8 ONNX (Phase 04 Passed ✅ làm sớm), Bắt gói tin Scapy (Phase 05 Passed ✅ làm sớm) & Khay hệ thống System Tray ([Phase 04](./edgeguard-nids-full-submit/phase-04-int8-quantization-and-onnx-export.md) - [Phase 06](./edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md))
  - **Sprint 4 (02/12 - 16/12 | Tuần 7 & Nghiệm thu; nộp sản phẩm trước 08/12):** Benchmark đối chứng, Kiểm định tự động, Báo cáo Word/PDF UIT, Slide PPTX, Video Demo 2K & Gói nộp bài - Toàn bộ 12/12 phase đã đóng & nộp Drive Nhóm 6 ([Phase 07](./edgeguard-nids-full-submit/phase-07-empirical-benchmarking-ablation.md) - [Phase 11](./edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md))

---

## 🔗 Tài Liệu Tham Chiếu

- 🛡️ **Sub-plan chi tiết Phase 06:** [plans/edgeguard-desktop-tray-gui/plan.md](./edgeguard-desktop-tray-gui/plan.md) (Kế hoạch phân rã 4 phase GUI PySide6 & Tường lửa)
- 📐 **Kiến trúc hệ thống:** [docs/edge-nids-architecture.md](../docs/edge-nids-architecture.md)
- 📜 **Bản thuyết minh đề tài:** [docs/topic-proposal.md](../docs/topic-proposal.md)
- 📅 **Nhật ký tiến độ:** [docs/progress-log.md](../docs/progress-log.md)
