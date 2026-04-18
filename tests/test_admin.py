from fastapi import status
from db import get_db
from routers.admin import get_current_user
from .utils import *


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_read_all_authenticated(test_todo):
    response = client.get("/admin/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{"id": 1, "title": "Test Todo", "description": "This is a test todo", "priority": 1, "completed": False, "owner_id": 1}]


def test_delete_todo(test_todo):
    response = client.delete("/admin/todo/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    item = db.query(Todo).filter(Todo.id == 1).first()
    assert item is None
    db.close()


def test_delete_nonexistent_todo():
    response = client.delete("/admin/todo/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "Todo not found"}