FROM python:3.11-slim

# Установка системных зависимостей (если понадобятся для работы с БД или файлами)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Копируем зависимости и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код
COPY app/ ./app/
COPY migrations/ ./migrations/
COPY seeds/ ./seeds/

# Создаём директорию для загрузок
RUN mkdir -p /app/uploads/tickets

# Переменные окружения по умолчанию
ENV PYTHONUNBUFFERED=1
ENV HOST=0.0.0.0
ENV PORT=8000

# Запуск приложения через Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]