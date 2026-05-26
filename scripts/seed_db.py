#!/usr/bin/env python
"""
Скрипт для инициализации тестовых данных в БД
Использование: python scripts/seed_db.py
"""

import sys
import os

# Добавить путь проекта
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models import Category, Product

def seed_database():
    """Заполнить БД тестовыми данными"""
    db = SessionLocal()
    
    try:
        # Проверить, есть ли уже данные
        if db.query(Category).count() > 0:
            print("ℹ️ Данные уже существуют в БД. Пропуск...")
            return
        
        print("📝 Заполнение категорий...")
        categories = [
            Category(
                name='Смартфоны',
                description='Мобильные телефоны и смартфоны',
                image_url='📱'
            ),
            Category(
                name='Ноутбуки',
                description='Портативные компьютеры',
                image_url='💻'
            ),
            Category(
                name='Планшеты',
                description='Планшетные компьютеры и iPad',
                image_url='📲'
            ),
            Category(
                name='Наушники',
                description='Беспроводные и проводные наушники',
                image_url='🎧'
            ),
            Category(
                name='Аксессуары',
                description='Зарядки, кабели, защитные чехлы',
                image_url='🔌'
            ),
            Category(
                name='Игровые устройства',
                description='Игровые приставки и геймпады',
                image_url='🎮'
            ),
        ]
        db.add_all(categories)
        db.commit()
        print(f"✅ Добавлено {len(categories)} категорий")
        
        # Получить категории
        phone_cat = db.query(Category).filter(Category.name == 'Смартфоны').first()
        laptop_cat = db.query(Category).filter(Category.name == 'Ноутбуки').first()
        tablet_cat = db.query(Category).filter(Category.name == 'Планшеты').first()
        headphones_cat = db.query(Category).filter(Category.name == 'Наушники').first()
        
        print("📝 Заполнение товаров...")
        products = [
            # Смартфоны
            Product(
                name='iPhone 15 Pro Max',
                description='Флагманский смартфон Apple с процессором A17 Pro, 6.7" ProMotion экран',
                category_id=phone_cat.id,
                price=129999,
                stock=5,
                brand='Apple',
                warranty_months=12,
                image_url='📱'
            ),
            Product(
                name='Samsung Galaxy S24 Ultra',
                description='Топовый Android смартфон с 200MP камерой и S Pen',
                category_id=phone_cat.id,
                price=119999,
                stock=8,
                brand='Samsung',
                warranty_months=12,
                image_url='📱'
            ),
            Product(
                name='Xiaomi 14 Ultra',
                description='Умный смартфон с отличной камерой от Leica',
                category_id=phone_cat.id,
                price=59999,
                stock=10,
                brand='Xiaomi',
                warranty_months=24,
                image_url='📱'
            ),
            Product(
                name='Google Pixel 8 Pro',
                description='Смартфон Google с искусственным интеллектом в камере',
                category_id=phone_cat.id,
                price=74999,
                stock=6,
                brand='Google',
                warranty_months=12,
                image_url='📱'
            ),

            # Ноутбуки
            Product(
                name='MacBook Pro 16" M3 Max',
                description='Мощный ноутбук для профессионалов с чипом M3 Max',
                category_id=laptop_cat.id,
                price=249999,
                stock=3,
                brand='Apple',
                warranty_months=12,
                image_url='💻'
            ),
            Product(
                name='Dell XPS 15 OLED',
                description='Компактный ноутбук с OLED экраном и RTX 4070',
                category_id=laptop_cat.id,
                price=169999,
                stock=4,
                brand='Dell',
                warranty_months=24,
                image_url='💻'
            ),
            Product(
                name='ASUS ZenBook Pro',
                description='Ноутбук для творчества с второй сенсорной панелью',
                category_id=laptop_cat.id,
                price=139999,
                stock=2,
                brand='ASUS',
                warranty_months=24,
                image_url='💻'
            ),

            # Планшеты
            Product(
                name='iPad Pro 12.9" M2',
                description='Мощный планшет для творчества и работы с M2',
                category_id=tablet_cat.id,
                price=99999,
                stock=2,
                brand='Apple',
                warranty_months=12,
                image_url='📲'
            ),
            Product(
                name='iPad Air 11"',
                description='Стильный планшет средней ценовой категории',
                category_id=tablet_cat.id,
                price=59999,
                stock=5,
                brand='Apple',
                warranty_months=12,
                image_url='📲'
            ),

            # Наушники
            Product(
                name='Sony WH-1000XM5',
                description='Беспроводные наушники с активным шумоподавлением',
                category_id=headphones_cat.id,
                price=39999,
                stock=7,
                brand='Sony',
                warranty_months=24,
                image_url='🎧'
            ),
            Product(
                name='Apple AirPods Pro',
                description='Премиум наушники Apple с пространственным звуком',
                category_id=headphones_cat.id,
                price=29999,
                stock=15,
                brand='Apple',
                warranty_months=12,
                image_url='🎧'
            ),
        ]
        db.add_all(products)
        db.commit()
        print(f"✅ Добавлено {len(products)} товаров")
        
        print("✅ БД успешно инициализирована!")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Ошибка: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
