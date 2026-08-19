#!/usr/bin/env bash
set -u

echo "CTRL/PANEL Pi diagnostic"
echo "timestamp=$(date --iso-8601=seconds)"
echo "hostname=$(hostname)"
echo "kernel=$(uname -srmo)"

if [[ -r /etc/os-release ]]; then
  # PRETTY_NAME is quoted safely by the distribution file.
  . /etc/os-release
  echo "os=${PRETTY_NAME:-unknown}"
fi

echo "python=$(python3 --version 2>&1)"
echo "time_sync=$(timedatectl show --property=NTPSynchronized --value 2>/dev/null || echo unknown)"
echo "ssh_enabled=$(systemctl is-enabled ssh 2>/dev/null || true)"
echo "ssh_active=$(systemctl is-active ssh 2>/dev/null || true)"

if [[ -e /dev/i2c-1 ]]; then
  echo "i2c_device=/dev/i2c-1 present"
else
  echo "i2c_device=/dev/i2c-1 MISSING"
fi

if lsmod | awk '{print $1}' | grep -qx i2c_dev; then
  echo "i2c_dev=loaded"
else
  echo "i2c_dev=not-loaded"
fi

for spi_device in /dev/spidev0.0 /dev/spidev0.1; do
  if [[ -e ${spi_device} ]]; then
    echo "spi_device=${spi_device} present"
  else
    echo "spi_device=${spi_device} MISSING"
  fi
done

i2cdetect_command=$(command -v i2cdetect 2>/dev/null || true)
if [[ -z ${i2cdetect_command} && -x /usr/sbin/i2cdetect ]]; then
  i2cdetect_command=/usr/sbin/i2cdetect
fi

if [[ -n ${i2cdetect_command} && -e /dev/i2c-1 ]]; then
  echo "i2c_scan_begin"
  "${i2cdetect_command}" -y 1 || echo "i2c_scan=failed"
  echo "i2c_scan_end"
else
  echo "i2c_scan=skipped"
fi

if command -v vcgencmd >/dev/null 2>&1; then
  echo "throttled=$(vcgencmd get_throttled 2>/dev/null || echo unavailable)"
fi
