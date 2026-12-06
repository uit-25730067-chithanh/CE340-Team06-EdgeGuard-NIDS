"""Slide builders for Slides 10-18 (Perf, Real Screenshots, Demo, Conclusion, Refs, Q&A, Backups)."""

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
    add_arrow,
    add_image_fit,
    add_panel,
    add_slide_title,
    add_stat_tile,
    add_styled_table,
    set_footer,
    set_speaker_notes,
)

DEMO_VIDEO_URL = "https://aceteam-uit.vercel.app/l/u4a0B4"
# Local compressed copy of "CE340 - Demo - Nhóm 6.mp4" from Drive (1658x1080, 30 fps, 2:01);
# *.mp4 is gitignored, so without it Slide 12 falls back to screenshots + link.
DEMO_VIDEO_FILE = Path("draft/edgeguard-app/reports/video/EdgeGuard_Demo_1080p.mp4")
DEMO_POSTER_FILE = Path("draft/edgeguard-app/reports/video/EdgeGuard_Demo_poster.png")
DEMO_VIDEO_ASPECT = 1658 / 1080
DEMO_VIDEO_LEN = "2:01"
REPO_URL = "https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"


def build_slides_part_b(prs, root: Path, register_slide: Callable[[SlideContext], None]) -> None:
    fig_dir = root / "draft" / "edgeguard-app" / "reports" / "figures"
    shot_dir = root / "docs" / "screenshots"
    layout_inner = prs.slide_layouts[11]  # Trang trong 1
    layout_blank = prs.slide_layouts[3]   # BLANK (khung giống trang bìa)

    # --- Slide 10: 4.2 Hiệu Năng Thiết Bị Thật & Năng Lượng ---
    s10 = prs.slides.add_slide(layout_inner)
    ctx10 = SlideContext(s10, 10, [])
    add_slide_title(ctx10, "4.2 Hiệu năng thiết bị thật & Tiêu thụ năng lượng")
    set_footer(
        s10,
        "Nguồn: empirical_benchmark_metrics.json & phase07_{latency,cpu,battery}.json",
        slide_num=10,
    )
    add_image_fit(
        ctx10, fig_dir / "report_embedded_budget.png", SAFE_X0, 1.22, 6.25, 3.52,
        caption="Đối chiếu số đo thực tế với ngân sách tài nguyên CE340",
    )
    add_panel(
        ctx10, SAFE_X0, 4.92, 6.25, 1.82,
        "Chịu tải 10.000 gói/s & Điểm trung thực",
        [
            ("Độ bền hàng đợi", "Đạt 7.329 gói/s, Drop-Oldest (62,54%), RAM +0,08 MB"),
            ("RSS & Ngoại lệ", "RSS Python 86,3 MB; 2/59 lần test CI Linux vượt 10 MB (cao nhất 10,68 MB)"),
        ],
        fill=PALETTE["bg_card"], accent=PALETTE["navy"], font_size=12.0, space_after=5.0,
    )
    add_stat_tile(ctx10, 7.12, 1.25, 2.68, 2.55, "20,4 / 51,8 µs", "Độ trễ INT8 TB", "M2 / M1 (max 626 µs)", PALETTE["blue"], PALETTE["bg_card"])
    add_stat_tile(ctx10, 10.00, 1.25, 2.68, 2.55, "5,6 - 6,5 MB", "RAM lõi AI + ORT", "Đạt ≤ 10 MB trên Win/Mac", PALETTE["green"], PALETTE["bg_card"])
    add_stat_tile(ctx10, 7.12, 4.10, 2.68, 2.63, "2,35% / 0,20%", "CPU 1 luồng / toàn máy", "Tải mô phỏng 78,1 gói/s", PALETTE["amber"], PALETTE["bg_card"])
    add_stat_tile(ctx10, 10.00, 4.10, 2.68, 2.63, "+1,2% .. +4,7%", "Mức xả pin tăng", "+94,2 .. +387,6 mW (44p)", PALETTE["navy"], PALETTE["bg_card"])
    set_speaker_notes(
        s10,
        "[5:55 - 6:40 | Cẩm] Trên 2 máy thật ở 4 ô bên phải, độ trễ suy luận chỉ vài chục micro-giây nên rất nhẹ so với ngưỡng 2 mili-giây. "
        "RAM lõi AI giữ dưới 10 MB, tải dồn dập không tràn bộ nhớ và đo xả pin thực tế chỉ tốn thêm 1 đến 5%. "
        "Bên cạnh đó, nhóm ghi nhận thẳng 2 điểm còn cao do chạy trên Python là CPU 1 luồng đơn và RAM cả tiến trình.",
    )
    register_slide(ctx10)

    # --- Slide 11: 4.3 Kết Quả Triển Khai Thực Địa Qua Wi-Fi (4 Ảnh Screenshots Thật) ---
    s11 = prs.slides.add_slide(layout_inner)
    ctx11 = SlideContext(s11, 11, [])
    add_slide_title(ctx11, "4.3 Triển khai thực địa: Luồng vận hành qua Wi-Fi")
    set_footer(s11, "Nguồn: docs/screenshots/{01,02,09,11} & real_nmap_test_macos.json", slide_num=11)

    shot_flow = [
        ("01_popup_network_secure.png", "1. An toàn (SECURE)"),
        ("02_popup_monitoring_flows.png", "2. Giám sát (MONITORING)"),
        ("09_live_nmap_alert_block_button.png", "3. Báo động (ALERT)"),
        ("11_live_popup_ip_isolated_blocked.png", "4. Cô lập IP (BLOCKED)"),
    ]
    sw, arr_w = 2.74, 0.22
    cur_x = SAFE_X0
    for idx_s, (fname, cap) in enumerate(shot_flow):
        add_image_fit(ctx11, shot_dir / fname, cur_x, 1.22, sw, 3.85, caption=cap)
        cur_x += sw
        if idx_s < len(shot_flow) - 1:
            add_arrow(ctx11, cur_x + 0.05, 2.90, arr_w, 0.30, "right", PALETTE["navy"])
            cur_x += arr_w + 0.12

    add_panel(
        ctx11, SAFE_X0, 5.20, SAFE_W, 1.58,
        "Kiểm chứng quét nmap thật qua Wi-Fi (Windows 11 -> MacBook Pro en0)",
        [
            ("Phát hiện chính xác", "137 luồng PortScan (44-47 luồng/đợt), 10 cảnh báo đúng IP kẻ tấn công (đợt 02/12)"),
            ("Chặn & Giao diện", "Chế độ --live-firewall chạy route blackhole cô lập 24/24 cổng filtered; giữ nút 30 s"),
            ("Lưu ý ảnh", "Ảnh 3 và 4 chụp ở các đợt quét khác nhau (IP máy tấn công 192.168.1.136 và 192.168.1.189)"),
        ],
        fill=PALETTE["bg_green"], accent=PALETTE["green"], font_size=12.0, space_after=3.0,
    )
    set_speaker_notes(
        s11,
        "[6:40 - 7:20 | Cẩm] Đây là 4 màn hình giao diện app chạy thật qua Wi-Fi khi quét thử từ Windows sang MacBook: "
        "từ bình thường (xanh), đang theo dõi (cam), bật báo động đỏ giữ nút chặn 30 giây cho tới lúc cô lập xong IP (ảnh chụp ở các đợt quét khác nhau nên IP máy tấn công khác nhau). "
        "Kết quả kiểm thử ngoài thực tế cho thấy app bắt trọn đợt quét và khóa khiến máy tấn công thấy cả 24 cổng đều bị lọc.",
    )
    register_slide(ctx11)

    # --- Slide 12: 4.4 Video Demo Thực Nghiệm (Gần Cuối) ---
    s12 = prs.slides.add_slide(layout_inner)
    ctx12 = SlideContext(s12, 12, [])
    add_slide_title(ctx12, "4.4 Video Demo: Phát hiện & Cô lập nmap qua Wi-Fi")
    video_file = root / DEMO_VIDEO_FILE
    poster_file = root / DEMO_POSTER_FILE
    has_video = video_file.is_file() and poster_file.is_file()
    set_footer(
        s12,
        f"Nguồn: demo/Link_video_demo.txt (video {DEMO_VIDEO_LEN} trên Drive)" if has_video
        else "Nguồn: demo/Link_video_demo.txt & docs/screenshots/{08,12}",
        slide_num=12,
    )
    if has_video:
        # Embed the compressed demo clip (gitignored, see DEMO_VIDEO_FILE) so it plays offline.
        vid_h = 4.30
        vid_w = vid_h * DEMO_VIDEO_ASPECT
        s12.shapes.add_movie(
            str(video_file), Inches(SAFE_X0 + (8.10 - vid_w) / 2.0), Inches(1.22),
            Inches(vid_w), Inches(vid_h), poster_frame_image=str(poster_file), mime_type="video/mp4",
        )
        btn_y, btn_h = 5.66, 1.07
    else:
        add_image_fit(
            ctx12, shot_dir / "08_windows_nmap_filtered_terminal.png", SAFE_X0, 1.22, 4.25, 3.15,
            caption="Win 11: 24/24 cổng chuyển sang filtered",
        )
        add_image_fit(
            ctx12, shot_dir / "12_live_blocked_ips_active.png", 5.05, 1.22, 3.70, 3.15,
            caption="macOS: IP bị cô lập tại thẻ Blocked IPs",
        )
        btn_y, btn_h = 4.52, 1.08

    btn = s12.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(SAFE_X0), Inches(btn_y), Inches(8.10), Inches(btn_h)
    )
    btn.fill.solid()
    btn.fill.fore_color.rgb = PALETTE["navy"]
    btn.line.fill.background()
    btf = btn.text_frame
    btf.word_wrap = True
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp0 = btf.paragraphs[0]
    bp0.alignment = PP_ALIGN.CENTER
    bp0.space_after = Pt(4)
    br0 = bp0.add_run()
    br0.text = (
        f"▶  MỞ VIDEO TRÊN DRIVE ({DEMO_VIDEO_LEN}) NẾU VIDEO NHÚNG KHÔNG PHÁT" if has_video
        else "▶  XEM VIDEO DEMO THỰC NGHIỆM (1080p - NHẤN ĐỂ MỞ)"
    )
    _set_run_font(br0, 16.0, bold=True, color=PALETTE["white"])
    bp1 = btf.add_paragraph()
    bp1.alignment = PP_ALIGN.CENTER
    br1 = bp1.add_run()
    br1.text = (
        f"{DEMO_VIDEO_URL}  |  Dự phòng: python main.py --cli --simulate --mode int8" if has_video
        else f"Bản quay thực địa qua Wi-Fi  |  {DEMO_VIDEO_URL}"
    )
    _set_run_font(br1, 11.5, italic=True, color=PALETTE["bg_blue"])
    # Link on the whole button keeps the text white (run hyperlinks take the theme link color).
    btn.click_action.hyperlink.address = DEMO_VIDEO_URL
    ctx12.register_anim(btn)

    if not has_video:
        add_panel(
            ctx12, SAFE_X0, 5.75, 8.10, 0.98,
            "Phương án dự phòng: python main.py --cli --simulate --mode int8",
            [], fill=PALETTE["bg_card"], accent=PALETTE["blue"], title_size=13.0,
        )
    add_panel(
        ctx12, 8.95, 1.22, 3.73, 5.51,
        "Kịch bản Demo 3 bước",
        [
            ("1. Nền bình thường", "MacBook (en0) chạy --live-firewall: NETWORK SECURE"),
            ("2. Tấn công Wi-Fi", "Win 11 quét nmap -sT 24 cổng -> Popup INTRUSION ALERT!"),
            ("3. Cô lập IP", "Bấm Block IP Now -> IP vào thẻ Blocked IPs (24/24 cổng filtered, slide 11)"),
        ],
        fill=PALETTE["bg_blue"], accent=PALETTE["blue"], font_size=13.2, space_after=12.0,
    )
    set_speaker_notes(
        s12,
        "[7:20 - 8:50 | Cẩm mở/chốt + Clip Thanh lồng tiếng] Trước clip (~10s): Mời Thầy và các bạn xem đoạn video demo đã có sẵn lời thoại "
        + ("minh họa quá trình quét và chặn thật qua Wi-Fi. [Bấm vào video trên slide để phát, dài " + DEMO_VIDEO_LEN + "]. "
           if has_video else "minh họa quá trình quét và chặn thật qua Wi-Fi. [Mở link video demo]. ")
        + "Sau clip (~10s): Như mọi người vừa thấy, app bật cảnh báo đúng IP máy quét và IP đó đã vào danh sách chặn.",
    )
    if has_video:
        # No entrance animations here: keep the media <p:timing> written by add_movie.
        ctx12.anim_shapes.clear()
    register_slide(ctx12)

    # --- Slide 13: 5. Tổng Kết, Đánh Giá Mục Tiêu & Hướng Phát Triển ---
    s13 = prs.slides.add_slide(layout_inner)
    ctx13 = SlideContext(s13, 13, [])
    add_slide_title(ctx13, "5. Tổng kết nghiệm thu & Hướng phát triển")
    set_footer(s13, "Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 5.1 & Mục 5.2)", slide_num=13)
    add_panel(
        ctx13, SAFE_X0, 1.22, 5.88, 2.68,
        "Kết quả đạt mục tiêu",
        [
            ("Chính xác & Nén", "Holdout 98,50%; INT8 3,86x (ΔF1 = 0,02 điểm %)"),
            ("Độ trễ & RAM lõi", "20 - 52 µs (< 2 ms); RAM lõi 5,6 - 6,5 MB (Win/Mac)"),
            ("Thực địa & Pin", "Cảnh báo ≤ 0,065 s (RTT ≤ 5 ms); chặn 24/24; pin +1,2..+4,7%"),
        ],
        fill=PALETTE["bg_green"], accent=PALETTE["green"], title_color=PALETTE["green"], font_size=12.5, space_after=6.0,
    )
    add_panel(
        ctx13, SAFE_X0, 4.08, 5.88, 2.68,
        "Hạn chế ghi nhận trung thực",
        [
            ("Lớp Python", "CPU 1 luồng 2,35% (> 1,5%, toàn máy 0,20%); RSS 86,3 MB"),
            ("INT8 động", "Chậm hơn FP32 1,7 - 1,9x (+22 nút scale động)"),
            ("RTT ≥ 6 ms", "Tập train trung vị 0,69 ms -> sót cổng đóng khi RTT cao"),
        ],
        fill=PALETTE["bg_red"], accent=PALETTE["red"], title_color=PALETTE["red"], font_size=12.5, space_after=6.0,
    )
    add_panel(
        ctx13, 6.80, 1.22, 5.88, 2.68,
        "3 Bài học thiết kế AI Nhúng",
        [
            ("Lượng tử hóa động", "Giảm ROM 3,86x nhưng không tự nhanh hơn ở mạng nhỏ"),
            ("Kiểm thử cả chuỗi", "Lỗi báo nhầm 60/70 chỉ lộ khi replay đúng luồng app"),
            ("Khớp miền dữ liệu", "Dữ liệu mạng dây cần bổ sung mẫu Wi-Fi RTT thật"),
        ],
        fill=PALETTE["bg_card"], accent=PALETTE["navy"], font_size=12.5, space_after=6.0,
    )
    add_panel(
        ctx13, 6.80, 4.08, 5.88, 2.68,
        "4 Hướng phát triển tiếp theo",
        [
            ("C++ / Rust + ORT", "Viết lại vòng bắt gói & ORT tối giản đưa RSS < 10 MB"),
            ("Static INT8 / NPU", "Loại bỏ chi phí scale động trên CPU/NPU biên"),
            ("Dữ liệu Wi-Fi thật", "Thu mẫu RTT cao & sửa SYN=0 giữ đủ 15 đặc trưng"),
            ("Mở rộng quét", "Bổ sung Null/FIN/UDP & thử nghiệm trên vi điều khiển"),
        ],
        fill=PALETTE["bg_blue"], accent=PALETTE["blue"], font_size=12.2, space_after=5.0,
    )
    set_speaker_notes(
        s13,
        "[8:50 - 9:30 | Cẩm] Tổng hợp lại như 4 ô trên slide: đồ án đã chứng minh laptop có thể tự phòng vệ mạng cục bộ bằng AI ngoại tuyến 0 đồng, "
        "đạt độ chính xác, tốc độ lõi và hiệu quả chặn thực tế. Bước tiếp theo, nhóm sẽ viết lại phần xử lý bằng C++ hoặc Rust giảm RAM xuống dưới 10 MB, "
        "dùng nén tĩnh và thu thêm dữ liệu Wi-Fi độ trễ cao.",
    )
    register_slide(ctx13)

    # --- Slide 14: Tài Liệu Tham Khảo (2 cột vuông vức chuẩn IEEE) ---
    s14 = prs.slides.add_slide(layout_inner)
    ctx14 = SlideContext(s14, 14, [])
    add_slide_title(ctx14, "Tài liệu tham khảo (Chuẩn IEEE)")
    set_footer(s14, "Nguồn: docs/academic/4-bao-cao-do-an.md", slide_num=14)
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
        tb = s14.shapes.add_textbox(Inches(col_x), Inches(1.22), Inches(5.88), Inches(5.50))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, ref in enumerate(col_refs):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(8.5)
            p.line_spacing = 1.12
            r = p.add_run()
            r.text = ref
            _set_run_font(r, 12.0, color=PALETTE["slate"])
        ctx14.register_anim(tb)
    set_speaker_notes(
        s14,
        "[9:30 - 9:45 | Cẩm] Trên slide là 13 tài liệu tham khảo chuẩn IEEE làm cơ sở cho dữ liệu, mô hình đối chiếu và công cụ đo đạc của nhóm.",
    )
    register_slide(ctx14)

    # --- Slide 15: Cảm Ơn Thầy Cô & Các Bạn - Hỏi Đáp (Q&A) ---
    s15 = prs.slides.add_slide(layout_blank)
    ctx15 = SlideContext(s15, 15, [])
    set_footer(s15, "Nhóm 6  |  CE340.G12.LT.TTNT", slide_num=15)

    hero = s15.shapes.add_textbox(Inches(1.80), Inches(1.82), Inches(9.73), Inches(1.35))
    htf = hero.text_frame
    htf.word_wrap = True
    hp0 = htf.paragraphs[0]
    hp0.alignment = PP_ALIGN.CENTER
    hp0.space_after = Pt(10)
    hr0 = hp0.add_run()
    hr0.text = "XIN CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE!"
    _set_run_font(hr0, 27, bold=True, color=PALETTE["navy"])
    hp1 = htf.add_paragraph()
    hp1.alignment = PP_ALIGN.CENTER
    hr1 = hp1.add_run()
    hr1.text = "Mời Thầy và các bạn đặt câu hỏi thảo luận (Q&A)"
    _set_run_font(hr1, 19, bold=True, color=PALETTE["blue"])
    ctx15.register_anim(hero)

    c15 = s15.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(1.66), Inches(3.42), Inches(10.01), Inches(2.22)
    )
    c15.fill.solid()
    c15.fill.fore_color.rgb = PALETTE["bg_blue"]
    c15.line.fill.background()
    bar15 = s15.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(1.66), Inches(3.42), Inches(0.06), Inches(2.22)
    )
    bar15.name = "ce340_accent_bar"
    bar15.fill.solid()
    bar15.fill.fore_color.rgb = PALETTE["navy"]
    bar15.line.fill.background()

    ctf15 = c15.text_frame
    ctf15.word_wrap = True
    ctf15.margin_left = Inches(0.28)
    ctf15.margin_right = Inches(0.20)
    ctf15.margin_top = Inches(0.18)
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
        rl.text = f"▪ {lbl}: "
        _set_run_font(rl, 13.5, bold=True, color=PALETTE["navy"])
        rv = cp.add_run()
        rv.text = val
        if url:
            rv.hyperlink.address = url
        _set_run_font(rv, 13.5, bold=False, color=PALETTE["blue"] if url else PALETTE["slate"])
    ctx15.register_anim(c15)
    ctx15.register_anim(bar15)

    set_speaker_notes(
        s15,
        "[9:45 - 10:00 | Cẩm] Phần trình bày của Nhóm 6 đến đây là hết. Link GitHub và Demo gắn sẵn trên slide. Em cảm ơn Thầy Duy và các bạn đã lắng nghe, mời mọi người đặt câu hỏi ạ.",
    )
    register_slide(ctx15)

    # --- Slide 16: Phụ Lục A - 15 Đặc Trưng & Feature Ablation ---
    s16 = prs.slides.add_slide(layout_inner)
    ctx16 = SlideContext(s16, 16, [])
    add_slide_title(ctx16, "Phụ lục A: 15 đặc trưng luồng & Feature Ablation")
    set_footer(s16, "Nguồn: ablation_study_feature_selection.csv & phase03_feature_set_comparison.json", slide_num=16)
    add_styled_table(
        ctx16, SAFE_X0, 1.20, 5.75, 2.50,
        ["Cấu hình (5-Fold CV)", "Chiều", "RF F1", "MLP F1"],
        [
            ["Full-78D", "78", "0,9955 ± 0,0052", "0,9945 ± 0,0041"],
            ["Edge-15D (trích xuất)", "15", "0,9955 ± 0,0041", "0,9885 ± 0,0060"],
            ["Edge-13D-noFlags (CNN)", "13", "0,9940 ± 0,0042", "0,9783 ± 0,0114"],
            ["Minimal-4D", "4", "0,9634 ± 0,0065", "0,9580 ± 0,0080"],
        ],
        col_widths=[2.15, 0.72, 1.44, 1.44], right_align_cols=[1, 2, 3], font_size=11.5, head_size=12.0,
    )
    add_panel(
        ctx16, SAFE_X0, 3.88, 5.75, 2.85,
        "Stress Test cờ TCP (bỏ syn_flag_cnt, ack_flag_cnt)",
        [
            ("1D-CNN 15-D (8.626 params)", "Gặp nmap -sS (SYN=1, ACK=tot_bwd_pkts): F1 tụt từ 0,9876 -> 0,9263"),
            ("1D-CNN 13-D (7.602 params)", "Giữ bất biến F1 = 0,9851 (Recall 0,99) trên mọi kịch bản cờ"),
        ],
        fill=PALETTE["bg_blue"], accent=PALETTE["blue"], font_size=12.2, space_after=8.0,
    )
    add_image_fit(ctx16, fig_dir / "feature_importance_top15.png", 6.60, 1.20, 6.08, 2.72, caption="Top 15 / 78 đặc trưng CIC-IDS2017 (RF; 5/15 thuộc Edge-15D)")
    add_image_fit(ctx16, fig_dir / "phase02_input_dim_cost.png", 6.60, 4.05, 6.08, 2.72, caption="Chi phí MACs theo số chiều đầu vào (+1.328 MACs / 1 đặc trưng)")
    set_speaker_notes(
        s16,
        "Phụ lục A giải trình lý do rút gọn từ 78 xuống 15 rồi 13 đặc trưng: loại bỏ 2 cột đếm cờ bị lệch nhãn SYN=0 trong CIC-IDS2017.",
    )
    register_slide(ctx16)

    # --- Slide 17: Phụ Lục B - Giới Hạn RTT, Tăng Cường (5 seed) & McNemar ---
    s17 = prs.slides.add_slide(layout_inner)
    ctx17 = SlideContext(s17, 17, [])
    add_slide_title(ctx17, "Phụ lục B: Giới hạn RTT, Tăng cường (5 seed) & McNemar")
    set_footer(s17, "Nguồn: reports/rtt_augmentation_experiment.json & scan_open_ports_rtt.json", slide_num=17)
    add_image_fit(
        ctx17, fig_dir / "report_rtt_sweep.png", SAFE_X0, 1.20, 5.95, 3.15,
        caption="Xác suất P(PortScan) suy giảm khi RTT tăng (ngưỡng 0,70)",
    )
    add_panel(
        ctx17, SAFE_X0, 4.50, 5.95, 2.25,
        "Kiểm định McNemar (108.611 luồng)",
        [
            ("1D-CNN vs Cây quyết định", "CNN đúng riêng 3.224 luồng vs 614 (p ≈ 0, khác biệt ý nghĩa)"),
            ("FP32 vs INT8 (ngưỡng 0,70)", "FP32 đúng riêng 24 vs 16 (p = 0,268, tương đương thống kê)"),
        ],
        fill=PALETTE["bg_blue"], accent=PALETTE["blue"], font_size=12.0, space_after=5.0,
    )
    add_styled_table(
        ctx17, 6.80, 1.20, 5.88, 2.70,
        ["Cấu hình (FP32, 0,70)", "FPR TB", "Recall", "Seed đạt (/5) @ 1..50 ms"],
        [
            ["Gốc (k=0)", "1,11%", "98,72%", "4 / 0 / 0 / 0 / 0 / 0"],
            ["Nhẹ (k=1, 15ms, +686)", "1,24%", "98,50%", "4 / 4 / 4 / 4 / 4 / 3"],
            ["Mạnh (k=3, 40ms, +2.058)", "1,77%", "98,94%", "4 / 4 / 4 / 4 / 4 / 4"],
        ],
        col_widths=[2.10, 0.85, 0.85, 2.08], right_align_cols=[1, 2, 3], font_size=11.5, head_size=12.0,
    )
    add_panel(
        ctx17, 6.80, 4.10, 5.88, 2.65,
        "Lý do giữ nguyên mô hình triển khai",
        [
            ("Dao động seed", "Chỉ đổi seed khiến báo nhầm dao động 0,81 - 1,68%"),
            ("Đánh đổi FPR", "Bản tăng cường đẩy FPR lên 1,77%; seed 43 vẫn trượt tại 1 ms"),
        ],
        fill=PALETTE["bg_amber"], accent=PALETTE["amber"], font_size=12.0, space_after=6.0,
    )
    set_speaker_notes(
        s17,
        "Phụ lục B trình bày đồ thị suy giảm xác suất theo RTT, kết quả tăng cường qua 5 seed và kiểm định McNemar.",
    )
    register_slide(ctx17)

    # --- Slide 18: Phụ Lục C - Chi Tiết Đo Xả Pin & Kiểm Định 7 Tầng ---
    s18 = prs.slides.add_slide(layout_inner)
    ctx18 = SlideContext(s18, 18, [])
    add_slide_title(ctx18, "Phụ lục C: Đo xả pin thực nghiệm & Kiểm định 7 tầng")
    set_footer(s18, "Nguồn: reports/phase07_battery_drain.json & verify_final.py", slide_num=18)
    add_styled_table(
        ctx18, SAFE_X0, 1.22, 6.20, 2.65,
        ["Ước lượng (4x44p)", "Nền rảnh", "EdgeGuard", "Tăng thêm"],
        [
            ["Trung vị tức thời", "7.780,8 mW", "7.875,0 mW", "+94,2 mW (+1,21%)"],
            ["Sụt dung lượng pin", "8.721,2 mW", "8.928,0 mW", "+206,8 mW (+2,37%)"],
            ["Trung bình tức thời", "8.308,8 mW", "8.696,4 mW", "+387,6 mW (+4,67%)"],
        ],
        col_widths=[1.85, 1.25, 1.25, 1.85], right_align_cols=[1, 2, 3], font_size=11.5, head_size=12.0,
    )
    add_panel(
        ctx18, SAFE_X0, 4.05, 6.20, 2.70,
        "Điều kiện đo pin trên Máy 1 (Windows 11)",
        [
            ("Phương pháp", "Đọc root/wmi:BatteryStatus mỗi 10 s, 4 lượt 44 phút xen kẽ, rút sạc"),
            ("Kết quả", "2/2 cặp lượt tăng nhẹ +1,2% đến +4,7% trên nền ~8 W"),
        ],
        fill=PALETTE["bg_card"], accent=PALETTE["navy"], font_size=12.2, space_after=6.0,
    )
    add_panel(
        ctx18, 7.05, 1.22, 5.63, 5.53,
        "Kiểm thử tự động & 7 tầng verify_final.py",
        [
            ("Pytest Suite", "273 mục (Unix 270 đạt, 2 skip; Windows 269 đạt, 3 skip; 1 xfail RTT 10 ms)"),
            ("Tầng 1 - 3", "Kiểm cấu trúc thư mục, tệp bắt buộc & định danh nhóm"),
            ("Tầng 4 - 5", "100% liên kết Markdown hợp lệ & pytest sạch ResourceWarning"),
            ("Tầng 6 - 7", "Đóng gói ZIP < 50 MB & đối chiếu SSOT trên đĩa"),
        ],
        fill=PALETTE["bg_green"], accent=PALETTE["green"], font_size=12.4, space_after=10.0,
    )
    set_speaker_notes(
        s18,
        "Phụ lục C cung cấp số đo chi tiết công suất xả pin trên Windows 11 cùng 7 tầng kiểm định tự động.",
    )
    register_slide(ctx18)
