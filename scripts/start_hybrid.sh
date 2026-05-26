#!/bin/bash
# Локально: API + SQLite. Mini App — на GitHub Pages (нужен туннель ngrok).

set -e
cd "$(dirname "$0")/.."

if [ ! -f .env ]; then
    echo "Создайте .env: cp .env.hybrid.example .env"
    exit 1
fi

if [ ! -d venv ]; then
    python3 -m venv venv
fi
# shellcheck disable=SC1091
source venv/bin/activate

pip install -q -r requirements.txt
mkdir -p uploads/photos

echo ""
echo "=== Локальный API (SQLite) ==="
echo "Запуск: http://localhost:8000"
echo "Документация: http://localhost:8000/docs"
echo ""
echo "=== Mini App на GitHub ==="
echo "1. В другом терминале: ngrok http 8000"
echo "   (или: cloudflared tunnel --url http://localhost:8000)"
echo "2. HTTPS-URL из ngrok → GitHub Secret API_URL"
echo "3. Actions → перезапустить Deploy Mini App"
echo ""
echo "=== Бот (ещё один терминал) ==="
echo "   python bot/main.py"
echo ""

exec uvicorn backend.main:app --host 0.0.0.0 --port "${API_PORT:-8000}" --reload
