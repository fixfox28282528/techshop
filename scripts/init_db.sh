#!/bin/bash
# Скрипт для инициализации базы данных с тестовыми данными

set -e

echo "🔄 Инициализация базы данных..."

# Ждать, пока PostgreSQL будет доступна
echo "⏳ Ожидание подключения к PostgreSQL..."
for i in {1..30}; do
    if psql -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" -c "SELECT 1" 2>/dev/null; then
        echo "✅ PostgreSQL доступна"
        break
    fi
    echo "Попытка $i/30..."
    sleep 1
done

# Создать таблицы
echo "📊 Создание таблиц..."
python -c "
from backend.database import engine
from backend.models import Base
Base.metadata.create_all(bind=engine)
print('✅ Таблицы созданы')
"

# Заполнить тестовые данные
echo "📝 Заполнение тестовых данных..."
python -c "
from sqlalchemy.orm import Session
from backend.database import engine, SessionLocal
from backend.models import Category, Product

db = SessionLocal()

# Проверить, есть ли уже данные
if db.query(Category).count() == 0:
    # Создать категории
    categories = [
        Category(name='Смартфоны', description='Мобильные телефоны', image_url='📱'),
        Category(name='Ноутбуки', description='Портативные компьютеры', image_url='💻'),
        Category(name='Планшеты', description='Планшетные компьютеры', image_url='📲'),
        Category(name='Наушники', description='Беспроводные и проводные наушники', image_url='🎧'),
        Category(name='Аксессуары', description='Зарядки, кабели, чехлы', image_url='🔌'),
        Category(name='Игровые устройства', description='Приставки и геймпады', image_url='🎮'),
    ]
    db.add_all(categories)
    db.commit()

    # Получить категории
    phone_cat = db.query(Category).filter(Category.name == 'Смартфоны').first()
    laptop_cat = db.query(Category).filter(Category.name == 'Ноутбуки').first()
    tablet_cat = db.query(Category).filter(Category.name == 'Планшеты').first()
    headphones_cat = db.query(Category).filter(Category.name == 'Наушники').first()

    # Создать товары
    products = [
        # Смартфоны
        Product(
            name='iPhone 15 Pro',
            description='Флагман Apple с процессором A17 Pro',
            category_id=phone_cat.id,
            price=129999,
            stock=5,
            brand='Apple',
            warranty_months=12,
            image_url='📱'
        ),
        Product(
            name='Samsung Galaxy S24',
            description='Топовый Android флагман',
            category_id=phone_cat.id,
            price=89999,
            stock=8,
            brand='Samsung',
            warranty_months=12,
            image_url='📱'
        ),
        Product(
            name='Xiaomi 14 Ultra',
            description='Смартфон с отличной камерой',
            category_id=phone_cat.id,
            price=59999,
            stock=10,
            brand='Xiaomi',
            warranty_months=24,
            image_url='📱'
        ),

        # Ноутбуки
        Product(
            name='MacBook Pro 16\"',
            description='Мощный ноутбук для профессионалов',
            category_id=laptop_cat.id,
            price=249999,
            stock=3,
            brand='Apple',
            warranty_months=12,
            image_url='💻'
        ),
        Product(
            name='Dell XPS 15',
            description='Компактный и мощный ноутбук',
            category_id=laptop_cat.id,
            price=139999,
            stock=4,
            brand='Dell',
            warranty_months=24,
            image_url='💻'
        ),

        # Планшеты
        Product(
            name='iPad Pro 12.9\"',
            description='Мощный планшет для творчества',
            category_id=tablet_cat.id,
            price=99999,
            stock=2,
            brand='Apple',
            warranty_months=12,
            image_url='📲'
        ),

        # Наушники
        Product(
            name='Sony WH-1000XM5',
            description='Беспроводные наушники с шумоподавлением',
            category_id=headphones_cat.id,
            price=39999,
            stock=7,
            brand='Sony',
            warranty_months=24,
            image_url='🎧'
        ),
    ]
    db.add_all(products)
    db.commit()
    print(f'✅ Добавлено {len(categories)} категорий и {len(products)} товаров')
else:
    print('ℹ️ Данные уже есть в БД')

db.close()
"

echo "✅ Инициализация завершена!"
