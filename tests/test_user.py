from fastapi import status
from db import get_db
from routers.user import get_current_user
from .utils import *


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_read_user(test_user):
    response = client.get("/user/")
    assert response.status_code == status.HTTP_200_OK

    db = TestingSessionLocal()
    user = db.query(User).filter(User.id == 1).first()
    assert user.username == "teazmaj"
    assert user.role == "admin"
    db.close()


def test_update_password_success(test_user):
    response = client.put("/user/change-password", json={
        "old_password": "password",
        "new_password": "newpassword123"
    })
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Password changed successfully"}


def test_update_password_incorrect_current_password(test_user):
    response = client.put("/user/change-password", json={
        "old_password": "wrongpassword",
        "new_password": "newpassword123"
    })
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Invalid old password"}


def test_update_user_info(test_user):
    response = client.put("/user/update-number?new_number=0619988777")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Phone number updated successfully"}
