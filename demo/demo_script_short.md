# Kịch Bản Thuyết Minh Video Demo Ngắn (EdgeGuard NIDS - CE340)

> **Video gốc tham chiếu:** `export-1796537817455.mp4` (`02:00` / `120s`, `60fps`)
> **Mục đích:** Dùng để lồng tiếng trực tiếp vào video khi trình chiếu ở Slide 12 (giọng nói tự nhiên như đang thuyết trình và thao tác trực tiếp trước lớp).
> **Nhịp nói thiết kế:** Tổng ~209 từ cho `120s` (khoảng `100 - 105 từ/phút`), tốc độ chậm rãi, có khoảng thở ở các nhịp đứng đợi và chuyển tab.
> **Xưng hô:** Người nói xưng `em / tụi em / nhóm em`, gọi `Thầy và các bạn`.

---

## 1. Mở Ứng Dụng Từ Thanh Menu, Xem Radar & Tạm Dừng / Bật Lại (`00:00 - 00:18` | `~34 từ`)

- **Thao tác video:**
  - `00:00 - 00:03`: Đưa chuột lên thanh menu bar góc trên phải bấm mở popover **EdgeGuard NIDS** (`NETWORK SECURE`).
  - `00:03 - 00:11`: Rê chuột quanh vòng tròn radar xanh ngọc đang tỏa sóng và các thông số lưu lượng.
  - `00:11.5 - 00:14`: Bấm **Pause Protection** (radar đứng lại màu xám) rồi bấm **Resume Protection** (bật xanh trở lại).
  - `00:14.5 - 00:18`: Rê qua icon Nhật ký và bấm icon **Bánh răng** mở cửa sổ **Preferences**.
- **Lời dẫn:**
  > *"Đây là ứng dụng EdgeGuard ở thanh menu phía trên. Khi mở lên, vòng radar sẽ tỏa sóng theo lưu lượng mạng, em có thể tạm dừng hoặc bật lại bảo vệ ngay, rồi mở phần Cài đặt bên góc phải."*

---

## 2. Cấu Hình Lõi AI Biên, Card Mạng, Độ Nhạy & Song Ngữ (`00:18 - 00:41.5` | `~37 từ`)

- **Thao tác video:**
  - `00:18.5 - 00:23.5`: Tab **General** hiển thị `EdgeGuard Active (1D-CNN INT8)` và `ONNX Runtime CPU (<0.5ms SLA)`.
  - `00:23.5 - 00:27.5`: Mở danh sách **Monitored Network Adapter** (`en0 - Wi-Fi` và `Simulation Mode`).
  - `00:28 - 00:31`: Mở **PortScan Detection Sensitivity** (`2 / 3 / 5 flows`).
  - `00:31.5 - 00:37.5`: Đổi **Interface Language** sang `Tiếng Việt (vi)` rồi quay lại `English (en)`.
  - `00:38 - 00:41.5`: Rê qua 3 tùy chọn bên dưới (tùy chọn tự động chặn đang tắt).
- **Lời dẫn:**
  > *"Ở tab General, mô hình 1D-CNN chạy ngoại tuyến hoàn toàn trên CPU. Tụi em chọn được card Wi-Fi thật, chỉnh độ nhạy phát hiện, đổi ngôn ngữ Việt - Anh trực tiếp, và đang tắt tự động chặn để lát thao tác chặn tay."*

---

## 3. Xem Nhật Ký Luồng, Các Tab Cấu Hình & Chờ Quét Qua Wi-Fi (`00:41.5 - 01:08` | `~44 từ`)

- **Thao tác video:**
  - `00:41.5 - 00:48.5`: Qua tab **Forensic Logs** (các luồng TCP đang ở trạng thái `BENIGN 100.0%`).
  - `00:48.5 - 00:52`: Qua tab **Blocked IPs** (`Active blocks: 0`).
  - `00:52.5 - 01:00.5`: Lướt nhanh qua tab **Feedback** và **Advanced** (thống kê, `Split Tunnel`, nút test).
  - `01:00.5 - 01:08`: Quay lại **Blocked IPs**, giữ màn hình chờ máy khác thực hiện quét cổng thật qua Wi-Fi.
- **Lời dẫn:**
  > *"Tab Forensic Logs ghi lại các luồng bình thường là Benign, còn Blocked IPs đang trống. Bên Advanced có thêm thống kê và Split Tunnel để bỏ qua IP tin cậy. Giờ em giữ màn hình chờ một máy khác quét cổng thật qua Wi-Fi."*

---

## 4. Phát Hiện Quét Cổng (`INTRUSION ALERT!`) & Bấm Chặn IP (`01:08.5 - 01:41.5` | `~58 từ`)

- **Thao tác video:**
  - `01:08.5 - 01:29.5`: Máy tấn công (`192.168.1.136`) quét cổng qua Wi-Fi. Popover bật đỏ **INTRUSION ALERT!**, ghim cảnh báo `PortScan detected from IP: 192.168.1.136` kèm nút **Block IP Now** (máy quay zoom cận ở `01:19.5`).
  - `01:29.5 - 01:30`: Bấm **Block IP Now** -> nút đổi thành `IP Isolated (Blocked)`, bảng **Blocked IPs** nhảy `Active blocks: 1` với dòng `192.168.1.136 | PortScan (3 ports) | Blocked`.
  - `01:32 - 01:41.5`: Bấm **Refresh** xác nhận danh sách chặn.
- **Lời dẫn:**
  > *"Khi máy kia quét tới, app đợi luồng kết thúc rồi mới phân loại, gom đủ 3 luồng quét trong 3 giây thì lập tức bật đỏ `INTRUSION ALERT!` và báo IP `192.168.1.136`. Bây giờ em bấm `Block IP Now` để tường lửa cô lập ngay địa chỉ này. Bên bảng `Blocked IPs` cũng cập nhật `192.168.1.136` đang bị chặn."*

---

## 5. Truy Vết Nhật Ký Pháp Y, Lọc Mối Đe Dọa & Gỡ Chặn (`01:41.5 - 02:00` | `~36 từ`)

- **Thao tác video:**
  - `01:41.5 - 01:49.5`: Qua tab **Forensic Logs** xem loạt luồng đỏ `PORTSCAN` từ `192.168.1.136`.
  - `01:50 - 01:53.5`: Bấm bộ lọc `All Verdicts` -> chọn `Threats Only (PortScan)` rồi trả về `All Verdicts`.
  - `01:55.5 - 02:00`: Quay lại **Blocked IPs**, bấm **Unblock** cho `192.168.1.136` -> `Active blocks: 0`.
- **Lời dẫn:**
  > *"Bên Forensic Logs có đầy đủ vết các luồng quét và lọc riêng được mối đe dọa. Cuối cùng em vào Blocked IPs bấm Unblock để gỡ chặn. Phần demo của nhóm em xin hết ạ."*
