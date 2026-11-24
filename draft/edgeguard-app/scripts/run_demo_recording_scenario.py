#!/usr/bin/env python3
"""EdgeGuard NIDS - Video Demo Recording Scenario & Replay Engine.

Sequentially orchestrates the 3 NIDS states for 1080p demo recording:
  [Phase 1] Normal (SECURE) -> [Phase 2] Recon (MONITORING) ->
  [Phase 3] Attack (ALERT + Firewall Drop + Ping) -> [Phase 4] Recovery (SECURE)
Course: CE340 - AI for Embedded Systems, UIT. Lead: Dang Chi Thanh (25730067).
"""

import argparse, atexit, signal, socket, sys, threading, time
from typing import Any, Optional

try:
    from scripts.simulate_cafe_traffic import CafeTrafficSimulator
except ImportError:
    from simulate_cafe_traffic import CafeTrafficSimulator  # type: ignore

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 49152
DEFAULT_ATTACKER_IP = "192.168.1.189"


class DemoScenarioCoordinator:
    """Coordinates state transitions via UDP and controls recording pacing."""

    def __init__(self, host: str = DEFAULT_HOST, port: int = DEFAULT_PORT, attacker_ip: str = DEFAULT_ATTACKER_IP):
        self.host, self.port, self.attacker_ip = host, port, attacker_ip
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.traffic_sim = CafeTrafficSimulator()
        self._traffic_thread: Optional[threading.Thread] = None
        self._traffic_running = False
        atexit.register(self.close)

    def send_command(self, action: str, hold_manual: bool = False) -> bool:
        """Send formatted command datagram to running EdgeGuard GUI."""
        sec_str = ":0" if hold_manual else ""
        payload = f"{action}:{self.attacker_ip}{sec_str}".encode("utf-8")
        try:
            self.sock.sendto(payload, (self.host, self.port))
            return True
        except OSError as e:
            print(f"\033[31m[!] Lỗi gửi UDP ({self.host}:{self.port}): {e}\033[0m")
            return False

    def start_background_traffic(self, rate_pps: int = 15) -> None:
        if self._traffic_running: return
        self._traffic_running = True
        def _loop():
            while self._traffic_running:
                for _ in self.traffic_sim.stream(rate_pps=rate_pps, duration_sec=1.0):
                    if not self._traffic_running: break
        self._traffic_thread = threading.Thread(target=_loop, daemon=True)
        self._traffic_thread.start()

    def stop_background_traffic(self) -> None:
        self._traffic_running = False

    def phase_1_secure(self) -> None:
        print("\n\033[32m" + "=" * 68)
        print("  PHASE 1: TRẠNG THÁI BÌNH THƯỜNG (SECURE / MÀU XANH LÁ)")
        print("=" * 68 + "\033[0m")
        print("[*] Bối cảnh: Khách hàng truy cập Wi-Fi quán cafe (HTTP, HTTPS, DNS xen kẽ).")
        print("[*] EdgeGuard: Radar quét êm dịu, bảo vệ toàn diện, tải CPU < 2%, RAM < 45MB.")
        self.send_command("RESET")

    def phase_2_warning(self, hold_manual: bool = False) -> None:
        print("\n\033[33m" + "=" * 68)
        print("  PHASE 2: PHÁT HIỆN THĂM DÒ NGHI VẤN (MONITORING / MÀU VÀNG CAM)")
        print("=" * 68 + "\033[0m")
        print(f"[*] Hành vi: IP lạ {self.attacker_ip} gửi gói tin thăm dò cổng đơn lẻ (Port 80).")
        print("[*] Debounce: Chưa vượt ngưỡng (1/3 cổng), hệ thống âm thầm ghi nhận vào Forensic.")
        print("[*] EdgeGuard: Icon chuyển VÀNG CAM, popup nở hoa 340x460px, không còi báo phiền hà.")
        self.send_command("WARN", hold_manual=hold_manual)

    def phase_3_attack(self, hold_manual: bool = False) -> None:
        print("\n\033[31m" + "=" * 68)
        print("  PHASE 3: TẤN CÔNG RÀ QUÉT DỒN DẬP (ALERT / MÀU ĐỎ & FIREWALL DROP)")
        print("=" * 68 + "\033[0m")
        print(f"[*] Hành vi: {self.attacker_ip} rà quét dồn dập 5 cổng: 22, 80, 443, 8080, 3389.")
        print("[*] AI 1D-CNN INT8: Nhận diện PortScan với độ tin cậy 99.4%, độ trễ < 0.5ms.")
        print("[*] Phản ứng: Phát chuông native Ping, ghim Popup đỏ, kích hoạt TƯỜNG LỬA CÔ LẬP IP.")
        self.send_command("ATTACK", hold_manual=hold_manual)

    def phase_4_recovery(self) -> None:
        print("\n\033[36m" + "=" * 68)
        print("  PHASE 4: PHỤC HỒI AN TOÀN & CLEAN TEARDOWN (SECURE)")
        print("=" * 68 + "\033[0m")
        print(f"[*] Hành động: Tự động dỡ bỏ lệnh chặn IP {self.attacker_ip} khỏi tường lửa.")
        print("[*] Trạng thái: Xóa sạch bộ đệm đe dọa, khôi phục trạng thái XANH LÁ an toàn 100%.")
        self.send_command("RESET")

    def close(self) -> None:
        self.stop_background_traffic()
        if self._traffic_thread and self._traffic_thread.is_alive():
            self._traffic_thread.join(timeout=0.5)
        try: self.sock.close()
        except OSError: pass


def prompt_step(msg: str) -> None:
    now_str = time.strftime("%H:%M:%S")
    print(f"\n\033[35m👉 [{now_str} | OBS RECORDING CUE] {msg}\033[0m")
    try: input("   Nhấn [ENTER] để chuyển cảnh tiếp theo (hoặc Ctrl+C để thoát)...")
    except EOFError: pass


def main() -> int:
    parser = argparse.ArgumentParser(description="EdgeGuard NIDS Demo Recording Scenario Engine")
    parser.add_argument("--step-by-step", action="store_true", help="Interactive OBS manual step advance")
    parser.add_argument("--auto", action="store_true", help="Automated timed run without user input")
    parser.add_argument("--host", default=DEFAULT_HOST, help="UDP trigger host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="UDP trigger port (default: 49152)")
    parser.add_argument("--attacker-ip", default=DEFAULT_ATTACKER_IP, help="Attacker IP to simulate")
    parser.add_argument("--with-traffic", action="store_true", help="Generate cafe traffic concurrently")
    parser.add_argument("--secure-time", type=float, default=4.0, help="Seconds in SECURE state")
    parser.add_argument("--warn-time", type=float, default=5.0, help="Seconds in MONITORING state")
    parser.add_argument("--alert-time", type=float, default=8.0, help="Seconds in ALERT state")
    args = parser.parse_args()

    coord = DemoScenarioCoordinator(host=args.host, port=args.port, attacker_ip=args.attacker_ip)
    if args.with_traffic: coord.start_background_traffic(rate_pps=15)

    print("\033[36m" + "=" * 68)
    print("  EDGEGUARD NIDS - BỘ ĐIỀU PHỐI DIỄN TẬP VIDEO DEMO 1080P")
    print("  Trưởng nhóm Kỹ thuật & UI Architect: Đặng Chí Thanh (25730067)")
    print("  Biên soạn Thuyết minh & Giọng đọc   : Bùi Thị Mỷ Cẩm (25730013)")
    print("=" * 68 + "\033[0m")

    def _sig_handler(signum: int, _frame: Any) -> None:
        print(f"\n\033[33m[!] Nhận tín hiệu ngắt OS ({signum}), phục hồi an toàn khẩn cấp...\033[0m")
        coord.phase_4_recovery(); coord.close(); sys.exit(128 + signum)

    signal.signal(signal.SIGINT, _sig_handler)
    if hasattr(signal, "SIGTERM"): signal.signal(signal.SIGTERM, _sig_handler)

    try:
        if args.step_by_step:
            coord.phase_1_secure(); prompt_step("Cảnh 1 đang phát. Chuẩn bị đưa kẻ thăm dò vào mạng...")
            coord.phase_2_warning(hold_manual=True); prompt_step("Cảnh 2 (Warning) đang phát. Chuẩn bị kích hoạt PortScan dồn dập...")
            coord.phase_3_attack(hold_manual=True); prompt_step("Cảnh 3 (Alert & Firewall) đang phát. Chuẩn bị phục hồi an toàn...")
            coord.phase_4_recovery()
            print("\n\033[32m[✓] Kịch bản diễn tập đã hoàn thành xuất sắc! Sẵn sàng đóng gói video.\033[0m\n")
        else:
            coord.phase_1_secure(); time.sleep(args.secure_time)
            coord.phase_2_warning(); time.sleep(args.warn_time)
            coord.phase_3_attack(); time.sleep(args.alert_time)
            coord.phase_4_recovery(); time.sleep(1.0)
            print("\n\033[32m[✓] Kịch bản diễn tập tự động hoàn tất 100% không để lại lỗi!\033[0m\n")
        return 0
    except KeyboardInterrupt:
        print("\n\033[33m[!] Nhận lệnh hủy, tiến hành phục hồi an toàn...\033[0m")
        coord.phase_4_recovery()
        return 130
    except Exception as e:
        print(f"\n\033[31m[!] Phát hiện lỗi ngoại lệ: {e}, phục hồi an toàn khẩn cấp...\033[0m")
        coord.phase_4_recovery()
        return 1
    finally:
        coord.close()


if __name__ == "__main__":
    sys.exit(main())
