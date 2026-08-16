#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

echo "This will discard uncommitted changes to app/app.py and app/crypto.py."
read -r -p "Continue? [y/N] " answer
case "$answer" in
  y|Y|yes|YES)
    git restore --source=HEAD -- app/app.py app/crypto.py
    echo "Lab reset to the committed starter state."
    ;;
  *)
    echo "Reset cancelled."
    ;;
esac
