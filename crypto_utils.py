import os, hashlib, base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# ======================
# RSA 2048
# ======================
def generate_rsa_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    return private_key, private_key.public_key()

def rsa_encrypt(data, public_key):
    return public_key.encrypt(
        data,
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

def rsa_decrypt(data, private_key):
    return private_key.decrypt(
        data,
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

# ======================
# AES-256 CBC / GCM
# ======================
def aes_encrypt(data, mode="CBC"):
    key = os.urandom(32)   # AES-256
    iv = os.urandom(16)

    cipher = Cipher(
        algorithms.AES(key),
        modes.GCM(iv) if mode == "GCM" else modes.CBC(iv)
    )

    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data) + encryptor.finalize()

    return key, iv, ciphertext

def aes_decrypt(ciphertext, key, iv, mode="CBC"):
    cipher = Cipher(
        algorithms.AES(key),
        modes.GCM(iv) if mode == "GCM" else modes.CBC(iv)
    )

    decryptor = cipher.decryptor()
    return decryptor.update(ciphertext) + decryptor.finalize()

# ======================
# HASH SHA-256
# ======================
def sha256(data):
    return hashlib.sha256(data).hexdigest()
