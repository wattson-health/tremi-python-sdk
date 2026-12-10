#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

case "${1:-}" in
  package) shift; python scripts/package.py "$@" ;;
  check) python scripts/package.py ;;
  *) echo "Usage: $0 {package [version]|check}" >&2; exit 2 ;;
esac
