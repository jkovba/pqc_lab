#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

echo "=========================================="
echo " PQC Migration Lab"
echo "=========================================="
echo

echo "Building and starting the lab..."
echo "The first build may take several minutes."
echo

docker compose up --build -d
