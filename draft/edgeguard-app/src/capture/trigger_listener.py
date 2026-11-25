"""Local UDP trigger listener for external intrusion testing scenarios (CE340).
Allows terminal scripts to trigger simulated PortScan attack bursts on the running app.
"""

import socket
import threading
from typing import Callable, Optional

DEFAULT_TRIGGER_PORT = 49152


class TriggerListener:
    """Listens on 127.0.0.1:49152 for external CLI attack trigger datagrams."""

    def __init__(self, on_trigger: Callable[[str], None], port: int = DEFAULT_TRIGGER_PORT):
        self.on_trigger = on_trigger
        self.port = port
        self._sock: Optional[socket.socket] = None
        self._thread: Optional[threading.Thread] = None
        self._running = False

    def start(self) -> None:
        if self._running:
            return
        try:
            self._sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self._sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self._sock.bind(("127.0.0.1", self.port))
            self._sock.settimeout(1.0)
            self._running = True
            self._thread = threading.Thread(target=self._listen_loop, daemon=True)
            self._thread.start()
        except OSError:
            self._running = False
            self._sock = None

    def _listen_loop(self) -> None:
        while self._running and self._sock:
            try:
                data, _ = self._sock.recvfrom(1024)
                cmd = data.decode("utf-8", errors="ignore").strip().upper()
                if any(k in cmd for k in ("ATTACK", "SCAN", "WARN", "PROBE", "SECURE", "RESET", "NORMAL", "REVERT")):
                    self.on_trigger(cmd)
            except socket.timeout:
                continue
            except OSError:
                break

    def stop(self) -> None:
        self._running = False
        if self._sock:
            try:
                self._sock.close()
            except OSError:
                pass
            self._sock = None
