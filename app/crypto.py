"""STUDENT WORK AREA.

Goal: replace the RSA public-key operations with:
  * ML-KEM-768 for key establishment
  * ML-DSA-65 for digital signatures

Keep AES-256-GCM for bulk message encryption.

The automated migration tests intentionally fail until this module is
implemented.
"""

import base64
import json

# TODO: import oqs and the required standard-library/cryptography helpers.


def encrypt_message(message: str) -> dict:
    """Use ML-KEM-768 to establish a shared secret, then AES-GCM to encrypt."""
    raise NotImplementedError("Student exercise: implement ML-KEM-768 encryption")


def decrypt_message(payload: dict) -> str:
    """Decapsulate the ML-KEM ciphertext and decrypt the AES-GCM payload."""
    raise NotImplementedError("Student exercise: implement ML-KEM-768 decryption")


def sign_message(message: str) -> str:
    """Create an ML-DSA-65 signature."""
    raise NotImplementedError("Student exercise: implement ML-DSA-65 signing")


def verify_message(message: str, signature_b64: str) -> bool:
    """Verify an ML-DSA-65 signature."""
    raise NotImplementedError("Student exercise: implement ML-DSA-65 verification")
