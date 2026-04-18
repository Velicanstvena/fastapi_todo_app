from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Depends
from starlette import status
import models
from db import database
from models import Todo
from request_models import TodoRequest
from .auth import get_current_user

router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)

db_dependency = database
user_dependency = Annotated[dict, Depends(get_current_user)]


@router.get("/", status_code=status.HTTP_200_OK)
async def read_all_todos(user: user_dependency, db: db_dependency):
    if user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Access denied")
    return db.query(models.Todo).all()


@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt = 0)):
    if user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Access denied")
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
