"""Slide builders for Slides 01-09 (Cover, Intro, Design, Model, Accuracy)."""

from pathlib import Path
from typing import Callable

from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from slide_style import (
    PALETTE,
    SAFE_W,
    SAFE_X0,
    SlideContext,
    _set_run_font,
    add_card,
    add_image_fit,
    add_slide_title,
    add_stat_tile,
    add_styled_table,
    set_footer,
    set_speaker_notes,
)


def build_slides_part_a(prs, root: Path, register_slide: Callable[[SlideContext], None]) -> None:
    fig_dir = root / "draft" / "edgeguard-app" / "reports" / "figures"
    layout_cover = prs.slide_layouts[0]   # Tiêu đề
    layout_inner = prs.slide_layouts[11]  # Trang trong 1

    # --- Slide 01: Trang Chào Mừng & Bìa Đồ Án ---
    s1 = prs.slides.add_slide(layout_cover)
    ctx1 = SlideContext(s1, 1, [])
    for ph in s1.placeholders:
        idx = ph.placeholder_format.idx
        tf = ph.text_frame
        tf.clear()
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        if idx == 1:
            ph.left, ph.top, ph.width, ph.height = Inches(1.4), Inches(1.65), Inches(10.53), Inches(0.50)
            r = p.add_run()
            r.text = "TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG (CE340.G12.LT.TTNT)"
            _set_run_font(r, 19.5, bold=True, color=PALETTE["blue"])
        elif idx == 2:
            ph.left, ph.top, ph.width, ph.height = Inches(0.80), Inches(2.25), Inches(11.73), Inches(1.55)
            p.space_after = Pt(8)
            r0 = p.add_run()
            r0.text = "EDGEGUARD NIDS"
            _set_run_font(r0, 34, bold=True, color=PALETTE["navy"])
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            r1 = p2.add_run()
            r1.text = "Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng"
            _set_run_font(r1, 22, bold=True, color=PALETTE["navy"])
        elif idx == 4:
            ph.left, ph.top, ph.width, ph.height = Inches(1.5), Inches(4.05), Inches(10.33), Inches(1.30)
            p.space_after = Pt(6)
            r0 = p.add_run()
            r0.text = "GVHD: ThS. Phan Đình Duy"
            _set_run_font(r0, 18, bold=True, color=PALETTE["slate"])
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            r1 = p2.add_run()
            r1.text = "Đặng Chí Thanh (25730067)   |   Bùi Thị Mỷ Cẩm (25730013)"
            _set_run_font(r1, 17, bold=False, color=PALETTE["navy"])
        elif idx == 3:
            ph.left, ph.top, ph.width, ph.height = Inches(3.16), Inches(5.65), Inches(7.0), Inches(0.45)
            r = p.add_run()
            r.text = "Nhóm 6  |  Báo cáo Đồ án Cuối kỳ  |  12/2026"
            _set_run_font(r, 14, bold=True, color=PALETTE["muted"])
    set_speaker_notes(
        s1,
        "Kính chào Thầy Phan Đình Duy và các bạn. Nhóm 6 xin trình bày đồ án CE340: "
        "EdgeGuard NIDS, hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.",
    )
    register_slide(ctx1)

    # --- Slide 02: Giới Thiệu Nhóm & Mục Lục ---
    s2 = prs.slides.add_slide(layout_inner)
    ctx2 = SlideContext(s2, 2, [])
    add_slide_title(ctx2, "Giới thiệu Nhóm 6 & Lộ trình 10 phút", "Mở đầu | 30s")
    set_footer(s2, "Phân vai 50% - 50% (10 phút báo cáo + 5-10 phút Q&A)", slide_num=2)
    add_card(
        ctx2, SAFE_X0, 1.15, 5.85, 3.48,
        "Thành viên thực hiện (Phối hợp 50% - 50%)",
        [
            ("Đặng Chí Thanh (25730067)", "Kiến trúc 5 tầng, bắt gói Scapy (Npcap/BPF), Tray UI & Video Demo."),
            ("Bùi Thị Mỷ Cẩm (25730013)", "Dữ liệu CIC-IDS2017, 1D-CNN, lượng tử hóa INT8, Benchmark & Đo xả pin."),
            ("Phân bổ thời gian", "10 phút trình bày (Thanh 295s + Cẩm 270s + chung 35s) + 5-10p Q&A."),
        ],
        fill=PALETTE["bg_card"], border=PALETTE["border"], font_size=13.2,
    )
    add_card(
        ctx2, SAFE_X0, 4.78, 5.85, 2.00,
        "Thông điệp cốt lõi: Laptop chính là Thiết bị Nhúng",
        [
            ("Lý do thực tế", "Ở quán cà phê không thể gắn bo mạch rời vào router của quán."),
            ("Phần cứng tại chỗ", "Card Wi-Fi = Cảm biến, CPU đơn luồng = Xử lý, Tray/Firewall = Chấp hành (0 VNĐ)."),
        ],
        fill=PALETTE["bg_blue"], border=PALETTE["blue"], font_size=12.8,
    )
    add_card(
        ctx2, 6.78, 1.15, 5.90, 5.63,
        "Mục lục trình bày (5 phần trong 10 phút)",
        [
            ("1. Tổng quan & Mục tiêu (40s)", "Nguy cơ quét cổng trên Wi-Fi công cộng và 4 ràng buộc chung sống."),
            ("2. Cơ sở lý thuyết & Định vị (40s)", "Luồng 5-tuple, 1D-CNN, INT8 ONNX Runtime và các nghiên cứu liên quan."),
            ("3. Thiết kế Hệ thống (3p05s)", "Kiến trúc 5 tầng, đường đi gói tin trên 2 máy, chống báo nhầm, INT8."),
            ("4. Thực nghiệm & Demo (3p35s)", "Độ chính xác 108.611 luồng, hiệu năng thật, xả pin, RTT & Video Demo."),
            ("5. Tổng kết, Tham khảo & Q&A (1p10s)", "Đối chiếu mục tiêu Đạt/Chưa đạt, bài học nhúng và hướng phát triển."),
        ],
        fill=PALETTE["white"], border=PALETTE["navy"], font_size=13.3,
    )
    set_speaker_notes(
        s2,
        "Nhóm gồm 2 thành viên chia đều 50%-50%. Điểm xuất phát của đề tài là tại quán cà phê, "
        "người dùng không thể gắn Raspberry Pi vào router, nên chính laptop phải đóng vai trò thiết bị biên.",
    )
    register_slide(ctx2)

    # --- Slide 03: 1. Tổng Quan & Mục Tiêu Ràng Buộc Nhúng ---
    s3 = prs.slides.add_slide(layout_inner)
    ctx3 = SlideContext(s3, 3, [])
    add_slide_title(ctx3, "1. Tổng quan: Wi-Fi công cộng & Ngân sách chung sống", "Thanh | 40s")
    set_footer(s3, "Nguồn: docs/academic/1-de-cuong-chi-tiet.md (Mục 1.1 - 1.2)", slide_num=3)
    add_card(
        ctx3, SAFE_X0, 1.18, 5.85, 3.85,
        "Bài toán & Khoảng trống bảo vệ đầu cuối",
        [
            ("Quét cổng âm thầm", "Wi-Fi thiếu Client Isolation; nmap -sS/-sT dò SSH, SMB, dev ports trong vài giây."),
            ("VPN / AdGuard", "Chỉ mã hóa/lọc lưu lượng ra Internet, không giám sát quét cổng nội bộ."),
            ("Firewall mặc định", "Chặn thụ động theo luật tĩnh, không nhận diện chuỗi thời gian rà quét."),
            ("Snort / Cloud AI", "NIDS truyền thống nặng cho laptop; Cloud AI lộ gói tin riêng tư và tăng độ trễ."),
        ],
        fill=PALETTE["bg_red"], border=PALETTE["red"], title_color=PALETTE["red"], font_size=13.0,
    )
    add_card(
        ctx3, 6.78, 1.18, 5.90, 3.85,
        "4 Ràng buộc Nhúng trên Thiết bị Dùng chung",
        [
            ("Độ trễ suy luận", "< 2,0 ms mỗi luồng (đề cương đặt < 1,5 ms) để theo kịp tốc độ gói Wi-Fi."),
            ("RAM lõi AI", "≤ 10,0 MB tăng thêm khi nạp mô hình, nhường bộ nhớ cho trình duyệt/IDE."),
            ("CPU chạy nền", "< 1,5% khi giám sát liên tục, không gây nóng máy hay tụt pin nhanh."),
            ("Chất lượng INT8", "Nén trọng số 3 - 4x, suy giảm độ chính xác < 1%, cảnh báo popup < 3,0 s."),
        ],
        fill=PALETTE["bg_green"], border=PALETTE["green"], title_color=PALETTE["green"], font_size=13.0,
    )
    add_stat_tile(ctx3, SAFE_X0, 5.25, 2.80, 1.48, "< 2,0 ms", "Độ trễ suy luận", "Mục tiêu < 1,5 ms", PALETTE["blue"], PALETTE["bg_blue"])
    add_stat_tile(ctx3, 3.68, 5.25, 2.80, 1.48, "≤ 10 MB", "RAM lõi mô hình", "Không tràn bộ nhớ", PALETTE["green"], PALETTE["bg_green"])
    add_stat_tile(ctx3, 6.78, 5.25, 2.80, 1.48, "< 1,5%", "Tải CPU chạy nền", "Chung sống tác vụ", PALETTE["amber"], PALETTE["bg_amber"])
    add_stat_tile(ctx3, 9.88, 5.25, 2.80, 1.48, "100%", "Ngoại tuyến (Offline)", "0 VNĐ phần cứng", PALETTE["navy"], PALETTE["bg_card"])
    set_speaker_notes(
        s3,
        "Khác thiết bị nhúng chuyên dụng, laptop phải chạy đồng thời với trình duyệt và công việc của người dùng. "
        "Do đó ngân sách chung sống về độ trễ, RAM và CPU là tiêu chí cốt lõi.",
    )
    register_slide(ctx3)

    # --- Slide 04: 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu ---
    s4 = prs.slides.add_slide(layout_inner)
    ctx4 = SlideContext(s4, 4, [])
    add_slide_title(ctx4, "2. Cơ sở lý thuyết & Định vị nghiên cứu", "Cẩm | 40s")
    set_footer(s4, "Nguồn: docs/academic/4-bao-cao-do-an.md (Chương 2, Bảng 2.1 & 4.4)", slide_num=4)
    add_card(
        ctx4, SAFE_X0, 1.18, 4.75, 5.55,
        "Nền tảng kỹ thuật áp dụng",
        [
            ("Luồng 5-tuple & nmap", "Mỗi lần dò cổng tạo luồng ngắn 2 - 4 gói kết thúc bằng cờ RST hoặc hết hạn."),
            ("1D-CNN chia sẻ trọng số", "Xem vector đặc trưng luồng là chuỗi 1 kênh; số tham số cực nhỏ, hợp thiết bị biên."),
            ("Lượng tử hóa INT8", "Ánh xạ trọng số fp32 -> uint8 theo q = round(x/s) + z giúp giảm ~4x dung lượng."),
            ("ONNX Runtime đơn luồng", "Thiết lập intra_op = 1, inter_op = 1 (tuần tự) để không tranh nhân CPU."),
        ],
        fill=PALETTE["bg_card"], border=PALETTE["border"], font_size=13.0,
    )
    add_styled_table(
        ctx4, 5.65, 1.18, 7.03, 4.10,
        ["Nghiên cứu", "Nền tảng triển khai", "Mô hình & Dữ liệu", "Kết quả nêu trong bài"],
        [
            ["[3] Qazi (2022)", "Không nêu thiết bị biên", "1D-CNN, 4 tấn công (CIC-IDS2017)", "Accuracy 98,96%"],
            ["[4] Im & Lee (2025)", "Vi điều khiển nRF52840", "CNN nhỏ, mạng CAN ô tô", "20,44 KB flash, 26,44 KB RAM"],
            ["[5] Realguard (2022)", "Raspberry Pi gateway", "DNN, 10 tấn công IoT", "Acc 99,57%, 10.600 gói/s"],
            ["EdgeGuard (Đề tài)", "Laptop CPU (không GPU)", "1D-CNN INT8, quét cổng TCP (-sS/-sT)", "Holdout 98,50%; 7.868 B; 20-52 µs"],
        ],
        col_widths=[1.62, 1.80, 1.93, 1.68], font_size=11.0,
    )
    add_card(
        ctx4, 5.65, 5.45, 7.03, 1.28,
        "Điểm khác biệt của EdgeGuard NIDS",
        [
            ("Chuyển vị trí phòng vệ", "Đặt mô hình từ gateway xuống trực tiếp laptop nạn nhân, đo tài nguyên khi chạy chung tác vụ."),
        ],
        fill=PALETTE["bg_blue"], border=PALETTE["blue"], font_size=12.8,
    )
    set_speaker_notes(
        s4,
        "Kế thừa 1D-CNN từ Qazi và hướng triển khai gọn nhẹ của Realguard, nhóm dịch chuyển điểm suy luận "
        "từ gateway xuống trực tiếp máy cá nhân cần bảo vệ.",
    )
    register_slide(ctx4)

    # --- Slide 05: 3.1 Kiến Trúc Tổng Thể 5 Tầng ---
    s5 = prs.slides.add_slide(layout_inner)
    ctx5 = SlideContext(s5, 5, [])
    add_slide_title(ctx5, "3.1 Kiến trúc 5 tầng theo vòng lặp nhúng", "Thanh | 45s")
    set_footer(s5, "Nguồn: docs/edge-nids-architecture.md & Hình 3.1", slide_num=5)
    add_card(
        ctx5, SAFE_X0, 1.18, 4.95, 5.58,
        "Cảm biến -> Xử lý -> Chấp hành (Local-First)",
        [
            ("Tầng 1 - Cảm biến", "Card mạng Wi-Fi / Ethernet sẵn có trên laptop (chi phí 0 VNĐ)."),
            ("Tầng 2 - Thu nhận", "Scapy AsyncSniffer (lọc nhân 'tcp or udp'), hàng đợi vòng 1.000 gói."),
            ("Tầng 3 - Trích đặc trưng", "Gom luồng 5-tuple, tính 15 đặc trưng, lọc 13 chiều & chuẩn hóa log1p(x)."),
            ("Tầng 4 - Suy luận AI biên", "Mô hình 1D-CNN INT8 chạy đơn luồng trên ONNX Runtime CPU."),
            ("Tầng 5 - Quyết định & Chấp hành", "P ≥ 0,70 (≥ 3 luồng / 3 s), Tray PySide6 & FirewallBlocker (--live-firewall)."),
        ],
        fill=PALETTE["bg_card"], border=PALETTE["navy"], font_size=12.4,
    )
    add_image_fit(
        ctx5, fig_dir / "report_architecture.png", 5.82, 1.18, 6.86, 5.58,
        caption="Hình 3.1: Kiến trúc 5 tầng dữ liệu một chiều trên thiết bị biên",
    )
    set_speaker_notes(
        s5,
        "Hệ thống gồm 5 tầng dữ liệu đi một chiều: từ cảm biến card mạng qua tầng thu nhận giới hạn bộ nhớ, "
        "trích đặc trưng, suy luận INT8 và tầng quyết định chấp hành cảnh báo hoặc chặn IP.",
    )
    register_slide(ctx5)

    # --- Slide 06: 3.2 Thiết Kế Phần Cứng & Đường Đi Gói Tin ---
    s6 = prs.slides.add_slide(layout_inner)
    ctx6 = SlideContext(s6, 6, [])
    add_slide_title(ctx6, "3.2 Phần cứng mục tiêu & Đường đi gói tin", "Thanh | 45s")
    set_footer(s6, "Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 3.2 & Hình 3.2)", slide_num=6)
    add_styled_table(
        ctx6, SAFE_X0, 1.15, SAFE_W, 2.05,
        ["Thành phần", "Máy 1 (Bùi Thị Mỷ Cẩm - x86_64)", "Máy 2 (Đặng Chí Thanh - ARM64)"],
        [
            ["Thiết bị & CPU", "Lenovo 83LK | Core i5-12450HX (8 nhân/12 luồng)", "MacBook Pro 18,3 | Apple M1 Pro (8 nhân)"],
            ["Cache & RAM", "L1d 32-48 KB/nhân, L2 7 MB, L3 12 MB | RAM 15,7 GB", "L1d 64-128 KB/nhân, L2 4-24 MB | RAM 16 GB"],
            ["Cảm biến & OS", "Intel Wi-Fi 6 AX203 | Windows 11 + Npcap", "Wi-Fi 6 (en0) | macOS 26.4.1 + BPF"],
        ],
        col_widths=[1.85, 5.10, 5.08], font_size=11.0, head_size=11.5,
    )
    add_image_fit(
        ctx6, fig_dir / "report_hardware_path.png", SAFE_X0, 3.30, 8.15, 3.50,
        caption="Hình 3.2: Đường đi gói tin từ sóng Wi-Fi qua Npcap/BPF vào hàng đợi vòng",
    )
    add_card(
        ctx6, 8.98, 3.30, 3.70, 3.45,
        "Tối ưu cấp phần cứng",
        [
            ("Trọng số lọt L1 Cache", "INT8 chỉ 7.868 B, nhỏ hơn L1d (32-48 KB ở M1; 64-128 KB ở M2)."),
            ("Lọc nhân sớm", "BPF loại gói nhiễu ở kernel trước khi sao chép lên Python."),
            ("Chi phí bổ sung", "0 VNĐ (không GPU/NPU/bo mạch rời)."),
        ],
        fill=PALETTE["bg_blue"], border=PALETTE["blue"], font_size=12.4,
    )
    set_speaker_notes(
        s6,
        "Nhóm đo đạc trên 2 kiến trúc laptop thật: Windows x86_64 dùng Npcap và macOS ARM64 dùng BPF. "
        "Toàn bộ trọng số INT8 dưới 8 KB nên nằm gọn trong L1 Data Cache.",
    )
    register_slide(ctx6)

    # --- Slide 07: 3.3 Pipeline Phần Mềm & Triệt Tiêu Báo Nhầm ---
    s7 = prs.slides.add_slide(layout_inner)
    ctx7 = SlideContext(s7, 7, [])
    add_slide_title(ctx7, "3.3 Chuỗi xử lý luồng & Giải pháp triệt tiêu báo nhầm", "Thanh | 45s")
    set_footer(s7, "Nguồn: reports/flow_classification_e2e.json & flow_classification_e2e_before_fix.json", slide_num=7)
    add_image_fit(
        ctx7, fig_dir / "report_flow_decision.png", SAFE_X0, 1.15, 5.75, 4.15,
        caption="Lưu đồ phân loại khi kết thúc luồng (FIN/RST/Timeout)",
    )
    add_image_fit(
        ctx7, fig_dir / "report_false_alerts.png", 6.65, 1.15, 6.03, 4.15,
        caption="Tỷ lệ chạy gây báo nhầm trước và sau khi sửa thời điểm phân loại",
    )
    add_card(
        ctx7, SAFE_X0, 5.42, 5.75, 1.38,
        "Nguyên nhân báo nhầm ở bản cũ",
        [("Phân loại luồng dở dang", "Kết nối HTTPS mở sẵn mới bắt tay 3 gói giống nmap -sT (gây 60/70 lần báo nhầm).")],
        fill=PALETTE["bg_amber"], border=PALETTE["amber"], font_size=11.8, title_size=13.8,
    )
    add_card(
        ctx7, 6.65, 5.42, 6.03, 1.38,
        "Kết quả sau khi sửa (chỉ xét luồng kết thúc từ IP ngoài)",
        [("Triệt tiêu 100% báo nhầm", "0/35 cấu hình bình thường báo nhầm; bắt 10/10 đợt quét trong ≤ 0,065 s (ở RTT ≤ 5 ms).")],
        fill=PALETTE["bg_green"], border=PALETTE["green"], font_size=11.8, title_size=13.8,
    )
    set_speaker_notes(
        s7,
        "Khi kiểm thử cả chuỗi xử lý, nhóm phát hiện kết nối trình duyệt mở sẵn từng gây 60/70 lần báo nhầm. "
        "Chuyển sang phân loại khi luồng kết thúc và chỉ tính luồng từ ngoài đã đưa báo nhầm về 0/35.",
    )
    register_slide(ctx7)

    # --- Slide 08: 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8 ---
    s8 = prs.slides.add_slide(layout_inner)
    ctx8 = SlideContext(s8, 8, [])
    add_slide_title(ctx8, "3.4 Mô hình 1D-CNN & Nghịch lý tối ưu INT8", "Cẩm | 50s")
    set_footer(s8, "Nguồn: reports/phase04_int8_quantization.json & phase03_feature_set_comparison.json", slide_num=8)
    add_styled_table(
        ctx8, SAFE_X0, 1.18, 5.85, 2.35,
        ["Lớp mạng (13 đầu vào)", "Đầu ra", "Tham số", "Phép nhân cộng"],
        [
            ["Conv1d(1 -> 16, k=3)", "16 x 13", "64", "624"],
            ["Conv1d(16 -> 16, k=3)", "16 x 13", "784", "9.984"],
            ["Linear(208 -> 32 -> 2)", "32 -> 2", "6.754", "6.720"],
            ["Tổng toàn mô hình", "-", "7.602", "17.328"],
        ],
        col_widths=[2.22, 0.98, 1.07, 1.58], right_align_cols=[2, 3], font_size=11.0, head_size=11.2,
    )
    add_card(
        ctx8, SAFE_X0, 3.68, 5.85, 3.08,
        "Vì sao INT8 động nhỏ hơn 3,86x nhưng chậm hơn 1,7 - 1,9x?",
        [
            ("Loại bỏ 2 cột cờ SYN/ACK", "CIC-IDS2017 ghi SYN = 0 ở mọi luồng quét; giữ lại làm giảm F1 khi gặp nmap thật."),
            ("Nén trọng số đạt chuẩn", "30.408 B -> 7.868 B (3,86x); tệp ONNX 31,66 -> 15,61 KB; đồng thuận nhãn 99,971%."),
            ("Chi phí đồ thị động", "Dynamic INT8 tăng từ 11 lên 33 nút (DynamicQuantizeLinear, Cast, Mul) nên chậm hơn FP32 trên mô hình siêu nhỏ."),
        ],
        fill=PALETTE["bg_amber"], border=PALETTE["amber"], font_size=11.8, title_size=14.2,
    )
    add_image_fit(
        ctx8, fig_dir / "report_model_size.png", 6.72, 1.25, 5.96, 5.45,
        caption="So sánh dung lượng tệp ONNX và độ trễ 3 phương án lượng tử hóa",
    )
    set_speaker_notes(
        s8,
        "Đây là bài học nhúng quan trọng: với mô hình chỉ 17 nghìn phép nhân cộng, lượng tử hóa động nén trọng số 3,86 lần "
        "nhưng thêm 22 nút tính scale lúc chạy nên chậm hơn FP32 khoảng 1,7 đến 1,9 lần.",
    )
    register_slide(ctx8)

    # --- Slide 09: 4.1 Độ Chính Xác & Kiểm Định Tập Mở Rộng ---
    s9 = prs.slides.add_slide(layout_inner)
    ctx9 = SlideContext(s9, 9, [])
    add_slide_title(ctx9, "4.1 Độ chính xác Holdout & 108.611 luồng (argmax)", "Cẩm | 40s")
    set_footer(s9, "Nguồn: reports/phase07_extended_evaluation.json (argmax & ngưỡng 0,70)", slide_num=9)
    add_styled_table(
        ctx9, SAFE_X0, 1.15, SAFE_W, 2.25,
        ["Mô hình (luật argmax)", "Holdout Acc (400)", "Recall mở rộng (922)", "Báo nhầm (107.689)", "F1 mở rộng"],
        [
            ["1D-CNN FP32", "98,50% [96,77; 99,31]", "98,70% [97,74; 99,25]", "1,03% [0,97; 1,10]", "0,6180"],
            ["1D-CNN INT8 (ngưỡng 0,70: FPR 0,85%)", "98,50% [96,77; 99,31]", "98,70% [97,74; 99,25]", "1,03% [0,98; 1,10]", "0,6178"],
            ["Cây quyết định (depth=3)", "97,75% [95,78; 98,81]", "97,29% [96,03; 98,16]", "3,45% [3,34; 3,56]", "0,3245"],
            ["Ngưỡng 1 đặc trưng", "91,00% [87,79; 93,43]", "94,25% [92,56; 95,58]", "10,05% [9,87; 10,23]", "0,1378"],
        ],
        col_widths=[3.15, 2.25, 2.25, 2.68, 1.70], right_align_cols=[1, 2, 3, 4], font_size=10.6,
    )
    add_image_fit(
        ctx9, fig_dir / "phase03_training_and_confusion.png", SAFE_X0, 3.52, 6.25, 3.25,
        caption="Loss huấn luyện 150 epoch & Ma trận nhầm lẫn Holdout (400 mẫu)",
    )
    add_image_fit(
        ctx9, fig_dir / "phase07_extended_accuracy_ci.png", 7.10, 3.52, 5.58, 3.25,
        caption="Wilson 95% CI trên 108.611 luồng (báo nhầm giảm 3,3x vs Tree)",
    )
    set_speaker_notes(
        s9,
        "INT8 chỉ giảm 0,02 điểm phần trăm F1 trên 108.611 luồng (Holdout không đổi) và giảm báo nhầm 3,3 lần so với cây quyết định. "
        "Ở ngưỡng triển khai 0,70, báo nhầm giảm tiếp còn 0,85%; hệ thống gom ≥ 3 luồng/3 giây do mất cân bằng 117:1.",
    )
    register_slide(ctx9)
