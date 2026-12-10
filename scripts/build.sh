#!/usr/bin/env bash
# Maintainers can run this from any directory to package the checked-in client.
# SDK CI invokes check, SDK Release supplies a version, and the WattsonHealth
# preview workflow invokes package in a temporary checkout. Source and schema
# come from the checkout. Validated packages and provenance are written to dist/.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

usage() {
  cat <<'EOF'
Usage: ./scripts/build.sh [package [VERSION] | check | --help]

Run without arguments, with package, or with check to build and install-test a
preview wheel in dist/. The preview version is 0.0.0+preview.g<commit> for
a WattsonHealth source commit, or 0.0.0 for the synthetic bootstrap source.

Use package VERSION to build a release from source synced from WattsonHealth
main. VERSION must be a three-part version such as 0.1.0 with no leading v,
leading zeroes, or suffix. The version 0.0.0 is reserved for preview builds.

The build reads the checked-in SDK, openapi.yml, and provenance.json. Every
package includes provenance identifying the WattsonHealth ref, commit, and
schema SHA-256. CI uses Python 3.12 and the checked-in dependency lock.

Examples:
  ./scripts/build.sh
  ./scripts/build.sh check
  ./scripts/build.sh package 0.1.0
EOF
}

usage_error() {
  printf 'Error: %s\n\n' "$1" >&2
  usage >&2
  exit 2
}

case "${1-package}" in
  -h|--help)
    (( $# == 1 )) || usage_error "Help accepts no additional arguments."
    usage
    ;;
  package)
    (( $# <= 2 )) || usage_error "Package accepts at most one release version."
    exec python scripts/package.py "${@:2}"
    ;;
  check)
    (( $# == 1 )) || usage_error "Check accepts no arguments."
    exec python scripts/package.py
    ;;
  *) usage_error "Unknown command '$1'." ;;
esac
