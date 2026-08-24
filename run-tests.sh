#!/bin/bash

# Run from the directory containing this script.
cd "$(dirname "$0")" || exit 1

echo "=========================================="
echo "       PQC MIGRATION LAB TESTS"
echo "=========================================="
echo


docker compose run --rm test
status=$?

if [ "$status" -ne 0 ]; then
    echo
    echo "Some tests failed. That may be expected while you are completing the migration."
else
    echo
    echo "All tests passed."
fi

echo
read -n 1 -s -r -p "Press any key to continue..."
echo
