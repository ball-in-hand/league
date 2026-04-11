from datetime import date
from pydantic import BaseModel


class PublicMatchResponse(BaseModel):
    week_number: int
    date: date
    home_team_id: int
    away_team_id: int
    table_id: int | None
    status: str


class PublicScheduleResponse(BaseModel):
    session_name: str
    division_id: int
    matches: list[PublicMatchResponse]
