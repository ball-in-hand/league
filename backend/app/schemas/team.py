from pydantic import BaseModel


class TeamCreate(BaseModel):
    name: str


class TeamUpdate(BaseModel):
    name: str | None = None


class TeamResponse(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
