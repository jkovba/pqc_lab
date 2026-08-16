# Instructor solution

## 1. Replace the import

In `app/app.py`, replace:

```python
from vulnerable_crypto import encrypt_message, public_key_pem, sign_message, verify_message
```

with imports from the student's completed `crypto.py`. The reference implementation does not expose an RSA public key, so `/api/crypto-info` should be updated accordingly.

## 2. Reference implementation

`crypto_solution.py` contains a compact working implementation using `ML-KEM-768` and `ML-DSA-65` through `liboqs-python`.

Copy its functions into `app/crypto.py` for the reference solution.

## 3. Important teaching note

The reference code is intentionally compact and is **not production key management**. It generates key material at process start and keeps private material in memory. Students should identify this as a limitation in their migration report.

The lab deliberately uses a KEM to establish a shared secret and AES-256-GCM for bulk encryption. Students should understand that ML-KEM is a key-encapsulation mechanism, not a replacement for AES-GCM as a general-purpose message cipher.

## 4. Signature migration

The baseline uses RSA-PSS/SHA-256. The migration uses ML-DSA-65. Students should explain that both are signature mechanisms, but their security assumptions and key/signature sizes differ.

## 5. Expected test result

After copying the reference implementation into `app/crypto.py`, the migration tests should pass:

```text
4 passed
```

The exact pytest summary may differ if students add additional tests.
