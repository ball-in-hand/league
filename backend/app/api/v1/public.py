from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db import get_db
from app.models.session import Session
from app.models.match import Match
from app.models.league import Division
from app.schemas.public import PublicScheduleResponse, PublicMatchResponse

router = APIRouter()


@router.get("/divisions/{division_id}/schedule", response_model=PublicScheduleResponse)
async def get_public_schedule(division_id: int, db: AsyncSession = Depends(get_db)):
    """Public endpoint — no auth required. Returns the active session schedule for a division."""
    result = await db.execute(
        select(Session)
        .where(Session.division_id == division_id, Session.status == "active")
        .options(selectinload(Session.matches))
    )
    session = result.scalar_one_or_none()
    if not session:
        raise HTTPException(status_code=404, detail="No active session for this division")

    result = await db.execute(
        select(Match)
        .where(Match.session_id == session.id)
        .order_by(Match.week_number, Match.date)
    )
    matches = result.scalars().all()

    return PublicScheduleResponse(
        session_name=session.name,
        division_id=division_id,
        matches=[
            PublicMatchResponse(
                week_number=m.week_number,
                date=m.date,
                home_team_id=m.home_team_id,
                away_team_id=m.away_team_id,
                table_id=m.table_id,
                status=m.status.value,
            )
            for m in matches
        ],
    )
