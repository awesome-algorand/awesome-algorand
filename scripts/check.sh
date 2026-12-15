#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

FIX=false
INSTALL_HOOKS=false

for arg in "$@"; do
  case "$arg" in
    --fix) FIX=true ;;
    --install-hooks) INSTALL_HOOKS=true ;;
    -h|--help)
      cat <<'EOF'
Usage: ./scripts/check.sh [--fix] [--install-hooks]

Run all Awesome Algorand validation checks locally (matching CI).

Options:
  --fix            Auto-sort README.md section lists before checking
  --install-hooks  Install git pre-commit hooks via uv
  -h, --help       Show this help message
EOF
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 2
      ;;
  esac
done

if [ "$INSTALL_HOOKS" = true ]; then
  if ! command -v uv >/dev/null 2>&1; then
    echo "uv is required for --install-hooks: https://docs.astral.sh/uv/" >&2
    exit 1
  fi
  echo "==> Installing pre-commit hooks via uv"
  uv tool install --upgrade pre-commit
  pre-commit install
  exit 0
fi

echo "==> Checking README list order"
if [ "$FIX" = true ]; then
  python3 scripts/check-list-order.py --fix README.md
else
  python3 scripts/check-list-order.py README.md
fi

echo "==> Running awesome-lint"
npx --yes awesome-lint README.md

echo "==> Running markdown lint (remark)"
if command -v remark >/dev/null 2>&1; then
  remark --frail --quiet --no-stdout README.md CONTRIBUTING.md
else
  npx --yes remark-cli --frail --quiet --no-stdout README.md CONTRIBUTING.md
fi

echo "==> Running spell check (typos)"
if command -v typos >/dev/null 2>&1; then
  typos README.md CONTRIBUTING.md
else
  echo "Skipping typos (not installed). Install with: brew install typos-cli" >&2
fi

echo "==> Testing min-stars checker"
python3 -B -m unittest scripts/test_check_min_stars.py

echo "==> Checking minimum GitHub stars on new listings"
if command -v gh >/dev/null 2>&1; then
  python3 scripts/check-min-stars.py README.md
else
  echo "Skipping min-stars check (gh CLI not installed)." >&2
fi

echo "All checks passed."
