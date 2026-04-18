from pydantic import BaseModel, Field

"""
Pydantic models for request and response data
"""

class CreateUserRequest(BaseModel):
    username: str = Field(min_length=3, max_length=255)
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=3, max_length=255)
    role: str = Field(default="user")
    first_name: str = Field(min_length=3, max_length=255)
    last_name: str = Field(min_length=3, max_length=255)
    phone_number: str = Field(min_length=3, max_length=255)


class TodoRequest(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=3, max_length=255, default=None)
    priority: int = Field(ge=1, le=5)
    completed: bool = Field(default=False)


class ChangePasswordRequest(BaseModel):
    old_password: str = Field(min_length=3, max_length=255)
    new_password: str = Field(min_length=3, max_length=255)


# Response models
class Token(BaseModel):
    access_token: str
    token_type: str
