from fastapi import FastAPI, status
import models
from db import engine
from routers import auth, todo, admin, user
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

app = FastAPI()
app.include_router(auth.router)
app.include_router(todo.router)
app.include_router(admin.router)
app.include_router(user.router)

"""
Database Builder (bridge between Python classes and actual SQLite file)

This line tells SQLAlchemy to look at all classes that inherit from "Base" (in models.py)
and create the corresponding tables in the database (todos.db) if they don't already exist.

1.  models.Base: This is the "parent" class you created in db.py. Every class you make (like class Todo(Base)) 
    "registers" itself with this Base.
2.  .metadata: This is an object that keeps a list of every table, column, and data type you've defined in your Python 
    code. It’s like a blueprint.
3.  .create_all(...): This is the action. It tells SQLAlchemy: "Look at my blueprints (metadata) and check the database.
    If any tables are missing, create them right now."
4.  bind=engine: This tells the builder where to build the tables. It uses your engine (which points to todos.db) to 
    know which database file to use.
    
- If todos.db doesn't exist: This line will create the file and the tables.
- If todos.db exists but is empty: It creates the tables.
- If the tables already exist: It does nothing.

Crucially: If you change a column (e.g., rename title to header) and restart your app, this line will NOT update your 
database. It only adds new tables; it never modifies existing ones. For those kinds of changes, you would eventually 
need a tool called Alembic.
"""
models.Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home_html():
    return RedirectResponse(url="/todo/todo-page", status_code=status.HTTP_302_FOUND)

# @app.get("/")
# def read_all():
#     return []

@app.get("/health")
def health_check():
    return {'status': 'Healthy'}