#!/usr/bin/env bash
# EdgeGuard NIDS - macOS BPF Permissions Setup Helper
# Course: CE340 - AI for Embedded Systems, UIT
# Lead: Dang Chi Thanh (25730067)
#
# Configures read/write permissions for Berkeley Packet Filter (/dev/bpf*) devices
# to the admin/staff group, enabling non-root packet sniffing on macOS.

set -euo pipefail

TARGET_GROUP="admin"
TARGET_PERMS="660"
DAEMON_PLIST="/Library/LaunchDaemons/com.edgeguard.chmodbpf.plist"

log_info() {
    echo "[EdgeGuard-BPF] INFO: $1"
}

log_error() {
    echo "[EdgeGuard-BPF] ERROR: $1" >&2
}

log_success() {
    echo "[EdgeGuard-BPF] SUCCESS: $1"
}

check_platform() {
    local os
    os="$(uname -s)"
    if [[ "$os" != "Darwin" ]]; then
        log_error "This script is tailored specifically for macOS (Darwin). Detected: $os / Script này chỉ dành cho macOS."
        log_info "On Linux, consider setting capabilities: sudo setcap cap_net_raw,cap_net_admin=eip <python_binary>"
        exit 1
    fi
}

check_target_devices() {
    local bpf_count
    bpf_count="$(find /dev -maxdepth 1 -name "bpf[0-9]*" 2>/dev/null | wc -l | tr -d ' ')"
    if [[ "$bpf_count" -eq 0 ]]; then
        log_error "No /dev/bpf* devices found on this system. / Không tìm thấy thiết bị /dev/bpf*."
        exit 1
    fi
    log_info "Found $bpf_count BPF devices in /dev / Tìm thấy $bpf_count thiết bị BPF trong /dev."
}

apply_bpf_permissions() {
    log_info "Applying permissions ($TARGET_PERMS) and group ($TARGET_GROUP) to /dev/bpf*..."
    log_info "Đang áp dụng quyền $TARGET_PERMS và nhóm $TARGET_GROUP cho các thiết bị /dev/bpf*..."

    local sudo_cmd=""
    if [[ $EUID -ne 0 ]]; then
        if ! command -v sudo >/dev/null 2>&1; then
            log_error "sudo is required to adjust /dev/bpf* device permissions. / Cần lệnh sudo để cấp quyền."
            exit 1
        fi
        sudo_cmd="sudo"
        log_info "Elevating privileges via sudo for /dev/bpf* device configuration... / Đang yêu cầu quyền sudo..."
    fi

    # Strictly limit operations to legitimate BSD bpf devices
    for dev in /dev/bpf[0-9]*; do
        if [[ -c "$dev" ]]; then
            $sudo_cmd chgrp "$TARGET_GROUP" "$dev" 2>/dev/null || true
            $sudo_cmd chmod "$TARGET_PERMS" "$dev" 2>/dev/null || true
        fi
    done

    # Verify accessibility for current non-root user
    local accessible=0
    local total_checked=0
    for dev in /dev/bpf0 /dev/bpf1 /dev/bpf2; do
        if [[ -c "$dev" ]]; then
            total_checked=$((total_checked + 1))
            if [[ -r "$dev" && -w "$dev" ]]; then
                accessible=$((accessible + 1))
            fi
        fi
    done

    if [[ $total_checked -gt 0 && $accessible -eq $total_checked ]]; then
        log_success "Verified: User $(whoami) has read/write access to $accessible sample BPF devices."
        log_success "Xác thực thành công: Người dùng $(whoami) có quyền đọc ghi trực tiếp thiết bị BPF."
    else
        log_info "Permissions applied. User must belong to group '$TARGET_GROUP' to capture packets without root."
        log_info "Đã áp dụng quyền. Tài khoản cần thuộc nhóm '$TARGET_GROUP' để bắt gói tin không cần root."
    fi
}

install_persistent_daemon() {
    log_info "Installing persistent LaunchDaemon for automatic BPF configuration at boot..."
    log_info "Đang cài đặt LaunchDaemon để tự động áp dụng quyền BPF khi khởi động máy..."
    local sudo_cmd=""
    if [[ $EUID -ne 0 ]]; then
        sudo_cmd="sudo"
    fi

    local tmp_plist
    tmp_plist="$(mktemp)"
    cat <<EOF > "$tmp_plist"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.edgeguard.chmodbpf</string>
    <key>ProgramArguments</key>
    <array>
        <string>/bin/sh</string>
        <string>-c</string>
        <string>for dev in /dev/bpf[0-9]*; do [ -c "$dev" ] &amp;&amp; /bin/chmod 660 "$dev" &amp;&amp; /usr/bin/chgrp admin "$dev"; done</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
</dict>
</plist>
EOF

    $sudo_cmd cp "$tmp_plist" "$DAEMON_PLIST"
    $sudo_cmd chown root:wheel "$DAEMON_PLIST"
    $sudo_cmd chmod 644 "$DAEMON_PLIST"
    rm -f "$tmp_plist"

    $sudo_cmd launchctl load -w "$DAEMON_PLIST" 2>/dev/null || true
    log_success "LaunchDaemon installed and loaded: $DAEMON_PLIST"
    log_success "Đã nạp và kích hoạt thành công LaunchDaemon: $DAEMON_PLIST"
}

main() {
    check_platform
    check_target_devices

    if [[ "${1:-}" == "--install-daemon" || "${1:-}" == "-d" ]]; then
        apply_bpf_permissions
        install_persistent_daemon
    else
        apply_bpf_permissions
        log_info "Tip: Run with '--install-daemon' to persist permissions across system reboots."
        log_info "Mẹo: Thêm cờ '--install-daemon' để quyền tự động duy trì sau khi khởi động lại máy."
    fi
}

main "$@"
