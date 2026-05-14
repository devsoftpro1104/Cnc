# Kivy MVC Template

Базовый шаблон Kivy-приложения с разделением по архитектуре MVC.

## Структура

```
.
├── app/
│   ├── __init__.py
│   ├── app.py                # Kivy App: загрузка .kv и инициализация контроллера
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── main_controller.py
│   ├── kv/
│   │   └── main.kv           # UI-разметка
│   ├── models/
│   │   ├── __init__.py
│   │   └── counter_model.py  # Бизнес-логика и состояние
│   └── views/
│       ├── __init__.py
│       └── main_view.py      # Виджет — корень UI
├── assets/                   # Ресурсы (картинки, шрифты, звуки)
├── main.py                   # Точка входа
├── requirements.txt
└── .gitignore
```

## Принцип

- **Model** (`counter_model.py`) — хранит состояние через `NumericProperty`,
  предоставляет методы изменения. Не знает ничего про UI.
- **View** (`main_view.py` + `main.kv`) — описывает интерфейс. Эмитит события
  (`on_increment`, `on_decrement`, `on_reset`), но сам решения не принимает.
- **Controller** (`main_controller.py`) — связывает события View с методами
  Model и обновляет View при изменении Model.

## Запуск

```bash
# 1. Виртуальное окружение
python3 -m venv .venv
source .venv/bin/activate

# 2. Зависимости
pip install -r requirements.txt

# 3. Запуск
python main.py
```

## Расширение

Чтобы добавить новый экран/фичу:

1. Создайте модель в `app/models/` (наследник `EventDispatcher` с `Property`).
2. Создайте view в `app/views/` + соответствующий `.kv` в `app/kv/`.
3. Создайте контроллер в `app/controllers/`, который связывает их.
4. Зарегистрируйте экспорт в `__init__.py` соответствующего пакета.
