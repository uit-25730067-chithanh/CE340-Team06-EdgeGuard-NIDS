#!/bin/bash
# EdgeGuard NIDS Desktop GUI Launcher (macOS / Linux)
# Course: CE340 - AI for Embedded Systems, UIT.
# Lead: Dang Chi Thanh (25730067).

cd "$(dirname "$0")"
echo "Starting EdgeGuard NIDS Desktop Tray Application in Simulation Mode..."
python3 main.py --gui --simulate
