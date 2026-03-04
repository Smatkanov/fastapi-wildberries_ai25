from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Category
from mysite.db.schema import CategorySchema
from typing import List


category_router = APIRouter(prefix='/category',tags=['Category'] )

async def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@category_router.post('/create', response_model=CategorySchema)
async def create_category(category_data: CategorySchema, db: Session = Depends(get_db)):
    category_db = Category(**category_data.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@category_router.get('/List', response_model=List[CategorySchema])
async def get_category(db: Session = Depends(get_db)):
    category_db = db.query(Category).all()
    return category_db

@category_router.get('/detail', response_model=CategorySchema)
async def category_detail(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai category bazada jok')
    return category_db


@category_router.put('/update')
async def update_category(category_id: int, category_data: CategorySchema, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai adam jok')
    for category_key, category_value in category_data.dict().items():
        setattr(category_db, category_key,category_value)
    db.commit()
    db.refresh(category_db)
    return category_db

@category_router.delete('/delete')
async def delete_category(category_id: int, db:Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai category jok')
    db.delete(category_db)
    db.commit()
    return {'message':'success deleted'}