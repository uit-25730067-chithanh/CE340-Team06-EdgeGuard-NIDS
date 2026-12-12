"""
Sơ đồ cho báo cáo đồ án (Phase 09): kiến trúc 5 tầng, phần cứng và đường đi gói tin trong laptop, lưu đồ phân loại luồng.
Vẽ bằng Graphviz (`dot` phải có trong PATH), xuất PNG 300 DPI vào `reports/figures/report_*.png`.

Chạy từ thư mục gốc repository:
    python scripts/make_report_diagrams.py
Thông số trong sơ đồ lấy từ mã nguồn: `src/capture/sniffer.py` (BPF `tcp or udp`, hàng đợi 1,000 gói), `src/ui/tray_app.py`
(nhịp 50 ms, phân loại khi luồng kết thúc hoặc hết hạn 3 s), `src/engine/inference_engine.py` (ONNX Runtime CPU đơn luồng,
ngưỡng 0.70), `src/ui/threat_tracker.py` (gom >= 3 luồng trong 3 s theo IP nguồn).
"""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

APP_DIR = Path(__file__).resolve().parents[1]
FONT = 'fontname="Arial"'  # Pango đọc "Roman" trong "Times New Roman" là kiểu chữ nên không tải được phông
HEAD = f'graph [{FONT}, fontsize=13, dpi=300, nodesep=0.35, ranksep=0.35]; node [{FONT}, fontsize=12]; edge [{FONT}, fontsize=11];'

# Giai đoạn ngoại tuyến theo scripts/train_baseline_fp32.py, scripts/quantize_int8.py và
# reports/phase04_int8_quantization.json (trọng số 30.408 -> 7.868 byte).
ARCHITECTURE = f"""digraph G {{ {HEAD} rankdir=TB; newrank=true;
node [shape=box, style="rounded,filled", width=4.2];
subgraph cluster_off {{ label="Giai đoạn ngoại tuyến (huấn luyện một lần)"; style="rounded,dashed"; color="#555555";
  ds [label="Dữ liệu: CIC-IDS2017, tệp PortScan thứ Sáu\\n2.000 luồng cân bằng, tách 80/20 (seed 42)", fillcolor="#F2F2F2"];
  tr [label="Huấn luyện 1D-CNN FP32 (PyTorch)\\n13 đặc trưng log1p, 150 epoch, Adam", fillcolor="#F2F2F2"];
  qt [label="Xuất ONNX, lượng tử hóa động INT8\\ntrọng số 30.408 -> 7.868 byte", fillcolor="#F2F2F2"];
  mf [label="Tệp mô hình edgeguard_int8.onnx", shape=note, width=3.0, fillcolor="#FFFFFF"];
  ds -> tr -> qt -> mf; }}
subgraph cluster_on {{ label="Giai đoạn trực tuyến trên laptop của người dùng"; style="rounded"; color="#555555";
  nic [label="Tầng 1 - Cảm biến: card mạng Wi-Fi / Ethernet có sẵn", fillcolor="#DCE9F5"];
  cap [label="Tầng 2 - Thu nhận: Scapy AsyncSniffer, lọc BPF tcp or udp\\nhàng đợi vòng 1.000 gói, bỏ gói cũ nhất khi đầy", fillcolor="#DCE9F5"];
  feat [label="Tầng 3 - Trích đặc trưng: bảng luồng hai chiều 5-tuple\\n15 đặc trưng, chuẩn hóa log1p, dùng 13 cho mô hình", fillcolor="#E2F0D9"];
  ai [label="Tầng 4 - Suy luận AI biên: 1D-CNN INT8 (7.602 tham số)\\nONNX Runtime CPU, 1 luồng, tuần tự, batch 1", fillcolor="#E2F0D9"];
  act [label="Tầng 5 - Quyết định và chấp hành: gom cảnh báo theo IP nguồn\\nkhay hệ thống (an toàn / giám sát / cảnh báo), popup, chặn IP", fillcolor="#FBE5D6"];
  nic -> cap [label=" gói tin thô"]; cap -> feat [label=" tiêu đề gói"]; feat -> ai [label=" vector [1, 13]"];
  ai -> act [label=" P(PortScan)"]; }}
{{ rank=same; ds; nic; }}
mf -> ai [style=dashed, label=" nạp khi khởi động", constraint=false];
}}"""

HARDWARE = f"""digraph G {{ {HEAD} rankdir=TB; newrank=true;
node [shape=box, style="rounded,filled", fillcolor="#FFFFFF"];
air [label="Mạng Wi-Fi công cộng (máy khác trong cùng mạng)", shape=ellipse, fillcolor="#F2F2F2"];
subgraph cluster_laptop {{ label="Laptop của người dùng = thiết bị biên (không thêm phần cứng ngoài)"; style="rounded"; color="#555555";
  nic [label="Card mạng Intel Wi-Fi 6 AX203 (máy 1)", fillcolor="#DCE9F5"];
  drv [label="Nhân hệ điều hành: trình điều khiển bắt gói\nNpcap (Windows) / BPF (macOS), lọc tcp or udp", fillcolor="#DCE9F5"];
  subgraph cluster_proc {{ label="Tiến trình EdgeGuard (Python 3.12)"; style=dashed;
    snf [label="Luồng bắt gói\n(AsyncSniffer)"]; buf [label="Hàng đợi vòng\n1.000 gói"];
    wrk [label="Luồng xử lý, nhịp 50 ms\nđặc trưng + ONNX Runtime"]; ui [label="Giao diện khay\nPySide6", fillcolor="#FBE5D6"];
    {{ rank=same; snf; buf; wrk; ui; }} }}
  cpu [label="CPU Intel Core i5-12450HX\n8 nhân / 12 luồng\nL1d 32 - 48 KB/nhân, L2 7 MB, L3 12 MB", fillcolor="#E2F0D9"];
  ram [label="RAM 15,7 GB\ndùng chung", fillcolor="#E2F0D9"];
  apps [label="Ứng dụng khác của người dùng\n(trình duyệt, IDE...)", fillcolor="#F2F2F2"];
  {{ rank=same; cpu; ram; apps; }} }}
air -> nic [label=" sóng Wi-Fi"]; nic -> drv; drv -> snf [label=" gói đã lọc"]; snf -> buf -> wrk -> ui;
wrk -> cpu [style=dashed, arrowhead=none, label=" 1 nhân"]; wrk -> ram [style=dashed, arrowhead=none, label=" RSS"];
apps -> cpu [style=dashed, arrowhead=none, constraint=false]; apps -> ram [style=dashed, arrowhead=none, constraint=false];
}}"""

FLOW = f"""digraph G {{ {HEAD} rankdir=TB;
node [shape=box, style="rounded,filled", fillcolor="#FFFFFF"];
pkt [label="Gói mới từ hàng đợi", shape=ellipse, fillcolor="#DCE9F5"];
upd [label="Cập nhật bảng luồng 5-tuple\\n(đếm gói, byte, khoảng cách gói, cờ; FIN/RST -> luồng đã đóng)"];
tick [label="Mỗi nhịp 50 ms: duyệt các luồng", shape=box];
due [label="Luồng đã đóng (FIN/RST)\\nhoặc rảnh quá 3 s?", shape=diamond, fillcolor="#FFF2CC"];
wait [label="Chưa phân loại\\n(tránh gắn nhầm luồng dở dang)", fillcolor="#F2F2F2"];
inf [label="Trích 13 đặc trưng, log1p\\nsuy luận 1D-CNN INT8", fillcolor="#E2F0D9"];
thr [label="P(PortScan) >= 0,70?", shape=diamond, fillcolor="#FFF2CC"];
ben [label="Lành tính: ghi nhật ký luồng", fillcolor="#F2F2F2"];
out [label="Luồng do chính máy\\nnày khởi tạo?", shape=diamond, fillcolor="#FFF2CC"];
log [label="Chỉ ghi nhật ký\\n(không tính là tấn công)", fillcolor="#F2F2F2"];
trk [label="Ghi vào cửa sổ 3 s của IP nguồn"];
cnt [label=">= 3 luồng khác nhau trong 3 s?", shape=diamond, fillcolor="#FFF2CC"];
mon [label="Trạng thái GIÁM SÁT", fillcolor="#FFF2CC"];
alr [label="CẢNH BÁO: đổi màu khay, popup\\ndanh sách cổng bị quét, tùy chọn chặn IP", fillcolor="#FBE5D6"];
pkt -> upd -> tick -> due; due -> wait [label=" không"]; due -> inf [label=" có"]; inf -> thr;
thr -> ben [label=" không"]; thr -> out [label=" có"]; out -> log [label=" có"]; out -> trk [label=" không"];
trk -> cnt; cnt -> mon [label=" chưa"]; cnt -> alr [label=" đủ"];
}}"""


def render(dot_src: str, out: Path) -> None:
    # dot trên Windows không ghi được ra đường dẫn có dấu tiếng Việt: vẽ ra file tạm rồi chuyển vào chỗ
    with tempfile.TemporaryDirectory() as tmp:
        tmp_png = Path(tmp) / "diagram.png"
        subprocess.run(["dot", "-Tpng", "-o", str(tmp_png)], input=dot_src.encode("utf-8"), check=True)
        shutil.move(str(tmp_png), str(out))
    print(f"[OK] {out.name}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Vẽ sơ đồ cho báo cáo đồ án bằng Graphviz")
    ap.add_argument("--out-dir", default=str(APP_DIR / "reports" / "figures"))
    a = ap.parse_args(argv)
    if shutil.which("dot") is None:
        print("[ERROR] Không tìm thấy Graphviz `dot` trong PATH", file=sys.stderr)
        return 1
    out = Path(a.out_dir)
    for name, src in (("report_architecture", ARCHITECTURE), ("report_hardware_path", HARDWARE), ("report_flow_decision", FLOW)):
        render(src, out / f"{name}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
