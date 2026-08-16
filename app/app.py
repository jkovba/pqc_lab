from flask import Flask, jsonify, render_template, request

# The baseline intentionally imports vulnerable_crypto. Students should change
# this import to crypto after completing the migration.
from vulnerable_crypto import encrypt_message, public_key_pem, sign_message, verify_message

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/crypto-info")
def crypto_info():
    return jsonify({
        "status": "baseline",
        "public_key": public_key_pem(),
        "message": "Inspect the source and identify the public-key cryptography.",
    })


@app.post("/api/encrypt")
def encrypt():
    body = request.get_json(force=True)
    return jsonify(encrypt_message(body["message"]))


@app.post("/api/sign")
def sign():
    body = request.get_json(force=True)
    message = body["message"]
    return jsonify({"signature": sign_message(message)})


@app.post("/api/verify")
def verify():
    body = request.get_json(force=True)
    return jsonify({"valid": verify_message(body["message"], body["signature"])})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
