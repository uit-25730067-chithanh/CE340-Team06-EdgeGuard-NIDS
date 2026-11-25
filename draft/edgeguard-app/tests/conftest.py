"""Pytest session isolation fixtures for EdgeGuard NIDS.
Course: CE340 - AI for Embedded Systems, UIT.
"""

import pytest


@pytest.fixture(autouse=True)
def _isolate_os_notifications(monkeypatch):
    """Keep desktop OS audio/popups disabled during tests unless explicitly enabled."""
    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "0")
