##  полноценный бекенд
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
├── setup.ps1                # для быстрого старта
├── start.ps1                # для быстрого старта
└── docker-compose.yml        # Локальный запуск БД + сервиса
```
- **Язык**: Python 3.11+
- **Фреймворк**: FastAPI + Uvicorn (асинхронный)
- **База данных**: PostgreSQL 16 + SQLAlchemy (Async) + Alembic/чистые SQL миграции
- **Валидация**: Pydantic v2
- **Контейнеризация**: Docker, Docker Compose
  
### 1. Клонирование
```
git clone -b feature/backend-api https://github.com/e12q4/system-monitoring-app.git
cd academy-support-backend
```
### 2. Создание окружения и установка зависимостей
```
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Копирование .env
```
Copy-Item .env.example .env
```

### 4. Запуск БД и применение миграций
```
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

### 5. Запуск backend
```
powershell -ExecutionPolicy Bypass -File .\start.ps1
```

### Проверка 

Открой в браузере: http://localhost:8000/docs <br>
Должна открыться Swagger-документация. В базе уже есть тестовые данные: <br>
4 пользователя <br>
3 аудитории <br>
12 ПК <br>


#### Быстрый тест

В Swagger найди GET /api/workstations/by-qr/{qr_token} <br>
Введи: qr_room301_pc01 <br>
Нажми Execute → должен вернуться JSON с данными ПК <br>


#### Остановка

Backend: Ctrl+C в терминале<br>
База данных: docker compose down<br>
Полная очистка (с удалением данных): docker compose down -v<br>

#### Если что-то пошло не так
Проблема<br>
-Решение<br>
No module named 'greenlet'<br>
-pip install greenlet "sqlalchemy[asyncio]"<br>
relation "users" does not exist<br>
-Запусти .\setup.ps1 заново<br>
Порт 8000 занят<br>
-Останови другой процесс или измени порт в команде запуска<br>
Docker не запускается<br>
-Убедись, что Docker Desktop запущен<br>.env<br>
POSTGRES_USER=academy<br>
POSTGRES_PASSWORD=secret<br>
POSTGRES_DB=academy_support<br>
POSTGRES_HOST=localhost<br>
POSTGRES_PORT=5432<br>
INTERNAL_API_KEY=your-secret-key-change-in-production<br>
BASE_URL=http://localhost:8000<br>
