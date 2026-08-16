#!/usr/bin/env bash
set -euo pipefail
openssl x509 -in server.crt -text -noout
