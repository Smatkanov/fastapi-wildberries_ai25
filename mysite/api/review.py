from sys import prefix

from fastapi import HTTPException, APIRouter, Depends, status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Review
from mysite.db.schema import ReviewSchema
from typing import List


review_router = APIRouter(prefix='/review', tags=['Review'])

async def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@review_router.post('/create',response_model=ReviewSchema)
async def create_review(review_data: ReviewSchema, db:Session = Depends(get_db)):
    review_db = Review(**review_data.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.get('/List', response_model=List[ReviewSchema])
async def get_review(db:Session = Depends(get_db)):
    review_db = db.query(Review).all()
    return review_db

@review_router.get('/detail')
async def detail_review(review_id: int , db: Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    return review_db

@review_router.put('/update')
async def update_review(review_id:int, review_data: ReviewSchema, db:Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat saktalgan emes')
    for review_key, review_value in review_data.dict().items():
        setattr(review_db, review_key, review_value)
    db.commit()
    db.refresh(review_db)
    return review_db

@review_router.delete('/delete', response_model=dict)
async def delete_review(review_id:int, db:Session = Depends(get_db)):
    review_db = db.query(Review).filter(Review.id == review_id).first()
    if not review_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Мындай продукт жок')
    db.delete(review_db)
    db.commit()
    return {'message':'success deleted'}