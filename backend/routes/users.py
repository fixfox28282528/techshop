from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from backend.database import get_db
from backend.models import User, Order, Payment, PaymentStatus, OrderStatus
from backend.schemas import UserCreate, UserResponse, UserUpdate, PaymentResponse, PaymentCreate, PaymentConfirm
from typing import Optional

router = APIRouter(prefix="/api/v1/users", tags=["users"])

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Создать или получить пользователя по Telegram ID"""
    existing_user = db.query(User).filter(User.telegram_id == user.telegram_id).first()
    if existing_user:
        return existing_user
    
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/{telegram_id}", response_model=UserResponse)
def get_user(telegram_id: str, db: Session = Depends(get_db)):
    """Получить пользователя по Telegram ID"""
    user = db.query(User).filter(User.telegram_id == telegram_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return user

@router.put("/{telegram_id}", response_model=UserResponse)
def update_user(
    telegram_id: str,
    user_update: UserUpdate,
    db: Session = Depends(get_db)
):
    """Обновить данные пользователя"""
    user = db.query(User).filter(User.telegram_id == telegram_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    
    update_data = user_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user, key, value)
    
    db.commit()
    db.refresh(user)
    return user

# Payment Routes
payments_router = APIRouter(prefix="/api/v1/payments", tags=["payments"])

@payments_router.post("/{order_id}", response_model=PaymentResponse)
def create_payment(
    order_id: int,
    payment: PaymentCreate,
    db: Session = Depends(get_db)
):
    """Создать платёж к заказу"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    
    db_payment = Payment(
        order_id=order_id,
        amount=payment.amount,
        payment_method=payment.payment_method,
        receipt_url=payment.receipt_url,
        status=PaymentStatus.UNDER_REVIEW
    )
    
    order.payment_status = PaymentStatus.UNDER_REVIEW
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

@payments_router.put("/{payment_id}/confirm", response_model=PaymentResponse)
def confirm_payment(
    payment_id: int,
    confirm: PaymentConfirm,
    db: Session = Depends(get_db)
):
    """Подтвердить или отклонить платёж (только администратор)"""
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Платёж не найден")
    
    if confirm.confirmed:
        payment.status = PaymentStatus.CONFIRMED
        payment.confirmed_at = datetime.now()
        payment.confirmed_by_admin = True
        
        # Обновить статус заказа
        order = db.query(Order).filter(Order.id == payment.order_id).first()
        order.payment_status = PaymentStatus.CONFIRMED
        order.status = OrderStatus.PACKING
    else:
        payment.status = PaymentStatus.REJECTED
        order = db.query(Order).filter(Order.id == payment.order_id).first()
        order.payment_status = PaymentStatus.REJECTED
    
    payment.notes = confirm.notes
    db.commit()
    db.refresh(payment)
    return payment

@payments_router.get("/{order_id}", response_model=Optional[PaymentResponse])
def get_payment(order_id: int, db: Session = Depends(get_db)):
    """Получить платёж по заказу"""
    payment = db.query(Payment).filter(Payment.order_id == order_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Платёж не найден")
    return payment

router.include_router(payments_router)
