from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
import logging
from backend.config import settings
from backend.database import engine, Base
import backend.models  # noqa: F401 — регистрация моделей
from backend.routes import products, orders, users, admin, notifications

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    logger.info("База данных инициализирована: %s", settings.database_url.split("@")[-1])
    yield


app = FastAPI(
    title="Tech Store API",
    description="API для интернет-магазина техники",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS (для GitHub Pages укажите CORS_ORIGINS в .env)
_cors_origins = [
    o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins or ["*"],
    allow_credentials=bool(_cors_origins),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Статические файлы
os.makedirs("uploads", exist_ok=True)
os.makedirs("uploads/photos", exist_ok=True)
if os.path.exists("uploads"):
    app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Роуты
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(users.router)
app.include_router(admin.router)
app.include_router(notifications.router)

@app.get("/")
def read_root():
    return {
        "message": "Tech Store API",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG
    )
