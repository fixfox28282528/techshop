# Быстрый старт Telegram бота

Этот документ содержит все необходимые инструкции для запуска Telegram бота викторины.

## 1. Настройка переменных окружения

Создайте файл `.env` в корневой директории проекта:

```env
# Telegram Bot
BOT_TOKEN=123456789:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefgh
ADMIN_CHAT_ID=987654321

# Backend API
API_URL=http://localhost:8000
API_HOST=0.0.0.0
API_PORT=8000
SECRET_KEY=your-secret-key

# Database
DB_USER=techshop_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=techshop_db

# Mini App
MINI_APP_URL=http://localhost:3000

# Environment
ENVIRONMENT=development
DEBUG=true
```

## 2. Запуск Backend

```bash
# Убедиться, что PostgreSQL работает
docker-compose up -d postgres

# Установить зависимости
pip install -r requirements.txt

# Инициализировать БД
python scripts/seed_db.py

# Запустить Backend API
python -m backend.main
```

## 3. Запуск Telegram Bot

```bash
# В отдельном терминале
python bot/main.py
```

## 4. Получение Telegram Bot Token

1. Откройте Telegram
2. Найдите BotFather (@BotFather)
3. Выполните команду `/newbot`
4. Следуйте инструкциям
5. Скопируйте полученный token
6. Вставьте в `.env` как `BOT_TOKEN`

## 5. Получение Admin Chat ID

1. Запустите бота
2. Отправьте в бот первое сообщение
3. В логах бота будет выведен ваш Telegram ID
4. Вставьте этот ID в `.env` как `ADMIN_CHAT_ID`

## 6. Запуск Mini App (опционально)

```bash
cd frontend
python server.py
# Приложение доступно на http://localhost:3000
```

## Команды бота

- `/start` - Главное меню
- `/help` - Справка
- `🛍️ Каталог товаров` - Открыть магазин
- `📦 Мои заказы` - Просмотреть заказы
- `ℹ️ О магазине` - Информация о магазине
- `👨‍💼 Связь с администратором` - Контакты

## Тестирование

### Проверить, что все работает

```bash
# 1. Проверить Backend
curl http://localhost:8000/health

# 2. Проверить API
curl http://localhost:8000/api/v1/products/categories

# 3. Отправить сообщение боту
# Откройте бота в Telegram и сделайте /start
```

## Решение проблем

### "Bot token not set"
- Убедитесь, что `BOT_TOKEN` установлен в `.env`
- Убедитесь, что `.env` находится в корневой директории
- Перезагрузитесь и попробуйте снова

### "Connection refused"
- Убедитесь, что Backend работает на `http://localhost:8000`
- Проверьте, что порты 8000 и 5432 не заняты
- Проверьте firewall

### "Database connection error"
- Убедитесь, что PostgreSQL контейнер запущен
- Проверьте credentials в `.env`
- Проверьте, что порт 5432 открыт

## Архитектура потока данных

```
Telegram User
     ↓
  Telegram Bot (aiogram)
     ↓
Backend API (FastAPI)
     ↓
PostgreSQL Database
     ↓
External Services (Payments, Delivery)
```

## Дополнительные ресурсы

- [aiogram документация](https://docs.aiogram.dev/)
- [FastAPI документация](https://fastapi.tiangolo.com/)
- [SQLAlchemy документация](https://docs.sqlalchemy.org/)
- [Telegram Bot API](https://core.telegram.org/bots/api)

## Следующие шаги

1. Добавьте реальный Telegram Bot Token
2. Разместите бота на сервере (не локально)
3. Добавьте процесс автоматических платежей
4. Настройте уведомления по электронной почте
5. Создайте админ-панель
6. Добавьте аналитику и логирование
