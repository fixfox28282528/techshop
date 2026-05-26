#!/bin/bash
# Главный скрипт запуска проекта

set -e

echo "🚀 Запуск Tech Shop проекта..."

# Проверить .env файл
if [ ! -f .env ]; then
    echo "⚠️ Файл .env не найден. Создаю из .env.example..."
    cp .env.example .env
    echo "⚠️ Пожалуйста, отредактируйте .env файл!"
fi

# Установить зависимости Python
echo "📦 Установка зависимостей Python..."
pip install -r requirements.txt

# Создать необходимые директории
mkdir -p uploads/photos

# Запустить Docker контейнеры
echo "🐳 Запуск Docker контейнеров..."
docker-compose up -d

# Ждать подключения к БД
echo "⏳ Ожидание инициализации БД..."
sleep 5

# Инициализировать БД
echo "📊 Инициализация базы данных..."
bash scripts/init_db.sh

echo ""
echo "✅ Проект запущен!"
echo ""
echo "📍 URLs:"
echo "   🌐 API:       http://localhost:8000"
echo "   📚 API Docs:  http://localhost:8000/docs"
echo "   🛍️  Mini App: http://localhost:3000 (нужно запустить отдельно)"
echo ""
echo "🤖 Для запуска Telegram бота:"
echo "   python bot/main.py"
echo ""
