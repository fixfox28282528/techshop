# 🛍️ Tech Shop - Telegram Bot

**Полнофункциональное решение для интернет-магазина техники на Telegram**

[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/fastapi-0.104.1-green)](https://fastapi.tiangolo.com/)
[![aiogram](https://img.shields.io/badge/aiogram-3.3.0-blue)](https://docs.aiogram.dev/)
[![PostgreSQL](https://img.shields.io/badge/postgresql-16-orange)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## 🎯 Возможности

### 👥 Для пользователей
- 📱 Просмотр каталога товаров в Telegram Mini App
- 🛒 Добавление товаров в корзину и оформление заказов
- 💳 Процесс оплаты с проверкой администратором
- 📦 Отслеживание статуса заказа в реальном времени
- 📸 Получение фото упакованного товара перед отправкой
- 🔔 Уведомления об изменении статуса

### 👨‍💼 Для администратора
- 📊 Управление каталогом товаров (добавление, редактирование, удаление)
- 📋 Просмотр и управление заказами
- 💰 Проверка и подтверждение платежей
- 📸 Загрузка фото упакованного товара
- 🔍 Отслеживание статусов доставки
- 📈 Анализ продаж

## 🚀 Быстрый старт

### Требования
- Python 3.11+
- Docker & Docker Compose
- PostgreSQL 16+ (или используйте Docker)
- Telegram Bot Token

### Установка

```bash
# 1. Клонирование
git clone <repository>
cd tech_shop

# 2. Подготовка
cp .env.example .env
# Редактируйте .env и установите свои значения

# 3. Установка зависимостей
pip install -r requirements.txt

# 4. Запуск Docker контейнеров
docker-compose up -d

# 5. Инициализация БД
python scripts/seed_db.py

# 6. Запуск компонентов (в отдельных терминалах)
python -m backend.main          # Backend API
python bot/main.py              # Telegram Bot
cd frontend && python server.py # Mini App Frontend
```

Готово! 🎉

- 🌐 API: http://localhost:8000 (Swagger UI: http://localhost:8000/docs)
- 🤖 Бот: Найдите в Telegram и нажмите /start
- 🛍️ Frontend: http://localhost:3000

## 📖 Документация

| Документ | Назначение |
|----------|-----------|
| [QUICKSTART.md](docs/QUICKSTART.md) | Быстрый старт для разработчиков |
| [ADMIN_GUIDE.md](docs/ADMIN_GUIDE.md) | Руководство для администраторов |
| [API_EXAMPLES.md](docs/API_EXAMPLES.md) | Примеры использования API |
| [DEPLOYMENT.md](docs/DEPLOYMENT.md) | Развертывание на продакшен |
| [ORDER_FLOW.md](docs/ORDER_FLOW.md) | Описание процесса заказа |
| [FAQ.md](docs/FAQ.md) | Частые вопросы |

## 🏗️ Архитектура

```
┌─────────────────────────────────────────────────────────┐
│                    Telegram App                          │
└─────────────┬──────────────────────────────┬─────────────┘
              │                              │
         ┌────▼────┐                    ┌────▼────┐
         │  aiogram │                    │ Mini App│
         │  Bot     │                    │Frontend │
         └────┬─────┘                    └────┬────┘
              │                              │
              └──────────────┬───────────────┘
                             │
                        ┌────▼────────┐
                        │  FastAPI    │
                        │  Backend    │
                        └────┬────────┘
                             │
                        ┌────▼────────┐
                        │ PostgreSQL  │
                        │  Database   │
                        └─────────────┘
```

## 🔐 Безопасность

- ✅ Валидация входных данных (Pydantic)
- ✅ Подтверждение платежей только администратором
- ✅ Логирование всех действий
- ✅ Защита от SQL injection (ORM)
- ✅ HTTPS поддержка

## 📊 Статусы заказов

```
Новый → Ожидает оплаты → Оплата на проверке → Оплата подтверждена 
→ Упаковывается → Фото загружено → Готов к отправке → Отправлен → Завершён
```

## 💾 Структура БД

### Основные таблицы:
- **users** - пользователи и администраторы
- **products** - каталог товаров
- **categories** - категории товаров
- **orders** - заказы
- **order_items** - товары в заказе
- **payments** - платежи
- **packed_photos** - фото упакованных товаров
- **admin_logs** - логирование действий администратора

## 🛠️ Используемые технологии

- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Bot**: aiogram 3.x, asyncio
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: PostgreSQL
- **Container**: Docker, Docker Compose
- **API Docs**: Swagger UI, ReDoc

## 📈 Масштабирование

Проект готов к масштабированию:
- Поддержка load balancing
- Database replication ready
- Redis caching support (placeholder)
- CDN compatible frontend

## 🚀 Развертывание

### На продакшены поддерживаются:
- AWS (EC2, RDS, S3)
- Azure (VMs, PostgreSQL, Blob Storage)
- DigitalOcean (Droplets, Managed DB)
- Heroku
- Самостоятельный сервер

Смотрите [DEPLOYMENT.md](docs/DEPLOYMENT.md) для подробных инструкций.

## 🤝 Вклад

Вспомогательные вклады приветствуются! Пожалуйста:

1. Fork репозиторий
2. Создайте feature branch (`git checkout -b feature/amazing-feature`)
3. Commit изменения (`git commit -m 'Add amazing feature'`)
4. Push в branch (`git push origin feature/amazing-feature`)
5. Откройте Pull Request

## 📝 Лицензия

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 📞 Поддержка

- 📧 Email: support@techshop.local
- 🐛 Issues: [GitHub Issues](https://github.com/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/discussions)

## 🙏 Спасибо

- [aiogram](https://github.com/aiogram/aiogram) - Telegram Bot API
- [FastAPI](https://github.com/tiangolo/fastapi) - Web Framework
- [SQLAlchemy](https://github.com/sqlalchemy/sqlalchemy) - ORM

## 📅 Roadmap

- [ ] Admin Web Panel
- [ ] Payment Gateway Integration (Stripe, PayPal)
- [ ] Email Notifications
- [ ] Analytics Dashboard
- [ ] Multi-language Support
- [ ] Mobile App (React Native)
- [ ] Webhook System
- [ ] API Rate Limiting
- [ ] Two-Factor Authentication

---

**Made with ❤️ for small and medium businesses**

Если вам понравился проект, поставьте ⭐ Star на GitHub!
