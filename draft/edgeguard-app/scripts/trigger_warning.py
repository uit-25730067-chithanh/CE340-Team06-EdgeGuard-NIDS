#!/usr/bin/env python3
"""Kịch bản mô phỏng thăm dò rà quét nhẹ (Warning / Màu Vàng) tới EdgeGuard NIDS.

Sử dụng:
    python3 draft/edgeguard-app/scripts/trigger_warning.py [IP_NGHI_VẤN]

Ví dụ:
    python3 draft/edgeguard-app/scripts/trigger_warning.py 192.168.1.189
"""

import socket
import sys

TRIGGER_HOST = "127.0.0.1"
TRIGGER_PORT = 49152


def main() -> int:
    probe_ip = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.189"
    print("\033[33m" + "=" * 68)
    print("  EDGEGUARD NIDS - KỊCH BẢN THĂM DÒ NGHI VẤN (WARNING / MÀU VÀNG)")
    print("=" * 68 + "\033[0m")
    print(f"[*] Địa chỉ IP thăm dò: {probe_ip}")
    print("[*] Loại hành vi: Thăm dò rà quét đơn lẻ 1 cổng (chưa vượt ngưỡng cảnh báo)")
    print(f"[*] Gửi gói tin điều khiển tới EdgeGuard GUI (UDP {TRIGGER_HOST}:{TRIGGER_PORT})...")

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        payload = f"WARN:{probe_ip}".encode("utf-8")
        sock.sendto(payload, (TRIGGER_HOST, TRIGGER_PORT))
        print("\033[32m[✓] Đã gửi tín hiệu thăm dò thành công!\033[0m")
        print("\n\033[33m[!] Hãy quan sát giao diện EdgeGuard trên thanh Menu Bar:")
        print("    1. Biểu tượng radar và trạng thái chuyển sang MÀU VÀNG / CAM (Monitoring).")
        print("    2. Tiêu đề hiển thị: 'ĐANG GIÁM SÁT LUỒNG' (Không gây phiền toái bằng còi báo).")
        print("    3. Hệ thống sẽ tự động hạ về trạng thái AN TOÀN (Màu Xanh) sau 6 giây.\033[0m\n")
        return 0
    except Exception as e:
        print(f"\033[31m[✗] Lỗi kết nối tới EdgeGuard: {e}\033[0m")
        print("    Vui lòng kiểm tra ứng dụng EdgeGuard.app đã được mở trên máy chưa.")
        return 1
    finally:
        sock.close()


if __name__ == "__main__":
    sys.exit(main())
