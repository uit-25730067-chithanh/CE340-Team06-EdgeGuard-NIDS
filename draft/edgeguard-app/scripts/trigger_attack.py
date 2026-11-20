#!/usr/bin/env python3
"""Kịch bản gửi tín hiệu mô phỏng tấn công mạng tới ứng dụng EdgeGuard NIDS đang chạy.

Sử dụng:
    python3 draft/edgeguard-app/scripts/trigger_attack.py [IP_TẤN_CÔNG]

Ví dụ:
    python3 draft/edgeguard-app/scripts/trigger_attack.py 192.168.1.189
"""

import socket
import sys
import time

TRIGGER_HOST = "127.0.0.1"
TRIGGER_PORT = 49152


def main() -> int:
    attacker_ip = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.189"
    print("\033[36m" + "=" * 68)
    print("  EDGEGUARD NIDS - KÍCH HOẠT KỊCH BẢN MÔ PHỎNG TẤN CÔNG (CLI TRIGGER)")
    print("=" * 68 + "\033[0m")
    print(f"[*] Địa chỉ IP kẻ tấn công giả lập: {attacker_ip}")
    print("[*] Loại tấn công: PortScan (Rà quét dồn dập các cổng 22, 80, 443, 8080, 3389)")
    print(f"[*] Gửi gói tin điều khiển tới EdgeGuard GUI (UDP {TRIGGER_HOST}:{TRIGGER_PORT})...")

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        payload = f"ATTACK:{attacker_ip}".encode("utf-8")
        sock.sendto(payload, (TRIGGER_HOST, TRIGGER_PORT))
        print("\033[32m[✓] Đã gửi tín hiệu kích hoạt tấn công thành công!\033[0m")
        print("\n\033[33m[!] Hãy quan sát giao diện EdgeGuard trên thanh Menu Bar:")
        print("    1. Biểu tượng radar chuyển sang màu ĐỎ (Cảnh báo Xâm nhập).")
        print("    2. Popup hiển thị thông tin kẻ tấn công và nút 'Cô lập IP'.")
        print("    3. Hệ thống sẽ tự động hạ cảnh báo và phục hồi an toàn sau 8 giây.\033[0m\n")
        return 0
    except Exception as e:
        print(f"\033[31m[✗] Lỗi kết nối tới EdgeGuard: {e}\033[0m")
        print("    Vui lòng kiểm tra ứng dụng EdgeGuard.app đã được mở trên máy chưa.")
        return 1
    finally:
        sock.close()


if __name__ == "__main__":
    sys.exit(main())
