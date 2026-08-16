# PQC Migration Lab

## Quantum-Safe Cryptography Migration

This laboratory gives students hands-on experience identifying and remediating cryptography that is vulnerable to a future cryptographically relevant quantum computer.

The lab uses a deliberately vulnerable Python/Flask application and an optional TLS certificate challenge.

## Start Here

**Students:** Read [`GETTING_STARTED.md`](GETTING_STARTED.md) before doing anything else.

The recommended environment is **Docker Desktop**. Students do not need to install Python, OpenSSL, liboqs, or pytest on the host computer.

### Quick start — Windows

1. Install and open Docker Desktop.
2. Download or clone this repository.
3. Double-click **`START-LAB.bat`**.
4. Open Docker Desktop → **Containers**.
5. Find the **PQC Migration Lab** application.
6. Confirm the `app` container is running.
7. Select the published port to open the lab in a browser.
8. Go to **http://127.0.0.1:5000** if the browser does not open automatically.

After the initial launch, students can use Docker Desktop's GUI to start, stop, restart, inspect, view logs, and open the application's published port. Docker Desktop supports management of Compose applications directly from the Containers view. citeturn2search6

## Lab Tracks

### Track A — Application Cryptography

Identify and remediate classical public-key cryptography in the Python application using:

- **ML-KEM-768** for post-quantum key establishment
- **ML-DSA-65** for post-quantum digital signatures
- AES-256-GCM for symmetric authenticated encryption

### Track B — TLS / Certificate Challenge

Inspect a deliberately vulnerable RSA certificate and investigate the practical challenges involved in migrating a web service toward post-quantum TLS/PKI.

## Learning Objectives

By completing the lab, students should be able to:

1. Identify classical cryptographic algorithms in a software application.
2. Explain how Shor's algorithm threatens RSA and elliptic-curve public-key cryptography.
3. Distinguish key establishment, digital signatures, and symmetric encryption.
4. Implement a basic migration from RSA-based cryptography to ML-KEM and ML-DSA.
5. Use automated tests to validate a cryptographic migration.
6. Explain why PQC migration involves more than replacing a single algorithm.

## Safety

This lab is intentionally vulnerable. It is designed to run locally and should not be exposed to the public Internet.

## References

See [`docs/REFERENCES.md`](docs/REFERENCES.md) for standards and project references.
