from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import SubCategory
from mysite.db.schema import SubCategorySchema
from typing import List

sub_category_router = APIRouter(prefix='/sub_category', tags=['SubCategory'])

async def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@sub_category_router.post('/create', response_model=SubCategorySchema)
async def create_subcategory(subcategory_data: SubCategorySchema, db:Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory_data.dict())
    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db

@sub_category_router.get('/List', response_model=List[SubCategorySchema])
async def get_subcategory(db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).all()
    return subcategory_db

@sub_category_router.get('/detail', response_model=SubCategorySchema)
async def detail_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    return subcategory_db

@sub_category_router.put('/update')
async def update_subcategory(subcategory_id: int, subcategory_data: SubCategorySchema, db:Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Мындай категория жок')
    for subcategory_key, subcategory_value in subcategory_data.dict().items():
        setattr(subcategory_db, subcategory_key, subcategory_value)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db

@sub_category_router.delete('/delete', response_model=dict)
async def subcategory_delete(subcategory_id: int, db:Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    db.delete(subcategory_db)
    db.commit()
    return {'message': 'success deleted'}


