from datetime import date
from pydantic import BaseModel
from app.models.session import SessionStatus


class SessionCreate(BaseModel):
    division_id: int
    name: str
    start_date: date
    end_date: date


class SessionUpdate(BaseModel):
    name: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: SessionStatus | None = None


class SessionResponse(BaseModel):
    id: int
    division_id: int
    name: str
    start_date: date
    end_date: date
    status: SessionStatus

    model_config = {"from_attributes": True}


class SessionTeamAdd(BaseModel):
    team_id: int
