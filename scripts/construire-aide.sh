#!/usr/bin/env bash
# Construit l'aide dans site-aide/. Le mode strict refuse un lien ou une ancre cassés.
set -euo pipefail
cd "$(dirname "$0")/.."
ZENSICAL='zensical==0.1.5'
if command -v uvx >/dev/null 2>&1; then
  uvx --from "$ZENSICAL" zensical build --strict --clean
else
  pipx run --spec "$ZENSICAL" zensical build --strict --clean
fi
