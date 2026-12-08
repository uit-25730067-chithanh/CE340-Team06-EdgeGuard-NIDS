"""Slides 10-18: Slidesgo Industrial-Modern EdgeGuard Emerald frames + single-shape rounded cards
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
    add_rule,
    add_square_badge,
    apply_slide_background,
    apply_soft_shadow,
    load_speaker_notes_from_script,
    set_footer,
    set_speaker_notes,
)

DEMO_VIDEO_URL = "https://aceteam-uit.vercel.app/l/u4a0B4"
DEMO_VIDEO_LEN = "2:01"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


def _new_slide(prs, bg_path: Path):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    apply_slide_background(slide, bg_path)
    return slide


def build_slides_part_b(
    prs, root: Path, bgs: Dict[str, Path], register_slide: Callable[[SlideContext], None]
) -> None:
    fig_dir = root / "draft" / "edgeguard-app" / "reports" / "figures"
    shot_dir = root / "docs" / "screenshots"
    illus_dir = root / "draft" / "edgeguard-app" / "slides" / "assets"
    script_notes = load_speaker_notes_from_script(root)

    # =========================================================================
    # SLIDE 10 (Frame C - Real Hardware Perf, Wi-Fi Load & Battery)
    # =========================================================================
    s10 = _new_slide(prs, bgs["C"])
    ctx10 = SlideContext(s10, 10, [])
    set_footer(s10, "Nguồn: empirical_benchmark_metrics.json & phase07_*.json", slide_num=10)

    add_marked_header(
        ctx10, "HIỆU NĂNG THỰC TẾ &", "TIÊU THỤ NĂNG LƯỢNG",
        badge="4.2", subtitle="Đo trên 2 laptop thật: không nghẽn Wi-Fi, pin nhẹ và ghi nhận thẳng lớp Python",
        x=0.86, y=0.28, prefix_w=3.70, hl_w=4.25, font_size=22.0,
    )

    add_arch_img(
        ctx10, fig_dir / "report_embedded_budget.png", 0.86, 1.24, 5.95, 3.54,
        caption="Số đo thực tế 2 máy so với ngưỡng tài nguyên CE340",
        framed=True, shadow=True,
    )
    add_arch_box(
        ctx10, 0.86, 4.98, 5.95, 1.72,
        "CHỊU TẢI WI-FI & LỚP PYTHON",
        [
            ("Chịu tải 10.000 gói/s", "Xử lý 7.329 gói/s • Drop-Oldest • +0,08 MB RAM"),
            ("RSS toàn ứng dụng", "86,3 MB Python/UI (lõi AI đạt 5,6 - 6,5 MB)"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["emerald"], shadow=True,
        font_size=12.4, title_size=13.2, space_after=6.5,
    )

    add_arch_kpi(
        ctx10, 7.08, 1.24, 2.62, 2.54,
        "20,4 / 51,8 µs", "ĐỘ TRỄ INT8 TB", "M2 / M1 (max 626 µs)",
        bg=PALETTE["emerald"], val_color=PALETTE["charcoal"], lbl_color=PALETTE["charcoal"],
        sub_color=PALETTE["charcoal"], shadow=True, val_size=21.5,
    )
    add_arch_kpi(
        ctx10, 9.92, 1.24, 2.62, 2.54,
        "5,6 - 6,5 MB", "RAM LÕI AI + ORT", "Đạt ≤ 10 MB (Win/Mac)",
        bg=PALETTE["white"], val_color=PALETTE["forest"], lbl_color=PALETTE["charcoal"],
        sub_color=PALETTE["muted"], shadow=True, val_size=21.5,
    )
    add_arch_kpi(
        ctx10, 7.08, 4.10, 2.62, 2.56,
        "2,35% / 0,20%", "CPU 1 NHÂN / MÁY", "Tải mô phỏng 78,1 gói/s",
        bg=PALETTE["white"], val_color=PALETTE["amber_dark"], lbl_color=PALETTE["charcoal"],
        sub_color=PALETTE["muted"], shadow=True, val_size=21.5,
    )
    add_arch_kpi(
        ctx10, 9.92, 4.10, 2.62, 2.56,
        "+1,2..+4,7%", "MỨC XẢ PIN TĂNG", "+94,2 .. +387,6 mW (44p)",
        bg=PALETTE["charcoal"], val_color=PALETTE["emerald"], lbl_color=PALETTE["white"],
        sub_color=PALETTE["gray_blk"], shadow=True, val_size=21.5,
    )

    set_speaker_notes(s10, script_notes.get(10, "[5:30 - 6:10 | Cẩm] Hiệu năng 2 laptop thật, chịu tải Wi-Fi & đo pin."))
    register_slide(ctx10)

    # =========================================================================
    # SLIDE 11 (Frame E - Field Deployment Over Wi-Fi)
    # =========================================================================
    s11 = _new_slide(prs, bgs["E"])
    ctx11 = SlideContext(s11, 11, [])
    set_footer(s11, "Nguồn: docs/screenshots/{01,02,09,11} & real_nmap_test_macos.json", slide_num=11)

    add_marked_header(
        ctx11, "TRIỂN KHAI THỰC ĐỊA", "QUA WI-FI THẬT",
        badge="4.3", subtitle="4 trạng thái menu bar macOS khi nhận đợt quét nmap từ máy Windows 11",
        x=0.82, y=0.28, prefix_w=3.55, hl_w=3.20, font_size=22.0,
    )

    shot_flow = [
        ("01_popup_network_secure.png", "01. AN TOÀN (SECURE)", PALETTE["emerald"], PALETTE["charcoal"]),
        ("02_popup_monitoring_flows.png", "02. GIÁM SÁT (MONITORING)", PALETTE["amber"], PALETTE["charcoal"]),
        ("09_live_nmap_alert_block_button.png", "03. BÁO ĐỘNG (ALERT)", PALETTE["red"], PALETTE["white"]),
        ("11_live_popup_ip_isolated_blocked.png", "04. CÔ LẬP IP (BLOCKED)", PALETTE["charcoal"], PALETTE["emerald"]),
    ]
    sw = 2.68
    gap_s = (11.72 - 4 * sw) / 3.0
    for idx_s, (fname, badge_txt, sbg, sfg) in enumerate(shot_flow):
        sx = 0.82 + idx_s * (sw + gap_s)
        add_square_badge(ctx11, sx, 1.24, sw, 0.38, badge_txt, bg=sbg, fg=sfg, font_size=10.8)
        add_arch_img(ctx11, shot_dir / fname, sx, 1.68, sw, 3.34, framed=True, shadow=True)
        if idx_s < 3:
            arr = s11.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(sx + sw + 0.08), Inches(3.22), Inches(0.18), Inches(0.24))
            arr.fill.solid()
            arr.fill.fore_color.rgb = PALETTE["emerald"]
            arr.line.fill.background()

    add_arch_box(
        ctx11, 0.82, 5.24, 11.72, 1.48,
        "KIỂM CHỨNG NMAP THẬT QUA WI-FI (WIN 11 -> MACBOOK EN0)",
        [
            ("Phát hiện đúng IP", "137 luồng PortScan • 10 cảnh báo đúng IP kẻ quét"),
            ("Cô lập tức thời", "Route blackhole khóa 24/24 cổng filtered (nút Block 30 s)"),
            ("Ghi chú minh bạch", "Ảnh 3 & 4 chụp 2 đợt DHCP khác nhau (.136 & .189)"),
        ],
        fill=PALETTE["charcoal"], border=PALETTE["charcoal"], shadow=True, dot_color=PALETTE["emerald"],
        title_color=PALETTE["emerald"], body_color=PALETTE["white"], font_size=12.4, title_size=13.0, space_after=4.5,
    )

    set_speaker_notes(s11, script_notes.get(11, "[6:10 - 6:45 | Cẩm] 4 trạng thái giao diện chạy thật qua Wi-Fi."))
    register_slide(ctx11)

    # =========================================================================
    # SLIDE 12 (Frame F - 5-Step Storyboard + QuickTime Launcher)
    # =========================================================================
    s12 = _new_slide(prs, bgs["F"])
    ctx12 = SlideContext(s12, 12, [])
    set_footer(s12, f"Nguồn: demo/Link_video_demo.txt (Video 2K {DEMO_VIDEO_LEN}) & docs/screenshots", slide_num=12)

    add_marked_header(
        ctx12, "KỊCH BẢN DEMO", "5 BƯỚC THỰC ĐỊA",
        badge="4.4", subtitle="Vòng đời demo qua Wi-Fi thật từ phát hiện quét cổng đến cô lập & phục hồi",
        x=0.88, y=0.28, prefix_w=2.62, hl_w=3.55, font_size=22.0,
    )

    add_rule(ctx12, 1.50, 1.58, 10.20, 0.045, PALETTE["charcoal"])
    demo_steps = [
        ("01", "KHỞI CHẠY", "Menu bar MacBook\nRadar xanh SECURE\nBật/tắt 1 chạm", PALETTE["charcoal"], PALETTE["emerald"], PALETTE["emerald"]),
        ("02", "CÀI ĐẶT & LOG", "1D-CNN INT8\nChọn Wi-Fi • TV/EN\nForensic Logs", PALETTE["charcoal"], PALETTE["white"], PALETTE["charcoal"]),
        ("03", "QUÉT NMAP", "Win 11 nmap -sT\n≥ 3 luồng bật Đỏ\nHiện đúng IP (.136)", PALETTE["amber"], PALETTE["charcoal"], PALETTE["amber"]),
        ("04", "CÔ LẬP IP", "Bấm Block IP Now\n24/24 cổng filtered\nQuét tiếp vẫn Xanh", PALETTE["red"], PALETTE["white"], PALETTE["red"]),
        ("05", "PHỤC HỒI", "Unblock -> quét lại\nBáo Đỏ xác nhận\nHỗ trợ Auto-Block", PALETTE["emerald"], PALETTE["charcoal"], PALETTE["emerald"]),
    ]
    cw12 = 2.08
    gap12 = 0.30
    cur_x = 0.88
    for idx_d, (dn, dh, db, dbg, dfg, ddot) in enumerate(demo_steps):
        add_square_badge(ctx12, cur_x + (cw12 - 0.62) / 2.0, 1.28, 0.62, 0.62, dn, bg=dbg, fg=dfg, font_size=18.0)
        add_arch_box(
            ctx12, cur_x, 2.04, cw12, 2.06,
            dh,
            [("", ln) for ln in db.split("\n")],
            fill=PALETTE["white"], border=PALETTE["charcoal"], shadow=True, dot_color=ddot,
            title_color=PALETTE["charcoal"], font_size=12.0, title_size=12.4, space_after=4.5,
        )
        cur_x += cw12 + gap12

    add_arch_box(
        ctx12, 0.88, 4.38, 6.08, 2.24,
        "MÔI TRƯỜNG & THÔNG SỐ DEMO",
        [
            ("Hai máy thật Wi-Fi", "Win 11 tấn công -> MacBook Pro (en0) phòng vệ"),
            ("Thực thi lõi AI", "1D-CNN INT8 ngoại tuyến + --live-firewall"),
            ("Hoàn thiện đóng gói", ".dmg / .exe • Chọn card Wi-Fi • Auto-Block 4-5 s"),
        ],
        fill=PALETTE["white"], border=PALETTE["charcoal"], shadow=True, dot_color=PALETTE["emerald"],
        font_size=12.6, title_size=13.2, space_after=6.5,
    )

    btn = add_rounded_rect(s12, 7.20, 4.38, 5.26, 1.42, radius_in=0.14)
    btn.fill.solid()
    btn.fill.fore_color.rgb = PALETTE["charcoal"]
    btn.line.color.rgb = PALETTE["charcoal"]
    btn.line.width = Pt(1.25)
    apply_soft_shadow(btn, alpha_pct=15, blur_pt=5.0, dist_pt=2.0)
    btf = btn.text_frame
    btf.word_wrap = True
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    btf.margin_left = btf.margin_right = Inches(0.20)
    bp0 = btf.paragraphs[0]
    bp0.alignment = PP_ALIGN.CENTER
    bp0.space_after = Pt(4)
    br0 = bp0.add_run()
    br0.text = f"VIDEO DEMO THỰC ĐỊA ({DEMO_VIDEO_LEN} · 2K 60fps)"
    _set_run_font(br0, 14.2, bold=True, color=PALETTE["emerald"])
    bp1 = btf.add_paragraph()
    bp1.alignment = PP_ALIGN.CENTER
    bp1.space_after = Pt(3)
    br1 = bp1.add_run()
    br1.text = "Phát trực tiếp bằng QuickTime Player  |  Nhấn mở Drive"
    _set_run_font(br1, 11.2, color=PALETTE["white"])
    bp2 = btf.add_paragraph()
    bp2.alignment = PP_ALIGN.CENTER
    br2 = bp2.add_run()
    br2.text = DEMO_VIDEO_URL
    _set_run_font(br2, 11.4, italic=True, color=PALETTE["mint_hl"])
    btn.click_action.hyperlink.address = DEMO_VIDEO_URL

    add_arch_box(
        ctx12, 7.20, 5.96, 5.26, 0.66,
        "Dự phòng CLI: python main.py --cli --simulate --mode int8",
        [], fill=PALETTE["white"], border=PALETTE["charcoal"], shadow=True,
        title_color=PALETTE["charcoal"], title_size=11.8,
    )

    set_speaker_notes(s12, script_notes.get(12, "[6:45 - 9:20 | Cẩm dẫn & chốt + QuickTime 2:01] Demo 5 bước."))
    register_slide(ctx12)

    # =========================================================================
    # SLIDE 13 (Frame D - Conclusion, 3 Lessons & 3 Practical Future Directions)
    # =========================================================================
    s13 = _new_slide(prs, bgs["D"])
    ctx13 = SlideContext(s13, 13, [])
    set_footer(s13, "Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 5.1 & Mục 5.2)", slide_num=13)

    add_marked_header(
        ctx13, "TỔNG KẾT &", "HƯỚNG PHÁT TRIỂN",
        badge="05", subtitle="Nghiệm thu trung thực, 3 bài học nhúng và 3 hướng tối ưu thực tế",
        x=0.88, y=0.28, prefix_w=2.00, hl_w=3.75, font_size=22.0,
    )

    add_arch_box(
        ctx13, 0.88, 1.24, 5.32, 2.54,
        "KẾT QUẢ ĐẠT MỤC TIÊU",
        [
            ("Chính xác & Nén", "Holdout 98,50% • INT8 3,86x (ΔF1 0,02%)"),
            ("Độ trễ & RAM lõi", "20 - 52 µs (<< 2 ms) • RAM lõi 5,6 - 6,5 MB"),
            ("Thực địa & Pin", "Báo ≤ 0,065 s • Khóa 24/24 • Pin +1,2..+4,7%"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["emerald"], shadow=True,
        title_color=PALETTE["forest"], font_size=12.6, title_size=13.4, space_after=7.0,
    )
    add_arch_box(
        ctx13, 0.88, 4.02, 5.32, 2.58,
        "HẠN CHẾ GHI NHẬN TRUNG THỰC",
        [
            ("Lớp app Python", "CPU 1 nhân 2,35% • RSS toàn tiến trình 86,3 MB"),
            ("INT8 động", "Chậm hơn FP32 1,7-1,9x (+22 nút scale)"),
            ("Wi-Fi trễ cao", "RTT ≥ 6 ms dễ sót cổng đóng (train RTT 0,69 ms)"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["red"], shadow=True,
        title_color=PALETTE["red_dark"], font_size=12.6, title_size=13.4, space_after=7.0,
    )

    rt1 = s13.shapes.add_textbox(Inches(6.50), Inches(1.22), Inches(5.76), Inches(0.36))
    r1 = rt1.text_frame.paragraphs[0].add_run()
    r1.text = "3 BÀI HỌC THỰC TẾ"
    _set_run_font(r1, 14.0, bold=True, color=PALETTE["charcoal"])

    lessons = [
        ("01", "Nén không tự nhanh hơn:", "INT8 động giảm RAM 3,86x nhưng thêm nút scale"),
        ("02", "Test trọn vòng đời:", "Lỗi báo nhầm 60/70 chỉ lộ khi giữ luồng mở sẵn"),
        ("03", "Lab khác Wi-Fi thật:", "Mạng công cộng có độ trễ RTT cao hơn nhiều"),
    ]
    ly = 1.68
    for ln, ll, lb in lessons:
        add_square_badge(ctx13, 6.50, ly, 0.46, 0.46, ln, bg=PALETTE["charcoal"], fg=PALETTE["emerald"], font_size=13.0)
        tb = s13.shapes.add_textbox(Inches(7.08), Inches(ly - 0.02), Inches(5.18), Inches(0.62))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = 1.18
        rl = p.add_run()
        rl.text = f"{ll} "
        _set_run_font(rl, 12.6, bold=True, color=PALETTE["charcoal"])
        rb = p.add_run()
        rb.text = lb
        _set_run_font(rb, 12.2, color=PALETTE["body"])
        ly += 0.72

    add_rule(ctx13, 6.50, 3.88, 5.76, 0.025, PALETTE["charcoal"])

    rt2 = s13.shapes.add_textbox(Inches(6.50), Inches(4.02), Inches(5.76), Inches(0.36))
    r2 = rt2.text_frame.paragraphs[0].add_run()
    r2.text = "3 HƯỚNG PHÁT TRIỂN THỰC TẾ"
    _set_run_font(r2, 14.0, bold=True, color=PALETTE["forest"])

    futures = [
        ("01", "Viết lại lõi C++ / Rust:", "Hạ RSS toàn app từ 86,3 MB xuống < 10 MB"),
        ("02", "Static INT8 & NPU biên:", "Bỏ chi phí scale động, tận dụng NPU laptop"),
        ("03", "Mẫu RTT cao & quét mới:", "Thu Wi-Fi RTT ≥ 6 ms, thêm quét UDP/FIN/Null"),
    ]
    fy = 4.48
    for fn, fl, fb in futures:
        add_square_badge(ctx13, 6.50, fy, 0.46, 0.46, fn, bg=PALETTE["emerald"], fg=PALETTE["charcoal"], font_size=13.0)
        tb = s13.shapes.add_textbox(Inches(7.08), Inches(fy - 0.02), Inches(5.18), Inches(0.62))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = 1.18
        rl = p.add_run()
        rl.text = f"{fl} "
        _set_run_font(rl, 12.6, bold=True, color=PALETTE["charcoal"])
        rb = p.add_run()
        rb.text = fb
        _set_run_font(rb, 12.2, color=PALETTE["body"])
        fy += 0.74

    set_speaker_notes(s13, script_notes.get(13, "[9:20 - 9:55 | Cẩm] Tổng kết nghiệm thu & 3 hướng phát triển thực tế."))
    register_slide(ctx13)

    # =========================================================================
    # SLIDE 14 (Frame E - Clean Single-Card IEEE References)
    # =========================================================================
    s14 = _new_slide(prs, bgs["E"])
    ctx14 = SlideContext(s14, 14, [])
    set_footer(s14, "Nguồn: docs/academic/4-bao-cao-do-an.md", slide_num=14)

    add_marked_header(
        ctx14, "TÀI LIỆU", "THAM KHẢO CHUẨN IEEE",
        x=0.82, y=0.28, prefix_w=1.50, hl_w=4.60, font_size=22.0,
    )

    refs_left = [
        "[1] I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, \"Toward generating a new intrusion detection dataset and intrusion traffic characterization,\" ICISSP, 2018, pp. 108-116.",
        "[2] M. Roopak, G. Y. Tian, and J. Chambers, \"Deep learning models for cyber security in IoT networks,\" IEEE CCWC, 2019, pp. 452-457.",
        "[3] E. U. H. Qazi et al., \"A 1D-CNN based deep learning system for network intrusion detection,\" Applied Sciences, vol. 12, no. 16, Art. no. 7986, 2022.",
        "[4] H. Im and S. Lee, \"TinyML-based IDS for in-vehicle network using CNN on embedded devices,\" IEEE Embedded Systems Letters, vol. 17, no. 2, pp. 67-70, 2025.",
        "[5] X.-H. Nguyen et al., \"Realguard: A lightweight NIDS for IoT gateways,\" Sensors, vol. 22, no. 2, Art. no. 432, 2022.",
        "[6] P.-C. Nguyen, Q.-T. Nguyen, and K.-H. Le, \"An ensemble feature selection algorithm for ML-based IDS,\" IEEE NICS, 2021, pp. 50-54.",
    ]
    refs_right = [
        "[7] W. Eddy, Ed., \"Transmission Control Protocol (TCP),\" RFC 9293, IETF, Aug. 2022.",
        "[8] G. F. Lyon, Nmap Network Scanning: The Official Nmap Project Guide. Insecure.Com LLC, 2009.",
        "[9] B. Jacob et al., \"Quantization and training of neural networks for efficient integer-arithmetic-only inference,\" CVPR, 2018, pp. 2704-2713.",
        "[10] A. Paszke et al., \"PyTorch: An imperative style, high-performance deep learning library,\" NeurIPS, 2019, pp. 8024-8035.",
        "[11] ONNX Runtime developers, \"ONNX Runtime,\" https://onnxruntime.ai (01/12/2026).",
        "[12] P. Biondi and the Scapy community, \"Scapy: Packet crafting for Python,\" https://scapy.net (01/12/2026).",
        "[13] K. Hinum, \"Apple M1 Pro processor - Benchmarks and specs,\" Notebookcheck (02/12/2026).",
    ]
    for col_x, col_refs in ((0.82, refs_left), (6.80, refs_right)):
        card = add_rounded_rect(s14, col_x, 1.08, 5.74, 5.54, radius_in=0.14)
        card.fill.solid()
        card.fill.fore_color.rgb = PALETTE["white"]
        card.line.color.rgb = PALETTE["charcoal"]
        card.line.width = Pt(1.25)
        apply_soft_shadow(card, alpha_pct=14, blur_pt=5.0, dist_pt=2.0)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.22)
        tf.margin_right = Inches(0.20)
        tf.margin_top = Inches(0.18)
        for i, ref in enumerate(col_refs):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.LEFT
            p.space_after = Pt(8.0)
            p.line_spacing = 1.15
            r = p.add_run()
            r.text = ref
            _set_run_font(r, 11.4, color=PALETTE["body"])

    set_speaker_notes(s14, script_notes.get(14, "[9:55 - 10:08 | Cẩm] 13 tài liệu tham khảo chuẩn IEEE."))
    register_slide(ctx14)

    # =========================================================================
    # SLIDE 15 (Frame F - Slidesgo PPE Closing & Q&A)
    # =========================================================================
    s15 = _new_slide(prs, bgs["F"])
    ctx15 = SlideContext(s15, 15, [])
    set_footer(s15, "CE340.G12.LT.TTNT  |  EdgeGuard NIDS", slide_num=15)

    add_square_badge(ctx15, 0.92, 0.96, 3.65, 0.42, "NHÓM 6  |  EDGEGUARD NIDS", bg=PALETTE["charcoal"], fg=PALETTE["emerald"], font_size=12.4)

    h15 = s15.shapes.add_textbox(Inches(0.92), Inches(1.56), Inches(6.20), Inches(1.50))
    h15tf = h15.text_frame
    h15tf.word_wrap = True
    h15tf.margin_left = h15tf.margin_right = h15tf.margin_top = h15tf.margin_bottom = 0
    p0 = h15tf.paragraphs[0]
    p0.space_after = Pt(4)
    r0 = p0.add_run()
    r0.text = "XIN CẢM ƠN!"
    _set_run_font(r0, 44.0, bold=True, color=PALETTE["charcoal"])
    p1 = h15tf.add_paragraph()
    r1 = p1.add_run()
    r1.text = "THẦY DUY & CÁC BẠN ĐÃ LẮNG NGHE"
    _set_run_font(r1, 18.0, bold=True, color=PALETTE["body"])

    qa_bar = add_rounded_rect(s15, 0.92, 3.22, 5.80, 0.48, radius_in=0.11)
    qa_bar.fill.solid()
    qa_bar.fill.fore_color.rgb = PALETTE["emerald"]
    qa_bar.line.fill.background()
    apply_soft_shadow(qa_bar, alpha_pct=10, blur_pt=4.0, dist_pt=1.5)
    qtf = qa_bar.text_frame
    qtf.vertical_anchor = MSO_ANCHOR.MIDDLE
    qtf.margin_left = Inches(0.16)
    qp = qtf.paragraphs[0]
    qp.alignment = PP_ALIGN.LEFT
    qr = qp.add_run()
    qr.text = "MỜI THẦY VÀ CÁC BẠN ĐẶT CÂU HỎI THẢO LUẬN (Q&A)"
    _set_run_font(qr, 13.6, bold=True, color=PALETTE["charcoal"])

    c15 = add_rounded_rect(s15, 0.92, 3.94, 6.25, 2.42, radius_in=0.14)
    c15.fill.solid()
    c15.fill.fore_color.rgb = PALETTE["white"]
    c15.line.color.rgb = PALETTE["charcoal"]
    c15.line.width = Pt(1.25)
    apply_soft_shadow(c15, alpha_pct=14, blur_pt=5.0, dist_pt=2.0)
    ctf15 = c15.text_frame
    ctf15.word_wrap = True
    ctf15.vertical_anchor = MSO_ANCHOR.MIDDLE
    ctf15.margin_left = Inches(0.24)
    ctf15.margin_right = Inches(0.20)
    p_head = ctf15.paragraphs[0]
    p_head.alignment = PP_ALIGN.LEFT
    p_head.space_after = Pt(8)
    rd = p_head.add_run()
    rd.text = "●  "
    _set_run_font(rd, 13.5, bold=True, color=PALETTE["emerald"])
    rh = p_head.add_run()
    rh.text = "THÔNG TIN & TÀI NGUYÊN ĐỒ ÁN"
    _set_run_font(rh, 13.4, bold=True, color=PALETTE["charcoal"])

    contact_rows = [
        ("Thành viên", "Đặng Chí Thanh (25730067) | Bùi Thị Mỷ Cẩm (25730013)", None),
        ("GVHD", "ThS. Phan Đình Duy (Khoa Kỹ thuật Máy tính - UIT)", None),
        ("GitHub Repo", REPO_URL, REPO_URL),
        ("Video Demo 2K", DEMO_VIDEO_URL, DEMO_VIDEO_URL),
    ]
    for lbl, val, url in contact_rows:
        cp = ctf15.add_paragraph()
        cp.alignment = PP_ALIGN.LEFT
        cp.space_after = Pt(5.5)
        rl = cp.add_run()
        rl.text = f"• {lbl}: "
        _set_run_font(rl, 11.6, bold=True, color=PALETTE["charcoal"])
        rv = cp.add_run()
        rv.text = val
        if url:
            rv.hyperlink.address = url
        _set_run_font(rv, 11.6, bold=bool(url), color=PALETTE["forest"] if url else PALETTE["body"])

    add_arch_img(ctx15, illus_dir / "illus_closing_qa.png", 7.42, 1.10, 4.92, 5.20, framed=False)

    set_speaker_notes(s15, script_notes.get(15, "[10:08 - 10:21 | Cẩm] Cảm ơn & mời Q&A."))
    register_slide(ctx15)

    # =========================================================================
    # SLIDE 16 (Frame E - Phụ Lục A: 15 Đặc Trưng & Feature Ablation)
    # =========================================================================
    s16 = _new_slide(prs, bgs["E"])
    ctx16 = SlideContext(s16, 16, [])
    set_footer(s16, "Nguồn: ablation_study_feature_selection.csv & phase03_feature_set_comparison.json", slide_num=16)

    add_marked_header(
        ctx16, "PHỤ LỤC A:", "15 ĐẶC TRƯNG & ABLATION",
        badge="PL-A", subtitle="5-Fold CV & Stress Test cờ TCP lý giải chọn 13 đặc trưng ổn định",
        x=0.82, y=0.28, prefix_w=1.84, hl_w=4.65, font_size=21.5,
    )

    add_arch_table(
        ctx16, 0.82, 1.24, 5.65, 2.46,
        ["Cấu hình (5-Fold CV)", "Chiều", "RF F1", "MLP F1"],
        [
            ["Full-78D", "78", "0,9955 ± 0,0052", "0,9945 ± 0,0041"],
            ["Edge-15D (trích xuất)", "15", "0,9955 ± 0,0041", "0,9885 ± 0,0060"],
            ["Edge-13D-noFlags (CNN)", "13", "0,9940 ± 0,0042", "0,9783 ± 0,0114"],
            ["Minimal-4D", "4", "0,9634 ± 0,0065", "0,9580 ± 0,0080"],
        ],
        col_widths=[2.12, 0.73, 1.40, 1.40], right_align_cols=[1, 2, 3], font_size=11.4, head_size=11.8,
    )
    add_arch_box(
        ctx16, 0.82, 3.92, 5.65, 2.74,
        "STRESS TEST CỜ TCP",
        [
            ("1D-CNN 15-D (8.626 params)", "Gặp nmap -sS: F1 tụt 0,9876 -> 0,9263"),
            ("1D-CNN 13-D (7.602 params)", "Giữ vững F1 = 0,9851 (Recall 0,99) mọi cờ TCP"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["emerald"], shadow=True,
        font_size=12.6, title_size=13.2, space_after=8.0,
    )
    add_arch_img(
        ctx16, fig_dir / "feature_importance_top15.png", 6.74, 1.24, 5.80, 2.66,
        caption="Top 15 / 78 đặc trưng CIC-IDS2017 (RF; 5/15 thuộc Edge-15D)",
        framed=True, shadow=True,
    )
    add_arch_img(
        ctx16, fig_dir / "phase02_input_dim_cost.png", 6.74, 4.04, 5.80, 2.66,
        caption="Chi phí MACs theo số chiều (+1.328 MACs / 1 đặc trưng)",
        framed=True, shadow=True,
    )

    set_speaker_notes(s16, script_notes.get(16, "Phụ lục A: Giải trình rút gọn từ 78 -> 15 -> 13 đặc trưng."))
    register_slide(ctx16)

    # =========================================================================
    # SLIDE 17 (Frame C - Phụ Lục B: Giới Hạn RTT, Tăng Cường & McNemar)
    # =========================================================================
    s17 = _new_slide(prs, bgs["C"])
    ctx17 = SlideContext(s17, 17, [])
    set_footer(s17, "Nguồn: reports/rtt_augmentation_experiment.json & scan_open_ports_rtt.json", slide_num=17)

    add_marked_header(
        ctx17, "PHỤ LỤC B:", "GIỚI HẠN RTT & MCNEMAR",
        badge="PL-B", subtitle="Giới hạn độ trễ Wi-Fi (RTT ≥ 6 ms), tăng cường 5 seed & kiểm định thống kê",
        x=0.86, y=0.28, prefix_w=1.84, hl_w=4.45, font_size=21.5,
    )

    add_arch_img(
        ctx17, fig_dir / "report_rtt_sweep.png", 0.86, 1.24, 5.72, 3.06,
        caption="P(PortScan) suy giảm khi RTT tăng (ngưỡng 0,70)",
        framed=True, shadow=True,
    )
    add_arch_box(
        ctx17, 0.86, 4.50, 5.72, 2.18,
        "KIỂM ĐỊNH MCNEMAR (108.611 LUỒNG)",
        [
            ("CNN vs Cây quyết định", "Đúng riêng 3.224 vs 614 (p ≈ 0, ý nghĩa rõ)"),
            ("FP32 vs INT8 (0,70)", "Đúng riêng 24 vs 16 (p = 0,268, tương đương)"),
        ],
        fill=PALETTE["charcoal"], border=PALETTE["charcoal"], shadow=True, dot_color=PALETTE["emerald"],
        title_color=PALETTE["emerald"], body_color=PALETTE["white"], font_size=12.4, title_size=12.8, space_after=7.0,
    )

    add_arch_table(
        ctx17, 6.84, 1.24, 5.70, 2.66,
        ["Cấu hình (FP32, 0,70)", "FPR TB", "Recall", "Seed đạt (/5) @ 1..50 ms"],
        [
            ["Gốc (k=0)", "1,11%", "98,72%", "4 / 0 / 0 / 0 / 0 / 0"],
            ["Nhẹ (k=1, 15ms, +686)", "1,24%", "98,50%", "4 / 4 / 4 / 4 / 4 / 3"],
            ["Mạnh (k=3, 40ms, +2.058)", "1,77%", "98,94%", "4 / 4 / 4 / 4 / 4 / 4"],
        ],
        col_widths=[2.04, 0.82, 0.82, 2.02], right_align_cols=[1, 2, 3], font_size=11.4, head_size=11.8,
    )
    add_arch_box(
        ctx17, 6.84, 4.14, 5.70, 2.54,
        "LÝ DO GIỮ MÔ HÌNH GỐC",
        [
            ("Dao động seed", "Đổi seed khiến FPR dao động 0,81 - 1,68%"),
            ("Đánh đổi báo nhầm", "Bản mạnh đẩy FPR lên 1,77%; seed 43 vẫn trượt"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["amber"], shadow=True,
        title_color=PALETTE["amber_dark"], font_size=12.4, title_size=13.0, space_after=7.5,
    )

    set_speaker_notes(s17, script_notes.get(17, "Phụ lục B: Đồ thị giới hạn RTT, tăng cường 5 seed và McNemar."))
    register_slide(ctx17)

    # =========================================================================
    # SLIDE 18 (Frame D - Phụ Lục C: Chi Tiết Đo Xả Pin & Kiểm Định 7 Tầng)
    # =========================================================================
    s18 = _new_slide(prs, bgs["D"])
    ctx18 = SlideContext(s18, 18, [])
    set_footer(s18, "Nguồn: reports/phase07_battery_drain.json & verify_final.py", slide_num=18)

    add_marked_header(
        ctx18, "PHỤ LỤC C:", "ĐO PIN & KIỂM ĐỊNH 7 TẦNG",
        badge="PL-C", subtitle="4 lượt đo pin Windows 11 cùng kiểm thử tự động 273 mục",
        x=0.88, y=0.28, prefix_w=1.84, hl_w=4.75, font_size=21.5,
    )

    add_arch_table(
        ctx18, 0.88, 1.24, 5.95, 2.60,
        ["Ước lượng (4x44p)", "Nền rảnh", "EdgeGuard", "Tăng thêm"],
        [
            ["Trung vị tức thời", "7.780,8 mW", "7.875,0 mW", "+94,2 mW (+1,21%)"],
            ["Sụt dung lượng pin", "8.721,2 mW", "8.928,0 mW", "+206,8 mW (+2,37%)"],
            ["Trung bình tức thời", "8.308,8 mW", "8.696,4 mW", "+387,6 mW (+4,67%)"],
        ],
        col_widths=[1.82, 1.18, 1.18, 1.77], right_align_cols=[1, 2, 3], font_size=11.4, head_size=11.8,
    )
    add_arch_box(
        ctx18, 0.88, 4.06, 5.95, 2.58,
        "ĐIỀU KIỆN ĐO PIN (WINDOWS 11)",
        [
            ("Phương pháp", "Đọc BatteryStatus mỗi 10 s • 4 lượt 44p rút sạc"),
            ("Kết quả thực đo", "2/2 cặp lượt tăng nhẹ +1,2% đến +4,7% (~8 W)"),
        ],
        fill=PALETTE["white"], dot_color=PALETTE["charcoal"], shadow=True,
        font_size=12.4, title_size=13.0, space_after=7.5,
    )
    add_arch_box(
        ctx18, 7.08, 1.24, 5.44, 5.40,
        "KIỂM THỬ & 7 TẦNG VERIFY_FINAL.PY",
        [
            ("Pytest Suite", "273 mục (Unix 270 pass; Win 269 pass; 1 xfail RTT)"),
            ("Tầng 1 - 3", "Cấu trúc thư mục, tệp bắt buộc & thành viên Nhóm 6"),
            ("Tầng 4 - 5", "100% liên kết Markdown & pytest sạch cảnh báo"),
            ("Tầng 6 - 7", "Đóng gói ZIP nộp bài < 50 MB & toàn vẹn SSOT"),
        ],
        fill=PALETTE["charcoal"], border=PALETTE["charcoal"], shadow=True, dot_color=PALETTE["emerald"],
        title_color=PALETTE["emerald"], body_color=PALETTE["white"], font_size=12.6, title_size=13.2, space_after=10.5,
    )

    set_speaker_notes(s18, script_notes.get(18, "Phụ lục C: Chi tiết đo xả pin trên Windows 11 & kiểm định 7 tầng."))
    register_slide(ctx18)
