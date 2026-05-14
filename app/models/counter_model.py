from kivy.event import EventDispatcher
from kivy.properties import NumericProperty


class CounterModel(EventDispatcher):
    value = NumericProperty(0)

    def increment(self, step: int = 1) -> None:
        self.value += step

    def decrement(self, step: int = 1) -> None:
        self.value -= step

    def reset(self) -> None:
        self.value = 0
