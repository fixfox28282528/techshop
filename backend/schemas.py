from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from backend.models import OrderStatus, PaymentStatus

# User Schemas
class UserCreate(BaseModel):
    telegram_id: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    username: Optional[str] = None

class UserUpdate(BaseModel):
    phone: Optional[str] = None
    address: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    telegram_id: str
    first_name: Optional[str]
    last_name: Optional[str]
    username: Optional[str]
    phone: Optional[str]
    address: Optional[str]
    is_admin: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Category Schemas
class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    image_url: Optional[str]
    
    class Config:
        from_attributes = True

# Product Schemas
class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    category_id: int
    price: float
    stock: int
    image_url: Optional[str]
    brand: Optional[str]
    warranty_months: int
    
    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    name: str
    description: Optional[str]
    category_id: int
    price: float
    stock: int
    image_url: Optional[str]
    brand: Optional[str]
    warranty_months: int = 12

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None

# Order Schemas
class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    price: float
    product: ProductResponse
    
    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    user_id: int
    items: List[dict]  # [{product_id, quantity}]
    delivery_address: Optional[str] = None

class OrderResponse(BaseModel):
    id: int
    order_number: str
    user_id: int
    status: OrderStatus
    payment_status: PaymentStatus
    total_amount: float
    delivery_cost: float
    created_at: datetime
    updated_at: datetime
    items: List[OrderItemResponse]
    
    class Config:
        from_attributes = True

class OrderStatusUpdate(BaseModel):
    status: OrderStatus

# Payment Schemas
class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: float
    payment_method: Optional[str]
    status: PaymentStatus
    confirmed_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class PaymentCreate(BaseModel):
    amount: float
    payment_method: Optional[str] = None
    receipt_url: Optional[str] = None

class PaymentConfirm(BaseModel):
    confirmed: bool
    notes: Optional[str] = None

# Packed Photo Schemas
class PackedPhotoResponse(BaseModel):
    id: int
    order_id: int
    photo_url: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class PackedPhotoCreate(BaseModel):
    photo_url: str
