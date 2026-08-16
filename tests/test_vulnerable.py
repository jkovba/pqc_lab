import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

import vulnerable_crypto


def test_baseline_uses_rsa():
    assert vulnerable_crypto.PRIVATE_KEY.key_size == 2048


def test_baseline_signature_round_trip():
    message = "baseline message"
    sig = vulnerable_crypto.sign_message(message)
    assert vulnerable_crypto.verify_message(message, sig)
    assert not vulnerable_crypto.verify_message(message + "!", sig)
