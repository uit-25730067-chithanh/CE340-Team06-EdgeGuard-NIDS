"""Section builders part 2 (Sections 4, 5, 6) for Table 1 Row 5.

Implements the 5 Main Contents, Scope (Limits), and Expected Outcomes.
All typography strictly standardized to 13pt Times New Roman matching master template.
"""

from docx_helpers import add_rich_paragraph, add_styled_paragraph


def build_main_contents(cell):
    """Render Section 4: 5 Main Contents."""
    add_styled_paragraph(cell, "Các nội dung chính:", bold=True, size_pt=13.0, space_before=4.0, space_after=2.0)

    contents = [
        (
            "Nội dung 1: Khảo sát thực tế bài toán an ninh Wi-Fi cá nhân, phân tích tập dữ liệu CIC-IDS2017 và đặc tả 15 đặc trưng luồng mạng",
            "Khảo sát các nguy cơ an ninh khi làm việc từ xa trên Wi-Fi quán cà phê và nguyên lý quét cổng nmap; khảo cứu dataset CIC-IDS2017; chọn lọc 15 đặc trưng luồng mạng tối ưu cho thiết bị biên.",
            "Nghiên cứu bài giảng Buổi 1, 3 môn CE340 và bài báo IEEE; dùng Pandas/Scikit-Learn phân tích tương quan đặc trưng; tích hợp hàm chuẩn hóa phi tuyến log1p(x) = ln(1 + x) trực tiếp trên máy.",
            "Báo cáo tổng quan thực tế; bản đặc tả kỹ thuật 15 chiều đặc trưng biên; tập dữ liệu tiền xử lý cân bằng (Balanced Dataset 2,000 mẫu) sẵn sàng huấn luyện.",
        ),
        (
            "Nội dung 2: Xây dựng module bắt gói tin thời gian thực từ card mạng và module trích xuất đặc trưng luồng (Packet Sniffer & Flow Extractor)",
            "Phát triển module bắt gói tin thời gian thực từ giao diện card mạng Wi-Fi/Ethernet; xây dựng module quản lý luồng hai chiều và trích xuất vector 15 đặc trưng.",
            "Lập trình bắt gói bằng Scapy (BPF tcp or udp) kết hợp Ring Buffer chống tràn bộ đệm; quản lý luồng 5-tuple với timeout 3.0 giây; tích hợp bộ phát luồng mô phỏng hỗ trợ kiểm thử không cần root.",
            "Module sniffer.py bắt gói ổn định trên card mạng; module flow_extractor.py trích xuất vector [1, 15] với độ trễ dưới 0.5 ms/flow.",
        ),
        (
            "Nội dung 3: Thiết kế, huấn luyện mô hình học sâu 1D-CNN và tối ưu hóa lượng tử hóa INT8 ONNX Runtime CPU",
            "Thiết kế cấu trúc mạng 1D-CNN phân loại luồng mạng; huấn luyện mô hình cơ sở FP32 trên PyTorch; lượng tử hóa mô hình sang định dạng số nguyên 8-bit INT8 và đóng gói bằng chuẩn ONNX.",
            "Xây dựng mạng 1D-CNN gọn nhẹ (Conv1D, BatchNorm, ReLU, FC); huấn luyện với hàm mất mát Cross-Entropy và Adam; xuất đồ thị ONNX tĩnh; dùng onnxruntime.quantization lượng tử hóa sang QUInt8; cấu hình intra_op_num_threads = 1.",
            "Cặp mô hình AI đối chứng: edgeguard_fp32.onnx (~282 KB) và edgeguard_int8.onnx (< 100 KB, thực tế ~78 KB) đạt F1-Score ≥ 95.0%, độ trễ suy luận < 1.50 ms/flow trên CPU.",
        ),
        (
            "Nội dung 4: Tích hợp hệ thống EdgeGuard NIDS và phát triển giao diện người dùng khay hệ thống (Desktop System Tray UI)",
            "Ghép nối các khối chức năng thành pipeline hoàn chỉnh: Bắt gói → Trích xuất luồng → Suy luận ONNX → Cảnh báo; xây dựng ứng dụng khay hệ thống trực quan cho người dùng.",
            "Phân tách đa luồng (Worker Thread bắt gói/suy luận, Main Thread hiển thị GUI); bộ quy tắc Threat Decider kích hoạt báo động khi số luồng PortScan vượt ngưỡng syn_alert_threshold = 10; đổi màu biểu tượng và popup native.",
            "Ứng dụng Desktop EdgeGuard NIDS hoàn chỉnh, vận hành ổn định trên máy tính cá nhân; tiêu thụ RAM thực tế ≤ 10.0 MB và CPU < 1.5%.",
        ),
        (
            "Nội dung 5: Thực nghiệm đo đạc hiệu năng đối chứng, kiểm thử tấn công thực tế, viết báo cáo học thuật và đóng gói sản phẩm",
            "Đo đạc thực nghiệm toàn diện các chỉ số đối chứng giữa FP32 và INT8; thực hiện kịch bản kiểm thử tấn công nmap thật; soạn thảo trọn bộ hồ sơ học thuật UIT và đóng gói sản phẩm nghiệm thu.",
            "Chạy script measure_latency.py trên 1,000 mẫu để lấy số liệu benchmark 4 chỉ số (Latency, Model Size, RAM, CPU); thiết lập kịch bản 0 VNĐ tại bàn với 2 laptop cùng Wi-Fi; kiểm định 7 tầng bằng verify_final.py và đóng gói submit package.",
            "Bảng số liệu benchmark thực nghiệm định lượng; trọn bộ hồ sơ học thuật hợp lệ; tệp nén bàn giao submit/25730067_25730013.zip đạt 100% tiêu chuẩn kiểm định tự động.",
        ),
    ]

    for title, what, how, result in contents:
        add_styled_paragraph(cell, title, bold=True, size_pt=13.0, space_before=3.0, space_after=1.0)
        add_rich_paragraph(cell, [("- Thực hiện cái gì: ", True, False, 13.0), (what, False, False, 13.0)], space_after=1.0)
        add_rich_paragraph(cell, [("- Thực hiện như thế nào: ", True, False, 13.0), (how, False, False, 13.0)], space_after=1.0)
        add_rich_paragraph(cell, [("- Dự kiến kết quả: ", True, False, 13.0), (result, False, False, 13.0)], space_after=2.0)


def build_scope(cell):
    """Render Section 5: Scope and Limits."""
    add_styled_paragraph(cell, "Giới hạn của đề tài:", bold=True, size_pt=13.0, space_before=4.0, space_after=2.0)
    scopes = [
        ("Về phần cứng và nền tảng thực thi: ", "Tập trung nghiên cứu trên máy tính cá nhân (laptop/desktop x86_64, ARM64 Apple Silicon); toàn bộ quá trình suy luận thực thi 100% trên CPU On-Device, tuyệt đối không dùng GPU hay NPU ngoài; 100% Zero-Cloud (không gửi dữ liệu ra máy chủ ngoài); 100% Zero-Sensor (không dùng cảm biến vật lý hay camera, chỉ dùng card mạng sẵn có)."),
        ("Về chức năng và phạm vi phát hiện xâm nhập: ", "Tập trung giám sát lưu lượng tại card mạng Wi-Fi/Ethernet trong môi trường mạng công cộng; phát hiện chuyên sâu các hành vi quét cổng thám sát (TCP SYN Scan, Connect Scan, Null/FIN Scan) và phân biệt với lưu lượng bình thường (Benign: lướt web, nghe nhạc, họp online); hoạt động ở chế độ phát hiện và cảnh báo sớm qua khay hệ thống, không can thiệp sâu chặn gói firewall để đảm bảo ổn định mạng."),
        ("Về tập dữ liệu nghiên cứu: ", "Sử dụng tập dữ liệu chuẩn quốc tế CIC-IDS2017 (phân bố PortScan và Benign ngày Friday) làm dữ liệu huấn luyện và kiểm định cơ sở; mở rộng kiểm chứng bằng kịch bản quét thực tế bằng nmap thật trên mạng Wi-Fi cục bộ."),
    ]
    for title, desc in scopes:
        runs = [(title, True, False, 13.0), (desc, False, False, 13.0)]
        add_rich_paragraph(cell, runs, space_after=2.0)


def build_expected_outcomes(cell):
    """Render Section 6: Expected Deliverables and Outcomes."""
    add_styled_paragraph(cell, "Kết quả mong đợi:", bold=True, size_pt=13.0, space_before=4.0, space_after=2.0)
    outcomes = [
        ("Về sản phẩm phần mềm và mô hình AI: ", "Cặp mô hình AI nhúng chuẩn ONNX gồm edgeguard_fp32.onnx (~282 KB, F1 ≥ 98%) và edgeguard_int8.onnx (< 100 KB [thực tế ~78 KB], F1 ≥ 95.0%, độ trễ < 1.50 ms/flow trên CPU); ứng dụng Desktop System Tray NIDS chạy ngầm mượt mà, RAM ≤ 10.0 MB, CPU < 1.5%, kích hoạt popup cảnh báo native khi có đợt quét cổng."),
        ("Về số liệu thực nghiệm và bằng chứng khoa học: ", "Bảng số liệu đối chứng thực nghiệm định lượng giữa FP32 và INT8 theo 4 chỉ số (Kích thước nén > 3.6x, Độ trễ < 1.50 ms, RAM ≤ 10 MB, CPU < 1.5%); video clip demo thực nghiệm 5 phút chia đôi màn hình đối chứng trực tiếp giữa máy tấn công nmap và máy nạn nhân cảnh báo."),
        ("Về hồ sơ tài liệu học thuật và đóng gói bàn giao: ", "Trọn bộ hồ sơ học thuật UIT gồm Bản đề cương chi tiết (Word/Markdown), Kế hoạch thực hiện 10 tuần (Excel), Báo cáo tiến độ tuần định kỳ, Cuốn báo cáo đồ án toàn văn (30 - 70 trang, Times New Roman 13pt, dãn dòng 1.3), Bộ slide thuyết trình 16:9; toàn bộ mã nguồn đạt 100% 7 tầng kiểm định verify_final.py và gói bàn giao submit/25730067_25730013.zip sẵn sàng nộp nghiệm thu."),
    ]
    for title, desc in outcomes:
        runs = [(title, True, False, 13.0), (desc, False, False, 13.0)]
        add_rich_paragraph(cell, runs, space_after=2.0)
