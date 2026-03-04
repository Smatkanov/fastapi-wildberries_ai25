from fastapi import FastAPI
from mysite.api import (user_profile,category,sub_category,product,image_product,review,cart,
                        cart_item,favorite,favorite_item,auth)
from mysite.admin.setup import setup_admin


from mysite.db.database import SessionLocal

wildberries_app = FastAPI(title='wildberries-AI25')
wildberries_app.include_router(user_profile.user_router)
wildberries_app.include_router(category.category_router)
wildberries_app.include_router(sub_category.sub_category_router)
wildberries_app.include_router(product.product_router)
wildberries_app.include_router(image_product.image_product_router)
wildberries_app.include_router(review.review_router)
wildberries_app.include_router(cart.cart_router)
wildberries_app.include_router(cart_item.cart_item_router)
wildberries_app.include_router(favorite.favorite_router)
wildberries_app.include_router(favorite_item.favorite_item_router)
wildberries_app.include_router(auth.auth_router)


setup_admin(wildberries_app)




