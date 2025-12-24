from kivy.uix.boxlayout import BoxLayout

USERS = {}

class LoginGUI(BoxLayout):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app

    def register(self):
        u = self.ids.username.text
        p = self.ids.password.text
        if u not in USERS:
            USERS[u] = p
            self.ids.status.text = "Registered successfully"
        else:
            self.ids.status.text = "User already exists"

    def login(self):
        u = self.ids.username.text
        p = self.ids.password.text
        if u in USERS and USERS[u] == p:
            self.app.open_chat(u)
        else:
            self.ids.status.text = "Invalid login"
