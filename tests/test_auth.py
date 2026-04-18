from db import get_db
from routers.auth import authenticate_user, create_access_token, SECRET_KEY, ALGORITHM, get_current_user
from .utils import *
from jose import jwt
from datetime import timedelta
import pytest
from fastapi import HTTPException


app.dependency_overrides[get_db] = override_get_db


def test_authenticate_user(test_user):
    db = TestingSessionLocal()

    authenticated_user = authenticate_user(db=db, username=test_user.username, password="password")
    assert authenticated_user is not None
    assert authenticated_user.username == test_user.username

    authenticated_user = authenticate_user(db=db, username="wronguser", password="password")
    assert authenticated_user is False


def test_create_access_token(test_user):
    token = create_access_token(test_user.username, test_user.id, test_user.role, timedelta(days=30))
    decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"verify_signature": False})
    assert decoded["sub"] == test_user.username
    assert decoded["id"] == test_user.id
    assert decoded["role"] == test_user.role


@pytest.mark.asyncio
async def test_get_current_user_valid_token(test_user):
    token = create_access_token(test_user.username, test_user.id, test_user.role, timedelta(days=30))
    current_user = await get_current_user(token)
    assert current_user == {"username": test_user.username, "id": test_user.id, "role": test_user.role}


@pytest.mark.asyncio
async def test_get_current_user_missing_payload():
    encode = {"role": "admin"}
    token = jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(token)

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Invalid token"