#!/usr/bin/env bash
set -euo pipefail

if [[ $(id -u) -eq 0 ]]; then
  echo "Run this script as the normal admin user, not with sudo." >&2
  exit 1
fi

repo_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)

sudo apt update
sudo apt install --yes git ca-certificates python3 python3-venv i2c-tools

sudo raspi-config nonint do_ssh 0
sudo raspi-config nonint do_i2c 0
sudo raspi-config nonint do_spi 0

python3 -m venv "${repo_dir}/.venv"

sudo install -o root -g root -m 0755 \
  "${repo_dir}/scripts/pi/diagnose.sh" \
  /usr/local/lib/ctrl-panel-pi-diagnose

sudo install -o root -g root -m 0644 \
  "${repo_dir}/scripts/pi/ctrl-panel-boot-check.service" \
  /etc/systemd/system/ctrl-panel-boot-check.service

sudo systemctl daemon-reload
sudo systemctl enable ctrl-panel-boot-check.service

echo "Bootstrap complete. Reboot, reconnect, and run:"
echo "  bash scripts/pi/diagnose.sh"
echo "  systemctl status ctrl-panel-boot-check.service --no-pager"
echo "  journalctl -u ctrl-panel-boot-check.service -b --no-pager"
