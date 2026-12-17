##  Технологический стек
- **Язык**: Python 3.11+
- **Фреймворк**: FastAPI + Uvicorn (асинхронный)
- **База данных**: PostgreSQL 16 + SQLAlchemy (Async) + Alembic/чистые SQL миграции
- **Валидация**: Pydantic v2
- **Контейнеризация**: Docker, Docker Compose

##  Структура проекта
```text
├── app/
│   ├── main.py               # Точка входа, регистрация роутеров
│   ├── config.py             # Настройки из .env
│   ├── database.py           # Асинхронное подключение к БД
│   ├── models/               # SQLAlchemy модели (схема БД)
│   ├── schemas/              # Pydantic схемы для валидации JSON
│   ├── routers/              # API эндпоинты (auth, rooms, tickets)
│   └── middleware/           # Проверка X-Internal-Api-Key
├── migrations/               # SQL-скрипты создания таблиц
├── seeds/                    # SQL-скрипты тестовых данных
├── uploads/                  # Директория для загруженных фото/видео
├── Dockerfile                # Образ для деплоя на сервер
└── docker-compose.yml        # Локальный запуск БД + сервиса
```

## начало
```
git clone <этот репозиторий>
cd academy-support-db
python -m venv venv
source venv/bin/activate  # Linux
venv\Scripts\activate  # Windows
pip install -r requirements.txt

cp .env.example .env

docker compose up -d db

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
