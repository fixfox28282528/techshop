# 📖 Документация Tech Shop

Полная документация интернет-магазина на Telegram.

## 📑 Структура документации

### Для пользователей:
- [Быстрый старт](QUICKSTART.md) - Как запустить проект
- [FAQ](FAQ.md) - Часто задаваемые вопросы

### Для разработчиков:
- [API Examples](API_EXAMPLES.md) - Примеры использования API
- [Deployment](DEPLOYMENT.md) - Развертывание на разные платформы

### Для администраторов:
- [Admin Guide](ADMIN_GUIDE.md) - Управление магазином
- [Процесс заказа](ORDER_FLOW.md) - Описание процесса (в файле ниже)

## 🚀 Сравнение компонентов

| Компонент | Технология | Назначение |
|-----------|-----------|-----------|
| Backend API | FastAPI + PostgreSQL | Логика магазина, хранение данных |
| Bot | aiogram 3.x | Интерфейс в Telegram |
| Frontend | HTML/CSS/JS | Web версия каталога (Mini App) |
| DB | PostgreSQL | Хранилище данных |

## 📊 Статусы заказов

```
Новый заказ
    ↓
Ожидает оплаты (User должен оплатить)
    ↓
Оплата на проверке (Admin проверяет)
    ↓
Оплата подтверждена (Admin подтвердил)
    ↓
Упаковывается (Admin упаковывает)
    ↓
Фото загружено (Admin загружает фото)
    ↓
Готов к отправке
    ↓
Отправлен (Delivery)
    ↓
Завершён
```

Или → Отменён (в любой момент)

## 🔌 API Endpoints Карта

```
/api/v1/
├── products/
│   ├── GET /categories
│   ├── GET / (с фильтром category_id)
│   ├── GET /{id}
│   ├── POST / (admin)
│   ├── PUT /{id} (admin)
│   └── GET /search/{query}
├── orders/
│   ├── POST / (создать)
│   ├── GET /user/{user_id}
│   ├── GET /{id}
│   └── PUT /{id}/status (admin)
├── payments/
│   ├── POST /{order_id} (создать)
│   ├── GET /{order_id}
│   └── PUT /{payment_id}/confirm (admin)
├── users/
│   ├── POST / (создать)
│   ├── GET /{telegram_id}
│   └── PUT /{telegram_id} (обновить)
├── admin/
│   ├── POST /packed-photo/{order_id} (загрузить)
│   └── GET /packed-photo/{order_id} (получить)
└── notifications/
    ├── POST /order-status-changed/{order_id}
    ├── POST /payment-confirmed/{order_id}
    └── POST /packed-photo-uploaded/{order_id}
```

## 📁 Файловая структура проекта

```
.
├── backend/                    # Backend код
│   ├── models.py              # SQLAlchemy модели
│   ├── schemas.py             # Pydantic валидация
│   ├── database.py            # DB конфиг
│   ├── config.py              # App конфиг
│   ├── main.py                # Entry point
│   └── routes/                # API endpoints
│       ├── products.py
│       ├── orders.py
│       ├── users.py
│       ├── admin.py
│       └── notifications.py
├── bot/                        # Telegram bot
│   ├── main.py                # Entry point
│   ├── handlers.py            # Message handlers
│   ├── keyboards.py           # Telegram клавиатуры
│   └── api_client.py          # HTTP client к API
├── frontend/                   # Web interface
│   ├── index.html
│   ├── css/style.css
│   ├── js/
│   │   ├── app.js
│   │   ├── api.js
│   │   ├── cart.js
│   │   └── telegram-app.js
│   └── server.py
├── scripts/
│   ├── init_db.sh
│   ├── seed_db.py
│   └── start.sh
├── docs/
│   ├── QUICKSTART.md
│   ├── API_EXAMPLES.md
│   ├── ADMIN_GUIDE.md
│   ├── DEPLOYMENT.md
│   └── FAQ.md
├── docker-compose.yml
├── backend.Dockerfile
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 🔐 Безопасность

### Пароли иKeys
- Никогда не публикуйте `.env` файл
- Используйте разные passwords для dev и production
- Регулярно ротируйте SECRET_KEY
- Используйте strong passwords (12+ characters, mixed)

### Права доступа
- Только admin может подтвердить платежи
- Пользователи видят только свои заказы
- Пользователи не могут менять статусы

### Протоколирование
- Все админ действия логируются
- Все платежи проходят проверку
- Логи сохраняются в БД (AdminLog таблица)

## 📈 Масштабирование

### Если вы планируете большой трафик:

1. **Database**
   - Используйте managed DB (AWS RDS, Azure DB)
   - Настройте Read Replicas
   - Используйте Connection Pooling

2. **Backend**
   - Используйте Gunicorn с multiple workers
   - Добавьте Redis для caching
   - Используйте Load Balancer

3. **Frontend**
   - Разместите на CDN
   - Кешируйте фотографии
   - Минифицируйте CSS/JS

4. **Bot**
   - Используйте webhook вместо polling
   - Разместите на separate server
   - Добавьте message queue (Redis, RabbitMQ)

## 🐛 Debug Mode

Для отладки задайте в .env:
```env
DEBUG=true
ENVIRONMENT=development
```

Это включит:
- Verbose logging
- Detailed error messages
- API documentation

**ВНИМАНИЕ:** Никогда не используйте DEBUG=true в production!

## 📞 Другие ресурсы

- [GitHub Repository](https://github.com)
- [Issue Tracker](https://github.com/issues)
- [Discussion Forum](https://github.com/discussions)

## 📝 Лицензия

MIT License - Используется свободно в личных и коммерческих целях
