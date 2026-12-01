import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY_FILE = "secret.key"


def load_or_create_key():

    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as file:
            return file.read()

    key = AESGCM.generate_key(bit_length=256)

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    return key


key = load_or_create_key()
aes = AESGCM(key)


def encrypt_data(data):

    if not data:
        return ""

    nonce = os.urandom(12)

    encrypted = aes.encrypt(
        nonce,
        data.encode(),
        None
    )

    result = nonce + encrypted

    return base64.b64encode(result).decode()


def decrypt_data(encrypted_data):

    if not encrypted_data:
        return ""

    raw = base64.b64decode(encrypted_data)

    nonce = raw[:12]
    ciphertext = raw[12:]

    decrypted = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    return decrypted.decode()