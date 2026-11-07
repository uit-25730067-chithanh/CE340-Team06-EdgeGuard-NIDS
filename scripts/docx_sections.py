"""Section builders part 1 (Sections 1, 2, 3) for Table 1 Row 5.

Implements Literature Review with 4 IEEE citations, Objectives, and Methodology.
"""

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_content_data import ASCII_DIAGRAM, IEEE_REFS
from docx_helpers import add_code_block, add_rich_paragraph, add_styled_paragraph


def build_literature_review(cell):
    """Render Section 1: Literature Review, Background, and Solution Diagram."""
    add_styled_paragraph(cell, "1. Tổng quan đề tài (Literature Review)", bold=True, size_pt=13.0, space_before=6.0, space_after=3.0)

    add_styled_paragraph(cell, "1.1. Bối cảnh thực tế và lý do chọn đề tài", bold=True, italic=True, size_pt=13.0, space_before=4.0, space_after=2.0)
    p1 = (
        "Đề tài xuất phát trực tiếp từ thói quen sinh hoạt và học tập thực tế của sinh viên và người làm việc từ xa (remote work, hybrid study). "
        "Mọi người thường xuyên mang laptop ra quán cà phê, trà đá vỉa hè, thư viện hay sân bay làm việc, kết nối vào mạng Wi-Fi công cộng mở hoặc điểm phát 4G. "
        "Môi trường mạng này tiềm ẩn rủi ro lớn do thiếu cơ chế cách ly client (Client Isolation), khiến bất kỳ ai trong cùng subnet đều có thể rà quét IP "
        "và thực hiện các kỹ thuật quét cổng thám sát ngầm (nmap -sS, nmap -sT) để tìm kiếm các cổng dịch vụ đang mở trên máy cá nhân."
    )
    add_styled_paragraph(cell, p1, size_pt=13.0, space_after=3.0)

    p2 = (
        "Các giải pháp NIDS truyền thống (Snort, Zeek) quá nặng nề để chạy thường trực trên laptop cá nhân, trong khi giải pháp an ninh đám mây (Cloud NIDS) "
        "vừa gây độ trễ đường truyền lớn (30 - 150 ms) vừa vi phạm quyền riêng tư khi chuyển dữ liệu cá nhân ra máy chủ ngoài. "
        "Lấy cảm hứng từ cơ chế hoạt động nhẹ nhàng của tiện ích AdGuard (lọc cục bộ on-device, không đơ máy, không hao pin) kết hợp định hướng từ bài giảng "
        "môn CE340 của ThS. Phan Đình Duy (xem laptop cá nhân là thiết bị biên, tận dụng card mạng làm cảm biến thu nhận gói tin và áp dụng lượng tử hóa INT8), "
        "nhóm đề xuất giải pháp EdgeGuard NIDS: Tiện ích AI biên gọn nhẹ chạy dưới khay hệ thống, phân loại xâm nhập On-Device trên CPU bằng 1D-CNN INT8, "
        "cam kết 100% Zero-Cloud, Zero-Sensor và cảnh báo tức thời."
    )
    add_styled_paragraph(cell, p2, size_pt=13.0, space_after=3.0)

    add_styled_paragraph(cell, "1.2. Khảo cứu tài liệu học thuật và các giải pháp mã nguồn mở liên quan", bold=True, italic=True, size_pt=13.0, space_before=4.0, space_after=2.0)
    p_hf = (
        "Khảo sát trên cộng đồng mã nguồn mở và nền tảng Hugging Face cho thấy hầu hết mô hình NIDS hiện hữu đều là các mạng nơ-ron phức tạp phục vụ server có GPU mạnh, "
        "rất hiếm giải pháp tối ưu cho suy luận CPU thời gian thực trên máy trạm cá nhân. Nhóm kế thừa các công trình uy tín thuộc hệ thống IEEE:"
    )
    add_styled_paragraph(cell, p_hf, size_pt=13.0, space_after=2.0)

    for ref in IEEE_REFS:
        runs = [
            (f"- Tài liệu tham khảo {ref['num']}: ", True, False, 13.0),
            (ref["citation"] + " ", False, True, 12.0),
            ("Phân tích áp dụng: " + ref["analysis"], False, False, 13.0),
        ]
        add_rich_paragraph(cell, runs, space_after=2.0)

    add_styled_paragraph(cell, "1.3. Xác định vấn đề cần giải quyết và Sơ đồ giải pháp", bold=True, italic=True, size_pt=13.0, space_before=4.0, space_after=2.0)
    p3 = (
        "Đề tài giải quyết 3 vấn đề kỹ thuật trọng tâm: (1) Thu thập và rút gọn đặc trưng luồng mạng on-device qua bộ lọc BPF tcp/udp, bảng băm 5-tuple và chuẩn hóa log1p; "
        "(2) Nén mô hình bằng lượng tử hóa INT8 trên ONNX Runtime CPU luồng đơn tuần tự (intra_op_num_threads = 1); "
        "(3) Xây dựng ứng dụng khay hệ thống (Desktop System Tray) siêu nhẹ (RAM ≤ 10 MB, CPU < 1.5%), kích hoạt popup native cảnh báo khi có đợt quét cổng."
    )
    add_styled_paragraph(cell, p3, size_pt=13.0, space_after=3.0)

    add_code_block(cell, ASCII_DIAGRAM, size_pt=8.5)


def build_objectives(cell):
    """Render Section 2: General and Quantitative Objectives."""
    add_styled_paragraph(cell, "2. Mục tiêu của đề tài", bold=True, size_pt=13.0, space_before=6.0, space_after=3.0)

    add_styled_paragraph(cell, "2.1. Mục tiêu tổng quát", bold=True, italic=True, size_pt=13.0, space_before=4.0, space_after=2.0)
    p_obj = (
        "Xây dựng thành công ứng dụng an ninh mạng biên EdgeGuard NIDS chạy thường trực dưới khay hệ thống trên máy tính cá nhân, "
        "hoạt động theo cơ chế giám sát cục bộ (100% Zero-Cloud, Zero-Sensor), tự động phát hiện và cảnh báo sớm các hành vi quét cổng thám sát (PortScan) "
        "từ mạng Wi-Fi công cộng mà không làm chậm máy, bảo vệ quyền riêng tư và tiêu tốn tối thiểu tài nguyên."
    )
    add_styled_paragraph(cell, p_obj, size_pt=13.0, space_after=3.0)

    add_styled_paragraph(cell, "2.2. Mục tiêu định lượng cụ thể", bold=True, italic=True, size_pt=13.0, space_before=4.0, space_after=2.0)
    objs = [
        "1. Dữ liệu & Đặc trưng: Xây dựng pipeline trích xuất 15 chiều đặc trưng luồng mạng 2 chiều thời gian thực kết hợp chuẩn hóa log1p(x) = ln(1 + x) on-device.",
        "2. Mô hình cơ sở FP32: Thiết kế mạng 1D-CNN trên PyTorch đạt Accuracy ≥ 98.0% và F1-Score ≥ 98.0% trên tập kiểm định CIC-IDS2017.",
        "3. Tối ưu hóa lượng tử hóa INT8: Nén mô hình sang định dạng ONNX QUInt8, dung lượng file < 100.0 KB (thực tế ~78 KB, nén > 3.6x), F1-Score cam kết ≥ 95.0% (suy giảm < 1.0%).",
        "4. Hiệu năng suy luận CPU: Độ trễ trung bình < 1.50 ms/flow trên CPU thông thường, thông lượng suy luận > 800 flows/giây.",
        "5. Tiêu tốn tài nguyên máy tính: Mức tiêu thụ bộ nhớ RAM cư trú ≤ 10.0 MB và tỷ lệ chiếm dụng CPU khi chạy nền < 1.5%.",
        "6. Trải nghiệm người dùng: Ứng dụng Desktop System Tray phản hồi 2 trạng thái (Xanh - An toàn, Đỏ - Báo động) và kích hoạt popup native trong < 3.0 giây khi phát hiện đợt quét cổng.",
    ]
    for o in objs:
        add_styled_paragraph(cell, f"- {o}", size_pt=13.0, space_after=2.0)


def build_methodology(cell):
    """Render Section 3: Research, Experimental, and Evaluation Methodology."""
    add_styled_paragraph(cell, "3. Phương pháp thực hiện", bold=True, size_pt=13.0, space_before=6.0, space_after=3.0)
    methods = [
        ("3.1. Phương pháp nghiên cứu tài liệu: ", "Nghiên cứu giao thức TCP/IP, cấu trúc gói tin IPv4/TCP flags, nguyên lý quét cổng nmap; khảo cứu dataset CIC-IDS2017, công cụ CICFlowMeter; tìm hiểu kiến trúc lọc cục bộ (AdGuard) và kỹ thuật lượng tử hóa động PTQ INT8 trên ONNX Runtime."),
        ("3.2. Phương pháp thực nghiệm: ", "Lập trình bắt gói tin tầng mạng bằng Scapy (bộ lọc BPF tcp/udp) với cấu trúc Ring Buffer không chặn; quản lý luồng 5-tuple với timeout 3.0 giây; huấn luyện 1D-CNN trên PyTorch, xuất đồ thị ONNX và lượng tử hóa sang QUInt8; phát triển ứng dụng Desktop khay hệ thống đa luồng."),
        ("3.3. Phương pháp kiểm thử và đánh giá: ", "Kiểm thử offline trên tập kiểm định cân bằng CIC-IDS2017 (Accuracy, Precision, Recall, F1); đo đạc hiệu năng tự động bằng script measure_latency.py trên 1,000 mẫu (Latency P50/P90/P99, RAM, CPU); kiểm thử thực tế tại bàn 0 VNĐ bằng kịch bản quét nmap thật giữa 2 máy tính trên cùng mạng Wi-Fi."),
    ]
    for title, desc in methods:
        runs = [(title, True, True, 13.0), (desc, False, False, 13.0)]
        add_rich_paragraph(cell, runs, space_after=2.5)
