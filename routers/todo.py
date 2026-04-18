from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Depends, Request
from starlette import status
from starlette.responses import RedirectResponse
import models
from db import database
from models import Todo
from request_models import TodoRequest
from .auth import get_current_user
from fastapi.templating import Jinja2Templates

router = APIRouter(
    prefix="/todo",
    tags=["todo"]
)

templates = Jinja2Templates(directory="templates")

db_dependency = database
user_dependency = Annotated[dict, Depends(get_current_user)]


def redirect_to_login():
    redirect_response = RedirectResponse(url="/auth/login-page", status_code=status.HTTP_302_FOUND)
    redirect_response.delete_cookie("access_token")
    return redirect_response


### Pages
@router.get("/todo-page")
async def render_todo_page(request: Request, db: db_dependency):
    try:
        user = await get_current_user(request.cookies.get("access_token"))
        if user is None:
            return redirect_to_login()
        todos = db.query(models.Todo).filter(models.Todo.owner_id == user.get('id')).all()
        return templates.TemplateResponse("todo.html", {"request": request, "todos": todos, "user": user})
    except:
        return redirect_to_login()


@router.get("/add-todo-page")
async def render_add_todo_page(request: Request):
    try:
        user = await get_current_user(request.cookies.get("access_token"))
        if user is None:
            return redirect_to_login()
        return templates.TemplateResponse("add-todo.html", {"request": request, "user": user})
    except:
        return redirect_to_login()


@router.get("/edit-todo-page/{todo_id}")
async def render_edit_todo_page(request: Request, todo_id: int, db: db_dependency):
    try:
        user = await get_current_user(request.cookies.get("access_token"))
        if user is None:
            return redirect_to_login()

        todo = db.query(models.Todo).filter(models.Todo.id == todo_id).filter(models.Todo.owner_id == user.get('id')).first()
        if todo is None:
            raise HTTPException(status_code=404, detail="Todo not found")

        return templates.TemplateResponse("edit-todo.html", {"request": request, "user": user, "todo": todo})
    except:
        return redirect_to_login()


### Endpoints
@router.get("/", status_code=status.HTTP_200_OK)
async def read_all_todos(user: user_dependency, db: db_dependency):
    return db.query(models.Todo).filter(models.Todo.owner_id == user.get('id')).all()


@router.get("/{todo_id}", status_code=status.HTTP_200_OK)
async def read_todo_by_id(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
    result = db.query(models.Todo).filter(models.Todo.id == todo_id).filter(models.Todo.owner_id == user.get('id')).first()
    if result is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return result


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency, request: TodoRequest, db: db_dependency):
    # if user is None:
    #     raise HTTPException(status_code=401, detail="Unauthorized")

    todo = Todo(**request.model_dump(), owner_id=user.get('id'))
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


@router.put("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(user: user_dependency, request: TodoRequest, db: db_dependency, todo_id: int = Path(gt=0)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).filter(models.Todo.owner_id == user.get('id')).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.title = request.title
    todo.description = request.description
    todo.priority = request.priority
    todo.completed = request.completed
    db.add(todo) # not required for the update
    db.commit()


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt = 0)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).filter(models.Todo.owner_id == user.get('id')).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()