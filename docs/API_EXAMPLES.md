# 💡 Примеры использования API

## Базовые примеры

### 1. Создание пользователя

```python
import requests

url = "http://localhost:8000/api/v1/users/"
data = {
    "telegram_id": "123456789",
    "first_name": "Иван",
    "last_name": "Иванов",
    "username": "ivanov"
}

response = requests.post(url, json=data)
user = response.json()
print(f"Пользователь создан: {user['id']}")
```

### 2. Получение товаров

```python
import requests

# Все товары
response = requests.get("http://localhost:8000/api/v1/products/")
products = response.json()

# Товары в категории
response = requests.get("http://localhost:8000/api/v1/products/?category_id=1")
products = response.json()

# Поиск
response = requests.get("http://localhost:8000/api/v1/products/search/iPhone")
search_results = response.json()
```

### 3. Создание заказа

```python
import requests

url = "http://localhost:8000/api/v1/orders/"
data = {
    "user_id": 1,
    "items": [
        {"product_id": 1, "quantity": 2},
        {"product_id": 3, "quantity": 1}
    ],
    "delivery_address": "г. Москва, ул. Сухая, д. 24, кв. 15"
}

response = requests.post(url, json=data)
order = response.json()
print(f"Заказ создан: {order['order_number']}")
```

### 4. Проверка статуса заказа

```python
import requests

url = "http://localhost:8000/api/v1/orders/1"
response = requests.get(url)
order = response.json()

print(f"Статус: {order['status']}")
print(f"Оплата: {order['payment_status']}")
print(f"Сумма: {order['total_amount']} ₽")
```

### 5. Создание платежа

```python
import requests

url = "http://localhost:8000/api/v1/payments/1"
data = {
    "amount": 99999.0,
    "payment_method": "card",
    "receipt_url": "https://example.com/receipt.png"
}

response = requests.post(url, json=data)
payment = response.json()
print(f"Платеж создан: {payment['id']}")
```

### 6. Подтверждение платежа (администратор)

```python
import requests

url = "http://localhost:8000/api/v1/payments/1/confirm"
data = {
    "confirmed": True,
    "notes": "Платеж проверен и подтвержден"
}

response = requests.put(url, json=data)
payment = response.json()
print(f"Платеж подтвержден: {payment['status']}")
```

### 7. Загрузка фото упакованного товара

```python
import requests

url = "http://localhost:8000/api/v1/admin/packed-photo/1"
files = {'file': open('packed_box.jpg', 'rb')}

response = requests.post(url, files=files)
photo = response.json()
print(f"Фото загружено: {photo['photo_url']}")
```

## Примеры на Python с aiogram

### Получение заказов пользователя в боте

```python
from bot.api_client import api_client
from aiogram import types

@router.message(F.text == "📦 Мои заказы")
async def my_orders(message: types.Message):
    user = await api_client.get_user(str(message.from_user.id))
    orders = await api_client.get_user_orders(user['id'])
    
    if not orders:
        await message.answer("у вас нет заказов")
    else:
        text = "Ваши заказы:\n"
        for order in orders:
            text += f"• {order['order_number']} - {order['status']}\n"
        await message.answer(text)
```

### Отправка фото упакованного товара

```python
from aiogram import types
from bot.api_client import api_client

async def send_order_photo_to_user(order_id: int, user_telegram_id: str):
    try:
        # Получить фото из API
        photo = await api_client.get_packed_photo(order_id)
        
        # Отправить пользователю
        await bot.send_message(
            chat_id=user_telegram_id,
            text="✅ Ваш заказ упакован! Смотрите фото упакованного товара:"
        )
        
        await bot.send_photo(
            chat_id=user_telegram_id,
            photo=photo['photo_url']
        )
    except Exception as e:
        print(f"Ошибка: {e}")
```

## Примеры curl

### Получить все категории

```bash
curl http://localhost:8000/api/v1/products/categories
```

### Получить товары с фильтром

```bash
curl "http://localhost:8000/api/v1/products/?category_id=1&limit=10"
```

### Создать заказ

```bash
curl -X POST http://localhost:8000/api/v1/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "items": [{"product_id": 1, "quantity": 1}],
    "delivery_address": "г. Москва"
  }'
```

### Получить заказы пользователя

```bash
curl http://localhost:8000/api/v1/orders/user/1
```

### Получить платеж

```bash
curl http://localhost:8000/api/v1/payments/1
```

### Подтвердить оплату

```bash
curl -X PUT http://localhost:8000/api/v1/payments/1/confirm \
  -H "Content-Type: application/json" \
  -d '{"confirmed": true, "notes": "ОК"}'
```

### Загрузить фото

```bash
curl -X POST http://localhost:8000/api/v1/admin/packed-photo/1 \
  -F "file=@/path/to/photo.jpg"
```

## JavaScript примеры

### Получить товары из Mini App

```javascript
// Использует API класс из frontend/js/api.js
async function loadProducts() {
    try {
        const products = await api.getProducts();
        console.log('Товары:', products);
    } catch (error) {
        console.error('Ошибка:', error);
    }
}
```

### Создать заказ

```javascript
async function createOrder(userId, items, address) {
    try {
        const order = await api.createOrder(userId, items, address);
        console.log('Заказ создан:', order.order_number);
    } catch (error) {
        console.error('Ошибка:', error);
    }
}
```

## Automation примеры

### Скрипт для отправки уведомлений

```python
import asyncio
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models import Order, OrderStatus
from bot.api_client import api_client
from aiogram import Bot

bot = Bot(token="YOUR_BOT_TOKEN")

async def send_pending_notifications():
    db = SessionLocal()
    
    # Найти заказы со статусом "на проверке"
    pending_orders = db.query(Order).filter(
        Order.status == OrderStatus.PAYMENT_PENDING
    ).all()
    
    for order in pending_orders:
        user = order.user
        await bot.send_message(
            chat_id=user.telegram_id,
            text=f"🔔 Статус заказа {order.order_number}: {order.status}"
        )
    
    db.close()

# Запустить
asyncio.run(send_pending_notifications())
```

## Тестирование

### Юнит тесты API

```python
import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database import SessionLocal

client = TestClient(app)

def test_create_user():
    response = client.post("/api/v1/users/", json={
        "telegram_id": "123",
        "first_name": "Test"
    })
    assert response.status_code == 200
    assert response.json()["telegram_id"] == "123"

def test_get_products():
    response = client.get("/api/v1/products/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
```

Запуск тестов:
```bash
pytest tests/ -v
```
