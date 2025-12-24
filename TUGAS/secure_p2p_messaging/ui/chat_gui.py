from kivy.uix.boxlayout import BoxLayout
from core.peer import Peer
from kivy.clock import Clock
import random

class ChatGUI(BoxLayout):
    def __init__(self, username, **kwargs):
        super().__init__(**kwargs)
        self.username = username
        self.port = random.randint(5000, 6000)

        self.peer = Peer(self.receive_message, self.port)
        self.peer.start()

        self.ids.chat_log.text = f"Listening on port {self.port}\n"

    def send_message(self):
        ip = self.ids.peer_ip.text
        port = int(self.ids.peer_port.text)
        msg = self.ids.message_input.text

        if ip and msg:
            full_msg = f"{self.username}: {msg}"
            self.peer.send(ip, port, full_msg)
            self.ids.chat_log.text += f"You: {msg}\n"
            self.ids.message_input.text = ""

    def receive_message(self, message):
        Clock.schedule_once(lambda dt: self.display_message(message))

    def display_message(self, message):
        self.ids.chat_log.text += f"{message}\n"
