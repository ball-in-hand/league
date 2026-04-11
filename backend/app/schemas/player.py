from pydantic import BaseModel


class PlayerCreate(BaseModel):
    name: str
    user_id: int | None = None


class PlayerResponse(BaseModel):
    id: int
    name: str
    user_id: int | None

    model_config = {"from_attributes": True}


class TeamPlayerCreate(BaseModel):
    team_id: int
    player_id: int
    session_id: int
