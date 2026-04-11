from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db import get_db
from app.models.user import User, UserRole
from app.models.session import Session
from app.models.match import Match, Schedule
from app.auth.deps import require_role
from app.solver.service import run_table_assignment_solver
from app.schemas.schedule import ScheduleResponse, MatchCreate

router = APIRouter()


@router.post("/{session_id}/matches", status_code=201)
async def upload_matches(
    session_id: int,
    matches: list[MatchCreate],
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    """Upload match pairings (from LO) for a session."""
    result = await db.execute(select(Session).where(Session.id == session_id))
    session = result.scalar_one_or_none()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    db_matches = [
        Match(
            session_id=session_id,
            week_number=m.week_number,
            date=m.date,
            home_team_id=m.home_team_id,
            away_team_id=m.away_team_id,
        )
        for m in matches
    ]
    db.add_all(db_matches)
    await db.flush()
    return {"message": f"{len(db_matches)} matches created"}


@router.post("/{session_id}/solve", response_model=ScheduleResponse)
async def solve_table_assignments(
    session_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    """Run the table assignment solver for a session."""
    stats = await run_table_assignment_solver(session_id, db)

    schedule = Schedule(session_id=session_id, stats=stats)
    db.add(schedule)
    await db.flush()

    return schedule


@router.get("/{session_id}", response_model=ScheduleResponse)
async def get_schedule(
    session_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    result = await db.execute(
        select(Schedule).where(Schedule.session_id == session_id).order_by(Schedule.generated_at.desc())
    )
    schedule = result.scalar_one_or_none()
    if not schedule:
        raise HTTPException(status_code=404, detail="No schedule generated for this session")
    return schedule
