from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, status
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import Order, PackedPhoto
from backend.schemas import PackedPhotoResponse, PackedPhotoCreate
from typing import Optional
import os
from datetime import datetime

router = APIRouter(prefix="/api/v1/admin", tags=["admin"])

UPLOAD_DIR = "uploads/photos"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/packed-photo/{order_id}", response_model=PackedPhotoResponse)
async def upload_packed_photo(
    order_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Загрузить фото упакованного товара (администратор)"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    
    # Сохранить файл
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"packed_{order_id}_{timestamp}_{file.filename}"
    filepath = os.path.join(UPLOAD_DIR, filename)
    
    contents = await file.read()
    with open(filepath, "wb") as f:
        f.write(contents)
    
    photo_url = f"/uploads/photos/{filename}"
    
    # Удалить старое фото если есть
    old_photo = db.query(PackedPhoto).filter(PackedPhoto.order_id == order_id).first()
    if old_photo:
        old_file = old_photo.photo_url.replace("/uploads/photos/", "")
        old_filepath = os.path.join(UPLOAD_DIR, old_file)
        if os.path.exists(old_filepath):
            os.remove(old_filepath)
        db.delete(old_photo)
    
    # Создать новое фото
    db_photo = PackedPhoto(
        order_id=order_id,
        photo_url=photo_url,
        uploaded_by_admin="admin"  # Здесь должен быть ID администратора
    )
    
    db.add(db_photo)
    db.commit()
    db.refresh(db_photo)
    
    return db_photo

@router.get("/packed-photo/{order_id}", response_model=Optional[PackedPhotoResponse])
def get_packed_photo(order_id: int, db: Session = Depends(get_db)):
    """Получить фото упакованного товара"""
    photo = db.query(PackedPhoto).filter(PackedPhoto.order_id == order_id).first()
    if not photo:
        raise HTTPException(status_code=404, detail="Фото не найдено")
    return photo

@router.delete("/packed-photo/{order_id}")
def delete_packed_photo(order_id: int, db: Session = Depends(get_db)):
    """Удалить фото (администратор)"""
    photo = db.query(PackedPhoto).filter(PackedPhoto.order_id == order_id).first()
    if not photo:
        raise HTTPException(status_code=404, detail="Фото не найдено")
    
    # Удалить файл
    file = photo.photo_url.replace("/uploads/photos/", "")
    filepath = os.path.join(UPLOAD_DIR, file)
    if os.path.exists(filepath):
        os.remove(filepath)
    
    db.delete(photo)
    db.commit()
    return {"detail": "Фото удалено"}
