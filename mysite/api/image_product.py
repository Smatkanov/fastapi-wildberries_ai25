from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import ImageProduct
from mysite.db.schema import ImageProductSchema
from typing import List

image_product_router = APIRouter(prefix='/image_product', tags=['Image_Product'])

async def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@image_product_router.post('/create',response_model= ImageProductSchema)
async def create_image(image_data: ImageProductSchema, db:Session = Depends(get_db)):
    image_product_db = ImageProduct(**image_data.dict())
    db.add(image_product_db)
    db.commit()
    db.refresh(image_product_db)
    return image_product_db

@image_product_router.get('List', response_model=List[ImageProductSchema])
async def get_image_product(db:Session = Depends(get_db)):
    image_db = db.query(ImageProduct).all()
    return image_db

@image_product_router.get('/detail')
async def detail_image(image_id: int, db:Session = Depends(get_db)):
    image_db = db.query(ImageProduct).filter(ImageProduct.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai picture jok')
    return image_db

@image_product_router.put('/update')
async def update_image(image_id: int,image_data:ImageProductSchema, db:Session = Depends(get_db)):
    image_db = db.query(ImageProduct).filter(ImageProduct.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai picture jok')
    for image_key, image_value in image_data.dict().items():
        setattr(image_db,image_key,image_value)
    db.commit()
    db.refresh(image_db)
    return image_db

@image_product_router.delete('/delete',response_model=dict)
async def delete_image(image_id: int, db:Session  = Depends(get_db)):
    image_db = db.query(ImageProduct).filter(ImageProduct.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai image jok')
    db.delete(image_db)
    db.commit()
    return {"message":"success deleted"}