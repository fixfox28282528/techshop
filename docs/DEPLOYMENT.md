# 🚀 Гайд по развертыванию

## Локальное развертывание (разработка)

### Рекомендуемая конфигурация

- **ОС**: Ubuntu 20.04+/macOS/Windows с WSL2
- **Python**: 3.11+
- **Docker**: 20.10+
- **RAM**: минимум 2 ГБ
- **Диск**: 5 ГБ свободного места

### Шаги развертывания

1. **Клонирование**
   ```bash
   git clone <repo_url>
   cd tech_shop
   ```

2. **Подготовка**
   ```bash
   cp .env.example .env
   nano .env  # отредактировать
   ```

3. **Установка зависимостей**
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate  # Linux/macOS
   # или для Windows:
   venv\Scripts\activate
   
   pip install -r requirements.txt
   ```

4. **Запуск Docker**
   ```bash
   docker-compose up -d
   sleep 10  # ждем инициализации БД
   ```

5. **Инициализация БД**
   ```bash
   bash scripts/init_db.sh
   ```

6. **Запуск компонентов** (в отдельных терминалах)
   ```bash
   # Terminal 1: Backend
   python -m backend.main
   
   # Terminal 2: Bot
   python bot/main.py
   
   # Terminal 3: Frontend
   cd frontend && python server.py
   ```

7. **Проверка**
   - API: http://localhost:8000/docs
   - Mini App: http://localhost:3000
   - Бот: запустить /start

## Microsoft Azure

### Предварительная подготовка

1. Учетная запись Azure
2. Azure CLI установленный
3. SSH ключи

### Развертывание

```bash
# 1. Создать группу ресурсов
az group create --name techshop-rg --location eastus

# 2. Создать контейнер для регистрации
az acr create --resource-group techshop-rg \
  --name techshopackr --sku Basic

# 3. Создать VM
az vm create \
  --resource-group techshop-rg \
  --name techshop-vm \
  --image UbuntuLTS \
  --size Standard_B2s \
  --admin-username azureuser \
  --generate-ssh-keys

# 4. Подключиться и установить Docker
ssh azureuser@<public_ip>
sudo apt-get update
sudo apt-get install -y docker.io docker-compose
sudo usermod -aG docker $USER

# 5. Клонировать и запустить
git clone <repo>
cd tech_shop
cp .env.example .env
docker-compose up -d
```

## DigitalOcean

### С использованием App Platform

```bash
# 1. Создать приложение
doctl apps create --spec app.yaml

# 2. app.yaml
name: techshop
services:
- name: api
  github:
    repo: <your-repo>
    branch: main
  build_command: pip install -r requirements.txt
  http_port: 8000
  envs:
  - key: DATABASE_URL
    value: ${db.connection_string}
  - key: BOT_TOKEN
    value: ${BOT_TOKEN}
databases:
- name: db
  engine: PG
  version: 16
```

## Heroku

### Используя Git

```bash
# 1. Установить Heroku CLI
curl https://cli.heroku.com/install.sh | sh

# 2. Логин
heroku login

# 3. Создать приложение
heroku create techshop

# 4. Добавить PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# 5. Установить переменные окружения
heroku config:set BOT_TOKEN=<token>
heroku config:set SECRET_KEY=<key>

# 6. Развернуть
git push heroku main

# 7. Запустить миграции
heroku run bash scripts/init_db.sh
```

## Docker Compose (Production)

### Оптимизированный docker-compose.yml

```yaml
version: '3.9'

services:
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: always
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5

  backend:
    build:
      context: .
      dockerfile: backend.Dockerfile
    environment:
      DATABASE_URL: postgresql://${DB_USER}:${DB_PASSWORD}@postgres:5432/${DB_NAME}
      SECRET_KEY: ${SECRET_KEY}
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
    restart: always
    volumes:
      - ./uploads:/app/uploads

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - backend
    restart: always
```

## SSL/TLS Setup

### Самоподписанный сертификат (разработка)

```bash
openssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365 -nodes
```

### Let's Encrypt (production)

```bash
# Используя Certbot
sudo apt-get install certbot
sudo certbot certonly --standalone -d techshop.com

# Скопировать в проект
sudo cp /etc/letsencrypt/live/techshop.com/fullchain.pem ./ssl/
sudo cp /etc/letsencrypt/live/techshop.com/privkey.pem ./ssl/
sudo chmod 644 ./ssl/*.pem
```

## Nginx конфигурация

```nginx
upstream backend {
    server backend:8000;
}

server {
    listen 80;
    server_name techshop.com;

    location /api {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location / {
        root /usr/share/nginx/html;
        index index.html;
    }
}
```

## Резервные копии

### PostgreSQL

```bash
# Создать бэкап
docker exec techshop_postgres pg_dump -U techshop_user techshop_db > backup_$(date +%Y%m%d).sql

# Восстановить
docker exec -i techshop_postgres psql -U techshop_user techshop_db < backup.sql
```

### Автоматические бэкапы

```bash
#!/bin/bash
# backup.sh

BACKUP_DIR="/backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$BACKUP_DIR/backup_$TIMESTAMP.sql.gz"

docker exec techshop_postgres pg_dump -U techshop_user techshop_db | gzip > "$BACKUP_FILE"

# Сохранить последние 7 дней
find $BACKUP_DIR -name "backup_*.sql.gz" -mtime +7 -delete

echo "Backup created: $BACKUP_FILE"
```

Добавить в crontab:
```bash
0 2 * * * /path/to/backup.sh >> /var/log/backup.log 2>&1
```

## Мониторинг

### Проверка здоровья

```bash
# API
curl -s http://localhost:8000/health

# БД
docker exec techshop_postgres pg_isready -U techshop_user
```

### Логирование

```bash
# All logs
docker-compose logs -f

# Specific service
docker-compose logs -f backend

# Last 100 lines
docker-compose logs --tail=100
```

## Скейлирование

### Горизонтально

1. Использовать Load Balancer (Nginx/HAProxy)
2. Несколько инстансов backend
3. Database Read Replicas

### Вертикально

1. Больше CPU/RAM
2. SSD для БД
3. CDN для статических файлов

## Troubleshooting

### Connection refused
- Проверить firewall
- Убедиться, что ports открыты
- Перезагрузить контейнеры

### Database locked
- Проверить активные connections
- Перезагрузить БД
- Проверить disk space

### Memory issues
- Увеличить Docker memory limit
- Оптимизировать queries
- Использовать caching (Redis)

## Чеклист перед продакшеном

- [ ] Использовать environment-specific configs
- [ ] Включить HTTPS
- [ ] Настроить резервные копии
- [ ] Настроить мониторинг и логирование
- [ ] Обновить зависимости (security patches)
- [ ] Настроить rate limiting
- [ ] Тестирование нагрузки
- [ ] Настроить CI/CD
- [ ] Документация развертывания
- [ ] План восстановления при сбое
