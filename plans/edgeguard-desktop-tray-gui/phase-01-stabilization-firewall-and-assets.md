---
phase: "01"
title: "Ổn Định Test Suite, Vector Assets & Module Chặn Tường Lửa"
status: completed
priority: P0
effort: "2h"
owner: "Subagent 1: Backend & Security Engineer"
dependencies: []
---

# Phase 01: Ổn Định Test Suite, Vector Assets & Module Chặn Tường Lửa

> **Kế hoạch chi tiết:** [plan.md](./plan.md)  
> **Kế hoạch tổng thể:** [Phase 06: Desktop Tray UI Application](../edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md)  
> **Người phụ trách:** Subagent 1 (Backend & Security Engineer)  
> **Mục tiêu:** Khôi phục 100% test suite, tạo bộ vector assets SVG/PNG đa độ phân giải cho khay hệ thống, và hiện thực hóa module chặn IP tường lửa thực thụ (macOS pfctl / Windows netsh).

---

## 1. Nhiệm Vụ Chi Tiết

1. **Khôi Phục & Bảo Đảm Toàn Bộ Unit Test Suite:**
   - Kiểm tra `pytest tests/` đạt 92/92 passed.
   - Bảo đảm các module `threat_tracker.py`, `sniffer.py`, `extractor.py`, `inference_engine.py` vận hành mượt mà không có bất kỳ regression nào.

2. **Thiết Kế Vector Assets Đa Độ Phân Giải (`assets/`):**
   - Thiết kế 3 trạng thái biểu tượng theo chuẩn bảo mật và Apple Human Interface Guidelines:
     + `icon_secure.svg`: Biểu tượng bảo vệ xanh lục viền mềm (`#10B981`), biểu thị mạng an toàn.
     + `icon_monitoring.svg`: Biểu tượng bảo vệ vàng cam hổ phách (`#F59E0B`), biểu thị đang quét hoặc phát hiện lưu lượng nghi vấn.
     + `icon_alert.svg`: Biểu tượng cảnh báo đỏ rực rỡ (`#EF4444`) kèm dấu chấm than cảnh báo xâm nhập.
   - Biên dịch tự động ra các kích thước PNG chuẩn Retina: `16x16`, `22x22` (chuẩn macOS menu bar), `32x32`, `64x64`, `128x128` (`@2x`).

3. **Module Chặn IP Tường Lửa Thật Sự (`src/ui/firewall_blocker.py`):**
   - Xây dựng lớp `FirewallBlocker` độc lập hệ điều hành:
     + macOS: Tích hợp bảng Packet Filter `pfctl -t edgeguard_blocklist -T add <ip>` hoặc `route add <ip> 127.0.0.1 -blackhole`.
     + Windows: Tích hợp `netsh advfirewall firewall add rule name="EdgeGuard_Block_<ip>" dir=in action=block remoteip=<ip>`.
   - Cơ chế kiểm tra đặc quyền (`sudo` / `Administrator`) an toàn, ghi log lỗi rõ ràng và hỗ trợ `dry_run` khi chạy trong môi trường unprivileged/CI.
   - Viết unit test `tests/test_firewall.py` kiểm thử mock subprocess thành công và thất bại.

---

## 2. Tiêu Chí Nghiệm Thu (Acceptance Criteria)

- [x] `pytest tests/` đạt 100% pass (bao gồm cả test firewall mới).
- [x] Thư mục `draft/edgeguard-app/assets/` có đầy đủ SVG và PNG đa kích thước cho cả 3 trạng thái.
- [x] Module `firewall_blocker.py` có hàm `block_ip(ip)` và `unblock_ip(ip)` hoạt động chuẩn xác với exit code 0.
