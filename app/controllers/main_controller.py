from app.models import CounterModel
from app.views import MainView


class MainController:
    def __init__(self) -> None:
        self.model = CounterModel()
        self.view = MainView()

        self.view.bind(on_increment=self._on_increment)
        self.view.bind(on_decrement=self._on_decrement)
        self.view.bind(on_reset=self._on_reset)

        self.model.bind(value=self._on_model_value)
        self.view.update_counter(self.model.value)

    def _on_increment(self, *_args) -> None:
        self.model.increment()

    def _on_decrement(self, *_args) -> None:
        self.model.decrement()

    def _on_reset(self, *_args) -> None:
        self.model.reset()

    def _on_model_value(self, _instance, value: int) -> None:
        self.view.update_counter(value)
