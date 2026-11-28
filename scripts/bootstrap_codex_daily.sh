#!/bin/bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
PYTHON_BIN="${DPR_PYTHON:-python3}"
if ! "$PYTHON_BIN" -c 'import sys; assert sys.version_info >= (3, 10)' 2>/dev/null; then
  BUNDLED="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
  if [[ -x "$BUNDLED" ]]; then PYTHON_BIN="$BUNDLED"; fi
fi
"$PYTHON_BIN" -c 'import sys; assert sys.version_info >= (3, 10), "Python 3.10+ required"'
"$PYTHON_BIN" -m venv "$ROOT_DIR/.venv-codex"
"$ROOT_DIR/.venv-codex/bin/python" -m pip install -r "$ROOT_DIR/requirements-codex.txt"
codex login status
echo "Ready: scripts/run_codex_daily.sh --publish"
