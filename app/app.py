from pathlib import Path

from kivy.app import App
from kivy.lang import Builder

from app.controllers import MainController

KV_DIR = Path(__file__).resolve().parent / "kv"


class KivyMVCApp(App):
    title = "Kivy MVC Template"

    def build(self):
        for kv_file in sorted(KV_DIR.glob("*.kv")):
            Builder.load_file(str(kv_file))
        self.controller = MainController()
        return self.controller.view
