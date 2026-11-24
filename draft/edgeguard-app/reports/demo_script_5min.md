# Kịch Bản Chi Tiết Video Demo Nghiệm Thu Đồ Án EdgeGuard NIDS (5 Phút)

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện (50% - 50%):**  
> - Bùi Thị Mỷ Cẩm (`25730013`): Thuyết minh giọng đọc & Kiến trúc mô hình AI biên  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Bắt gói tin & Điều phối diễn tập  

---

## 1. Phân Bổ Thời Gian & Phân Vai (5 Phút)

| Thời Gian | Tiêu Đề Phân Cảnh | Người Thuyết Minh | Hành Động Kỹ Thuật (Console & GUI) |
| :--- | :--- | :---: | :--- |
| **00:00 - 00:45** | Bối cảnh Wi-Fi Quán Cafe & Khởi Động Bảo Vệ | Bùi Thị Mỷ Cẩm | Chạy `main.py`, icon khay hệ thống chuyển màu XANH LÁ (`SECURE`). Luồng HTTP/DNS quán cafe sinh đều đặn. |
| **00:45 - 01:30** | Kẻ Tấn Công Thăm Dò Cổng Đơn Lẻ (Reconnaissance) | Bùi Thị Mỷ Cẩm | Nhấn Enter chuyển Cảnh 2: Kích hoạt `WARN:192.168.1.189`. Icon chuyển VÀNG CAM (`MONITORING`), popup hiển thị trạng thái giám sát. |
| **01:30 - 02:30** | Đợt Tấn Công Quét Cổng Dồn Dập & Phản Ứng Tức Thì | Bùi Thị Mỷ Cẩm | Nhấn Enter chuyển Cảnh 3: Kích hoạt `ATTACK:192.168.1.189`. Icon đỏ rực (`ALERT`), chuông Ping vang lên, Tường lửa tự động cô lập IP. |
| **02:30 - 03:15** | Khôi Phục An Toàn & Dỡ Bỏ Lệnh Chặn Tường Lửa | Bùi Thị Mỷ Cẩm | Nhấn Enter chuyển Cảnh 4: Kích hoạt `RESET`. Tường lửa unblock IP, xóa cache, hệ thống trở về trạng thái XANH LÁ an toàn. |
| **03:15 - 04:00** | Đối Chứng Thực Nghiệm Định Lượng (FP32 vs INT8) | Bùi Thị Mỷ Cẩm | Mở bảng đối chứng benchmark: Mô hình 15.8 KB (giảm 74.2%), độ trễ 0.448ms, RAM 42.1 MB. |
| **04:00 - 05:00** | Đánh Giá Toàn Diện & Kết Luận Đồ Án | Bùi Thị Mỷ Cẩm | Tóm tắt ưu thế Edge AI không phụ thuộc đám mây; cảm ơn ThS. Phan Đình Duy và hội đồng bảo vệ. |

---

## 2. Lời Thoại Thuyết Minh Chi Tiết Từng Phân Cảnh

### Cảnh 1: Bối cảnh Wi-Fi Quán Cafe & Khởi Động Bảo Vệ (00:00 - 00:45)
* **Giọng đọc Cẩm:**  
  "Kính chào Thầy Phan Đình Duy và các bạn! Khi làm việc tại các quán cafe công cộng, thiết bị của chúng ta liên tục kết nối vào các mạng Wi-Fi mở tiềm ẩn nguy cơ bị kẻ xấu dò quét và nghe lén dữ liệu.  
  Hôm nay, nhóm 06 xin giới thiệu EdgeGuard NIDS: giải pháp trí tuệ nhân tạo biên chạy hoàn toàn cục bộ trên máy tính cá nhân mà không gửi bất kỳ gói tin nào lên đám mây.  
  Trên màn hình bên phải, EdgeGuard NIDS đang hoạt động ở trạng thái XANH LÁ an toàn. Phía bên trái, hệ thống giả lập đang tái hiện lưu lượng mạng duyệt web, xem tin tức và tra cứu DNS điển hình của một quán cafe."

### Cảnh 2: Kẻ Tấn Công Thăm Dò Cổng Đơn Lẻ (00:45 - 01:30)
* **Giọng đọc Cẩm:**  
  "Bây giờ, một kẻ tấn công mang địa chỉ IP 192.168.1.189 trong cùng mạng Wi-Fi bắt đầu thăm dò nhẹ một cổng dịch vụ của chúng ta.  
  Nhờ cơ chế Debounce thông minh với ngưỡng 3 cổng trong 3 giây, EdgeGuard không vội vàng phát chuông báo động giả làm gián đoạn người dùng.  
  Thay vào đó, biểu tượng khay hệ thống chuyển sang màu VÀNG CAM: trạng thái Đang Giám Sát Luồng. Mọi gói tin nghi vấn đều được ghi nhận âm thầm vào bảng Forensic để theo dõi hành vi tiếp theo."

### Cảnh 3: Đợt Tấn Công Quét Cổng Dồn Dập & Phản Ứng Tức Thì (01:30 - 02:30)
* **Giọng đọc Cẩm:**  
  "Ngay sau đó, kẻ tấn công leo thang gửi dồn dập các gói tin TCP SYN rà quét các cổng trọng yếu: 22 SSH, 80 HTTP, 443 HTTPS, 8080 Web-Alt và 3389 Remote Desktop!  
  *(Tiếng chuông native Ping phát ra từ hệ thống)*  
  Ngay lập tức, mô hình 1D-CNN INT8 nhận diện hành vi PortScan với độ tin cậy lên tới 99.4% chỉ trong 0.45 mili-giây.  
  Biểu tượng đổi sang màu ĐỎ cảnh báo, popup bung nở hoa và tường lửa tự động kích hoạt cô lập địa chỉ IP của kẻ tấn công, bảo vệ máy tính an toàn tuyệt đối!"

### Cảnh 4: Khôi Phục An Toàn & Dỡ Bỏ Lệnh Chặn Tường Lửa (02:30 - 03:15)
* **Giọng đọc Cẩm:**  
  "Sau khi mối đe dọa kết thúc, quy trình phục hồi an toàn Clean Teardown tự động diễn ra: tường lửa dỡ bỏ quy tắc chặn IP, xóa sạch bộ đệm đe dọa và đưa hệ thống trở lại trạng thái XANH LÁ bình thường.  
  Quy trình này đảm bảo không gây gián đoạn kết nối mạng thực tế của người dùng và không để lại bất kỳ rác cấu hình nào trên hệ điều hành."

### Cảnh 5: Đối Chứng Thực Nghiệm Định Lượng (03:15 - 04:00)
* **Giọng đọc Cẩm:**  
  "Để đạt được hiệu năng thời gian thực này, nhóm đã tối ưu hóa mô hình qua kỹ thuật lượng tử hóa INT8 sau huấn luyện:  
  Kích thước mô hình giảm từ 61.3 KB xuống chỉ còn 15.8 KB (tiết kiệm 74.2% dung lượng lưu trữ).  
  Độ trễ suy luận đạt 0.448 mili-giây trên CPU đơn luồng, hoàn toàn vượt chỉ tiêu dưới 1 mili-giây của môn học.  
  Bộ nhớ RAM tiêu thụ duy trì ở mức 42.1 MB và phụ tải CPU chỉ xấp xỉ 1.8%."

### Cảnh 6: Đánh Giá Toàn Diện & Kết Luận Đồ Án (04:00 - 05:00)
* **Giọng đọc Cẩm:**  
  "EdgeGuard NIDS đã chứng minh rằng: Trí tuệ nhân tạo hoàn toàn có thể thực thi mạnh mẽ, chính xác và tức thời trực tiếp trên thiết bị biên mà không phụ thuộc vào kết nối Internet hay máy chủ đám mây đắt đỏ.  
  Nhóm 06 xin chân thành cảm ơn Thầy Phan Đình Duy đã tận tình hướng dẫn và định hướng chuyên môn trong suốt học phần CE340. Nhóm xin sẵn sàng lắng nghe câu hỏi và nhận xét từ Thầy!"
