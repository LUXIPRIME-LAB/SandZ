from kivy.app import App
from kivy.uix.label import Label

class SandZ(App):
    def build(self):
        return Label(
            text="SandZ",
            font_size=40
        )

SandZ().run()
