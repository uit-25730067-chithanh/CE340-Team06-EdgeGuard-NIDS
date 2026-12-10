"""Kiểm thử script dựng báo cáo tuần (.docx) hỗ trợ bảng đa cột, đoạn văn và chèn hình ảnh."""
from pathlib import Path
import sys

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from generate_weekly_docx import TEXT_DXA, build  # noqa: E402
from weekly_docx_lib import verify  # noqa: E402


def test_weekly_docx_embeds_images_paragraphs_and_tables(tmp_path):
    md_path = tmp_path / "sample_week.md"
    out_path = tmp_path / "sample_week.docx"
    img_path = ROOT / "draft/edgeguard-app/reports/figures/report_model_size.png"
    assert img_path.is_file()

    md_path.write_text(
        "\n".join(
            [
                "# BÁO CÁO TUẦN 7 - ĐỒ ÁN MÔN HỌC CE340",
                "## (02/12/2026 - 08/12/2026)",
                "",
                "**Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340.G12.LT.TTNT)",
                "**Giảng viên hướng dẫn:** ThS. Phan Đình Duy",
                "**Tên đề tài:** EdgeGuard NIDS",
                "",
                "| STT | Họ và Tên | MSSV | Email |",
                "|:---:|:---|:---:|:---|",
                "| 1 | Đặng Chí Thanh | 25730067 | 25730067@ms.uit.edu.vn |",
                "| 2 | Bùi Thị Mỷ Cẩm | 25730013 | 25730013@ms.uit.edu.vn |",
                "",
                "## 1. Nội dung công việc trong tuần",
                "",
                "Đoạn văn mô tả tổng quan quy trình nén và đo thông số thực nghiệm.",
                "",
                "![Hình minh họa nén mô hình INT8](draft/edgeguard-app/reports/figures/report_model_size.png)",
                "",
                "| Chỉ số | FP32 | INT8 | Tỷ lệ |",
                "|:---|---:|---:|:---:|",
                "| Trọng số (B) | 30.408 | 7.868 | 3,86 |",
                "",
                "*TP. Hồ Chí Minh, ngày 09 tháng 12 năm 2026*",
                "",
                "| Giảng viên hướng dẫn | Nhóm sinh viên thực hiện |",
                "|:---:|:---:|",
                "| ThS. Phan Đình Duy | Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013) |",
            ]
        ),
        encoding="utf-8",
    )

    tpl = ROOT / "docs/templates/3_mau_bao_cao_tuan.docx"
    md_lines = build(tpl, md_path, out_path)
    missing = verify(out_path, md_lines)
    assert missing == []

    doc = Document(str(out_path))
    assert len(doc.inline_shapes) == 1
    assert any("Hình minh họa nén mô hình INT8" in p.text for p in doc.paragraphs)
    assert any("Đoạn văn mô tả tổng quan" in p.text for p in doc.paragraphs)


def test_existing_weekly_reports_compile_with_media(tmp_path):
    tpl = ROOT / "docs/templates/3_mau_bao_cao_tuan.docx"
    for week in range(1, 8):
        md_path = ROOT / f"docs/academic/3.{week}-bao-cao-tuan-{week}.md"
        out_path = tmp_path / f"3.{week}.docx"
        md_lines = build(tpl, md_path, out_path)
        assert verify(out_path, md_lines) == []


def test_weekly_docx_enforces_table_xml_layout_and_vertical_alignment():
    for week in range(1, 8):
        out_path = ROOT / f"docs/weekly-reports/3.{week}-bao-cao-tuan-{week}.docx"
        doc = Document(str(out_path))
        assert len(doc.tables) >= 2
        for ti, tbl in enumerate(doc.tables):
            tbl_pr = tbl._tbl.tblPr
            tbl_w = tbl_pr.find(qn("w:tblW"))
            layout = tbl_pr.find(qn("w:tblLayout"))
            assert tbl_w is not None and int(tbl_w.get(qn("w:w"))) <= TEXT_DXA
            assert layout is not None and layout.get(qn("w:type")) == "fixed"
            for ri, row in enumerate(tbl.rows):
                tr_pr = row._tr.find(qn("w:trPr"))
                assert tr_pr is not None and tr_pr.find(qn("w:cantSplit")) is not None
                if ti < len(doc.tables) - 1 and ri == 0:
                    assert tr_pr.find(qn("w:tblHeader")) is not None
                for cell in row.cells:
                    tc_pr = cell._tc.find(qn("w:tcPr"))
                    va = tc_pr.find(qn("w:vAlign")) if tc_pr is not None else None
                    assert va is not None and va.get(qn("w:val")) == "center"
                    for p in cell.paragraphs:
                        sp = p._p.find(qn("w:pPr"))
                        sp = sp.find(qn("w:spacing")) if sp is not None else None
                        if sp is not None:
                            assert sp.get(qn("w:before")) == sp.get(qn("w:after"))
