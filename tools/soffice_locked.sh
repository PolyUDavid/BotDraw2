#!/usr/bin/env bash
# Serialize LibreOffice conversions. One soffice at a time across all figure jobs.
# Usage: soffice_locked.sh <profile-name> --headless ... 
set -euo pipefail
profile="${1:?profile name}"
shift
mkdir -p /tmp/lo-profiles
exec 9>/tmp/lo-profiles/soffice.lock
flock 9
exec soffice -env:UserInstallation="file:///tmp/lo-profiles/${profile}" "$@"
