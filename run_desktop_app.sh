#!/bin/bash
# EdgeGuard NIDS Desktop GUI Launcher
# Course: CE340 - AI for Embedded Systems, UIT.
# Author: Dang Chi Thanh (25730067)

cd "$(dirname "$0")/draft/edgeguard-app"
echo "Starting EdgeGuard NIDS Desktop System Tray Guard..."
python3 main.py --gui --simulate "$@"
