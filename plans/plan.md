# 🗺️ Master Plans Router: Đồ Án Cuối Kỳ CE340

> **Đề tài:** EdgeGuard NIDS - AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ (CE340.G12)  
> **Nhóm thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)  
> **Kế hoạch thực thi chính (SSOT):** 👉 [plans/edgeguard-nids-full-submit/plan.md](./edgeguard-nids-full-submit/plan.md)

---

## 🧭 Điều Hướng Kế Hoạch & Tiến Độ (Implementation Roadmap)

Toàn bộ 12 phase triển khai, tiêu chí nghiệm thu (Gate), phân công chi tiết và trạng thái thực thi được quản lý tập trung tại nguồn chân lý duy nhất (Single Source of Truth):

- 📋 **Kế hoạch chi tiết 12 Phase (SSOT):** [edgeguard-nids-full-submit/plan.md](./edgeguard-nids-full-submit/plan.md)
  - **Sprint 1 (22/10 - 28/10):** Setup môi trường biên ONNX/Scapy & Khảo sát dữ liệu CIC-IDS2017 ([Phase 00](./edgeguard-nids-full-submit/phase-00-env-and-repo-scaffold.md) - [Phase 01](./edgeguard-nids-full-submit/phase-01-dataset-acquisition-and-profiling.md))
  - **Sprint 2 (29/10 - 11/11):** Kỹ nghệ 15 đặc trưng, 1D-CNN Baseline FP32 & Lượng tử hóa INT8 ([Phase 02](./edgeguard-nids-full-submit/phase-02-feature-engineering-and-pipeline.md) - [Phase 04](./edgeguard-nids-full-submit/phase-04-int8-quantization-and-onnx-export.md))
  - **Sprint 3 (12/11 - 25/11):** Bắt gói tin Scapy, Khay hệ thống System Tray, Đo đạc Benchmark & pytest ([Phase 05](./edgeguard-nids-full-submit/phase-05-scapy-sniffer-and-engine.md) - [Phase 08](./edgeguard-nids-full-submit/phase-08-automated-testing-and-verification.md))
  - **Sprint 4 (26/11 - 16/12):** Báo cáo học thuật UIT (.docx), Slide PPTX & Gói nộp bài ([Phase 09](./edgeguard-nids-full-submit/phase-09-academic-report-documentation.md) - [Phase 11](./edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md))

---

## 🔗 Tài Liệu Tham Chiếu

- 📐 **Kiến trúc hệ thống:** [docs/edge-nids-architecture.md](../docs/edge-nids-architecture.md)
- 📜 **Bản thuyết minh đề tài:** [docs/topic-proposal.md](../docs/topic-proposal.md)
- 📅 **Nhật ký tiến độ:** [docs/progress-log.md](../docs/progress-log.md)
