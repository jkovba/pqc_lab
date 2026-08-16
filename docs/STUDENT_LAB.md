# Student Lab: Quantum-Safe the Application

## Scenario

You are a security engineer supporting a Python web application. A security review has found that the application relies on RSA-2048 for public-key cryptography.

Your organization is preparing for the transition to post-quantum cryptography (PQC).

Your mission is to identify the vulnerable cryptography, explain the quantum threat, and migrate the application to standardized PQC primitives.

## Rules

- Work only on the supplied local application.
- Do not expose the vulnerable service to the public Internet.
- Do not copy the instructor solution into your submission.
- Use the official documentation for the libraries and standards.

## Part 1 — Reconnaissance

1. Start the application.
2. Visit `/`.
3. Use the "Show Crypto Info" function.
4. Inspect `app/vulnerable_crypto.py`.
5. Identify every cryptographic primitive you find.
6. Classify each primitive as encryption, key establishment, authentication, signature, hashing, or symmetric encryption.

### Questions

- What public-key algorithm is vulnerable?
- What key size is used?
- Where is it used?
- Which quantum algorithm threatens it?
- What mathematical problem is the quantum attack exploiting?

## Part 2 — Understand the migration

Read the NIST FIPS 203 and FIPS 204 summaries in the references file.

Explain, in your own words:

- What is a KEM?
- What does ML-KEM establish?
- Why do we still use AES-GCM after ML-KEM?
- What does ML-DSA provide?
- Why is ML-DSA a replacement for the signature function rather than the encryption function?

## Part 3 — Migrate the application

Implement `app/crypto.py` so that:

- ML-KEM-768 replaces RSA-OAEP for public-key key establishment.
- AES-256-GCM remains the bulk encryption mechanism.
- ML-DSA-65 replaces RSA-PSS for digital signatures.

Use the `oqs.KeyEncapsulation` and `oqs.Signature` APIs.

## Part 4 — Test

Run:

```bash
pytest -q
```

Your migration should pass the supplied PQC tests.

Add at least three additional tests of your own. At least one should test tampering or invalid authentication.

## Part 5 — Engineering analysis

Submit a 1–2 page migration assessment addressing:

1. What changed?
2. Why does the new design address the quantum threat to RSA?
3. What security assumptions changed?
4. What happens if an attacker modifies the ciphertext?
5. What happens if an attacker modifies the signed message?
6. What key-management limitations exist in the lab implementation?
7. What would need to change before this could be deployed in production?
8. Would you recommend a hybrid classical/PQC deployment during migration? Why or why not?

## Optional challenge

Complete the certificate challenge in `certificate_challenge/`.
