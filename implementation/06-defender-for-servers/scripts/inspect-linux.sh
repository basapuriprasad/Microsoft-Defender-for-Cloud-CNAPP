#!/usr/bin/env bash
# Read-only; no configuration changes or scans.
set -euo pipefail
if ! command -v mdatp >/dev/null; then
  echo 'mdatp command missing; review OS support and onboarding.'
  exit 2
fi
for field in healthy licensed real_time_protection_enabled passive_mode_enabled antivirus_enforcement_level; do
  printf '%s: ' "$field"
  if ! mdatp health --field "$field"; then
    echo 'Unavailable; check platform version and permissions.'
  fi
done
if command -v azcmagent >/dev/null; then
  azcmagent show
else
  echo 'Arc agent absent; confirm whether this is an Azure-native VM.'
fi
echo 'Verify Defender device reporting, primary AV and actual vulnerability evidence separately.'
