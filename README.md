# Tasks Mini API

REST API для управления списком задач на базе FastAPI с асинхронной архитектурой.
## Оглавление
- [Особенности](#особенности)
- [Требования](#требования)
- [Установка](#установка)
- [Запуск](#запуск)
- [Тестирование приложения](#тестирование)
- [Code Quality](#code-quality)
- [Структура проекта](#структура-проекта)
- [API Документация](#api-документация)

---

## Особенности

### Архитектура и производительность
- **Асинхронный стек**: Полная поддержка async/await (FastAPI + uvicorn) для обработки тысяч параллельных запросов без блокировок.
- **In-memory хранилище**: Данные хранятся в памяти приложения.
- **Защита от гонок**: Использование asyncio.Lock гарантирует целостность данных при конкурентных записях.

### Качество кода и надежность
- **Валидация входных данных**: Pydantic v2 схемы обеспечивают строгую проверку.
- **Статическая типизация**: Полное покрытие аннотациями типов + проверка через mypy.
- **Авто-форматирование**: black + isort для единообразного стиля кода.
- **Линтинг**: flake8 с настройками под PEP8

### Тесты
- **Полное покрытие тестами**: pytest + httpx.AsyncClient для асинхронных интеграционных тестов.
- **Изоляция тестов**: Каждый тест получает чистый инстанс сервиса через dependency_overrides.
- **Отчёт о покрытии**: Генерация htmlcov/ для визуального анализа.

---

## Требования

| Компонент      | Версия | Зачем                            |
|----------------|--------|----------------------------------|
| Python         | 3.12   | Язык приложения                  |
| Poetry         | 2.0+   | Управление зависимостями         |
| pip            | 23.0+  | Установка пакетов (через Poetry) |

---

## Установка

### 1. Клонировать репозиторий
```bash
git clone https://github.com/MaxKryev/api_list_tasks.git
cd api_list_tasks
```

### 2. Установить зависимости через Poetry
```bash
poetry install
```

### 3. Активировать виртуальное окружение
```bash
poetry shell
```

## Запуск
```bash
poetry run uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Приложение доступно по адресу: http://localhost:8000


## Тестирование
Запустить с подробным выводом и покрытием
```bash
poetry run python -m pytest -v --cov=./ --cov-report=term-missing
```
Сгенерировать HTML-отчёт о покрытии
```bash
poetry run python -m pytest --cov=./ --cov-report=html
```
Открыть HTML-отчёт о покрытии
```bash
start htmlcov/index.html
```

## Code Quality
Отформатировать код (авто-исправление)
```bash
poetry run black .
poetry run isort .
```
Линтинг
```bash
poetry run pflake8 .
```
Проверка типов
```bash
poetry run mypy .
```
## Структура проекта
```plaintext
api_list_tasks/
├── tests/
│   ├── __init__.py           
│   ├── conftest.py           # Фикстуры pytest
│   └── test_tasks.py         # Интеграционные тесты эндпоинтов
├── .gitignore                # Исключения для Git
├── main.py                   # Точка входа: создание FastAPI app + подключение роутеров
├── pyproject.toml            # Зависимости и конфиги Poetry
├── poetry.lock               # Зафиксированные версии пакетов
├── router.py                 # APIRouter с эндпоинтами /tasks
├── schemas.py                # Pydantic-модели (DTO) + валидация
├── service.py                # Бизнес-логика + in-memory хранилище
└── README.md                 # Документация проекта
```

## API Документация

Swagger UI
http://localhost:8000/docs

ReDoc
http://localhost:8000/redoc


### Основные эндпоинты
1. Создать задачу

```bash
POST /tasks
Content-Type: application/json

{
  "title": "Купить молоко",
  "description": "2 литра",
  "status": "new"
}
```
Ответ (201 Created):
```bash
{
  "id": 1,
  "title": "Купить молоко",
  "description": "2 литра",
  "status": "new"
}
```

2. Получить список всех задач

```bash
GET /tasks
```
Ответ (200 OK):
```bash
[
  {
    "id": 1,
    "title": "Купить молоко",
    "description": "2 литра",
    "status": "new"
  }
]
```

3. Получить задачу по ID

```bash
GET /tasks/{task_id}
```
Ответ (200 OK):
```bash
{
  "id": 1,
  "title": "Купить молоко",
  "description": "2 литра",
  "status": "new"
}
```
Ответ (404 Not Found):
```bash
{
  "detail": "Задача с ID 100 не найдена"
}
```
