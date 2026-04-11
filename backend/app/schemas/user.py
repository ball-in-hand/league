from pydantic import BaseModel
from app.models.user import UserRole


class UserResponse(BaseModel):
    id: int
    email: str
    name: str
    avatar_url: str | None
    role: UserRole

    model_config = {"from_attributes": True}


class UserRoleUpdate(BaseModel):
    role: UserRole
