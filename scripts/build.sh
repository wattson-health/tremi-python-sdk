#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

case "${1:-}" in
  generate) shift; python scripts/generate.py "$@" ;;
  package) shift; python scripts/package.py "$@" ;;
  check)
    git ls-files --error-unmatch openapi.yml provenance.json tremi_sdk >/dev/null
    python scripts/generate.py openapi.yml
    if ! git diff --quiet -- tremi_sdk openapi.yml provenance.json ||
       [[ -n "$(git ls-files --others --exclude-standard -- tremi_sdk openapi.yml provenance.json)" ]]; then
      git status --short -- tremi_sdk openapi.yml provenance.json
      echo "Generated SDK is out of date. Run ./scripts/build.sh generate openapi.yml." >&2
      exit 1
    fi
    python scripts/package.py
    ;;
  *) echo "Usage: $0 {generate [schema [commit ref]]|package [version]|check}" >&2; exit 2 ;;
esac
