from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from ui.login_gui import LoginGUI
from ui.chat_gui import ChatGUI

Builder.load_file("ui/layout.kv")

class LoginScreen(Screen):
    pass

class ChatScreen(Screen):
    pass

class P2PApp(App):
    def build(self):
        self.sm = ScreenManager()
        login = LoginScreen(name="login")
        login.add_widget(LoginGUI(self))
        self.sm.add_widget(login)
        return self.sm

    def open_chat(self, username):
        chat = ChatScreen(name="chat")
        chat.add_widget(ChatGUI(username))
        self.sm.add_widget(chat)
        self.sm.current = "chat"

if __name__ == "__main__":
    P2PApp().run()
