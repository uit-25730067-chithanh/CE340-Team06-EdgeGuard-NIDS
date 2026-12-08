"""Slide builders for Slides 01-09 (Cover, Intro, Design, Model, Accuracy)."""

from pathlib import Path
from typing import Callable

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from slide_style import (
    PALETTE,
    SAFE_W,
    SAFE_X0,
    SlideContext,
    _set_run_font,
    add_arrow,
    add_flow_box,
    add_image_fit,
    add_panel,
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
            _set_run_font(r, 14, bold=True, color=PALETTE["white"])
    set_speaker_notes(
        s1,
        "[0:00 - 0:20 | Thanh] Em chào Thầy Duy và các bạn! Em là Chí Thanh, cùng bạn Bùi Thị Mỷ Cẩm đại diện Nhóm 6 "
        "xin trình bày đồ án: EdgeGuard NIDS - hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.",
    )
    register_slide(ctx1)

    # --- Slide 02: Thành Viên Nhóm & Lộ Trình Trình Bày ---
    s2 = prs.slides.add_slide(layout_inner)
    ctx2 = SlideContext(s2, 2, [])
    add_slide_title(ctx2, "Giới thiệu Nhóm 6 & Nội dung trình bày")
    set_footer(s2, "Phân công phối hợp 50% - 50%", slide_num=2)
    add_panel(
        ctx2, SAFE_X0, 1.18, 5.75, 2.85,
        "Thành viên",
        [
            ("Đặng Chí Thanh (25730067)", "Kiến trúc, Scapy (Npcap/BPF), Tray UI & Demo"),
            ("Bùi Thị Mỷ Cẩm (25730013)", "Dữ liệu, 1D-CNN, INT8 ONNX & Benchmark"),
        ],
        fill=PALETTE["bg_card"], accent=PALETTE["navy"], font_size=14.0, space_after=8.0,
    )
    add_panel(
        ctx2, SAFE_X0, 4.22, 5.75, 2.45,
        "Ý tưởng cốt lõi: Laptop = Thiết bị Biên",
        [
            ("Quán cà phê", "Không gắn được phần cứng ngoài vào router"),
            ("Chi phí 0 VNĐ", "Card Wi-Fi (cảm biến) -> CPU (AI) -> Tray/Firewall"),
        ],
        fill=PALETTE["bg_blue"], accent=PALETTE["blue"], font_size=13.8, space_after=8.0,
    )
    add_panel(
        ctx2, 6.72, 1.18, 5.96, 5.49,
        "Cấu trúc trình bày (5 phần)",
        [
            ("1. Tổng quan", "Nguy cơ Wi-Fi công cộng & 4 KPI ràng buộc"),
            ("2. Lý thuyết", "Luồng 5-tuple, 1D-CNN, INT8 & Định vị"),
            ("3. Thiết kế", "5 tầng nhúng, phần cứng, triệt tiêu báo nhầm, INT8"),
            ("4. Thực nghiệm", "Holdout, 108.611 luồng, hiệu năng & Demo Wi-Fi"),
            ("5. Tổng kết", "Nghiệm thu, bài học & hướng phát triển"),
        ],
        fill=PALETTE["bg_card"], accent=PALETTE["navy"], font_size=14.2, space_after=12.0,
    )
    set_speaker_notes(
        s2,
        "[0:20 - 0:50 | Thanh] Nhóm tụi em chia đều 50-50 giữa phần hệ thống và phần mô hình AI. "
        "Ý tưởng xuất phát từ thực tế đi quán cà phê không thể gắn mạch nhúng vào router, nên chính laptop phải là "
        "thiết bị biên 0 đồng: dùng Wi-Fi thu gói, CPU chạy AI và chặn ngay trên máy. Bài gồm 5 phần như trên slide.",
    )
    register_slide(ctx2)

    # --- Slide 03: 1. Tổng Quan & Mục Tiêu Ràng Buộc Nhúng ---
    s3 = prs.slides.add_slide(layout_inner)
    ctx3 = SlideContext(s3, 3, [])
    add_slide_title(ctx3, "1. Tổng quan: Wi-Fi công cộng & Ràng buộc nhúng")
    set_footer(s3, "Nguồn: docs/academic/1-de-cuong-chi-tiet.md (Mục 1.1 - 1.2)", slide_num=3)
    add_panel(
        ctx3, SAFE_X0, 1.18, 5.85, 3.30,
        "Vấn đề & Khoảng trống bảo vệ",
        [
            ("Quét cổng âm thầm", "Wi-Fi thiếu cách ly; nmap quét cổng mở trong vài giây"),
            ("VPN / Firewall tĩnh", "Không bắt hành vi rà quét nhiều cổng theo chuỗi"),
            ("Snort / Cloud AI", "Nặng máy cá nhân hoặc lộ lưu lượng ra ngoài"),
        ],
        fill=PALETTE["bg_red"], accent=PALETTE["red"], title_color=PALETTE["red"], font_size=14.0, space_after=10.0,
    )
    add_panel(
        ctx3, 6.78, 1.18, 5.90, 3.30,
        "Mục tiêu EdgeGuard NIDS",
        [
            ("100% Ngoại tuyến", "Suy luận cục bộ trên CPU laptop, không ra mạng"),
            ("Phát hiện tức thời", "Nhận diện nmap -sS/-sT, popup cảnh báo < 3,0 s"),
            ("Chung sống tác vụ", "Nhường RAM, CPU cho công việc hằng ngày"),
        ],
        fill=PALETTE["bg_green"], accent=PALETTE["green"], title_color=PALETTE["green"], font_size=14.0, space_after=10.0,
    )
    add_stat_tile(ctx3, SAFE_X0, 4.78, 2.82, 1.85, "< 2,0 ms", "Độ trễ suy luận", "Đề cương gốc < 1,5 ms", PALETTE["blue"], PALETTE["bg_card"])
    add_stat_tile(ctx3, 3.69, 4.78, 2.82, 1.85, "≤ 10 MB", "RAM lõi AI", "Tối ưu cho máy cá nhân", PALETTE["green"], PALETTE["bg_card"])
    add_stat_tile(ctx3, 6.78, 4.78, 2.82, 1.85, "< 1,5%", "Tải CPU nền", "Không làm chậm máy", PALETTE["amber"], PALETTE["bg_card"])
    add_stat_tile(ctx3, 9.86, 4.78, 2.82, 1.85, "< 1,0%", "Suy giảm INT8", "Nén trọng số 3 - 4 lần", PALETTE["navy"], PALETTE["bg_card"])
    set_speaker_notes(
        s3,
        "[0:50 - 1:30 | Thanh] Trên Wi-Fi công cộng thiếu cách ly, kẻ xấu chỉ mất vài giây để dò cổng mở. Tường lửa tĩnh "
        "hay VPN không bắt được kiểu quét chuỗi cổng, còn đẩy gói tin lên cloud thì vừa trễ vừa lộ thông tin riêng tư. "
        "Vì vậy, nhóm đặt mục tiêu chạy ngoại tuyến 100%, cảnh báo dưới 3 giây và giữ gọn 4 ngưỡng ở dưới: độ trễ, RAM lõi, tải CPU và mức suy giảm sau nén.",
    )
    register_slide(ctx3)

    # --- Slide 04: 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu ---
    s4 = prs.slides.add_slide(layout_inner)
    ctx4 = SlideContext(s4, 4, [])
    add_slide_title(ctx4, "2. Cơ sở lý thuyết & Định vị nghiên cứu")
    set_footer(s4, "Nguồn: docs/academic/4-bao-cao-do-an.md (Chương 2, Bảng 2.1 & 4.4)", slide_num=4)

    add_flow_box(ctx4, SAFE_X0, 1.18, 3.60, 1.55, "Luồng 5-tuple & Quét cổng", "nmap -sS/-sT tạo luồng ngắn\n2 - 4 gói kết thúc bằng RST", PALETTE["navy"], PALETTE["bg_card"], font_size=12.5)
    add_arrow(ctx4, 4.35, 1.78, 0.42, 0.34, "right", PALETTE["blue"])
    add_flow_box(ctx4, 4.86, 1.18, 3.60, 1.55, "Mạng 1D-CNN", "Trượt bộ lọc trên vector 13 chiều\nChia sẻ trọng số, ít tham số", PALETTE["blue"], PALETTE["bg_blue"], font_size=12.5)
    add_arrow(ctx4, 8.56, 1.78, 0.42, 0.34, "right", PALETTE["blue"])
    add_flow_box(ctx4, 9.08, 1.18, 3.60, 1.55, "INT8 & ONNX Runtime", "Nén trọng số fp32 -> uint8\nSuy luận đơn luồng (intra_op=1)", PALETTE["green"], PALETTE["bg_green"], font_size=12.5)

    add_styled_table(
        ctx4, SAFE_X0, 3.05, SAFE_W, 3.60,
        ["Nghiên cứu", "Nền tảng phần cứng", "Mô hình & Dữ liệu", "Kết quả / Định vị"],
        [
            ["[3] Qazi (2022)", "Chưa nêu phần cứng biên", "1D-CNN, 4 tấn công (CIC-IDS2017)", "Accuracy 98,96%"],
            ["[4] Im & Lee (2025)", "Vi điều khiển nRF52840", "CNN nhỏ, mạng CAN ô tô", "20,44 KB flash, 26,44 KB RAM"],
            ["[5] Realguard (2022)", "Raspberry Pi làm gateway", "DNN, 10 tấn công IoT", "Acc 99,57%, 10.600 gói/s"],
            ["EdgeGuard (Đề tài này)", "Laptop cá nhân (CPU)", "1D-CNN INT8, quét cổng TCP (-sS/-sT)", "Holdout 98,50% | 7.868 B | 20-52 µs"],
        ],
        col_widths=[2.45, 2.85, 3.45, 3.28], font_size=12.0, head_size=12.5,
    )
    set_speaker_notes(
        s4,
        "[1:30 - 2:10 | Thanh] Nhìn vào 3 khối trên slide: hành vi quét cổng luôn tạo ra các luồng rất ngắn, chỉ vài gói rồi ngắt. "
        "Nhóm chọn mạng tích chập 1 chiều gọn nhẹ, nén sang 8-bit để suy luận một luồng ngay trên CPU. "
        "So với 3 nghiên cứu trước thường đặt trên gateway hoặc vi điều khiển rời ở bảng dưới, nhóm đưa thẳng AI vào laptop cá nhân mà vẫn đạt độ chính xác 98,5%.",
    )
    register_slide(ctx4)

    # --- Slide 05: 3.1 Kiến Trúc Hệ Thống 5 Tầng (Native Diagram) ---
    s5 = prs.slides.add_slide(layout_inner)
    ctx5 = SlideContext(s5, 5, [])
    add_slide_title(ctx5, "3.1 Kiến trúc 5 tầng theo vòng lặp nhúng", "Dữ liệu đi một chiều, giới hạn bộ nhớ cố định ở mọi tầng")
    set_footer(s5, "Nguồn: docs/edge-nids-architecture.md", slide_num=5)

    layers = [
        ("Tầng 1: Cảm biến", "Card Wi-Fi / Ethernet\ncó sẵn trên laptop\n(0 VNĐ phần cứng)", PALETTE["navy"], PALETTE["bg_card"]),
        ("Tầng 2: Thu nhận", "Scapy AsyncSniffer\nLọc nhân tcp or udp\nHàng đợi 1.000 gói", PALETTE["blue"], PALETTE["bg_blue"]),
        ("Tầng 3: Đặc trưng", "Bảng luồng 5-tuple\n15 -> 13 đặc trưng\nChuẩn hóa log1p", PALETTE["blue"], PALETTE["bg_card"]),
        ("Tầng 4: AI Biên", "1D-CNN INT8\nONNX Runtime CPU\n1 luồng, batch 1", PALETTE["green"], PALETTE["bg_green"]),
        ("Tầng 5: Chấp hành", "Gom ≥ 3 luồng / 3s\nTray PySide6 & chặn IP\n(Whitelist Gateway)", PALETTE["amber"], PALETTE["bg_amber"]),
    ]
    bw, gap_w, arr_w = 2.10, 0.08, 0.22
    cur_x = SAFE_X0
    for idx_l, (lh, lb, lc, lfill) in enumerate(layers):
        add_flow_box(
            ctx5, cur_x, 1.45, bw, 3.05, lh, lb,
            hdr_bg=lc, fill=lfill, font_size=12.5, vertical_anchor=MSO_ANCHOR.MIDDLE,
        )
        cur_x += bw
        if idx_l < len(layers) - 1:
            add_arrow(ctx5, cur_x + gap_w / 2.0, 2.80, arr_w, 0.34, "right", PALETTE["navy"])
            cur_x += gap_w + arr_w

    add_panel(
        ctx5, SAFE_X0, 4.82, SAFE_W, 1.85,
        "Nguyên tắc thiết kế chung sống",
        [
            ("Không tràn RAM", "Hàng đợi đầy bỏ gói cũ nhất (Drop-Oldest); nhật ký tối đa 500 dòng"),
            ("Không tự cắt mạng", "Whitelist IP máy, Gateway, DNS; chỉ chặn khi bật --live-firewall"),
        ],
        fill=PALETTE["bg_card"], accent=PALETTE["navy"], font_size=13.5, space_after=6.0,
    )
    set_speaker_notes(
        s5,
        "[2:10 - 2:55 | Thanh] Như sơ đồ 5 tầng một chiều trên slide: gói tin đi từ card Wi-Fi có sẵn, qua bộ lọc ở nhân hệ điều hành, "
        "rút gọn còn 13 đặc trưng, vào mô hình 8-bit rồi gom đủ ngưỡng mới bật cảnh báo hoặc chặn IP. "
        "Để chạy êm khi người dùng làm việc hằng ngày, bộ đệm giữ giới hạn cố định, đầy thì tự bỏ gói cũ tránh tràn RAM và luôn bảo vệ sẵn IP máy, router.",
    )
    register_slide(ctx5)

    # --- Slide 06: 3.2 Thiết Kế Phần Cứng & Đường Đi Gói Tin ---
    s6 = prs.slides.add_slide(layout_inner)
    ctx6 = SlideContext(s6, 6, [])
    add_slide_title(ctx6, "3.2 Phần cứng mục tiêu & Đường đi gói tin", "Thực nghiệm trên 2 kiến trúc laptop cá nhân (x86_64 và ARM64)")
    set_footer(s6, "Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 3.2)", slide_num=6)

    add_styled_table(
        ctx6, SAFE_X0, 1.25, SAFE_W, 2.25,
        ["Thành phần", "Máy 1 (Cẩm - Windows x86_64)", "Máy 2 (Thanh - macOS ARM64)"],
        [
            ["Laptop & CPU", "Lenovo 83LK | i5-12450HX (8C/12T)", "MacBook Pro 18,3 | Apple M1 Pro (8C)"],
            ["Cache L1d & RAM", "L1d 32-48 KB | L2 7 MB, L3 12 MB | 16 GB", "L1d 64-128 KB | L2 4-24 MB | 16 GB"],
            ["Wi-Fi & Driver", "Intel AX203 | Windows 11 + Npcap", "Wi-Fi 6 (en0) | macOS 26.4.1 + BPF"],
        ],
        col_widths=[2.10, 4.96, 4.97], font_size=12.0, head_size=12.5,
    )

    hw_steps = [
        ("Sóng Wi-Fi", "Gói tin LAN\ncùng mạng con", PALETTE["slate"]),
        ("Card Wi-Fi", "AX203 / en0\n(Cảm biến)", PALETTE["navy"]),
        ("Nhân OS", "Npcap / BPF\nLọc tcp or udp", PALETTE["blue"]),
        ("Tiến trình App", "Ring Buffer\nNhịp xử lý 50 ms", PALETTE["blue"]),
        ("CPU & L1 Cache", "Trọng số 7,9 KB\nLọt gọn L1d", PALETTE["green"]),
    ]
    cur_x = SAFE_X0
    for idx_h, (hh, hb, hc) in enumerate(hw_steps):
        add_flow_box(
            ctx6, cur_x, 3.85, 2.10, 1.85, hh, hb,
            hdr_bg=hc, fill=PALETTE["bg_card"], font_size=12.0, vertical_anchor=MSO_ANCHOR.MIDDLE,
        )
        cur_x += 2.10
        if idx_h < len(hw_steps) - 1:
            add_arrow(ctx6, cur_x + 0.04, 4.62, 0.22, 0.32, "right", PALETTE["navy"])
            cur_x += 0.30

    add_panel(
        ctx6, SAFE_X0, 5.90, SAFE_W, 0.85,
        "Chi phí phần cứng ngoài: 0 VNĐ - trọng số INT8 (7.868 B) nằm gọn trong L1d của cả 2 máy.",
        [], fill=PALETTE["bg_blue"], accent=PALETTE["blue"], title_size=13.0,
    )
    set_speaker_notes(
        s6,
        "[2:55 - 3:40 | Thanh] Nhóm đo thực nghiệm trực tiếp trên 2 chiếc laptop phổ thông dùng Windows và MacBook như bảng cấu hình ở trên. "
        "Theo chuỗi đường đi bên dưới, gói mạng nội bộ đi qua card Wi-Fi, được lọc bớt ở nhân hệ điều hành trước khi vào ứng dụng. "
        "Vì toàn bộ trọng số sau nén chưa tới 8 KB nên nó nằm lọt trong bộ nhớ đệm L1 nhanh nhất của CPU cả hai máy, không tốn thêm phần cứng.",
    )
    register_slide(ctx6)

    # --- Slide 07: 3.3 Chuỗi Xử Lý Luồng & Triệt Tiêu Báo Nhầm ---
    s7 = prs.slides.add_slide(layout_inner)
    ctx7 = SlideContext(s7, 7, [])
    add_slide_title(ctx7, "3.3 Chuỗi xử lý luồng & Giải pháp triệt tiêu báo nhầm")
    set_footer(s7, "Nguồn: reports/flow_classification_e2e.json & flow_classification_e2e_before_fix.json", slide_num=7)

    dec_steps = [
        ("1. Đợi kết thúc luồng", "Chỉ phân loại khi thấy FIN/RST hoặc rảnh > 3 giây", PALETTE["navy"]),
        ("2. Suy luận 1D-CNN", "Tính P(PortScan) trên vector 13 chiều (ngưỡng ≥ 0,70)", PALETTE["blue"]),
        ("3. Lọc hướng kết nối", "Chỉ xét luồng khởi tạo từ IP ngoài; bỏ qua outbound", PALETTE["blue"]),
        ("4. Gom cảnh báo", "Đủ ≥ 3 luồng khác nhau trong 3 s -> Bật INTRUSION ALERT", PALETTE["green"]),
    ]
    cur_y = 1.25
    for idx_d, (dh, db, dc) in enumerate(dec_steps):
        add_flow_box(
            ctx7, SAFE_X0, cur_y, 4.85, 1.10, dh, db,
            hdr_bg=dc, fill=PALETTE["bg_card"], font_size=12.0, vertical_anchor=MSO_ANCHOR.MIDDLE,
        )
        cur_y += 1.10
        if idx_d < len(dec_steps) - 1:
            add_arrow(ctx7, 2.85, cur_y + 0.04, 0.36, 0.22, "down", PALETTE["navy"])
            cur_y += 0.30

    add_image_fit(
        ctx7, fig_dir / "report_false_alerts.png", 5.75, 1.22, 6.93, 3.75,
        caption="Trình duyệt mở sẵn: báo nhầm 60/70 lần trước sửa; sau sửa 0 báo nhầm trên 35 cấu hình",
    )
    add_panel(
        ctx7, 5.75, 5.12, 6.93, 1.60,
        "Bài học sửa lỗi thực tế",
        [
            ("Trước sửa", "Phân loại dở dang -> kết nối HTTPS mở sẵn báo nhầm 60/70 lần"),
            ("Sau sửa", "Đợi FIN/RST + IP ngoài -> 0/35 báo nhầm; bắt 10/10 quét ≤ 0,065 s (RTT ≤ 5 ms)"),
        ],
        fill=PALETTE["bg_green"], accent=PALETTE["green"], font_size=11.8, space_after=4.0,
    )
    set_speaker_notes(
        s7,
        "[3:40 - 4:25 | Thanh] Lúc đầu khi tụi em test cả chuỗi, app phân loại quá sớm ngay lúc kết nối vừa mở. "
        "Kết quả là với kịch bản trình duyệt mở sẵn nhiều kết nối, app báo nhầm tới 60 trên 70 lần chạy. "
        "Nhóm sửa theo 4 bước bên trái: đợi luồng kết thúc hẳn, chỉ xét kết nối từ ngoài vào và gom đủ 3 luồng quét mới cảnh báo. "
        "Sau sửa, cả 35 cấu hình bình thường không còn báo nhầm như biểu đồ bên phải, mà vẫn bắt trọn 10/10 lần quét dưới 65 mili-giây. "
        "[Chuyển lượt sang Cẩm]: Phần mô hình AI và kết quả đo đạc sau đây mời bạn Cẩm tiếp tục.",
    )
    register_slide(ctx7)

    # --- Slide 08: 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8 ---
    s8 = prs.slides.add_slide(layout_inner)
    ctx8 = SlideContext(s8, 8, [])
    add_slide_title(ctx8, "3.4 Mô hình 1D-CNN & Nghịch lý tối ưu INT8")
    set_footer(s8, "Nguồn: reports/phase04_int8_quantization.json & phase03_feature_set_comparison.json", slide_num=8)
    add_styled_table(
        ctx8, SAFE_X0, 1.22, 5.75, 2.35,
        ["Lớp mạng (13 đặc trưng)", "Đầu ra", "Tham số", "MACs"],
        [
            ["Conv1d(1 -> 16, k=3)", "16 x 13", "64", "624"],
            ["Conv1d(16 -> 16, k=3)", "16 x 13", "784", "9.984"],
            ["Linear(208 -> 32 -> 2)", "32 -> 2", "6.754", "6.720"],
            ["Tổng toàn mô hình", "-", "7.602", "17.328"],
        ],
        col_widths=[2.35, 1.05, 1.15, 1.20], right_align_cols=[2, 3], font_size=11.5, head_size=12.0,
    )
    add_panel(
        ctx8, SAFE_X0, 3.75, 5.75, 2.95,
        "INT8 nhỏ hơn 3,86x nhưng chậm hơn 1,7 - 1,9x",
        [
            ("Lọc 13 đặc trưng", "Bỏ SYN/ACK vì CIC-IDS2017 ghi SYN=0 ở mọi luồng quét"),
            ("Nén đạt chuẩn", "Trọng số 30,4 KB -> 7,87 KB (3,86x); file ONNX 31,66 -> 15,61 KB"),
            ("Chi phí đồ thị động", "Dynamic INT8 thêm 22 nút runtime nên chậm hơn FP32 trên mạng nhỏ"),
        ],
        fill=PALETTE["bg_amber"], accent=PALETTE["amber"], font_size=12.5, space_after=6.0,
    )
    add_image_fit(
        ctx8, fig_dir / "report_model_size.png", 6.62, 1.22, 6.06, 2.95,
        caption="Dung lượng ONNX và độ trễ 3 phương án lượng tử hóa",
    )
    add_panel(
        ctx8, 6.62, 4.35, 6.06, 2.35,
        "Đối chứng cấu trúc đồ thị ONNX & Đồng thuận",
        [
            ("Số nút đồ thị", "FP32: 11 nút  ->  Dynamic INT8: 33 nút (+22 nút scale động)"),
            ("Độ đồng thuận nhãn", "99,971% trên Holdout & tập mở rộng 108.611 luồng"),
        ],
        fill=PALETTE["bg_blue"], accent=PALETTE["blue"], font_size=12.5, space_after=6.0,
    )
    set_speaker_notes(
        s8,
        "[4:25 - 5:15 | Cẩm] Em cảm ơn anh Thanh. Em chào Thầy và các bạn, em là Mỷ Cẩm, xin trình bày tiếp phần mô hình và thực nghiệm. "
        "Từ 15 đặc trưng, nhóm bỏ 2 cột cờ hay bị lệch nhãn trong dữ liệu mẫu để giữ 13 đặc trưng ổn định cho mạng tích chập 1 chiều, hơn 7.600 tham số. "
        "Nén 8-bit giúp gọn gần 4 lần và vẫn giữ đúng nhãn 99,97%. Nhưng ở biểu đồ phải, bản 8-bit lại chậm hơn bản gốc gần gấp đôi vì nén động tự thêm các nút tính tỉ lệ lúc chạy trên một mạng vốn quá nhỏ.",
    )
    register_slide(ctx8)

    # --- Slide 09: 4.1 Độ Chính Xác & Kiểm Định Tập Mở Rộng ---
    s9 = prs.slides.add_slide(layout_inner)
    ctx9 = SlideContext(s9, 9, [])
    add_slide_title(ctx9, "4.1 Độ chính xác Holdout & 108.611 luồng mở rộng")
    set_footer(s9, "Nguồn: reports/phase07_extended_evaluation.json", slide_num=9)
    add_styled_table(
        ctx9, SAFE_X0, 1.18, SAFE_W, 2.02,
        ["Mô hình (luật argmax)", "Holdout Acc (400)", "Recall mở rộng (922)", "Báo nhầm (107.689)", "F1 mở rộng"],
        [
            ["1D-CNN FP32", "98,50% [96,77; 99,31]", "98,70% [97,74; 99,25]", "1,03% [0,97; 1,10]", "0,6180"],
            ["1D-CNN INT8", "98,50% [96,77; 99,31]", "98,70% [97,74; 99,25]", "1,03% [0,98; 1,10]", "0,6178"],
            ["Cây quyết định (depth=3)", "97,75% [95,78; 98,81]", "97,29% [96,03; 98,16]", "3,45% [3,34; 3,56]", "0,3245"],
            ["Ngưỡng 1 đặc trưng", "91,00% [87,79; 93,43]", "94,25% [92,56; 95,58]", "10,05% [9,87; 10,23]", "0,1378"],
        ],
        col_widths=[2.75, 2.38, 2.38, 2.79, 1.73], right_align_cols=[1, 2, 3, 4], font_size=11.0,
    )
    add_panel(
        ctx9, SAFE_X0, 3.26, SAFE_W, 0.42,
        "Ngưỡng triển khai P ≥ 0,70: INT8 giảm báo nhầm còn 0,85% & gom ≥ 3 luồng/3s (tỉ lệ nền 117:1).",
        [], fill=PALETTE["bg_green"], accent=PALETTE["green"], title_color=PALETTE["green"], title_size=11.5, animate=False,
    )
    add_image_fit(
        ctx9, fig_dir / "phase03_training_and_confusion.png", SAFE_X0, 3.78, 6.25, 3.00,
        caption="Loss huấn luyện 150 epoch & Ma trận nhầm lẫn Holdout (400 mẫu)",
    )
    add_image_fit(
        ctx9, fig_dir / "phase07_extended_accuracy_ci.png", 7.10, 3.78, 5.58, 3.00,
        caption="Wilson 95% CI trên 108.611 luồng (báo nhầm giảm 3,3x vs Cây quyết định)",
    )
    set_speaker_notes(
        s9,
        "[5:15 - 5:55 | Cẩm] Nhìn bảng và hai biểu đồ: trên 400 mẫu holdout cân bằng, mô hình đạt độ chính xác 98,5% và nén 8-bit không đổi nhãn nào. "
        "Trên hơn 108 nghìn luồng rất lệch ngoài thực tế, thu hồi 98,7% nhưng báo nhầm khoảng 1%, nên nhóm gom cảnh báo theo IP. So với cây quyết định, báo nhầm giảm hơn 3 lần, và ở ngưỡng 0,70 còn 0,85%.",
    )
    register_slide(ctx9)
