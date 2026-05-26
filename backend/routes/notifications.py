from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import Order, OrderStatus, PaymentStatus, User
from typing import List

router = APIRouter(prefix="/api/v1/notifications", tags=["notifications"])

# Здесь будут функции для отправки уведомлений через бота

@router.post("/order-status-changed/{order_id}")
async def order_status_changed(order_id: int, db: Session = Depends(get_db)):
    """
    Webhook для уведомления пользователя об изменении статуса заказа.
    Вызывается при изменении статуса заказа.
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    
    # Здесь будет отправка уведомления в Telegram через бота
    # TODO: Реализовать отправку уведомления
    
    return {
        "status": "sent",
        "order_id": order_id,
        "message": f"Заказ {order.order_number} - новый статус: {order.status}"
    }

@router.post("/payment-confirmed/{order_id}")
async def payment_confirmed(order_id: int, db: Session = Depends(get_db)):
    """
    Webhook для уведомления о подтверждении оплаты.
    Вызывается когда администратор подтверждает платеж.
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    
    # TODO: Отправить уведомление через бота
    
    return {
        "status": "sent",
        "order_id": order_id,
        "message": "Оплата подтверждена. Ваш заказ передан на упаковку."
    }

@router.post("/packed-photo-uploaded/{order_id}")
async def packed_photo_uploaded(order_id: int, db: Session = Depends(get_db)):
    """
    Webhook для отправки фото упакованного товара пользователю.
    Вызывается когда администратор загружает фото.
    """
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    
    # TODO: Отправить фото через бота
    
    return {
        "status": "sent",
        "order_id": order_id,
        "message": "Фото упакованного товара отправлено пользователю"
    }
