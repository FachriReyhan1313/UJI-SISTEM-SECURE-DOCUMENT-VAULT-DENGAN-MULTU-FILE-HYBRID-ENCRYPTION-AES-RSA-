from flask import Flask, request, jsonify
from pymongo import MongoClient
import os, uuid, base64, datetime

from crypto_utils import *

app = Flask(__name__)

# ======================
# CONFIG
# ======================
STORAGE_PATH = "vault_storage/encrypted"

os.makedirs(STORAGE_PATH, exist_ok=True)

# MongoDB
mongo = MongoClient("mongodb://localhost:27017/")
db = mongo["secure_vault"]
files_col = db["files"]

# RSA key disimpan server
PRIVATE_KEY, PUBLIC_KEY = generate_rsa_keys()

# ======================
# 5. POST /keys/generate
# ======================
@app.route("/keys/generate", methods=["POST"])
def keys_generate():
    return jsonify({
        "message": "RSA key pair generated (server-side)"
    })

# ======================
# 6. POST /encrypt-hybrid
# ======================
@app.route("/encrypt-hybrid", methods=["POST"])
def encrypt_hybrid():
    plaintext = request.json["plaintext"].encode()
    mode = request.json.get("mode", "CBC")

    aes_key, iv, cipher = aes_encrypt(plaintext, mode)
    enc_key = rsa_encrypt(aes_key, PUBLIC_KEY)

    return jsonify({
        "ciphertext": base64.b64encode(cipher).decode(),
        "encrypted_aes_key": base64.b64encode(enc_key).decode(),
        "iv": base64.b64encode(iv).decode(),
        "mode": mode
    })

# ======================
# 7. POST /decrypt-hybrid
# ======================
@app.route("/decrypt-hybrid", methods=["POST"])
def decrypt_hybrid():
    cipher = base64.b64decode(request.json["ciphertext"])
    enc_key = base64.b64decode(request.json["encrypted_aes_key"])
    iv = base64.b64decode(request.json["iv"])
    mode = request.json.get("mode", "CBC")

    aes_key = rsa_decrypt(enc_key, PRIVATE_KEY)
    plaintext = aes_decrypt(cipher, aes_key, iv, mode)

    return jsonify({
        "plaintext": plaintext.decode()
    })

# ======================
# 1. POST /vault/upload (multi-file)
# ======================
@app.route("/vault/upload", methods=["POST"])
def vault_upload():
    files = request.files.getlist("files")
    mode = request.form.get("mode", "CBC")

    result = []

    for f in files:
        raw = f.read()

        aes_key, iv, cipher = aes_encrypt(raw, mode)
        enc_key = rsa_encrypt(aes_key, PUBLIC_KEY)

        file_id = str(uuid.uuid4())
        file_path = f"{STORAGE_PATH}/{file_id}.bin"

        with open(file_path, "wb") as out:
            out.write(cipher)

        metadata = {
            "file_id": file_id,
            "filename": f.filename,
            "size": len(raw),
            "hash": sha256(raw),
            "aes_mode": mode,
            "encrypted_aes_key": base64.b64encode(enc_key).decode(),
            "iv": base64.b64encode(iv).decode(),
            "timestamp": datetime.datetime.utcnow()
        }

        files_col.insert_one(metadata)

        # FIX 2: hilangkan ObjectId agar JSON valid
        metadata.pop("_id", None)

        result.append(metadata)

    return jsonify(result)

# ======================
# 8. GET /vault/list
# ======================
@app.route("/vault/list")
def vault_list():
    data = []
    for doc in files_col.find({}, {"_id": 0}):
        data.append(doc)
    return jsonify(data)

# ======================
# 2. GET /vault/download/:id
# ======================
@app.route("/vault/download/<file_id>")
def vault_download(file_id):
    path = f"{STORAGE_PATH}/{file_id}.bin"

    # FIX 3: cegah FileNotFoundError
    if not os.path.exists(path):
        return jsonify({
            "error": "File not found in vault storage",
            "file_id": file_id
        }), 404

    with open(path, "rb") as f:
        return f.read()

# ======================
# 3. POST /vault/download-batch
# ======================
@app.route("/vault/download-batch", methods=["POST"])
def vault_download_batch():
    ids = request.json["ids"]
    output = {}

    for fid in ids:
        path = f"{STORAGE_PATH}/{fid}.bin"

        if os.path.exists(path):
            with open(path, "rb") as f:
                output[fid] = base64.b64encode(f.read()).decode()

    return jsonify(output)

# ======================
# 4. DELETE /vault/delete/:id
# ======================
@app.route("/vault/delete/<file_id>", methods=["DELETE"])
def vault_delete(file_id):
    path = f"{STORAGE_PATH}/{file_id}.bin"

    if os.path.exists(path):
        with open(path, "wb") as f:
            f.write(os.urandom(1024))  # pseudo secure wipe
        os.remove(path)

    files_col.delete_one({"file_id": file_id})

    return jsonify({"status": "deleted"})

# ======================
# RUN APP
# ======================
if __name__ == "__main__":
    app.run(debug=True)
