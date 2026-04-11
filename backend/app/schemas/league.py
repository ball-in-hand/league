from pydantic import BaseModel


class LeagueCreate(BaseModel):
    name: str


class LeagueUpdate(BaseModel):
    name: str | None = None


class LeagueResponse(BaseModel):
    id: int
    name: str
    owner_id: int

    model_config = {"from_attributes": True}
