from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker
from db import Base
import pytest
from sqlalchemy import text
from fastapi.testclient import TestClient
from main import app
from models import Todo, User
from routers.auth import bcrypt_context


DATABASE_URL = "sqlite:///test.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}, poolclass=StaticPool)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user():
    return {"username": "teazmaj", "id": 1, "role": "admin"}


client = TestClient(app)


@pytest.fixture
def test_todo():
    todo = Todo(title="Test Todo", description="This is a test todo", priority=1, completed=False, owner_id=1)

    db = TestingSessionLocal()
    db.add(todo)
    db.commit()
    db.refresh(todo)

    yield todo

    with engine.connect() as conn:
        conn.execute(text("DELETE FROM todo;"))
        conn.commit()



@pytest.fixture
def test_user():
    user = User(
        username="teazmaj",
        email="tea.dogandzic@outlook.com",
        first_name="Tea",
        last_name="Dogandzic",
        hashed_password=bcrypt_context.hash("password"),
        role="admin",
        is_active=True,
        phone_number="0612233444"
    )

    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    db.refresh(user)

    yield user

    with engine.connect() as conn:
        conn.execute(text("DELETE FROM 'user';"))
        conn.commit()