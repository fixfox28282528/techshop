# 👨‍💼 Руководство для администратора

## Доступ в админ-панель

### Получение ID администратора

После первого входа пользователя в Telegram бота:
1. Запросите Telegram ID пользователя (он будет выведен в логи)
2. Обновите USER в БД установив `is_admin = true`

```sql
UPDATE users SET is_admin = true WHERE telegram_id = 'YOUR_TELEGRAM_ID';
```

## Основные задачи администратора

### 1. Проверка новых заказов

Через Swagger UI (http://localhost:8000/docs):

1. Откройте эндпоинт `GET /api/v1/orders/`
2. Фильтруйте по статусу "WAITING_PAYMENT" или "PAYMENT_PENDING"
3. Просмотрите детали заказа (товары, сумму, адрес доставки)

### 2. Проверка оплаты

Когда пользователь нажимает "Я оплатил":
- Статус платежа становится "На проверке"
- Администратор видит платеж в API `/api/v1/payments/{order_id}`
- Проверяет квитанцию или чек (если приложен)

### 3. Подтверждение оплаты

Используя Swagger UI или curl:

```bash
curl -X PUT http://localhost:8000/api/v1/payments/{payment_id}/confirm \
  -H "Content-Type: application/json" \
  -d '{"confirmed": true, "notes": "Оплата подтверждена"}'
```

**Результат:**
- Статус заказа: "Оплата подтверждена"
- Статус платежа: "Подтверждена"
- Пользователь получает уведомление в Telegram

### 4. Упаковка товара

После подтверждения оплаты:
1. Упаковать товар
2. Загрузить фото упакованного товара

Используя форму в Swagger UI:
- Выберите файл (фото упакованного товара)
- Отправьте на `POST /api/v1/admin/packed-photo/{order_id}`

**Результат:**
- Пользователь получает в Telegram сообщение с фото
- Статус заказа: "Фото загружено"
- Гарантия, что клиент видит его товар перед отправкой

### 5. Отслеживание заказов

Все активные заказы доступны в:
- `GET /api/v1/orders/?status=PAYMENT_CONFIRMED` - ожидающие упаковки
- `GET /api/v1/orders/?status=PACKED` - упакованы
- `GET /api/v1/orders/?status=SHIPPED` - отправлены

## Управление товарами

### Просмотр товаров

```bash
curl http://localhost:8000/api/v1/products/
```

### Добавление нового товара

```bash
curl -X POST http://localhost:8000/api/v1/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "iPhone 15",
    "description": "Новый iPhone",
    "category_id": 1,
    "price": 99999,
    "stock": 10,
    "brand": "Apple",
    "warranty_months": 12
  }'
```

### Обновление цены или количества

```bash
curl -X PUT http://localhost:8000/api/v1/products/{product_id} \
  -H "Content-Type: application/json" \
  -d '{"price": 89999, "stock": 5}'
```

### Использование Swagger UI

Все эти операции можно выполнять через интерактивный Swagger UI:
1. Откройте http://localhost:8000/docs
2. Разверните нужный эндпоинт
3. Нажмите "Try it out"
4. Заполните параметры
5. Нажмите "Execute"

## Уведомления пользователей

### Виды уведомлений

1. **Оплата подтверждена**
   - Автоматически отправляется после подтверждения платежа
   - Сообщение: "Оплата подтверждена. Ваш заказ передан на упаковку."

2. **Фото упакованного товара**
   - Автоматически отправляется при загрузке фото
   - Сообщение: "Ваш заказ упакован и готов к отправке."
   - Прикрепляется фото товара

3. **Изменение статуса**
   - Отправляется при смене статуса заказа
   - Информирует о текущем статусе

### Как отправить специальное уведомление

Используя Telegram бота напрямую (если нужно авторизованным админам):

```python
from aiogram import Bot
from backend.models import User

bot = Bot(token="YOUR_BOT_TOKEN")
user = db.query(User).filter(User.telegram_id == "USER_TELEGRAM_ID").first()

await bot.send_message(
    chat_id=user.telegram_id,
    text="Ваше сообщение"
)
```

## Логирование и мониторинг

### Просмотр логов

```bash
# Логи бота
tail -f bot.log

# Логи API (если настроены)
docker-compose logs -f postgres
docker-compose logs -f backend
```

### Логи операций администратора

Все действия администратора (подтверждение оплаты, загрузка фото) хранятся в таблице `admin_logs`.

## Безопасность

### Рекомендации

1. **Используйте сильные пароли для БД**
   - Не используйте password из примера
   - Минимум 16 символов с буквами, цифрами, спецсимволами

2. **Не раскрывайте sensitive информацию**
   - Не публикуйте BOT_TOKEN
   - Не публикуйте DB_PASSWORD
   - Используйте .env файл

3. **Регулярно проверяйте платежи**
   - Убедитесь в легитимности платежа перед подтверждением
   - Сохраняйте квитанции für аудита

4. **Резервные копии БД**
   - Регулярно создавайте бэкапы PostgreSQL
   - Используйте `pg_dump` для экспорта

```bash
docker exec techshop_postgres pg_dump -U techshop_user techshop_db > backup.sql
```

## Часто задаваемые вопросы

### Q: Как изменить цену товара?
A: Используйте `PUT /api/v1/products/{product_id}` и передайте новую цену.

### Q: Можно ли отменить заказ?
A: Да, измените статус на "CANCELLED" используя `PUT /api/v1/orders/{order_id}/status`.

### Q: Что делать если пользователь не получил уведомление?
A: Проверьте логи bot.log, убедитесь что бот запущен и подключен к API.

### Q: Как получить отчет по продажам?
A: Используйте SQL запросы к БД:
```sql
SELECT 
  o.order_number,
  u.first_name,
  COUNT(oi.id) as items_count,
  o.total_amount,
  o.status
FROM orders o
JOIN users u ON o.user_id = u.id
JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id
ORDER BY o.created_at DESC;
```

## Контакты

Для вопросов по техническому процессу обратитесь к разработчику.
