from typing import Annotated

from fastapi import APIRouter, Depends
from passlib.context import CryptContext
from starlette import status
import models
from db import database
from request_models import ChangePasswordRequest
from .auth import get_current_user

router = APIRouter(
    prefix="/user",
    tags=["user"]
)

db_dependency = database
user_dependency = Annotated[dict, Depends(get_current_user)]
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.get("/", status_code=status.HTTP_200_OK)
async def get_user(user: user_dependency, db: db_dependency):
    user = db.query(models.User).filter(models.User.id == user.get('id')).first()
    return user


@router.put("/change-password", status_code=status.HTTP_200_OK)
async def change_password(user: user_dependency, db: db_dependency, request: ChangePasswordRequest ):
    user = db.query(models.User).filter(models.User.id == user.get('id')).first()
    if not bcrypt_context.verify(request.old_password, user.hashed_password):
        return {"message": "Invalid old password"}
    user.hashed_password = bcrypt_context.hash(request.new_password)
    db.commit()
    return {"message": "Password changed successfully"}


@router.put("/update-number", status_code=status.HTTP_200_OK)
async def update_number(user: user_dependency, db: db_dependency, new_number: str ):
    user = db.query(models.User).filter(models.User.id == user.get('id')).first()
    user.phone_number = new_number
    db.commit()
    return {"message": "Phone number updated successfully"}

