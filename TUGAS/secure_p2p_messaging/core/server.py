import socket
import threading
from core.crypto_handler import CryptoHandler

class PeerServer:
    def __init__(self, callback, port):
        self.callback = callback
        self.crypto = CryptoHandler()
        self.port = port

    def start(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind(("0.0.0.0", self.port))
        server.listen()
        print(f"[PeerServer] Listening on port {self.port}")

        while True:
            conn, _ = server.accept()
            threading.Thread(
                target=self.handle_connection,
                args=(conn,),
                daemon=True
            ).start()

    def handle_connection(self, conn):
        data = conn.recv(2048)
        if data:
            message = self.crypto.decrypt(data)
            self.callback(message)
        conn.close()
