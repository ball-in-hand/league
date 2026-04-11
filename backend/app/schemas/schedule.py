from datetime import date, datetime
from pydantic import BaseModel


class MatchCreate(BaseModel):
    week_number: int
    date: date
    home_team_id: int
    away_team_id: int


class ScheduleResponse(BaseModel):
    id: int
    session_id: int
    generated_at: datetime
    stats: dict | None

    model_config = {"from_attributes": True}
