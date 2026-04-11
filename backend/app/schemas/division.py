from pydantic import BaseModel


class DivisionCreate(BaseModel):
    league_id: int
    name: str
    format: str


class DivisionUpdate(BaseModel):
    name: str | None = None
    format: str | None = None


class DivisionResponse(BaseModel):
    id: int
    league_id: int
    name: str
    format: str

    model_config = {"from_attributes": True}
