"""Slides 01-09: Slidesgo Industrial-Modern EdgeGuard Emerald frames + single-shape rounded cards
with native blurred shadows (<a:outerShdw>), Aptos typography, and scannable checkpoints.
"""

from pathlib import Path
from typing import Callable, Dict

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from slide_style import (
    PALETTE,
    SlideContext,
    _set_run_font,
    add_arch_box,
    add_arch_img,
    add_arch_kpi,
    add_arch_table,
    add_marked_header,
    add_rounded_rect,
    add_square_badge,
    apply_slide_background,
    apply_soft_shadow,
    load_speaker_notes_from_script,
    set_footer,
    set_speaker_notes,
)


def _new_slide(prs, bg_path: Path):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    apply_slide_background(slide, bg_path)
    return slide


def build_slides_part_a(
    prs, root: Path, bgs: Dict[str, Path], register_slide: Callable[[SlideContext], None]
) -> None:
    fig_dir = root / "draft" / "edgeguard-app" / "reports" / "figures"
    illus_dir = root / "draft" / "edgeguard-app" / "slides" / "assets"
    script_notes = load_speaker_notes_from_script(root)

    # =========================================================================
    # SLIDE 01 (Frame A - Slidesgo PPE Cover Composition)
    # =========================================================================
    s1 = _new_slide(prs, bgs["A"])
    ctx1 = SlideContext(s1, 1, [])

    add_arch_img(ctx1, illus_dir / "illus_hero_cafe_shield.png", 0.56, 1.16, 5.10, 4.55, framed=False)

    t1 = s1.shapes.add_textbox(Inches(5.96), Inches(1.06), Inches(6.55), Inches(2.78))
    tf1 = t1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_right = tf1.margin_top = tf1.margin_bottom = 0
    for idx_l, (line_txt, sz) in enumerate([
        ("EDGEGUARD", 46.0),
        ("NIDS", 46.0),
        ("AI BIÊN TẠI CARD MẠNG", 24.5),
    ]):
        p = tf1.paragraphs[0] if idx_l == 0 else tf1.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = 1.16
        p.space_after = Pt(10 if idx_l < 2 else 0)
        r = p.add_run()
        r.text = line_txt
        _set_run_font(r, sz, bold=True, color=PALETTE["charcoal"])

    sub_bar = add_rounded_rect(s1, 5.96, 4.00, 6.35, 0.48, radius_in=0.11)
    sub_bar.fill.solid()
    sub_bar.fill.fore_color.rgb = PALETTE["emerald"]
    sub_bar.line.fill.background()
    apply_soft_shadow(sub_bar, alpha_pct=10, blur_pt=4.0, dist_pt=1.5)
    stf = sub_bar.text_frame
    stf.vertical_anchor = MSO_ANCHOR.MIDDLE
    stf.margin_left = Inches(0.16)
    sp = stf.paragraphs[0]
    sp.alignment = PP_ALIGN.LEFT
    sr = sp.add_run()
    sr.text = "Phát hiện xâm nhập mạng cục bộ 100% ngoại tuyến"
    _set_run_font(sr, 14.0, bold=True, color=PALETTE["charcoal"])

    cover_stats = [
        ("98,50%", "Accuracy", PALETTE["charcoal"], PALETTE["emerald"], PALETTE["white"]),
        ("7,87 KB", "Trọng số INT8", PALETTE["white"], PALETTE["charcoal"], PALETTE["muted"]),
        ("20 - 52 µs", "Suy luận CPU", PALETTE["white"], PALETTE["charcoal"], PALETTE["muted"]),
    ]
    cx = 5.96
    for val, lbl, bg, vc, lc in cover_stats:
        add_arch_kpi(
            ctx1, cx, 4.70, 2.00, 0.86, val, lbl, "",
            bg=bg, val_color=vc, lbl_color=lc, shadow=True, val_size=18.0,
        )
        cx += 2.17

    cred = s1.shapes.add_textbox(Inches(5.96), Inches(5.80), Inches(6.40), Inches(1.02))
    ctf = cred.text_frame
    ctf.word_wrap = True
    ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = 0
    cp0 = ctf.paragraphs[0]
    cp0.space_after = Pt(4)
    cr0 = cp0.add_run()
    cr0.text = "UIT ĐHQG-HCM  |  CE340.G12.LT.TTNT  |  GVHD: ThS. Phan Đình Duy"
    _set_run_font(cr0, 12.4, bold=True, color=PALETTE["charcoal"])
    cp1 = ctf.add_paragraph()
    cr1 = cp1.add_run()
    cr1.text = "Nhóm 6 (50% - 50%): Đặng Chí Thanh (25730067)  •  Bùi Thị Mỷ Cẩm (25730013)  •  12/2026"
    _set_run_font(cr1, 11.6, color=PALETTE["body"])

    set_speaker_notes(s1, script_notes.get(1, "[0:00 - 0:15 | Thanh] Chào mở đầu & Giới thiệu đề tài."))
    register_slide(ctx1)

    # =========================================================================
    # SLIDE 02 (Frame B - Slidesgo PPE Agenda 2x3 Grid)
    # =========================================================================
    s2 = _new_slide(prs, bgs["B"])
    ctx2 = SlideContext(s2, 2, [])
    set_footer(s2, "Phân công phối hợp 50% - 50%", slide_num=2)

    add_marked_header(
        ctx2, "NỘI DUNG", "TRÌNH BÀY & NHÓM 6",
        x=3.32, y=0.38, prefix_w=2.00, hl_w=4.35, font_size=26.0,
    )

    toc_items = [
        ("01", "TỔNG QUAN & RÀNG BUỘC", "Wi-Fi quán cà phê & 4 ngưỡng nhúng", PALETTE["emerald"], PALETTE["charcoal"]),
        ("02", "LÝ THUYẾT & ĐỊNH VỊ", "5-tuple, 1D-CNN, INT8 & 3 đối chứng", PALETTE["emerald"], PALETTE["charcoal"]),
        ("03", "KIẾN TRÚC & TỐI ƯU", "5 tầng biên, sửa báo nhầm & nghịch lý INT8", PALETTE["emerald"], PALETTE["charcoal"]),
        ("04", "THỰC NGHIỆM & DEMO", "108.611 luồng, Wi-Fi load, pin & Demo 5 bước", PALETTE["emerald"], PALETTE["charcoal"]),
        ("05", "TỔNG KẾT & MỞ RỘNG", "Nghiệm thu trung thực, 3 bài học & 3 hướng tiếp", PALETTE["emerald"], PALETTE["charcoal"]),
        ("N6", "NHÓM 6 & CÁCH TIẾP CẬN", "Thanh (Hệ thống/UI)  •  Cẩm (AI/Benchmark)\nLaptop = Thiết bị biên đóng gói (.dmg / .exe)", PALETTE["charcoal"], PALETTE["emerald"]),
    ]
    col_xs = [1.22, 6.76]
    row_ys = [1.46, 3.24, 5.02]
    for idx_t, (code, title, desc, bg, fg) in enumerate(toc_items):
        col = idx_t % 2
        row = idx_t // 2
        tx = col_xs[col]
        ty = row_ys[row]
        add_square_badge(ctx2, tx, ty, 0.72, 0.72, code, bg=bg, fg=fg, font_size=21.0)
        tb = s2.shapes.add_textbox(Inches(tx + 0.92), Inches(ty + 0.02), Inches(4.45), Inches(1.26))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p0 = tf.paragraphs[0]
        p0.alignment = PP_ALIGN.LEFT
        p0.space_after = Pt(4)
        r0 = p0.add_run()
        r0.text = title
        _set_run_font(r0, 15.0, bold=True, color=PALETTE["charcoal"])
        for dline in desc.split("\n"):
            p1 = tf.add_paragraph()
            p1.alignment = PP_ALIGN.LEFT
            p1.line_spacing = 1.22
            p1.space_after = Pt(2)
            r1 = p1.add_run()
            r1.text = dline
            _set_run_font(r1, 12.6, color=PALETTE["body"])

    set_speaker_notes(s2, script_notes.get(2, "[0:15 - 0:45 | Thanh] Giới thiệu thành viên & mạch trình bày."))
    register_slide(ctx2)

    # =========================================================================
    # SLIDE 03 (Frame C - Split Left Single Cards / Right Vector Threat)
    # =========================================================================
    s3 = _new_slide(prs, bgs["C"])
    ctx3 = SlideContext(s3, 3, [])
    set_footer(s3, "Nguồn: docs/academic/1-de-cuong-chi-tiet.md", slide_num=3)

    add_square_badge(ctx3, 0.86, 0.40, 0.60, 0.54, "01", bg=PALETTE["emerald"], fg=PALETTE["charcoal"], font_size=18.0)
    h3a = s3.shapes.add_textbox(Inches(1.60), Inches(0.40), Inches(5.30), Inches(0.54))
    h3tf = h3a.text_frame
    h3tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    h3r = h3tf.paragraphs[0].add_run()
    h3r.text = "WI-FI CÔNG CỘNG &"
    _set_run_font(h3r, 24.0, bold=True, color=PALETTE["charcoal"])

    hl3 = add_rounded_rect(s3, 0.86, 1.02, 4.55, 0.48, radius_in=0.11)
    hl3.fill.solid()
    hl3.fill.fore_color.rgb = PALETTE["emerald"]
    hl3.line.fill.background()
    hl3tf = hl3.text_frame
    hl3tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    hl3tf.margin_left = Inches(0.14)
    hl3p = hl3tf.paragraphs[0]
    hl3p.alignment = PP_ALIGN.LEFT
    hl3r = hl3p.add_run()
    hl3r.text = "RÀNG BUỘC HỆ THỐNG NHÚNG"
    _set_run_font(hl3r, 20.0, bold=True, color=PALETTE["charcoal"])

    add_arch_box(
        ctx3, 0.86, 1.76, 5.95, 1.54,
        "KHOẢNG TRỐNG BẢO VỆ",
        [
            ("Dò cổng tức thì", "AI Agent / nmap quét cổng trong vài giây"),
            ("Giải pháp cũ hụt hơi", "Firewall bỏ sót quét; Cloud trễ & lộ dữ liệu"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["red"], shadow=True,
        title_color=PALETTE["red_dark"], font_size=13.0, title_size=13.8, space_after=6.0,
    )
    add_arch_box(
        ctx3, 0.86, 3.48, 5.95, 1.54,
        "MỤC TIÊU EDGEGUARD NIDS",
        [
            ("100% Ngoại tuyến", "Suy luận CPU laptop, báo quét < 3,0 giây"),
            ("Chung sống êm ái", "Không nghẽn Wi-Fi, không hao pin làm việc"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["emerald"], shadow=True,
        title_color=PALETTE["forest"], font_size=13.0, title_size=13.8, space_after=6.0,
    )

    kpis3 = [
        ("< 2,0 ms", "Độ trễ AI", PALETTE["charcoal"], PALETTE["emerald"], PALETTE["white"]),
        ("≤ 10 MB", "RAM lõi", PALETTE["white"], PALETTE["charcoal"], PALETTE["muted"]),
        ("< 1,5%", "CPU nền", PALETTE["white"], PALETTE["amber_dark"], PALETTE["muted"]),
        ("< 1,0%", "Lệch INT8", PALETTE["mint_soft"], PALETTE["forest"], PALETTE["charcoal"]),
    ]
    kx = 0.86
    for kv, kl, kbg, kvc, klc in kpis3:
        add_arch_kpi(
            ctx3, kx, 5.24, 1.38, 1.24, kv, kl, "",
            bg=kbg, val_color=kvc, lbl_color=klc, shadow=True, val_size=17.0,
        )
        kx += 1.52

    add_arch_img(ctx3, illus_dir / "illus_wifi_threat.png", 7.05, 1.05, 5.38, 4.95, framed=False)

    set_speaker_notes(s3, script_notes.get(3, "[0:45 - 1:30 | Thanh] Nguy cơ Wi-Fi công cộng & 4 ngưỡng nhúng."))
    register_slide(ctx3)

    # =========================================================================
    # SLIDE 04 (Frame E - Scannable Pillars + Positioning Table)
    # =========================================================================
    s4 = _new_slide(prs, bgs["E"])
    ctx4 = SlideContext(s4, 4, [])
    set_footer(s4, "Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 2.1 & 4.4)", slide_num=4)

    add_marked_header(
        ctx4, "LÝ THUYẾT &", "ĐỊNH VỊ NGHIÊN CỨU",
        badge="02", subtitle="Luồng 5-tuple + 1D-CNN siêu gọn + INT8 chạy đơn luồng CPU",
        x=0.82, y=0.28, prefix_w=2.35, hl_w=3.95, font_size=22.0,
    )

    pillars = [
        ("01. LUỒNG 5-TUPLE", "nmap -sS/-sT: 2-4 gói -> RST", PALETTE["white"], PALETTE["amber"]),
        ("02. 1D-CNN GỌN NHẸ", "13 đặc trưng • 7.602 tham số", PALETTE["white"], PALETTE["emerald"]),
        ("03. INT8 & ORT CPU", "Nén 3,86x • 1 luồng (intra_op=1)", PALETTE["mint_soft"], PALETTE["forest"]),
    ]
    px = 0.82
    for idx_p, (pt, pb, pbg, pcol) in enumerate(pillars):
        add_arch_box(
            ctx4, px, 1.24, 3.68, 1.22,
            pt,
            [(pb, "")],
            fill=pbg, dot_color=pcol, shadow=True,
            font_size=13.4, title_size=13.8, space_after=3.0,
        )
        if idx_p < 2:
            arr = s4.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(px + 3.79), Inches(1.72), Inches(0.22), Inches(0.26))
            arr.fill.solid()
            arr.fill.fore_color.rgb = PALETTE["emerald"]
            arr.line.fill.background()
        px += 4.02

    add_arch_table(
        ctx4, 0.82, 2.74, 11.72, 3.94,
        ["Nghiên cứu", "Phần cứng biên", "Mô hình & Phạm vi", "Kết quả / Định vị"],
        [
            ["[3] Qazi (2022)", "Chưa nêu phần cứng", "1D-CNN, 4 lớp CIC-IDS2017", "Accuracy 98,96%"],
            ["[4] Im & Lee (2025)", "MCU nRF52840", "TinyCNN, mạng CAN ô tô", "20,44 KB flash • 26,44 KB RAM"],
            ["[5] Realguard (2022)", "Raspberry Pi gateway", "DNN, 10 tấn công IoT", "Acc 99,57% • 10.600 gói/s"],
            ["EdgeGuard (Đề tài này)", "Laptop cá nhân (CPU)", "1D-CNN INT8, quét TCP (-sS/-sT)", "Holdout 98,50% • 7.868 B • 20-52 µs"],
        ],
        col_widths=[2.45, 2.55, 3.55, 3.17], font_size=12.4, head_size=12.8,
    )

    set_speaker_notes(s4, script_notes.get(4, "[1:30 - 2:05 | Thanh] Cơ sở lý thuyết và định vị nghiên cứu."))
    register_slide(ctx4)

    # =========================================================================
    # SLIDE 05 (Frame D - 5-Layer Loop + Single-Card Coexistence Banner)
    # =========================================================================
    s5 = _new_slide(prs, bgs["D"])
    ctx5 = SlideContext(s5, 5, [])
    set_footer(s5, "Nguồn: docs/edge-nids-architecture.md", slide_num=5)

    add_marked_header(
        ctx5, "KIẾN TRÚC", "5 TẦNG VÒNG LẶP",
        badge="3.1", subtitle="Dữ liệu một chiều với bộ đệm cố định, bảo đảm không bao giờ tràn RAM",
        x=0.88, y=0.28, prefix_w=1.84, hl_w=3.75, font_size=22.0,
    )

    layers = [
        ("01", "CẢM BIẾN", "Card Wi-Fi / LAN\nSẵn trên laptop", PALETTE["charcoal"], PALETTE["emerald"]),
        ("02", "THU NHẬN", "Scapy AsyncSniffer\nHàng đợi 1.000 gói", PALETTE["charcoal"], PALETTE["white"]),
        ("03", "ĐẶC TRƯNG", "Bảng luồng 5-tuple\n13 chiều + log1p", PALETTE["emerald"], PALETTE["charcoal"]),
        ("04", "AI BIÊN", "1D-CNN INT8 ORT\nCPU 1 luồng (batch=1)", PALETTE["emerald"], PALETTE["charcoal"]),
        ("05", "CHẤP HÀNH", "Gom ≥ 3 luồng / 3 s\nTray UI & Chặn IP", PALETTE["charcoal"], PALETTE["emerald"]),
    ]
    cw = 2.08
    gap = 0.31
    cur_x = 0.88
    for idx_l, (lnum, lh, lb, hbg, hfg) in enumerate(layers):
        add_square_badge(ctx5, cur_x, 1.44, cw, 0.56, f"TẦNG {lnum}: {lh}", bg=hbg, fg=hfg, font_size=11.8)
        body = add_rounded_rect(s5, cur_x, 2.08, cw, 1.92, radius_in=0.14)
        body.fill.solid()
        body.fill.fore_color.rgb = PALETTE["white"]
        body.line.color.rgb = PALETTE["charcoal"]
        body.line.width = Pt(1.25)
        apply_soft_shadow(body, alpha_pct=13, blur_pt=5.0, dist_pt=2.0)
        tf = body.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Inches(0.14)
        for j, line in enumerate(lb.split("\n")):
            pl = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
            pl.alignment = PP_ALIGN.CENTER
            pl.space_after = Pt(8 if j == 0 else 0)
            rl = pl.add_run()
            rl.text = line
            _set_run_font(rl, 13.0, bold=(j == 0), color=PALETTE["charcoal"] if j == 0 else PALETTE["body"])

        if idx_l < 4:
            arr = s5.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(cur_x + cw + 0.06), Inches(2.92), Inches(0.19), Inches(0.24))
            arr.fill.solid()
            arr.fill.fore_color.rgb = PALETTE["emerald"]
            arr.line.fill.background()
        cur_x += cw + gap

    add_arch_box(
        ctx5, 0.88, 4.30, 11.64, 2.24,
        "NGUYÊN TẮC CHUNG SỐNG TRÊN LAPTOP",
        [
            ("Không tràn RAM", "Drop-Oldest khi đầy • Log giữ ≤ 500 dòng"),
            ("Không tự cắt mạng", "Whitelist Gateway/DNS • Chỉ chặn với --live-firewall"),
            ("Đa card mạng", "Chọn đúng giao diện Wi-Fi / Ethernet đang dùng"),
        ],
        fill=PALETTE["charcoal"], border=PALETTE["charcoal"], shadow=True, dot_color=PALETTE["emerald"],
        title_color=PALETTE["emerald"], body_color=PALETTE["white"], font_size=13.4, title_size=14.4, space_after=8.0,
    )

    set_speaker_notes(s5, script_notes.get(5, "[2:05 - 2:45 | Thanh] Kiến trúc 5 tầng & nguyên tắc chung sống."))
    register_slide(ctx5)

    # =========================================================================
    # SLIDE 06 (Frame E - Hardware Table + 5-Node Signal Path)
    # =========================================================================
    s6 = _new_slide(prs, bgs["E"])
    ctx6 = SlideContext(s6, 6, [])
    set_footer(s6, "Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 3.2)", slide_num=6)

    add_marked_header(
        ctx6, "PHẦN CỨNG MỤC TIÊU &", "ĐƯỜNG ĐI GÓI TIN",
        badge="3.2", subtitle="Đo thực nghiệm trực tiếp trên 2 laptop Windows x86_64 và macOS ARM64",
        x=0.82, y=0.28, prefix_w=3.92, hl_w=3.55, font_size=22.0,
    )

    add_arch_table(
        ctx6, 0.82, 1.24, 11.72, 2.18,
        ["Thành phần", "Máy 1 (Cẩm - Windows x86_64)", "Máy 2 (Thanh - macOS ARM64)"],
        [
            ["Laptop & CPU", "Lenovo 83LK  |  Intel i5-12450HX (8C/12T)", "MacBook Pro 18,3  |  Apple M1 Pro (8C)"],
            ["Cache L1d & RAM", "L1d 32-48 KB  |  L2 7 MB, L3 12 MB  |  16 GB", "L1d 64-128 KB  |  L2 4-24 MB  |  16 GB"],
            ["Wi-Fi & Driver", "Intel AX203  |  Windows 11 + Npcap", "Wi-Fi 6 (en0)  |  macOS 26.4.1 + BPF"],
        ],
        col_widths=[2.12, 4.80, 4.80], font_size=12.0, head_size=12.4,
    )

    hw_steps = [
        ("01. SÓNG WI-FI", "Gói LAN", PALETTE["white"], PALETTE["charcoal"], PALETTE["body"]),
        ("02. CARD WI-FI", "AX203 / en0", PALETTE["white"], PALETTE["charcoal"], PALETTE["body"]),
        ("03. NHÂN OS", "Npcap / BPF", PALETTE["white"], PALETTE["charcoal"], PALETTE["body"]),
        ("04. APP BUFFER", "Nhịp 50 ms", PALETTE["white"], PALETTE["charcoal"], PALETTE["body"]),
        ("05. L1D CACHE", "7,87 KB INT8", PALETTE["mint_hl"], PALETTE["charcoal"], PALETTE["forest"]),
    ]
    cur_x = 0.82
    cw6 = 2.08
    gap6 = 0.33
    for idx_h, (hh, hb, bg, hc, bc) in enumerate(hw_steps):
        add_arch_box(
            ctx6, cur_x, 3.74, cw6, 1.72,
            hh,
            [(hb, "")],
            fill=bg, dot_color=PALETTE["forest"] if idx_h == 4 else PALETTE["emerald"],
            shadow=True, title_color=hc, body_color=bc, font_size=12.6, title_size=12.6, space_after=4.5,
        )
        if idx_h < 4:
            arr = s6.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(cur_x + cw6 + 0.07), Inches(4.48), Inches(0.19), Inches(0.24))
            arr.fill.solid()
            arr.fill.fore_color.rgb = PALETTE["emerald"]
            arr.line.fill.background()
        cur_x += cw6 + gap6

    add_arch_box(
        ctx6, 0.82, 5.76, 11.72, 0.88,
        "KHÔNG PHẦN CỨNG NGOÀI: Toàn bộ trọng số INT8 (7.868 B) nằm trọn trong L1d Cache cả 2 CPU.",
        [], fill=PALETTE["charcoal"], border=PALETTE["charcoal"], shadow=True,
        title_color=PALETTE["emerald"], title_size=13.0,
    )

    set_speaker_notes(s6, script_notes.get(6, "[2:45 - 3:20 | Thanh] Phần cứng 2 máy thật & đường đi gói tin."))
    register_slide(ctx6)

    # =========================================================================
    # SLIDE 07 (Frame C - 60/70 -> 0/35 Single Hero Card + 4 Step Badges)
    # =========================================================================
    s7 = _new_slide(prs, bgs["C"])
    ctx7 = SlideContext(s7, 7, [])
    set_footer(s7, "Nguồn: reports/flow_classification_e2e*.json", slide_num=7)

    add_marked_header(
        ctx7, "XỬ LÝ LUỒNG &", "TRIỆT TIÊU BÁO NHẦM",
        badge="3.3", subtitle="Khắc phục lỗi báo nhầm trình duyệt mở sẵn bằng quy trình 4 bước",
        x=0.86, y=0.28, prefix_w=2.56, hl_w=4.10, font_size=22.0,
    )

    hero7 = add_rounded_rect(s7, 0.86, 1.24, 4.95, 1.44, radius_in=0.14)
    hero7.fill.solid()
    hero7.fill.fore_color.rgb = PALETTE["charcoal"]
    hero7.line.color.rgb = PALETTE["charcoal"]
    hero7.line.width = Pt(1.25)
    apply_soft_shadow(hero7, alpha_pct=15, blur_pt=5.0, dist_pt=2.0)
    h7tf = hero7.text_frame
    h7tf.word_wrap = True
    h7tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    h7p0 = h7tf.paragraphs[0]
    h7p0.alignment = PP_ALIGN.CENTER
    h7p0.space_after = Pt(4)
    r_old = h7p0.add_run()
    r_old.text = "60/70"
    _set_run_font(r_old, 28.0, bold=True, color=PALETTE["red"])
    r_ar = h7p0.add_run()
    r_ar.text = "  ->  "
    _set_run_font(r_ar, 22.0, bold=True, color=PALETTE["white"])
    r_new = h7p0.add_run()
    r_new.text = "0/35"
    _set_run_font(r_new, 28.0, bold=True, color=PALETTE["emerald"])
    h7p1 = h7tf.add_paragraph()
    h7p1.alignment = PP_ALIGN.CENTER
    r_s = h7p1.add_run()
    r_s.text = "Báo nhầm về 0  •  Bắt 10/10 quét ≤ 65 ms (RTT ≤ 5 ms)"
    _set_run_font(r_s, 11.4, bold=True, color=PALETTE["white"])

    dec_steps = [
        ("01", "ĐỢI KẾT THÚC LUỒNG", "Thấy cờ FIN/RST hoặc rảnh > 3 s"),
        ("02", "SUY LUẬN 1D-CNN INT8", "13 đặc trưng • Ngưỡng P ≥ 0,70"),
        ("03", "LỌC CHIỀU KẾT NỐI", "Chỉ xét luồng từ IP bên ngoài"),
        ("04", "GOM NGƯỠNG CẢNH BÁO", "≥ 3 luồng/3 s -> Bật ALERT"),
    ]
    cy = 2.98
    for idx_d, (dn, dh, db) in enumerate(dec_steps):
        bg_s = PALETTE["emerald"] if idx_d == 3 else PALETTE["charcoal"]
        fg_s = PALETTE["charcoal"] if idx_d == 3 else PALETTE["emerald"]
        add_square_badge(ctx7, 0.86, cy + 0.04, 0.52, 0.52, dn, bg=bg_s, fg=fg_s, font_size=14.0)
        tb = s7.shapes.add_textbox(Inches(1.52), Inches(cy), Inches(4.30), Inches(0.80))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p0 = tf.paragraphs[0]
        p0.alignment = PP_ALIGN.LEFT
        p0.space_after = Pt(2)
        r0 = p0.add_run()
        r0.text = dh
        _set_run_font(r0, 13.2, bold=True, color=PALETTE["charcoal"])
        p1 = tf.add_paragraph()
        p1.alignment = PP_ALIGN.LEFT
        r1 = p1.add_run()
        r1.text = db
        _set_run_font(r1, 12.2, color=PALETTE["body"])
        cy += 0.94

    add_arch_img(
        ctx7, fig_dir / "report_false_alerts.png", 6.08, 1.24, 6.46, 5.40,
        caption="Báo nhầm trình duyệt mở sẵn: Trước sửa (60/70) vs Sau sửa (0/35 cấu hình)",
        framed=True, shadow=True,
    )

    set_speaker_notes(s7, script_notes.get(7, "[3:20 - 4:00 | Thanh] Sửa lỗi báo nhầm 60/70 -> 0/35 & chuyển lượt Cẩm."))
    register_slide(ctx7)

    # =========================================================================
    # SLIDE 08 (Frame D - 1D-CNN Architecture & INT8 Paradox)
    # =========================================================================
    s8 = _new_slide(prs, bgs["D"])
    ctx8 = SlideContext(s8, 8, [])
    set_footer(s8, "Nguồn: reports/phase04_int8_quantization.json", slide_num=8)

    add_marked_header(
        ctx8, "MÔ HÌNH 1D-CNN &", "NGHỊCH LÝ NÉN INT8",
        badge="3.4", subtitle="Lọc 13 đặc trưng ổn định, nén 3,86x trọng số và giải mã chi phí nút scale",
        x=0.88, y=0.28, prefix_w=3.12, hl_w=3.95, font_size=22.0,
    )

    add_arch_table(
        ctx8, 0.88, 1.24, 5.56, 2.26,
        ["Lớp mạng (13 chiều)", "Đầu ra", "Tham số", "MACs"],
        [
            ["Conv1d(1 -> 16, k=3)", "16 x 13", "64", "624"],
            ["Conv1d(16 -> 16, k=3)", "16 x 13", "784", "9.984"],
            ["Linear(208 -> 32 -> 2)", "32 -> 2", "6.754", "6.720"],
            ["Tổng toàn mô hình", "-", "7.602", "17.328"],
        ],
        col_widths=[2.24, 1.00, 1.12, 1.20], right_align_cols=[2, 3], font_size=11.6, head_size=12.0,
    )

    add_arch_box(
        ctx8, 0.88, 3.74, 5.56, 2.90,
        "QUÁ TRÌNH NÉN INT8 & ĐỘ TRỄ",
        [
            ("Lọc 13 chiều", "Bỏ 2 cột cờ SYN/ACK bị lệch nhãn"),
            ("Tại sao nén", "Gọn trong app • Trọng số 7,87 KB vừa L1 Cache"),
            ("Nghịch lý INT8", "Chậm 1,7-1,9x do +22 nút scale động (11 -> 33)"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["amber"], shadow=True,
        title_color=PALETTE["amber_dark"], font_size=12.6, title_size=13.4, space_after=8.0,
    )

    add_arch_img(
        ctx8, fig_dir / "report_model_size.png", 6.70, 1.24, 5.82, 3.60,
        caption="File ONNX (31,66 -> 15,61 KB) & độ trễ 3 phương án nén",
        framed=True, shadow=True,
    )

    add_arch_kpi(
        ctx8, 6.70, 5.08, 2.80, 1.56,
        "3,86x", "NÉN TRỌNG SỐ", "30,4 -> 7,87 KB (-50,7% file)",
        bg=PALETTE["emerald"], val_color=PALETTE["charcoal"], lbl_color=PALETTE["charcoal"],
        sub_color=PALETTE["charcoal"], shadow=True, val_size=26.0,
    )
    add_arch_kpi(
        ctx8, 9.72, 5.08, 2.80, 1.56,
        "99,971%", "ĐỒNG THUẬN NHÃN", "Khớp FP32 trên 108.611 luồng",
        bg=PALETTE["charcoal"], val_color=PALETTE["emerald"], lbl_color=PALETTE["white"],
        sub_color=PALETTE["gray_blk"], shadow=True, val_size=25.0,
    )

    set_speaker_notes(s8, script_notes.get(8, "[4:00 - 4:50 | Cẩm] 1D-CNN 13 đặc trưng & nghịch lý INT8."))
    register_slide(ctx8)

    # =========================================================================
    # SLIDE 09 (Frame E - Holdout & 108.611 Extended Flows)
    # =========================================================================
    s9 = _new_slide(prs, bgs["E"])
    ctx9 = SlideContext(s9, 9, [])
    set_footer(s9, "Nguồn: reports/phase07_extended_evaluation.json", slide_num=9)

    add_marked_header(
        ctx9, "HOLDOUT &", "108.611 LUỒNG MỞ RỘNG",
        badge="4.1", subtitle="Đối chứng 1D-CNN với Cây quyết định trên tập cân bằng và lưu lượng lệch 117:1",
        x=0.82, y=0.26, prefix_w=2.12, hl_w=4.45, font_size=21.5,
    )

    add_arch_table(
        ctx9, 0.82, 1.18, 11.72, 1.98,
        ["Mô hình (argmax)", "Holdout Acc (400)", "Recall mở rộng (922)", "Báo nhầm (107.689)", "F1 mở rộng"],
        [
            ["1D-CNN FP32", "98,50% [96,77; 99,31]", "98,70% [97,74; 99,25]", "1,03% [0,97; 1,10]", "0,6180"],
            ["1D-CNN INT8", "98,50% [96,77; 99,31]", "98,70% [97,74; 99,25]", "1,03% [0,98; 1,10]", "0,6178"],
            ["Cây quyết định (depth=3)", "97,75% [95,78; 98,81]", "97,29% [96,03; 98,16]", "3,45% [3,34; 3,56]", "0,3245"],
            ["Ngưỡng 1 đặc trưng", "91,00% [87,79; 93,43]", "94,25% [92,56; 95,58]", "10,05% [9,87; 10,23]", "0,1378"],
        ],
        col_widths=[2.65, 2.34, 2.34, 2.74, 1.65], right_align_cols=[1, 2, 3, 4], font_size=11.4,
    )

    add_arch_box(
        ctx9, 0.82, 3.28, 11.72, 0.44,
        "NGƯỠNG P ≥ 0,70: INT8 giảm báo nhầm còn 0,85% (thấp hơn 3,3x Cây quyết định) & gom ≥ 3 luồng/3 s.",
        [], fill=PALETTE["charcoal"], border=PALETTE["charcoal"], shadow=False,
        title_color=PALETTE["emerald"], title_size=11.8,
    )

    add_arch_img(
        ctx9, fig_dir / "phase03_training_and_confusion.png", 0.82, 3.86, 6.02, 2.86,
        caption="Loss huấn luyện 150 epoch & Ma trận nhầm lẫn Holdout",
        framed=True, shadow=True,
    )
    add_arch_img(
        ctx9, fig_dir / "phase07_extended_accuracy_ci.png", 7.06, 3.86, 5.48, 2.86,
        caption="Wilson 95% CI trên 108.611 luồng (báo nhầm giảm 3,3x)",
        framed=True, shadow=True,
    )

    set_speaker_notes(s9, script_notes.get(9, "[4:50 - 5:30 | Cẩm] Độ chính xác Holdout và 108.611 luồng mở rộng."))
    register_slide(ctx9)
