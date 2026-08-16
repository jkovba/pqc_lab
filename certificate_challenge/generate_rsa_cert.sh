#!/usr/bin/env bash
set -euo pipefail

openssl req -x509 -newkey rsa:2048 -sha256 -nodes \
  -keyout server.key \
  -out server.crt \
  -days 30 \
  -subj "/C=US/ST=Maryland/L=Baltimore/O=PQC Lab/OU=Teaching/CN=127.0.0.1" \
  -addext "subjectAltName=IP:127.0.0.1,DNS:localhost"

echo "Created server.key and server.crt"
