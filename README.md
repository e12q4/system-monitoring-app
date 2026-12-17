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
.\setup.ps1
```

### 5. Запуск backend
```
.\start.ps1
```

#№№ Проверка
Открой в браузере: http://localhost:8000/docs
Должна открыться Swagger-документация. В базе уже есть тестовые данные:
4 пользователя
3 аудитории
12 ПК

#### Быстрый тест
В Swagger найди GET /api/workstations/by-qr/{qr_token}
Введи: qr_room301_pc01
Нажми Execute → должен вернуться JSON с данными ПК
#### Остановка
Backend: Ctrl+C в терминале
База данных: docker compose down
Полная очистка (с удалением данных): docker compose down -v
#### Если что-то пошло не так
Проблема
-Решение
No module named 'greenlet'
-pip install greenlet "sqlalchemy[asyncio]"
relation "users" does not exist
-Запусти .\setup.ps1 заново
Порт 8000 занят
-Останови другой процесс или измени порт в команде запуска
Docker не запускается
-Убедись, что Docker Desktop запущен
