# 🛍️ Tech Shop - Telegram Bot Интернет-магазина

Полнофункциональное решение для интернет-магазина техники с Telegram ботом, Mini App каталогом и FastAPI бэкенд-сервером.

## ✨ Возможности

### Для пользователей:
- ✅ Просмотр каталога товаров через Telegram Mini App
- ✅ Поиск товаров по категориям и названиям
- ✅ Добавление товаров в корзину
- ✅ Оформление заказа прямо в Telegram
- ✅ Отслеживание статуса заказа
- ✅ Получение уведомлений о подтверждении оплаты
- ✅ Получение фото упакованного товара

### Для администратора:
- 🔧 Управление каталогом товаров
- 📦 Просмотр новых заказов
- 💰 Проверка и подтверждение оплаты
- 📸 Загрузка фото упакованного товара
- 📊 Отслеживание статусов заказов
- 🔔 Отправка уведомлений пользователям

## 🏗️ Архитектура

```
Tech Shop
├── Backend API (FastAPI + PostgreSQL)
├── Telegram Bot (aiogram 3.x)
├── Mini App Frontend (HTML/CSS/JS)
└── Admin Panel (в разработке)
```

## 📋 Требования

- Python 3.11+
- Docker & Docker Compose
- PostgreSQL 16+
- Telegram Bot Token

## 🚀 Быстрый старт

### 1. Клонирование и подготовка

```bash
# Создать .env файл
cp .env.example .env

# Отредактировать .env файл
nano .env  # или используйте свой редактор
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Запуск с Docker

```bash
# Запустить PostgreSQL и Backend
docker-compose up -d

# Инициализировать БД
bash scripts/init_db.sh
```

### 4. Запуск компонентов

#### Backend API
```bash
python -m backend.main
# Доступен на http://localhost:8000
# Docs: http://localhost:8000/docs
```

#### Telegram Bot
```bash
python bot/main.py
```

#### Mini App Frontend
```bash
# Простой HTTP сервер
cd frontend
python -m http.server 3000
```

## 📁 Структура проекта

```
.
├── backend/              # FastAPI приложение
│   ├── models.py        # SQLAlchemy модели БД
│   ├── schemas.py       # Pydantic схемы
│   ├── database.py      # Конфигурация БД
│   ├── config.py        # Конфигурация приложения
│   ├── main.py          # API приложение
│   └── routes/          # API роуты
│       ├── products.py
│       ├── orders.py
│       ├── users.py
│       └── admin.py
├── bot/                 # aiogram Telegram бот
│   ├── main.py         # Точка входа бота
│   ├── handlers.py     # Обработчики сообщений
│   ├── keyboards.py    # Клавиатуры
│   └── api_client.py   # Client для Backend API
├── frontend/            # Mini App (HTML/CSS/JS)
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── app.js
│       ├── api.js
│       ├── cart.js
│       └── telegram-app.js
├── scripts/             # Вспомогательные скрипты
│   ├── init_db.sh      # Инициализация БД
│   └── start.sh        # Запуск всего проекта
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 🗄️ Модели БД

### User
- telegram_id (уникальный ID пользователя в Telegram)
- Личные данные (имя, фамилия, username)
- Контактные данные (телефон, адрес)
- Роли (обычный пользователь или администратор)

### Product
- name, description
- category_id
- price, stock
- brand, warranty_months
- image_url

### Category
- name, description
- image_url

### Order
- order_number (уникальный)
- user_id
- status (NEW, WAITING_PAYMENT, PAYMENT_CONFIRMED, SHIPPED и т.д.)
- payment_status (PENDING, UNDER_REVIEW, CONFIRMED, REJECTED)
- items (OrderItem)
- total_amount, delivery_cost

### Payment
- order_id
- amount, payment_method
- status, receipt_url
- confirmed_by_admin, confirmed_at

### PackedPhoto
- order_id
- photo_url
- uploaded_by_admin

## 🔄 Процесс оформления заказа

### 1. Создание заказа
- Пользователь выбирает товары в Mini App
- Клиент создает заказ через API
- Сервер создает заказ с статусом "WAITING_PAYMENT"

### 2. Оплата
- Пользователь оплачивает заказ
- Нажимает "Я оплатил"
- Статус меняется на "PAYMENT_PENDING"

### 3. Подтверждение оплаты (администратор)
- Администратор проверяет оплату
- Подтверждает платеж
- Статус становится "PAYMENT_CONFIRMED"
- Пользователь получает уведомление

### 4. Упаковка и фото
- Администратор упаковывает товар
- Загружает фото упакованного товара
- Бот отправляет пользователю фото
- Статус становится "PACKED"

### 5. Отправка
- Заказ передается на отправку
- Статус "SHIPPED"
- Отслеживание заказа

## 📡 API Endpoints

### Products
- `GET /api/v1/products/categories` - Получить категории
- `GET /api/v1/products/` - Получить товары
- `GET /api/v1/products/{id}` - Получить товар
- `GET /api/v1/products/search/{query}` - Поиск

### Orders
- `POST /api/v1/orders/` - Создать заказ
- `GET /api/v1/orders/user/{user_id}` - Заказы пользователя
- `GET /api/v1/orders/{order_id}` - Детали заказа

### Payments
- `POST /api/v1/payments/{order_id}` - Создать платеж
- `GET /api/v1/payments/{order_id}` - Получить платеж
- `PUT /api/v1/payments/{payment_id}/confirm` - Подтвердить платеж

### Admin
- `POST /api/v1/admin/packed-photo/{order_id}` - Загрузить фото
- `GET /api/v1/admin/packed-photo/{order_id}` - Получить фото

## 🔐 Безопасность

- ✅ Проверка прав доступа (только администратор может подтверждать оплату)
- ✅ Валидация входных данных (Pydantic)
- ✅ CORS настройки
- ✅ Безопасное сохранение паролей (хеширование)
- ✅ Логирование всех действий администратора

## 🧪 Тестирование

### Тестирование API
```bash
# Получить категории
curl http://localhost:8000/api/v1/products/categories

# Получить товары
curl http://localhost:8000/api/v1/products/

# Swagger UI
# Откройте: http://localhost:8000/docs
```

### Тестирование бота
1. Найдите бота в Telegram
2. Нажмите /start
3. Тестируйте функционал

## 📝 .env переменные

```env
# API
API_HOST=0.0.0.0
API_PORT=8000
SECRET_KEY=your-secret-key-here

# Database
DB_USER=techshop_user
DB_PASSWORD=secure_password_here
DB_HOST=localhost
DB_PORT=5432
DB_NAME=techshop_db

# Bot
BOT_TOKEN=your_telegram_bot_token_here
ADMIN_CHAT_ID=your_admin_chat_id_here

# Mini App
MINI_APP_URL=http://localhost:3000
```

## 🐛 Логирование

Логи сохраняются в:
- `bot.log` - Логи Telegram бота
- `backend.log` - Логи API сервера (в разработке)

## 📚 Документация API

Swagger UI: `http://localhost:8000/docs`
ReDoc: `http://localhost:8000/redoc`

## 🤝 Типичные проценты

### "Ошибка подключения к БД"
- Убедитесь, что Docker контейнер PostgreSQL запущен
- Проверьте credentials в .env файле
- Подождите, пока БД инициализируется

### "Бот не отвечает"
- Проверьте BOT_TOKEN в .env файле
- Убедитесь, что бот запущен
- Посмотрите логи в bot.log

### CORS ошибки
- Mini App должен быть на том же домене или иметь правильные CORS настройки
- проверьте API_URL в frontend/js/api.js

## 🚀 Деплой на продакшен

### Рекомендации:
1. Использовать переменные окружения для sensitive данных
2. Настроить HTTPS
3. Использовать Nginx как reverse proxy
4. Настроить логирование и мониторинг
5. Использовать Gunicorn вместо встроенного сервера
6. Настроить резервные копии БД

## 📞 Поддержка

Для вопросов и багов создавайте issues в репозитории.

## 📄 Лицензия

MIT License - используется свободно в личных и коммерческих целях.

---

**Создано с ❤️ для Tech Shop**
