import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

import crypto


def test_ml_kem_round_trip():
    payload = crypto.encrypt_message("hello from the quantum-safe lab")
    assert payload["algorithm"] == "ML-KEM-768 + AES-256-GCM"
    assert crypto.decrypt_message(payload) == "hello from the quantum-safe lab"


def test_ml_dsa_signature_round_trip():
    message = "authenticate this message"
    sig = crypto.sign_message(message)
    assert crypto.verify_message(message, sig)
    assert not crypto.verify_message(message + "!", sig)
