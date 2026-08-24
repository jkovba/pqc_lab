# Optional Advanced Challenge — PQC Certificate / TLS

This challenge is deliberately separate from the main Python cryptography exercise.

## Objective

Inspect a local Flask web server using an RSA-2048 certificate and develop a migration plan for a PQC-capable TLS/PKI deployment.

## Step 1 — Generate the intentionally vulnerable certificate

On macOS/Linux:

```bash
bash generate_rsa_cert.sh
```

On Windows, use the equivalent OpenSSL commands shown in the script.

## Step 2 — Run the HTTPS server

In this step, you will use the certificate you generated in Step 1 as part of an actual HTTPS connection. This demonstrates how the certificate is presented by a server and used for server authentication during TLS.

```bash
python server.py
```

Open `https://127.0.0.1:5443`.

A browser warning is expected because the certificate is self-signed.

## Step 3 — Inspect the certificate

```bash
bash inspect_certificate.sh
```

Identify:

- public-key algorithm
- key size
- signature algorithm
- issuer
- subject
- validity period

## Step 4 — Research the migration

Investigate the Open Quantum Safe provider ecosystem and determine how a current OpenSSL installation can be configured for PQC-capable TLS.

Your report must distinguish:

- certificate public-key/signature algorithms
- TLS key establishment
- server authentication
- client interoperability
- hybrid versus pure-PQC deployment

## Important

Do not assume that a browser will automatically support a PQC certificate or PQC TLS handshake. Provider support, OpenSSL version, TLS group support, certificate tooling, and client capabilities all matter.

A technically correct report explaining the current interoperability limitations is an acceptable outcome if the student's environment cannot demonstrate a complete end-to-end PQC browser connection.
