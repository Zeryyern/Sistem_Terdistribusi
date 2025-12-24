from cryptography.fernet import Fernet

# VALID Fernet key (generated once)
SHARED_KEY = b'R1J4bXh0c0VxN3R5Z2Z3R0VnM2F1XzFhQk9qT2p2YzE='

class CryptoHandler:
    def __init__(self):
        self.cipher = Fernet(SHARED_KEY)

    def encrypt(self, message: str) -> bytes:
        return self.cipher.encrypt(message.encode())

    def decrypt(self, encrypted: bytes) -> str:
        return self.cipher.decrypt(encrypted).decode()
