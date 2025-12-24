import threading
from core.client import PeerClient
from core.server import PeerServer

class Peer:
    def __init__(self, on_receive, port):
        self.client = PeerClient()
        self.server = PeerServer(on_receive, port)

    def start(self):
        threading.Thread(target=self.server.start, daemon=True).start()

    def send(self, ip, port, message):
        self.client.send(ip, port, message)
