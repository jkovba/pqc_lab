"""Reference solution for the student crypto.py exercise."""

import base64
import os

import oqs
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEM_NAME = "ML-KEM-768"
SIG_NAME = "ML-DSA-65"

# For a teaching lab, ephemeral key material is generated when the module is
# imported. A production system would need a real key-management design.
KEM = oqs.KeyEncapsulation(KEM_NAME)
KEM_PUBLIC_KEY = KEM.generate_keypair()
SIG = oqs.Signature(SIG_NAME)
SIG_PUBLIC_KEY = SIG.generate_keypair()


def encrypt_message(message: str) -> dict:
    ciphertext, shared_secret = KEM.encap_secret(KEM_PUBLIC_KEY)
    aes_key = shared_secret[:32]
    nonce = os.urandom(12)
    encrypted = AESGCM(aes_key).encrypt(nonce, message.encode(), None)
    return {
        "algorithm": "ML-KEM-768 + AES-256-GCM",
        "kem_ciphertext": base64.b64encode(ciphertext).decode(),
        "nonce": base64.b64encode(nonce).decode(),
        "ciphertext": base64.b64encode(encrypted).decode(),
    }


def decrypt_message(payload: dict) -> str:
    shared_secret = KEM.decap_secret(base64.b64decode(payload["kem_ciphertext"]))
    aes_key = shared_secret[:32]
    plaintext = AESGCM(aes_key).decrypt(
        base64.b64decode(payload["nonce"]),
        base64.b64decode(payload["ciphertext"]),
        None,
    )
    return plaintext.decode()


def sign_message(message: str) -> str:
    signature = SIG.sign(message.encode())
    return base64.b64encode(signature).decode()


def verify_message(message: str, signature_b64: str) -> bool:
    try:
        return SIG.verify(message.encode(), base64.b64decode(signature_b64), SIG_PUBLIC_KEY)
    except Exception:
        return False
