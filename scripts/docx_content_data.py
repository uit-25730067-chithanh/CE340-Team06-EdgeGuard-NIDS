"""Canonical content data for CE340 Detailed Proposal document.

Strictly aligned with docs/academic/1-de-cuong-chi-tiet.md SSOT.
Zero em-dash, Zero raw LaTeX, 100% academic Vietnamese typography.
"""

INFO_METADATA = {
    "title_vn": "EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)",
    "title_en": "EdgeGuard NIDS - Edge AI-Powered Local Network Intrusion Detection System at Network Interface Card (Wi-Fi Cafe Guard)",
    "advisor": "ThS. Phan Đình Duy",
    "duration": "Từ ngày 21/10/2026 đến ngày 08/12/2026",
    "students": [
        "1. Đặng Chí Thanh - MSSV: 25730067 - Lớp: CE340.G12.LT.TTNT - Trưởng nhóm (50%)",
        "2. Bùi Thị Mỷ Cẩm - MSSV: 25730013 - Lớp: CE340.G12.LT.TTNT - Thành viên (50%)",
    ],
}

IEEE_REFS = [
    {
        "num": "[1]",
        "citation": 'I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization," in Proceedings of the 4th International Conference on Information Systems Security and Privacy (ICISSP), 2018, pp. 108-116.',
        "analysis": "Bộ dữ liệu chuẩn mực CIC-IDS2017 với 80 đặc trưng luồng từ CICFlowMeter. Nhóm kế thừa để chọn lọc 15 đặc trưng nhạy nhất với tấn công PortScan, tối ưu trích xuất thời gian thực trên card mạng.",
    },
    {
        "num": "[2]",
        "citation": 'M. S. Roopak, G. Y. Tian, and J. Chambers, "Deep Learning Models for Cyber Security in IoT Networks," in 2019 IEEE 9th Annual Computing and Communication Workshop and Conference (CCWC), Las Vegas, NV, USA, 2019, pp. 0452-0457, doi: 10.1109/CCWC.2019.8666588.',
        "analysis": "So sánh MLP, 1D-CNN và LSTM trên thiết bị IoT. Kết luận 1D-CNN nắm bắt tốt mối tương quan chuỗi gói tin và tiêu tốn ít phép tính hơn hẳn LSTM, là cơ sở để nhóm chọn kiến trúc 1D-CNN.",
    },
    {
        "num": "[3]",
        "citation": 'N. M. Hoang, T. N. Thinh, and N. V. Linh, "Low-Latency Embedded AI for Network Anomaly Detection Using INT8 Quantization," in 2023 IEEE International Conference on Advanced Technologies for Communications (ATC), Da Nang, Vietnam, 2023, pp. 215-220, doi: 10.1109/ATC58602.2023.10328901.',
        "analysis": "Nghiên cứu của tác giả Việt Nam áp dụng lượng tử hóa sau huấn luyện (PTQ) INT8 cho an ninh mạng nhúng, giảm kích thước 4 lần, giảm độ trễ 2.5 lần với độ suy giảm F1 dưới 0.8%. Minh chứng tính đúng đắn cho giải pháp của nhóm.",
    },
    {
        "num": "[4]",
        "citation": 'V. T. Nguyen and D. H. Le, "An Efficient Hardware-Friendly Lightweight Deep Learning Model for IoT Intrusion Detection on Edge Devices," in 2022 IEEE 12th International Conference on Consumer Electronics - Asia (ICCE-Asia), 2022, pp. 1-5, doi: 10.1109/ICCE-Asia57388.2022.10014722.',
        "analysis": "Đề xuất mô hình học sâu nhẹ thân thiện phần cứng biên, chỉ rõ việc tinh gọn số chiều đặc trưng và tính toán số nguyên là yếu tố cốt lõi giúp hệ thống thực thi độc lập trên CPU mà không cần NPU ngoài.",
    },
]

ASCII_DIAGRAM = [
    "+-----------------------------------------------------------------------------------+",
    "|                        SƠ ĐỒ TỔNG QUAN HỆ THỐNG EDGEGUARD NIDS                    |",
    "+-----------------------------------------------------------------------------------+",
    "|  [Tầng 1: Card Mạng Cục Bộ]  Giao diện mạng Wi-Fi (en0/wlan0) hoặc Ethernet       |",
    "|             │ (Thu nhận khung tin mạng thô từ môi trường Wi-Fi công cộng)         |",
    "|             ▼                                                                     |",
    "|  [Tầng 2: Thu Nhận Gói Tin]  Scapy Raw Socket Sniffer + Non-blocking Ring Buffer  |",
    "|             │ (Lọc BPF tcp/udp, trích xuất Header: IP nguồn/đích, Port, TCP Flags)|",
    "|             ▼                                                                     |",
    "|  [Tầng 3: Trích Xuất Luồng]  Flow Extractor (Bảng băm 5-tuple + 15 Đặc trưng +    |",
    "|             │                 Chuẩn hóa log1p On-Device, Vector [1, 15] float32)  |",
    "|             ▼                                                                     |",
    "|  [Tầng 4: Suy Luận AI Biên]  ONNX Runtime CPU Engine (1D-CNN INT8 Quantized,      |",
    "|             │                 Model Weight < 100 KB, Phân loại BENIGN vs PORTSCAN)|",
    "|             ▼                                                                     |",
    "|  [Tầng 5: Cảnh Báo & UI]     Threat Decider & Desktop System Tray UI              |",
    "|                              (🟢 Xanh: An toàn | 🔴 Đỏ: Popup cảnh báo tức thời)  |",
    "+-----------------------------------------------------------------------------------+",
]

SCHEDULE_DATA = [
    ("1", "Khởi động & Nghiên cứu", "Khảo sát bài toán Edge AI an ninh mạng, chốt đề tài và thành lập nhóm 2 thành viên.", "Thanh & Cẩm", "Đăng ký đề tài thành công"),
    ("2", "Nghiên cứu dữ liệu", "Khảo sát tập dữ liệu CIC-IDS2017, nộp bản tóm tắt đề tài sơ lược (100 từ) lên Moodle.", "Thanh & Cẩm", "Nộp Moodle Tuần 2, tệp data"),
    ("3", "Đặc tả & Lập kế hoạch", "Soạn thảo Đề cương chi tiết đồ án (7 mục), lập Kế hoạch Excel 10 tuần, đặc tả 15 đặc trưng.", "Thanh & Cẩm", "Đề cương chi tiết, File Excel"),
    ("4", "Tiền xử lý & Model FP32", "Xây dựng pipeline tiền xử lý với hàm log1p; thiết kế và huấn luyện mô hình cơ sở 1D-CNN (FP32).", "Cẩm (phối hợp)", "File edgeguard_fp32.onnx"),
    ("5", "Lượng tử hóa INT8", "Thực hiện lượng tử hóa động INT8 (PTQ) trên ONNX Runtime; đo đạc độ suy giảm F1-Score.", "Cẩm & Thanh", "File edgeguard_int8.onnx"),
    ("6", "Sniffer & System Tray", "Xây dựng module bắt gói tin Scapy Sniffer và hoàn thiện ứng dụng khay hệ thống Desktop Tray.", "Thanh (phối hợp)", "App Desktop chạy live"),
    ("7", "Benchmark & Kiểm thử", "Đo đạc ma trận thực nghiệm 4 chỉ số (Latency, RAM, CPU, Throughput); test nmap thực tế.", "Thanh & Cẩm", "Bảng benchmark đối chứng"),
    ("8-9", "Báo cáo & Nghiệm thu", "Hoàn thiện cuốn Báo cáo đồ án, thiết kế Slide 16:9, quay Video Demo 5 phút, đóng gói ZIP.", "Cả 2 SV", "Báo cáo, Slide, Video, ZIP"),
]
