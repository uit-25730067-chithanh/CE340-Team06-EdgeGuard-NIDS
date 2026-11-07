"""Main generation pipeline for CE340 Detailed Proposal Word document (.docx).

Loads master template docs/templates/1_mau_de_cuong_chi_tiet.docx, populates all
sections while preserving OpenXML table borders, cell structures, and CBHD signature.
Outputs to docs/CE340_De_cuong_chi_tiet.docx and docs/formal-artifacts/.
"""

import os
import shutil
from pathlib import Path
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH

from docx_content_data import INFO_METADATA, SCHEDULE_DATA
from docx_helpers import add_rich_paragraph, add_styled_paragraph, clone_table_row, format_paragraph, set_run_font
from docx_sections import build_literature_review, build_methodology, build_objectives
from docx_sections_extra import build_expected_outcomes, build_main_contents, build_scope


def update_header_and_titles(doc):
    """Update National Header (Table 0) and main document titles."""
    t0 = doc.tables[0]
    c0, c1 = t0.rows[0].cells[0], t0.rows[0].cells[1]

    # Cell 0: UIT Header
    for p in c0.paragraphs[3:]:
        p._element.getparent().remove(p._element)
    t0_c0_texts = ["ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH", "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN", "KHOA KỸ THUẬT MÁY TÍNH"]
    while len(c0.paragraphs) < 3:
        c0.add_paragraph()
    for idx, text in enumerate(t0_c0_texts):
        p = c0.paragraphs[idx]
        p.text = ""
        format_paragraph(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=1, line_spacing=1.15)
        r = p.add_run(text)
        set_run_font(r, size_pt=12.0, bold=(idx > 0))

    # Cell 1: National Motto
    for p in c1.paragraphs[2:]:
        p._element.getparent().remove(p._element)
    t0_c1_texts = ["CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM", "Độc Lập - Tự Do - Hạnh Phúc"]
    for idx, text in enumerate(t0_c1_texts):
        p = c1.paragraphs[idx]
        p.text = ""
        format_paragraph(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=1, line_spacing=1.15)
        r = p.add_run(text)
        set_run_font(r, size_pt=12.0, bold=True)

    # Document titles outside tables
    if len(doc.paragraphs) > 1:
        p1 = doc.paragraphs[1]
        p1.text = ""
        format_paragraph(p1, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=2)
        set_run_font(p1.add_run("ĐỀ CƯƠNG CHI TIẾT"), size_pt=15.0, bold=True)

    if len(doc.paragraphs) > 2:
        p2 = doc.paragraphs[2]
        p2.text = ""
        format_paragraph(p2, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=8)
        set_run_font(p2.add_run("ĐỒ ÁN MÔN HỌC CE340 - TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG"), size_pt=13.0, bold=True)


def update_info_rows(t1):
    """Update Rows 0 to 4 in main form Table 1."""
    # Row 0: Vietnamese Title
    r0_p = t1.rows[0].cells[0].paragraphs[0]
    r0_p.text = ""
    format_paragraph(r0_p, space_before=2, space_after=2)
    set_run_font(r0_p.add_run("TÊN ĐỀ TÀI: "), size_pt=13.0, bold=True)
    set_run_font(r0_p.add_run(INFO_METADATA["title_vn"]), size_pt=13.0, bold=True)

    # Row 1: English Title
    r1_p = t1.rows[1].cells[0].paragraphs[0]
    r1_p.text = ""
    format_paragraph(r1_p, space_before=2, space_after=2)
    set_run_font(r1_p.add_run("TÊN ĐỀ TÀI (tiếng Anh): "), size_pt=13.0, bold=True)
    set_run_font(r1_p.add_run(INFO_METADATA["title_en"]), size_pt=13.0, bold=True)

    # Row 2: Advisor
    r2_p = t1.rows[2].cells[0].paragraphs[0]
    r2_p.text = ""
    format_paragraph(r2_p, space_before=2, space_after=2)
    set_run_font(r2_p.add_run("Cán bộ hướng dẫn: "), size_pt=13.0, bold=True)
    set_run_font(r2_p.add_run(INFO_METADATA["advisor"]), size_pt=13.0, bold=True)

    # Row 3: Duration
    r3_p = t1.rows[3].cells[0].paragraphs[0]
    r3_p.text = ""
    format_paragraph(r3_p, space_before=2, space_after=2)
    set_run_font(r3_p.add_run("Thời gian thực hiện: "), size_pt=13.0, bold=True)
    set_run_font(r3_p.add_run(INFO_METADATA["duration"]), size_pt=13.0, bold=False)

    # Row 4: Students
    c4 = t1.rows[4].cells[0]
    for p in c4.paragraphs[1:]:
        p._element.getparent().remove(p._element)
    r4_p0 = c4.paragraphs[0]
    r4_p0.text = ""
    format_paragraph(r4_p0, space_before=2, space_after=2)
    set_run_font(r4_p0.add_run("Sinh viên thực hiện:"), size_pt=13.0, bold=True)
    for st in INFO_METADATA["students"]:
        add_styled_paragraph(c4, st, bold=False, size_pt=13.0, space_before=1, space_after=2)


def update_content_row(t1):
    """Update Row 5 (Nội dung đề tài) with all 6 academic sections."""
    c5 = t1.rows[5].cells[0]
    for p in c5.paragraphs[1:]:
        p._element.getparent().remove(p._element)
    p0 = c5.paragraphs[0]
    p0.text = ""
    format_paragraph(p0, space_before=2, space_after=4)
    set_run_font(p0.add_run("Nội dung đề tài: "), size_pt=13.0, bold=True)
    set_run_font(p0.add_run("(Mô tả chi tiết mục tiêu, phạm vi, đối tượng, phương pháp thực hiện, kết quả mong đợi của đề tài)"), size_pt=13.0, italic=True)

    build_literature_review(c5)
    build_objectives(c5)
    build_methodology(c5)
    build_main_contents(c5)
    build_scope(c5)
    build_expected_outcomes(c5)


def update_schedule_and_signatures(t1):
    """Update Row 6 (Schedule & Responsibilities) and Row 7 (Signatures)."""
    c6 = t1.rows[6].cells[0]
    p0 = c6.paragraphs[0]
    p0.text = ""
    format_paragraph(p0, space_before=2, space_after=2)
    set_run_font(p0.add_run("Kế hoạch thực hiện: "), size_pt=13.0, bold=True)
    set_run_font(p0.add_run("(Mô tả kế hoạch làm việc và phân công công việc cho từng sinh viên tham gia)"), size_pt=13.0, italic=True)

    p1 = c6.paragraphs[1]
    p1.text = ""
    format_paragraph(p1, space_before=2, space_after=4)
    set_run_font(p1.add_run("Bảng tiến độ thực hiện dự kiến và phân công chi tiết (21/10/2026 - 08/12/2026):"), size_pt=13.0, bold=True)

    # Nested schedule table
    t_sched = c6.tables[0]
    while len(t_sched.rows) < len(SCHEDULE_DATA) + 1:
        clone_table_row(t_sched, source_row_idx=-1)

    for r_idx, row_data in enumerate(SCHEDULE_DATA, start=1):
        row = t_sched.rows[r_idx]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.CENTER if c_idx in (0, 3) else (WD_ALIGN_PARAGRAPH.LEFT if c_idx == 1 else WD_ALIGN_PARAGRAPH.JUSTIFY)
            format_paragraph(p, align=align, space_before=1, space_after=1, line_spacing=1.1)
            is_bold = (c_idx in (0, 1))
            size = 11.0 if c_idx in (0, 1) else 10.5
            set_run_font(p.add_run(val), size_pt=size, bold=is_bold)

    # Responsibilities text after table
    p_resp = c6.paragraphs[-1]
    p_resp.text = ""
    format_paragraph(p_resp, space_before=6, space_after=2)
    set_run_font(p_resp.add_run("Phân công trách nhiệm giữa các thành viên:"), size_pt=13.0, bold=True)

    resp_thanh = (
        "- Đặng Chí Thanh (MSSV: 25730067 - Trưởng nhóm - 50%): Phụ trách kiến trúc hệ thống tổng thể, Module bắt gói tin Scapy Sniffer, "
        "Ring Buffer không chặn, Giao diện Desktop System Tray UI; phối hợp kịch bản kiểm thử nmap, đóng gói và biên dịch tài liệu học thuật."
    )
    add_styled_paragraph(c6, resp_thanh, size_pt=13.0, space_after=2)

    resp_cam = (
        "- Bùi Thị Mỷ Cẩm (MSSV: 25730013 - Thành viên chính - 50%): Phụ trách khảo sát và tiền xử lý dữ liệu CIC-IDS2017, chuẩn hóa log1p, "
        "thiết kế và huấn luyện mô hình 1D-CNN FP32, lượng tử hóa INT8 trên ONNX Runtime; phối hợp đo benchmark, báo cáo đồ án và slide thuyết trình."
    )
    add_styled_paragraph(c6, resp_cam, size_pt=13.0, space_after=4)

    # Row 7: Signatures
    r7_c0, r7_c1 = t1.rows[7].cells[0], t1.rows[7].cells[1]
    r7_c0.paragraphs[0].text = "XÁC NHẬN CỦA CBHD"
    set_run_font(r7_c0.paragraphs[0].runs[0], size_pt=13.0, bold=True)
    r7_c0.paragraphs[1].text = "(Ký tên và ghi rõ họ tên)"
    set_run_font(r7_c0.paragraphs[1].runs[0], size_pt=11.0, italic=True)
    r7_c0.paragraphs[5].text = "ThS. Phan Đình Duy"
    set_run_font(r7_c0.paragraphs[5].runs[0], size_pt=13.0, bold=True)

    r7_c1.paragraphs[0].text = "TP. Hồ Chí Minh, ngày 04 tháng 11 năm 2026"
    set_run_font(r7_c1.paragraphs[0].runs[0], size_pt=12.0, italic=True)
    r7_c1.paragraphs[1].text = "ĐẠI DIỆN SINH VIÊN THỰC HIỆN"
    set_run_font(r7_c1.paragraphs[1].runs[0], size_pt=13.0, bold=True)
    r7_c1.paragraphs[2].text = "(Ký tên và ghi rõ họ tên)"
    set_run_font(r7_c1.paragraphs[2].runs[0], size_pt=11.0, italic=True)
    # Target bottom paragraph for student names
    p_names = r7_c1.paragraphs[-1]
    p_names.text = "Đặng Chí Thanh                    Bùi Thị Mỷ Cẩm"
    format_paragraph(p_names, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=20, space_after=2)
    set_run_font(p_names.runs[0], size_pt=13.0, bold=True)


def generate_proposal_docx(template_path: Path, output_path: Path) -> Path:
    """Generate styled Word document based on master template."""
    doc = docx.Document(str(template_path))
    update_header_and_titles(doc)
    t1 = doc.tables[1]
    update_info_rows(t1)
    update_content_row(t1)
    update_schedule_and_signatures(t1)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    print(f"[SUCCESS] Generated document: {output_path} ({os.path.getsize(output_path):,} bytes)")
    return output_path


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    tmpl = base_dir / "docs" / "templates" / "1_mau_de_cuong_chi_tiet.docx"
    target_primary = base_dir / "docs" / "CE340_De_cuong_chi_tiet.docx"
    target_formal = base_dir / "docs" / "formal-artifacts" / "CE340_De_cuong_chi_tiet.docx"

    generate_proposal_docx(tmpl, target_primary)
    target_formal.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(target_primary, target_formal)
    print(f"[SUCCESS] Synchronized formal artifact: {target_formal}")
