#!/usr/bin/env bash
# EdgeGuard NIDS - Root Dispatcher for macOS BPF Setup
# Course: CE340 - AI for Embedded Systems, UIT
# Lead: Dang Chi Thanh (25730067)
set -euo pipefail
exec "$(dirname "$0")/scripts/setup_macos_bpf_perms.sh" "$@"
