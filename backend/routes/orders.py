from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc
from datetime import datetime
import uuid
from backend.database import get_db
from backend.models import Order, OrderItem, Product, User, OrderStatus, PaymentStatus, Payment, PackedPhoto
from backend.schemas import OrderCreate, OrderResponse, OrderStatusUpdate, OrderItemResponse, PaymentResponse, PaymentConfirm
from typing import List

router = APIRouter(prefix="/api/v1/orders", tags=["orders"])

def generate_order_number():
    """Генерировать уникальный номер заказа"""
    return f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}-{str(uuid.uuid4())[:8].upper()}"

@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    """Создать новый заказ"""
    user = db.query(User).filter(User.id == order.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    
    total_amount = 0
    order_items = []
    
    for item in order.items:
        product = db.query(Product).filter(Product.id == item["product_id"]).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Товар {item['product_id']} не найден")
        
        if product.stock < item["quantity"]:
            raise HTTPException(status_code=400, detail=f"Недостаточно товара {product.name}")
        
        order_item = OrderItem(
            product_id=product.id,
            quantity=item["quantity"],
            price=product.price
        )
        order_items.append(order_item)
        total_amount += product.price * item["quantity"]
    
    db_order = Order(
        order_number=generate_order_number(),
        user_id=order.user_id,
        total_amount=total_amount,
        delivery_address=order.delivery_address,
        status=OrderStatus.WAITING_PAYMENT,
        payment_status=PaymentStatus.PENDING
    )
    
    db_order.items = order_items
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    return db_order

@router.get("/user/{user_id}", response_model=List[OrderResponse])
def get_user_orders(user_id: int, db: Session = Depends(get_db)):
    """Получить заказы пользователя"""
    orders = db.query(Order).filter(Order.user_id == user_id).order_by(desc(Order.created_at)).all()
    return orders

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """Получить заказ по ID"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    return order

@router.put("/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int,
    status_update: OrderStatusUpdate,
    db: Session = Depends(get_db)
):
    """Обновить статус заказа (только администратор)"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    
    order.status = status_update.status
    db.commit()
    db.refresh(order)
    return order

@router.get("/", response_model=List[OrderResponse])
def get_all_orders(
    status: str = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Получить все заказы (для администратора)"""
    query = db.query(Order).order_by(desc(Order.created_at))
    
    if status:
        query = query.filter(Order.status == status)
    
    orders = query.offset(skip).limit(limit).all()
    return orders
