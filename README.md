# PQC Migration Lab — Quantum-Safe the Application

A free, local, graduate-level laboratory for an Introduction to Quantum Computing course.

Students analyze a deliberately vulnerable Python web application, identify classical public-key cryptography threatened by Shor's algorithm, and migrate the application toward NIST-standardized post-quantum cryptography (PQC).

## Start here

**Students should read [`GETTING_STARTED.md`](GETTING_STARTED.md) before beginning the lab.**

The recommended workflow uses Docker so that students do not need to install Python, OpenSSL, or `liboqs` on their host machine.

### Fast start

Windows:

```text
START-LAB.bat
```

macOS/Linux:

```bash
./start-lab.sh
```

Or:

```bash
docker compose up --build
```

Then open:

**http://127.0.0.1:5000**

## Learning objectives

By the end of the lab, students should be able to:

1. Identify RSA-based public-key cryptography in a Python application.
2. Explain why RSA and elliptic-curve public-key cryptography are threatened by a sufficiently capable quantum computer.
3. Distinguish key establishment from digital signatures.
4. Use ML-KEM-768 for post-quantum key establishment.
5. Use ML-DSA-65 for post-quantum digital signatures.
6. Explain why a KEM normally establishes a symmetric key rather than directly encrypting application data.
7. Validate a cryptographic migration with automated tests.
8. Discuss practical PQC migration issues such as cryptographic agility, certificate infrastructure, interoperability, and hybrid deployment.

## Lab paths

### Required: Application Crypto

Students remediate RSA-2048 in the Flask application using ML-KEM-768 and ML-DSA-65.

### Optional advanced challenge: Web/TLS Certificate

Students inspect an RSA-2048 TLS certificate used by a local Flask server, identify the public-key/signature dependency, and research or implement a PQC-capable TLS migration using the Open Quantum Safe provider ecosystem. The certificate challenge is intentionally separated from the required application exercise because TLS/PQC interoperability depends on the OpenSSL/provider/client versions available on the student's machine.

## Safety

Run everything locally. Do not expose the intentionally vulnerable application to the public Internet.

## Testing

Run the test suite in a second terminal:

```bash
docker compose run --rm test
```

The baseline tests should pass while migration tests are expected to fail until students complete the exercise.

## Repository layout

```text
pqc-lab/
├── GETTING_STARTED.md
├── START-LAB.bat
├── start-lab.sh
├── STOP-LAB.bat
├── stop-lab.sh
├── RESET-LAB.bat
├── reset-lab.sh
├── app/
│   ├── app.py
│   ├── crypto.py              # student migration target
│   ├── vulnerable_crypto.py   # intentionally vulnerable baseline
│   └── templates/index.html
├── tests/
│   ├── test_vulnerable.py
│   └── test_pqc_migration.py
├── certificate_challenge/
│   ├── README.md
│   ├── generate_rsa_cert.sh
│   ├── server.py
│   └── inspect_certificate.sh
├── instructor_solution/
│   ├── crypto_solution.py
│   └── SOLUTION.md
├── docs/
│   ├── STUDENT_LAB.md
│   ├── GRADING_RUBRIC.md
│   ├── INSTRUCTOR_SETUP.md
│   └── REFERENCES.md
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .gitignore
```

## Instructor note

For the public GitHub repository, keep `instructor_solution/` in a private instructor repository or remove it from the student-facing repository. The student repository should contain the vulnerable starter application, tests, instructions, and certificate challenge, but not the reference implementation.
