# ❓ Часто задаваемые вопросы

## Общие вопросы

### Q: Как запустить проект?
A: Следуйте инструкциям в [QUICKSTART.md](QUICKSTART.md)

### Q: Какие требования?
A: Python 3.11+, Docker, PostgreSQL 16+

### Q: Где можно разместить?
A: AWS, Azure, DigitalOcean, Heroku, or on your own server. Смотрите [DEPLOYMENT.md](DEPLOYMENT.md)

### Q: Сколько стоит?
A: Зависит от платформы. Бесплатно на локальной машине.

### Q: Поддерживается ли Windows?
A: Да, используйте WSL2

## Технические вопросы

### Q: Как получить Telegram Bot Token?
A: 
1. Найдите @BotFather в Telegram
2. Выполните `/newbot`
3. Следуйте инструкциям
4. Скопируйте token

### Q: Как настроить SSL?
A: Используйте Let's Encrypt с Certbot. Смотрите DEPLOYMENT.md

### Q: Как добавить новый товар?
A: 
```bash
curl -X POST http://localhost:8000/api/v1/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "...", "price": 99999, ...}'
```

### Q: Как пользователь может оплатить?
A: На данный момент нужно реализовать интеграцию с payment gateway (Stripe, PayPal и т.д.)

### Q: Какой database engine использовать?
A: PostgreSQL рекомендуется. SQLite работает но только для разработки.

### Q: Как изменить номер версии API?
A: Обновите в routes: `/api/v1/` → `/api/v2/` и т.д.

## Проблемы и их решение

### Q: "Connection refused"
A: 
- Проверьте что backend запущен на port 8000
- Проверьте firewall правила
- Проверьте DB соединение

### Q: "Bot doesn't respond"
A:
- Проверьте BOT_TOKEN в .env
- Проверьте что бот запущен
- Посмотрите bot.log

### Q: "CORS error"
A:
- Убедитесь что Frontend на http://localhost:3000
- Проверьте CORS настройки в backend
- Используйте правильный API_URL

### Q: "Database locked"
A:
- Перезагрузите контейнер: `docker-compose restart postgres`
- Проверьте активные connections
- Проверьте disk space

### Q: "Port already in use"
A:
```bash
# Найти процесс
lsof -i :8000

# Killить процесс
kill -9 <PID>

# Или использовать другой порт
sed -i 's/8000/8001/g' .env
```

## Admin вопросы

### Q: Как подтвердить платеж?
A: Используйте Swagger UI: http://localhost:8000/docs
   Найдите `PUT /api/v1/payments/{payment_id}/confirm`

### Q: Как загрузить фото?
A: Используйте `POST /api/v1/admin/packed-photo/{order_id}`
   Выберите файл и отправьте

### Q: Как посмотреть логи?
A:
```bash
# All logs
docker-compose logs -f

# Specific service
docker-compose logs -f backend
```

### Q: Как создать бэкап?
A:
```bash
docker exec techshop_postgres pg_dump -U techshop_user techshop_db > backup.sql
```

### Q: Как восстановить из бэкапа?
A:
```bash
docker exec -i techshop_postgres psql -U techshop_user techshop_db < backup.sql
```

## API вопросы

### Q: Какой format данных использует API?
A: JSON. Все endpoints возвращают JSON responses.

### Q: Как pagination работает?
A: Используйте `skip` и `limit` параметры.
```
GET /api/v1/products/?skip=0&limit=20
```

### Q: Как фильтровать?
A: Используйте query параметры:
```
GET /api/v1/products/?category_id=1
GET /api/v1/orders/?status=PAID
```

### Q: Как сортировать?
A: Пока не реализовано. Используйте database queries.

### Q: Как искать?
A: Используйте endpoint поиска:
```
GET /api/v1/products/search/{query}
```

## Безопасность

### Q: Как защитить API?
A: Используйте API keys или OAuth2. Пока не реализовано.

### Q: Как защитить админ операции?
A: Проверьте is_admin флаг перед операциями.

### Q: Как зашифровать пароли?
A: Используйте bcrypt (уже используется для БД).

### Q: Как защитить от XSS?
A: Используйте Pydantic валидацию и HTML escaping.

### Q: Как защитить от SQL injection?
A: Используйте SQLAlchemy ORM (параметризованные запросы).

## Performance

### Q: Насколько быстро работает?
A: На локальной машине ответы: <100ms для большинства операций

### Q: Как оптимизировать?
A: 
- Используйте database indexes
- Кешируйте часто используемые данные
- Используйте CDN для файлов
- Оптимизируйте queries

### Q: Сколько пользователей может справиться?
A: Локально - ~100 одновременных пользователей
   На production - зависит от infrastructure

## Разработка

### Q: Как добавить новый feature?
A: 
1. Создайте новый API endpoint в routes
2. Добавьте UI в frontend/bot
3. Добавьте тесты
4. Commit & push

### Q: Как создать migration?
A: Используйте Alembic (пока не настроен):
```bash
alembic init migrations
```

### Q: Как писать тесты?
A: Используйте pytest:
```python
def test_create_order():
    response = client.post("/api/v1/orders/", json={...})
    assert response.status_code == 200
```

### Q: Как contribute?
A: 
1. Fork репозиторий
2. Создайте branch
3. Commit изменения
4. Create Pull Request

## Помощь и поддержка

### Q: Где получить помощь?
A:
- [GitHub Issues](https://github.com/issues)
- [StackOverflow](https://stackoverflow.com)
- Документация в docs/

### Q: Как отправить bug report?
A: Создайте issue с:
- Описанием проблемы
- Шагами воспроизведения
- Логами ошибок

### Q: Как предложить feature?
A: Создайте issue с тегом "enhancement"

---

Если вы не нашли ответ - создайте issue на GitHub!
