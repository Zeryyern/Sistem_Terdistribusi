import socket
from core.crypto_handler import CryptoHandler

class PeerClient:
    def __init__(self):
        self.crypto = CryptoHandler()

    def send(self, ip, port, message):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((ip, port))
        encrypted = self.crypto.encrypt(message)
        sock.send(encrypted)
        sock.close()
