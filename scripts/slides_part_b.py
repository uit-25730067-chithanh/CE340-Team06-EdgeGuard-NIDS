"""Slide builders for Slides 10-18 (Perf, Real Wi-Fi, Demo, Conclusion, Refs, Q&A, Appendices)."""

from pathlib import Path
from typing import Callable

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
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

DEMO_VIDEO_URL = "https://aceteam-uit.vercel.app/l/u4a0B4"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


def build_slides_part_b(prs, root: Path, register_slide: Callable[[SlideContext], None]) -> None:
    fig_dir = root / "draft" / "edgeguard-app" / "reports" / "figures"
    shot_dir = root / "docs" / "screenshots"
    layout_inner = prs.slide_layouts[11]  # Trang trong 1
    layout_blank = prs.slide_layouts[3]   # BLANK (khung giống trang bìa)

    # --- Slide 10: 4.2 Hiệu Năng Thiết Bị Thật & Năng Lượng ---
    s10 = prs.slides.add_slide(layout_inner)
    ctx10 = SlideContext(s10, 10, [])
    add_slide_title(ctx10, "4.2 Hiệu năng thiết bị thật & Tiêu thụ năng lượng", "Cẩm | 45s")
    set_footer(
        s10,
        "Nguồn: empirical_benchmark_metrics.json & phase07_{latency,cpu,battery}.json",
        slide_num=10,
    )
    add_image_fit(
        ctx10, fig_dir / "report_embedded_budget.png", SAFE_X0, 1.15, 6.20, 2.75,
        caption="Đối chiếu số đo thực nghiệm với ngân sách học phần",
    )
    add_image_fit(
        ctx10, fig_dir / "phase07_latency_distribution.png", SAFE_X0, 4.02, 6.20, 2.75,
        caption="Phân bố độ trễ suy luận trên Máy 1 (5 đợt x 2.000 lượt)",
    )
    add_stat_tile(ctx10, 7.05, 1.15, 2.70, 1.40, "20,4 / 51,8 µs", "Độ trễ INT8 TB", "M2 / M1 (max 626 µs)", PALETTE["blue"], PALETTE["bg_blue"])
    add_stat_tile(ctx10, 9.95, 1.15, 2.73, 1.40, "5,6 - 6,5 MB", "RAM lõi AI + ORT", "RSS Python CLI: 86,3 MB", PALETTE["green"], PALETTE["bg_green"])
    add_stat_tile(ctx10, 7.05, 2.70, 2.70, 1.40, "2,35% / 0,20%", "CPU 1 luồng / toàn máy", "78,1 gói/s (38 luồng/s)", PALETTE["amber"], PALETTE["bg_amber"])
    add_stat_tile(ctx10, 9.95, 2.70, 2.73, 1.40, "+1,2% .. +4,7%", "Mức xả pin tăng thêm", "+94,2 .. +387,6 mW (44p)", PALETTE["navy"], PALETTE["bg_card"])
    add_card(
        ctx10, 7.05, 4.28, 5.63, 2.48,
        "Kiểm thử chịu tải & Minh bạch kỹ thuật",
        [
            ("Bơm 10.000 gói/s", "Đạt 7.329 gói/s; hàng đợi thử nghiệm 500 gói bỏ gói cũ (62,54%), RAM +0,08 MB."),
            ("Điểm trung thực", "RSS tiến trình Python đạt 86,3 MB và 2/59 lần chạy CI Linux chạm 10,55 - 10,68 MB lõi AI."),
        ],
        fill=PALETTE["bg_card"], border=PALETTE["border"], font_size=12.0,
    )
    set_speaker_notes(
        s10,
        "Độ trễ INT8 chỉ chiếm 1-3% ngân sách 2 ms. Về pin trên Máy 1 qua 4 lượt 44 phút, EdgeGuard chỉ tăng 1,21-4,67% công suất xả.",
    )
    register_slide(ctx10)

    # --- Slide 11: 4.3 Kết Quả Triển Khai Thực Địa & Giới Hạn RTT ---
    s11 = prs.slides.add_slide(layout_inner)
    ctx11 = SlideContext(s11, 11, [])
    add_slide_title(ctx11, "4.3 Triển khai thực địa qua Wi-Fi & Giới hạn RTT", "Cẩm | 40s")
    set_footer(s11, "Nguồn: reports/real_nmap_test_macos.json & scan_open_ports_rtt.json", slide_num=11)
    add_image_fit(ctx11, shot_dir / "01_popup_network_secure.png", SAFE_X0, 1.15, 2.02, 2.70, caption="An toàn (SECURE)")
    add_image_fit(ctx11, shot_dir / "09_live_nmap_alert_block_button.png", 2.78, 1.15, 2.02, 2.70, caption="Cảnh báo (ALERT)")
    add_image_fit(ctx11, shot_dir / "12_live_blocked_ips_active.png", 4.92, 1.15, 2.65, 2.70, caption="Blocked IPs")
    add_card(
        ctx11, SAFE_X0, 4.02, 6.92, 2.75,
        "Thử nghiệm quét nmap thật qua Wi-Fi (Win 11 -> macOS en0)",
        [
            ("Đợt đo 02/12 (INT8)", "Bắt 137 luồng PortScan (44-47 luồng/đợt), 10 cảnh báo đúng IP, cô lập 24/24 cổng thành filtered (RTT router 4,14 ms)."),
            ("Đợt đo 03/12 (--live-firewall)", "Popup giữ nút Block IP Now 30 s; bấm chặn thực thi route blackhole tức thời & lưu Forensic Logs."),
        ],
        fill=PALETTE["bg_green"], border=PALETTE["green"], font_size=12.0,
    )
    add_image_fit(
        ctx11, fig_dir / "report_rtt_sweep.png", 7.75, 1.15, 4.93, 3.15,
        caption="Xác suất P(PortScan) suy giảm khi RTT mạng tăng",
    )
    add_card(
        ctx11, 7.75, 4.42, 4.93, 2.35,
        "Giới hạn miền theo độ trễ RTT",
        [
            ("Cổng đóng (RTT ≥ 6 ms)", "Trung vị luồng train chỉ 0,69 ms nên P(PortScan) rơi dưới ngưỡng 0,70."),
            ("Cổng mở (≥ 3 cổng)", "Vẫn bắt được tới 30 ms (-sS) và 80 ms (-sT)."),
        ],
        fill=PALETTE["bg_amber"], border=PALETTE["amber"], font_size=12.0,
    )
    set_speaker_notes(
        s11,
        "Ứng dụng chạy thực tế qua Wi-Fi bắt trọn 24/24 cổng quét và cô lập IP ngay trên macOS. "
        "Tuy nhiên ở RTT từ 6 ms trở lên, dò cổng đóng bị bỏ sót do lệch phân bố thời lượng tập train.",
    )
    register_slide(ctx11)

    # --- Slide 12: 4.4 Video Demo Thực Nghiệm (Kẹp Gần Cuối) ---
    s12 = prs.slides.add_slide(layout_inner)
    ctx12 = SlideContext(s12, 12, [])
    add_slide_title(ctx12, "4.4 Video Demo: Phát hiện & Cô lập nmap qua Wi-Fi", "Thanh | 90s")
    set_footer(s12, "Nguồn: demo/Link_video_demo.txt & docs/screenshots/08..15", slide_num=12)

    add_image_fit(
        ctx12, shot_dir / "08_windows_nmap_filtered_terminal.png", SAFE_X0, 1.15, 4.10, 3.00,
        caption="Win 11: nmap 24/24 cổng -> filtered",
    )
    add_image_fit(
        ctx12, shot_dir / "15_live_forensic_threats_only.png", 4.92, 1.15, 3.75, 3.00,
        caption="macOS: Forensic Logs (41 luồng PortScan)",
    )

    btn = s12.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(SAFE_X0), Inches(4.32), Inches(8.02), Inches(1.12)
    )
    btn.adjustments[0] = 0.08
    btn.fill.solid()
    btn.fill.fore_color.rgb = PALETTE["navy"]
    btn.line.color.rgb = PALETTE["blue"]
    btn.line.width = Pt(2.0)
    btf = btn.text_frame
    btf.word_wrap = True
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp0 = btf.paragraphs[0]
    bp0.alignment = PP_ALIGN.CENTER
    bp0.space_after = Pt(4)
    br0 = bp0.add_run()
    br0.text = "▶  XEM VIDEO DEMO THỰC NGHIỆM (1080p - NHẤN ĐỂ MỞ)"
    br0.hyperlink.address = DEMO_VIDEO_URL
    _set_run_font(br0, 16.0, bold=True, color=PALETTE["white"])
    bp1 = btf.add_paragraph()
    bp1.alignment = PP_ALIGN.CENTER
    br1 = bp1.add_run()
    br1.text = f"Bản quay thực địa 1080p qua Wi-Fi  |  {DEMO_VIDEO_URL}"
    br1.hyperlink.address = DEMO_VIDEO_URL
    _set_run_font(br1, 11.5, italic=True, color=PALETTE["bg_blue"])
    ctx12.register_anim(btn)

    add_card(
        ctx12, SAFE_X0, 5.58, 8.02, 1.22,
        "Phương án dự phòng trực tiếp (Offline Fallback)",
        [("Chế độ mô phỏng CLI/GUI", "Chạy python main.py --cli --simulate --mode int8 khi lớp học mất mạng.")],
        fill=PALETTE["bg_card"], border=PALETTE["border"], font_size=12.0, title_size=13.5,
    )
    add_card(
        ctx12, 8.85, 1.15, 3.83, 5.65,
        "Diễn biến 3 bước trong Demo",
        [
            ("1. Giám sát nền", "MacBook (en0, 192.168.1.164) bật --live-firewall ở trạng thái NETWORK SECURE."),
            ("2. Kích hoạt quét cổng", "Laptop Win 11 quét 24 cổng (22, 80, 443, 8000-8020) -> Popup bật INTRUSION ALERT!"),
            ("3. Cô lập & Hậu kiểm", "Nhấn Block IP Now -> Toàn bộ 24/24 cổng phía Win 11 lập tức chuyển sang filtered; kiểm chứng lịch sử trong Blocked IPs."),
        ],
        fill=PALETTE["bg_blue"], border=PALETTE["blue"], font_size=12.6,
    )
    set_speaker_notes(
        s12,
        "(Phát video demo) Đây là bản quay đối chứng trực tiếp qua Wi-Fi giữa Windows 11 và macOS. "
        "Khi Win 11 quét 24 cổng, EdgeGuard phát hiện trong tích tắc và chặn IP bằng route blackhole.",
    )
    register_slide(ctx12)

    # --- Slide 13: 5. Tổng Kết, Đánh Giá Mục Tiêu & Hướng Phát Triển ---
    s13 = prs.slides.add_slide(layout_inner)
    ctx13 = SlideContext(s13, 13, [])
    add_slide_title(ctx13, "5. Tổng kết nghiệm thu & Hướng phát triển", "Cẩm | 40s")
    set_footer(s13, "Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 5.1 & Mục 5.2)", slide_num=13)
    add_card(
        ctx13, SAFE_X0, 1.15, 5.95, 3.25,
        "Kết quả đạt mục tiêu đề cương",
        [
            ("Độ chính xác & Nén", "Holdout 98,50%; Trọng số INT8 giảm 3,86x (Holdout ΔF1 = 0; mở rộng 0,02 điểm %)."),
            ("Độ trễ & RAM lõi", "20-52 µs (< 2 ms); RAM lõi AI 5,6-6,5 MB (đạt chuẩn Win/Mac)."),
            ("Vận hành thực địa", "Cảnh báo ≤ 0,065 s (RTT ≤ 5 ms); chặn thật 24/24 cổng Wi-Fi; pin +1,2%..+4,7%."),
        ],
        fill=PALETTE["bg_green"], border=PALETTE["green"], title_color=PALETTE["green"], font_size=12.3,
    )
    add_card(
        ctx13, SAFE_X0, 4.52, 5.95, 2.28,
        "Điểm chưa đạt & Giới hạn ghi nhận trung thực",
        [
            ("Chi phí lớp Python", "CPU 1 luồng 2,35% (> 1,5%, toàn máy 0,20%); RSS tiến trình 86,3 MB."),
            ("INT8 động & RTT", "INT8 động chậm hơn FP32; bỏ sót dò cổng đóng khi RTT ≥ 6 ms."),
        ],
        fill=PALETTE["bg_red"], border=PALETTE["red"], title_color=PALETTE["red"], font_size=12.2,
    )
    add_card(
        ctx13, 6.82, 1.15, 5.86, 2.48,
        "3 Bài học thiết kế AI Nhúng",
        [
            ("1. Lượng tử hóa động", "Không tự nhanh hơn trên mô hình nhỏ (thêm 22 nút runtime)."),
            ("2. Kiểm thử cả chuỗi", "Lỗi báo nhầm kết nối mở sẵn chỉ lộ khi phát lại đầu cuối."),
            ("3. Khớp miền dữ liệu", "Tập train có dây (0,69 ms) cần bổ sung mẫu RTT Wi-Fi thật."),
        ],
        fill=PALETTE["bg_card"], border=PALETTE["navy"], font_size=12.2, space_after=3.5,
    )
    add_card(
        ctx13, 6.82, 3.76, 5.86, 3.04,
        "4 Hướng phát triển tiếp theo",
        [
            ("C++/Rust Runtime", "Viết lại vòng xử lý gói & ORT tối giản để giảm RSS dưới 10 MB."),
            ("Static INT8 / NPU", "Chuyển lượng tử hóa tĩnh QDQ hoặc tận dụng NPU laptop mới."),
            ("Dữ liệu Wi-Fi thật", "Thu mẫu RTT cao & sửa lệch cờ SYN=0 để giữ đủ 15 đặc trưng."),
            ("Mở rộng tấn công", "Bổ sung quét Null/FIN/UDP, quét chậm và thử nghiệm trên MCU."),
        ],
        fill=PALETTE["bg_blue"], border=PALETTE["blue"], font_size=12.0, space_after=3.5,
    )
    set_speaker_notes(
        s13,
        "Tổng kết lại, đồ án đã chứng minh laptop có thể tự phòng vệ AI ngoại tuyến với chi phí 0 đồng, "
        "đồng thời chỉ rõ nguyên nhân kỹ thuật của các hạn chế và lộ trình khắc phục bằng C++ và Static INT8.",
    )
    register_slide(ctx13)

    # --- Slide 14: Tài Liệu Tham Khảo (2 cột cân đối, giữ nguyên mã [1]..[13] chuẩn IEEE) ---
    s14 = prs.slides.add_slide(layout_inner)
    ctx14 = SlideContext(s14, 14, [])
    add_slide_title(ctx14, "Tài liệu tham khảo (Chuẩn IEEE)", "Cẩm | 15s")
    set_footer(s14, "Nguồn: docs/academic/4-bao-cao-do-an.md (Mục Tài liệu tham khảo)", slide_num=14)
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
    for col_x, col_refs in ((SAFE_X0, refs_left), (6.80, refs_right)):
        tb = s14.shapes.add_textbox(Inches(col_x), Inches(1.18), Inches(5.88), Inches(5.60))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, ref in enumerate(col_refs):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(8.5)
            p.line_spacing = 1.12
            r = p.add_run()
            r.text = ref
            _set_run_font(r, 11.0, color=PALETTE["slate"])
        ctx14.register_anim(tb)
    set_speaker_notes(s14, "Đây là 13 nguồn tài liệu tham khảo chuẩn IEEE xuyên suốt báo cáo và thực nghiệm.")
    register_slide(ctx14)

    # --- Slide 15: Cảm Ơn Thầy Cô & Các Bạn - Hỏi Đáp (Q&A) ---
    s15 = prs.slides.add_slide(layout_blank)
    ctx15 = SlideContext(s15, 15, [])
    set_footer(s15, "Nhóm 6  |  CE340.G12.LT.TTNT", slide_num=15)

    hero = s15.shapes.add_textbox(Inches(1.1), Inches(1.65), Inches(11.13), Inches(1.50))
    htf = hero.text_frame
    htf.word_wrap = True
    hp0 = htf.paragraphs[0]
    hp0.alignment = PP_ALIGN.CENTER
    hp0.space_after = Pt(10)
    hr0 = hp0.add_run()
    hr0.text = "XIN CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE!"
    _set_run_font(hr0, 32, bold=True, color=PALETTE["navy"])
    hp1 = htf.add_paragraph()
    hp1.alignment = PP_ALIGN.CENTER
    hr1 = hp1.add_run()
    hr1.text = "Kính mời Thầy và các bạn đặt câu hỏi thảo luận (Q&A: 5 - 10 phút)"
    _set_run_font(hr1, 20, bold=True, color=PALETTE["blue"])
    ctx15.register_anim(hero)

    c15 = s15.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.05), Inches(3.60), Inches(9.23), Inches(2.35)
    )
    c15.adjustments[0] = 0.04
    c15.fill.solid()
    c15.fill.fore_color.rgb = PALETTE["bg_blue"]
    c15.line.color.rgb = PALETTE["blue"]
    c15.line.width = Pt(1.2)
    ctf15 = c15.text_frame
    ctf15.word_wrap = True
    ctf15.margin_left = Inches(0.24)
    ctf15.margin_right = Inches(0.20)
    ctf15.margin_top = Inches(0.16)
    p_head = ctf15.paragraphs[0]
    p_head.space_after = Pt(8)
    rh = p_head.add_run()
    rh.text = "Thông tin liên hệ & Tài nguyên đồ án (Nhóm 6)"
    _set_run_font(rh, 16.0, bold=True, color=PALETTE["navy"])

    contact_rows = [
        ("Thành viên", "Đặng Chí Thanh (25730067)  |  Bùi Thị Mỷ Cẩm (25730013)  |  GVHD: ThS. Phan Đình Duy", None),
        ("GitHub Repo", REPO_URL, REPO_URL),
        ("Video Demo 1080p", DEMO_VIDEO_URL, DEMO_VIDEO_URL),
    ]
    for lbl, val, url in contact_rows:
        cp = ctf15.add_paragraph()
        cp.space_after = Pt(5.5)
        rl = cp.add_run()
        rl.text = f"• {lbl}: "
        _set_run_font(rl, 13.5, bold=True, color=PALETTE["navy"])
        rv = cp.add_run()
        rv.text = val
        if url:
            rv.hyperlink.address = url
        _set_run_font(rv, 13.5, bold=False, color=PALETTE["blue"] if url else PALETTE["slate"])
    ctx15.register_anim(c15)

    set_speaker_notes(
        s15,
        "Phần trình bày của Nhóm 6 đến đây là kết thúc. Xin cảm ơn Thầy và các bạn, mời Thầy và các bạn đặt câu hỏi.",
    )
    register_slide(ctx15)

    # --- Slide 16: Phụ Lục A - 15 Đặc Trưng & Feature Ablation ---
    s16 = prs.slides.add_slide(layout_inner)
    ctx16 = SlideContext(s16, 16, [])
    add_slide_title(ctx16, "Phụ lục A: 15 đặc trưng luồng & Feature Ablation", "Backup Q&A")
    set_footer(s16, "Nguồn: src/config.py, ablation_study_feature_selection.csv & phase03_feature_set_comparison.json", slide_num=16)
    add_styled_table(
        ctx16, SAFE_X0, 1.15, 5.75, 2.55,
        ["Cấu hình (5-Fold CV)", "Chiều", "RF F1", "MLP F1"],
        [
            ["Full-78D", "78", "0,9955 ± 0,0052", "0,9945 ± 0,0041"],
            ["Edge-15D (trích xuất)", "15", "0,9955 ± 0,0041", "0,9885 ± 0,0060"],
            ["Edge-13D-noFlags (CNN)", "13", "0,9940 ± 0,0042", "0,9783 ± 0,0114"],
            ["Minimal-4D", "4", "0,9634 ± 0,0065", "0,9580 ± 0,0080"],
        ],
        col_widths=[2.15, 0.72, 1.44, 1.44], right_align_cols=[1, 2, 3], font_size=10.5, head_size=11.0,
    )
    add_card(
        ctx16, SAFE_X0, 3.85, 5.75, 2.90,
        "Stress Test cờ TCP (bỏ syn_flag_cnt, ack_flag_cnt)",
        [
            ("1D-CNN 15-D (8.626 params)", "Khi gặp luồng kiểu nmap -sS (SYN=1, ACK=tot_bwd_pkts), F1 tụt từ 0,9876 xuống 0,9263 (Recall 0,88)."),
            ("1D-CNN 13-D (7.602 params)", "Giữ bất biến F1 = 0,9851 (Recall 0,99) trên mọi kịch bản cờ SYN/ACK."),
        ],
        fill=PALETTE["bg_blue"], border=PALETTE["blue"], font_size=11.8,
    )
    add_image_fit(ctx16, fig_dir / "feature_importance_top15.png", 6.60, 1.15, 6.08, 2.75, caption="Top 15 / 78 đặc trưng CIC-IDS2017 (RF; 5/15 thuộc Edge-15D)")
    add_image_fit(ctx16, fig_dir / "phase02_input_dim_cost.png", 6.60, 4.02, 6.08, 2.75, caption="Chi phí MACs theo số chiều đầu vào (+1.328 MACs / 1 đặc trưng)")
    set_speaker_notes(
        s16,
        "Phụ lục A giải trình lý do rút gọn từ 78 xuống 15 rồi 13 đặc trưng: loại bỏ 2 cột đếm cờ bị lệch nhãn SYN=0 trong CIC-IDS2017.",
    )
    register_slide(ctx16)

    # --- Slide 17: Phụ Lục B - Tăng Cường RTT & McNemar ---
    s17 = prs.slides.add_slide(layout_inner)
    ctx17 = SlideContext(s17, 17, [])
    add_slide_title(ctx17, "Phụ lục B: Tăng cường RTT (5 seed) & McNemar", "Backup Q&A")
    set_footer(s17, "Nguồn: reports/rtt_augmentation_experiment.json & phase07_extended_evaluation.json", slide_num=17)
    add_styled_table(
        ctx17, SAFE_X0, 1.18, SAFE_W, 2.45,
        ["Cấu hình (FP32, ngưỡng 0,70)", "Báo nhầm (TB)", "Dải 5 seed", "Recall", "Seed bắt cổng đóng @ 1/5/10/20/30/50 ms"],
        [
            ["Gốc (k=0)", "1,11%", "0,81 - 1,68%", "98,72%", "4 / 0 / 0 / 0 / 0 / 0"],
            ["Tăng cường nhẹ (k=1, 15 ms, +686)", "1,24%", "0,90 - 1,87%", "98,50%", "4 / 4 / 4 / 4 / 4 / 3"],
            ["Tăng cường mạnh (k=3, 40 ms, +2.058)", "1,77%", "1,21 - 1,97%", "98,94%", "4 / 4 / 4 / 4 / 4 / 4"],
        ],
        col_widths=[3.20, 1.55, 1.75, 1.25, 4.28], right_align_cols=[1, 2, 3, 4], font_size=11.0,
    )
    add_card(
        ctx17, SAFE_X0, 3.85, 5.88, 2.90,
        "Lý do chưa thay mô hình triển khai bằng bản tăng cường",
        [
            ("Dao động giữa các seed", "Chỉ đổi seed đã làm báo nhầm dao động 0,81-1,68%; holdout 400 mẫu chưa đủ chọn ổn định."),
            ("Đánh đổi báo nhầm", "Tăng cường mạnh nâng báo nhầm lên 1,77%, vẫn có 1/5 seed (seed 43) trượt dò cổng đóng 1 ms."),
        ],
        fill=PALETTE["bg_amber"], border=PALETTE["amber"], font_size=12.2,
    )
    add_card(
        ctx17, 6.80, 3.85, 5.88, 2.90,
        "Kiểm định McNemar chính xác trên 108.611 luồng",
        [
            ("1D-CNN vs Decision Tree (argmax)", "CNN đúng riêng 3.224 luồng, Tree đúng riêng 614 luồng (p ≈ 0, khác biệt ý nghĩa)."),
            ("FP32 vs INT8 (ngưỡng 0,70)", "FP32 đúng riêng 24, INT8 đúng riêng 16 (p = 0,268, không có khác biệt ý nghĩa thống kê)."),
        ],
        fill=PALETTE["bg_blue"], border=PALETTE["blue"], font_size=12.2,
    )
    set_speaker_notes(
        s17,
        "Phụ lục B trình bày chi tiết đánh đổi khi tăng cường RTT qua 5 seed và kiểm định McNemar chứng minh INT8 giữ vững chất lượng tương đương FP32.",
    )
    register_slide(ctx17)

    # --- Slide 18: Phụ Lục C - Chi Tiết Đo Xả Pin & Kiểm Định 7 Tầng ---
    s18 = prs.slides.add_slide(layout_inner)
    ctx18 = SlideContext(s18, 18, [])
    add_slide_title(ctx18, "Phụ lục C: Đo xả pin thực nghiệm & Kiểm định 7 tầng", "Backup Q&A")
    set_footer(s18, "Nguồn: reports/phase07_battery_drain.json & verify_final.py", slide_num=18)
    add_styled_table(
        ctx18, SAFE_X0, 1.18, 6.20, 2.65,
        ["Ước lượng (4x44p)", "Nền rảnh", "EdgeGuard", "Tăng thêm"],
        [
            ["Trung vị tức thời", "7.780,8 mW", "7.875,0 mW", "+94,2 mW (+1,21%)"],
            ["Sụt dung lượng pin", "8.721,2 mW", "8.928,0 mW", "+206,8 mW (+2,37%)"],
            ["Trung bình tức thời", "8.308,8 mW", "8.696,4 mW", "+387,6 mW (+4,67%)"],
        ],
        col_widths=[1.85, 1.25, 1.25, 1.85], right_align_cols=[1, 2, 3], font_size=10.5, head_size=11.0,
    )
    add_card(
        ctx18, SAFE_X0, 4.00, 6.20, 2.75,
        "Điều kiện đo pin trên Máy 1 (Windows 11)",
        [
            ("Phương pháp đo", "Đọc root/wmi:BatteryStatus mỗi 10 s, 2 lượt nền xen kẽ 2 lượt chạy INT8 mô phỏng, rút sạc, độ sáng cố định."),
            ("Kết luận", "Cả 2/2 cặp lượt đều tăng nhẹ ~1,2 - 4,7% trên nền máy rảnh ~8 W."),
        ],
        fill=PALETTE["bg_card"], border=PALETTE["border"], font_size=12.0,
    )
    add_card(
        ctx18, 7.05, 1.18, 5.63, 5.57,
        "Kiểm thử tự động & 7 tầng verify_final.py",
        [
            ("Pytest Suite", "273 mục kiểm thử (270 đạt, 2 skip phụ thuộc OS/thiếu CSV gốc, 1 xfail RTT 10 ms)."),
            ("Tầng 1 - 3", "Kiểm tra cấu trúc thư mục, tệp bắt buộc, định danh 25730067 & 25730013."),
            ("Tầng 4 - 5", "Quét 100% liên kết Markdown nội bộ không gãy & chạy pytest sạch ResourceWarning."),
            ("Tầng 6", "Đóng gói ZIP submit/25730067_25730013.zip < 50 MB và dọn sạch file tạm."),
            ("Tầng 7", "Đối chiếu Gantt README với trạng thái thực tế và vật phẩm trên đĩa."),
        ],
        fill=PALETTE["bg_green"], border=PALETTE["green"], font_size=12.2,
    )
    set_speaker_notes(
        s18,
        "Phụ lục C cung cấp số đo chi tiết công suất xả pin theo 3 cách tính trên Windows 11 cùng 7 tầng kiểm định tự động.",
    )
    register_slide(ctx18)
