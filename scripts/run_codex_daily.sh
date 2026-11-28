#!/bin/bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
PYTHON_BIN="$ROOT_DIR/.venv-codex/bin/python"
if [[ ! -x "$PYTHON_BIN" ]]; then
  echo "Run scripts/bootstrap_codex_daily.sh first." >&2
  exit 1
fi
exec "$PYTHON_BIN" "$ROOT_DIR/src/codex_daily.py" --root "$ROOT_DIR" "$@"
