from datetime import datetime
from pydantic import BaseModel
from app.models.user import UserRole


class UserResponse(BaseModel):
    id: int
    email: str
    name: str
    avatar_url: str | None
    role: UserRole
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class UserRoleUpdate(BaseModel):
    role: UserRole


class UserActiveUpdate(BaseModel):
    is_active: bool


class UserListResponse(BaseModel):
    users: list[UserResponse]
    total: int
    page: int
    page_size: int
