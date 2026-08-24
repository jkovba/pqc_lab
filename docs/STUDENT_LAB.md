# Student Lab: Quantum-Safe the Application

## Before You Begin

Complete the steps in GETTING_STARTED.md first. Once the application is running, return here and completes parts 1-5 in order. 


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
2. Open 'http://127.0.0.1:5000/' in your web browser. This is the application's main page.
3. Use the "Show Crypto Info" function in the application to begin identifying the cryptography currently in use.
4. Open and examine `app/vulnerable_crypto.py` to see how the application implements its cryptographic operations.
5. As you review the application and source code, identify the cryptographic algorithms and mechanisms being used and determine what role each one plays.
6. Classify each primitive according to its role: as encryption, key establishment, authentication, signature, hashing, or symmetric encryption.
7. Use your obsesrvations to answer the Questions below.

### Questions

- What public-key algorithm is vulnerable to quantum attack?
- What key size is used?
- What cryptographic operations in the application use this public-key algorithm?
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


## Part 4 - Connect and Test your PQC Implementation

1. Update app/app.py so it imports and uses the functions from app/crypto.py instead of app/vulnerable_crypto.py. 
2. Update the Crypto Info endpoint in app/app.py  so that it reports the algorithms now used by the application, including ML-KEM-768, ML-DSA-65, and AES-256-GCM, rather than the original RSA-based implementation.
3. Save your changes.
4. Rebuild and restart the application:
- Windows: START-LAB.bat
- macOS/Linux: start-lab.sh
5. Refresh http://127.0.0.1:5000/  and use Show Crypto Info to confirm the application is using the PQC implementation.
6. Run the tests:
- Windows: RUN-TESTS.bat
- macOS/Linux: run-tests.sh
7. Review the test results. Your migration should pass the supplied PQC tests. If they do not pass, make any necessary corrections, then rebuild and restart the application again (step 4) before testing again.

8. Once you have passed the supplied PQC tests, add at least three additional tests of your own. At least one should test tampering or invalid authentication. Run the test suite again and confirm that all tests pass.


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
