FROM python:3.11-slim

WORKDIR /app

# Установить зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копировать исходный код
COPY . .

# Создать необходимые директории
RUN mkdir -p uploads/photos

# Запустить приложение
CMD ["python", "-m", "backend.main"]
