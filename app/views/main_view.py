from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout


class MainView(BoxLayout):
    counter_text = StringProperty("0")

    __events__ = ("on_increment", "on_decrement", "on_reset")

    def on_increment(self, *_args) -> None:
        pass

    def on_decrement(self, *_args) -> None:
        pass

    def on_reset(self, *_args) -> None:
        pass

    def update_counter(self, value: int) -> None:
        self.counter_text = str(value)
