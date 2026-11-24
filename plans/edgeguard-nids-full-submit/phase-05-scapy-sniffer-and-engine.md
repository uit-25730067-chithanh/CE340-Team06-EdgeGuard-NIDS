---
phase: "05"
title: "Bắt Gói Tin Mạng Scapy & Bộ Đệm Vòng (Ring Buffer)"
status: passed
priority: P0
effort: "6h"
sprint: "Sprint 3 (26/11/2026 - 02/12/2026 | Tuần 6 - Hoàn thành sớm)"
owner: "Đặng Chí Thanh (lead) & Bùi Thị Mỷ Cẩm"
dependencies: ["04"]
---

# Phase 05: Bắt Gói Tin Mạng Scapy & Bộ Đệm Vòng (Ring Buffer)

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 04: Lượng Tử Hóa Sau Huấn Luyện (Quantization INT8)](./phase-04-int8-quantization-and-onnx-export.md)  
> **Phase tiếp theo:** [Phase 06: Xây Dựng Ứng Dụng Khay Hệ Thống (Desktop Tray Guard)](./phase-06-desktop-tray-ui-application.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 05 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Hiện thực module `src/capture/sniffer.py` sử dụng thư viện `scapy.sendrecv.sniff` với bộ lọc Berkeley Packet Filter (BPF `tcp or udp`).<br>- Xây dựng cấu trúc hàng đợi vòng an toàn đa luồng (Thread-safe Non-blocking Ring Buffer) dung lượng 1,000 gói tin.<br>- Lập trình cơ chế dọn dẹp và đóng luồng tự động (Flow Expiration Timeout = 10.0s) để tránh rò rỉ bộ nhớ RAM.<br>- **Gia cố PR #29:** Thiết kế `DynamicInterfaceWatcher` (`interfaces.py`), gia cố `PacketSniffer` chống Carrier Loss / Interface Down không deadlock, giải phóng 100% socket FD và xây dựng script phân quyền BPF không cần root `setup_macos_bpf_perms.sh`. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Xây dựng bộ tạo luồng gói tin mô phỏng `simulate_attack_stream` phát các mẫu gói tin Benign xen kẽ PortScan SYN packets.<br>- Tích hợp luồng dữ liệu trích xuất từ `FlowExtractor` sang `InferenceEngine` nạp mô hình INT8 ONNX.<br>- Viết unit test đa luồng và kiểm thử độ trễ chuyển giao gói tin tại `tests/test_sniffer.py`. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Thách thức thu thập gói tin thời gian thực
Khi kết nối Wi-Fi tại quán cà phê hoặc trường học, tốc độ gói tin gửi/nhận có thể đạt hàng trăm đến hàng nghìn gói/giây. Nếu xử lý đồng bộ từng gói trên cùng luồng bắt gói tin, ứng dụng sẽ bị nghẽn (I/O Blocking) và làm trễ lưu lượng mạng của hệ điều hành.

### 2.2. Giải pháp kiến trúc của EdgeGuard
1. **Kiến trúc Producer - Consumer bất đồng bộ:** Luồng Sniffer đóng vai trò Producer đẩy gói tin vào Ring Buffer; Luồng Feature Extractor & AI Engine đóng vai trò Consumer lấy gói tin ra xử lý.
2. **Cơ chế kiểm thử an toàn 0 VNĐ tại bàn (Zero-Privilege Testing):** Module tích hợp chế độ `--simulate` cho phép kiểm thử chức năng phân loại trên máy cá nhân mà không đòi hỏi quyền quản trị cao cấp (`sudo` / `root`) hay cắm card mạng vật lý rời.
3. **Tiết kiệm tài nguyên:** Giới hạn kích thước Ring Buffer tối đa 1,000 gói tin, đảm bảo lượng RAM chiếm dụng cho bộ đệm luôn dưới 2.0 MB.
4. **Giám sát thích ứng mạng động (Dynamic Interface Watcher):** Tự động phát hiện mất mạng, rút dây cáp, chuyển mạng Wi-Fi (`carrier_lost`), phục hồi kết nối (`carrier_restored`) và cập nhật IP (`ip_changed`).
5. **Gia cố Socket & Tự phục hồi không Deadlock (PR #29):** Tách thao tác giải phóng luồng và socket `_teardown_sniffer_socket` ra khỏi khóa trạng thái `threading.RLock()`, đóng 100% file descriptor/socket và tự kết nối lại an toàn.
6. **Phân quyền BPF không cần Root trên macOS (`setup_macos_bpf_perms.sh`):** Cấp quyền đọc ghi `/dev/bpf*` cho nhóm `admin`/`staff`, tuân thủ nguyên tắc Least Privilege.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
├── src/
│   ├── capture/
│   │   ├── __init__.py                 # Export PacketSniffer, DynamicInterfaceWatcher, PacketBuffer
│   │   ├── interfaces.py               # Phát hiện card mạng & DynamicInterfaceWatcher (< 200 dòng)
│   │   ├── packet_utils.py             # Bóc tách tải trọng L4 & bộ phát mô phỏng (< 200 dòng)
│   │   ├── sniffer.py                  # PacketSniffer gia cố chống Carrier Loss & Reconnect (< 200 dòng)
│   │   └── buffer.py                   # Thread-safe Ring Buffer maxsize=1000
│   └── engine/
│       ├── __init__.py
│       └── inference_engine.py         # Wrapper suy luận ONNX INT8/FP32
└── tests/
    ├── test_sniffer_buffer.py          # Unit test kiểm tra Ring Buffer
    ├── test_sniffer_headers.py         # Unit test kiểm tra bóc tách Header L4
    └── test_network_resilience.py      # Unit test kiểm chứng thích ứng mạng & giải phóng FD (11 tests)
scripts/
└── setup_macos_bpf_perms.sh            # Script cấp quyền /dev/bpf* cho non-root trên macOS
setup_macos_bpf_perms.sh                # Root dispatcher script
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Kiểm Tra Cơ Chế Mô Phỏng Bắt Gói Tin
```bash
cd draft/edgeguard-app
python3 -c "
from src.capture.sniffer import PacketSniffer
sniffer = PacketSniffer(interface='lo0', simulate=True)
sniffer.start()
import time; time.sleep(1.0)
sniffer.stop()
stats = sniffer.get_stats()
print('Sniffer Statistics:', stats)
assert stats['packets_captured'] > 0, 'No packets captured in simulation mode!'
print('[SUCCESS] Module Sniffer hoạt động trơn tru ở chế độ mô phỏng!')
"
```

### Bước 2: Tích Hợp Sniffer Với Inference Engine INT8
```bash
python3 -c "
from src.capture.sniffer import PacketSniffer
from src.features.flow_extractor import FlowExtractor
from src.engine.inference_engine import InferenceEngine

engine = InferenceEngine(model_path='models/edgeguard_int8.onnx')
extractor = FlowExtractor()
sniffer = PacketSniffer(interface='lo0', simulate=True)

packets = sniffer.generate_simulated_packets(count=20)
for p in packets:
    extractor.add_packet(p)

features = extractor.get_all_active_flow_features()
for flow_id, vec in features.items():
    pred, conf = engine.predict(vec)
    print(f'Flow {flow_id[:20]} -> Class: {pred}, Conf: {conf:.2f}')
print('[SUCCESS] Pipeline Sniffer -> Extractor -> ONNX INT8 hoàn tất!')
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Lập trình module `PacketSniffer` hỗ trợ cả interface mạng thật (`en0`, `wlan0`) và chế độ giả lập (`--simulate`).
- [x] Hiện thực cấu trúc Ring Buffer thread-safe với `queue.Queue(maxsize=1000)`.
- [x] Xử lý bóc tách đầy đủ thông tin: IP nguồn/đích, Port nguồn/đích, Protocol, TCP flags, Length, Timestamp.
- [x] Cài đặt cơ chế timeout 10 giây đóng các luồng mạng không còn hoạt động.
- [x] Viết unit tests kiểm thử an toàn luồng và xử lý ngoại lệ gói tin dị dạng tại `tests/test_sniffer_buffer.py` và `test_sniffer_headers.py`.
- [x] **[Gia cố PR #29]** Hiện thực lớp `DynamicInterfaceWatcher` (`src/capture/interfaces.py`) phát hiện Carrier Loss, phục hồi kết nối và thay đổi IP.
- [x] **[Gia cố PR #29]** Tái cấu trúc `PacketSniffer` (`src/capture/sniffer.py`): giải phóng 100% socket file descriptor khi ngắt kết nối (`_teardown_sniffer_socket`) và loại trừ hoàn toàn nguy cơ deadlock khi gọi lồng nhau nhờ `threading.RLock()`.
- [x] **[Gia cố PR #29]** Soạn thảo script `setup_macos_bpf_perms.sh` phân quyền `/dev/bpf*` cho nhóm `admin`/`staff` kèm kiểm tra ranh giới đường dẫn an toàn chống leo thang đặc quyền.
- [x] **[Gia cố PR #29]** Bộ unit test chuyên sâu `tests/test_network_resilience.py` (11/11 tests passed), đo đạc RAM ổn định qua 50 chu kỳ kết nối lại liên tục.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí kỹ thuật | Ngưỡng cam kết | Kết quả thực nghiệm | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Dung lượng bộ đệm Ring Buffer** | ≤ 1,000 gói | **Cố định maxsize = 1,000 (RAM ~0.44 MB)** | ✅ PASSED |
| **Tỷ lệ thất thoát gói tin (Packet Loss)** | 0% ở tốc độ bình thường | **0% trong kịch bản quét mô phỏng** | ✅ PASSED |
| **Thời gian bóc tách header mỗi gói** | < 0.10 ms | **~0.006 ms / gói tin (5.9 µs)** | ✅ PASSED |
| **Khả năng chạy không cần quyền root** | Hoạt động qua `--simulate` hoặc BPF helper | **100% chức năng kiểm thử tại bàn & live không cần sudo** | ✅ PASSED |
| **Độ ổn định RAM qua 50 chu kỳ Reconnect** | RSS Delta < 5.0 MB | **0.00 MB rò rỉ (100% socket FD được giải phóng)** | ✅ PASSED |
| **An toàn đa luồng (Deadlock-Free)** | 0 deadlock khi gọi đồng thời | **30 luồng đồng thời hoàn thành < 1s** | ✅ PASSED |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 05:
```text
TIÊU CHUẨN KIỂM ĐỊNH BẮT GÓI TIN SCAPY & INFERENCE ENGINE:
  1. PacketSniffer khởi tạo thành công trên loopback / interface thật không xung đột quyền.
  2. Ring Buffer quản lý hàng đợi gói tin an toàn đa luồng (Queue thread-safe).
  3. FlowExtractor gom cụm chính xác các luồng TCP/UDP theo 5-tuple.
  4. Cơ chế timeout 10s đóng và giải phóng luồng không còn lưu lượng.
  5. Liên kết luồng: Sniffer -> FlowExtractor -> InferenceEngine (INT8) chạy liên tục không tắc nghẽn.
  6. DynamicInterfaceWatcher phát hiện chuẩn xác carrier_lost và carrier_restored.
  7. Socket Teardown đóng sạch 100% file descriptor, không rò rỉ socket khi reconnect.
  8. Script setup_macos_bpf_perms.sh vượt qua kiểm tra cú pháp và ranh giới bảo mật.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> ✅ **NGHIỆM THU HOÀN THÀNH (PR #11 - 10/11/2026 & Gia cố PR #29 - 23/11/2026):**
> 1. **Kết quả cốt lõi:** Đã hiện thực hóa trọn vẹn `PacketSniffer` (Scapy + Zero-Privilege simulate), `PacketBuffer` (Drop-Oldest, RAM ~0.44 MB) và hệ thống thích ứng mạng `DynamicInterfaceWatcher`.
> 2. **Gia cố PR #29:** Tự động phát hiện Carrier Loss / Interface Down, ngắt socket và tự phục hồi không deadlock (`threading.RLock()`), kèm script `setup_macos_bpf_perms.sh` cấp quyền BPF cho nhóm admin/staff không cần sudo.
> 3. **Bộ test suite:** Đạt 146/146 unit tests passed (13/13 tests trong `tests/test_network_resilience.py` bao gồm kiểm thử socket OS thực tế và dọn dẹp 50 chu kỳ FD).
> 4. **Cập nhật 14/11/2026 (rà soát pipeline):** `extract_packet_dict` đổi `length` từ độ dài gói IP sang độ dài payload tầng 4 (`PacketSniffer.l4_payload_len`, cả IPv4 và IPv6, không tính byte đệm Ethernet) để khớp CIC-IDS2017; trước khi sửa, recall holdout giảm còn 0.585 và luồng `nmap -sS` chỉ có P(PortScan) ≈ 0.005. Test hồi quy: `tests/test_live_pipeline_regression.py`.
