from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.user import User, UserRole
from app.models.session import Session, SessionTeam, SessionStatus
from app.auth.deps import require_role
from app.schemas.session import SessionCreate, SessionResponse, SessionUpdate, SessionTeamAdd

router = APIRouter()


@router.get("/by-division/{division_id}", response_model=list[SessionResponse])
async def list_sessions(
    division_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    result = await db.execute(select(Session).where(Session.division_id == division_id))
    return result.scalars().all()


@router.post("/", response_model=SessionResponse, status_code=201)
async def create_session(
    body: SessionCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    session = Session(
        division_id=body.division_id,
        name=body.name,
        start_date=body.start_date,
        end_date=body.end_date,
        status=SessionStatus.draft,
    )
    db.add(session)
    await db.flush()
    return session


@router.patch("/{session_id}", response_model=SessionResponse)
async def update_session(
    session_id: int,
    body: SessionUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(Session).where(Session.id == session_id))
    session = result.scalar_one_or_none()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    for field in ("name", "start_date", "end_date", "status"):
        val = getattr(body, field, None)
        if val is not None:
            setattr(session, field, val)
    return session


@router.post("/{session_id}/teams", status_code=201)
async def add_team_to_session(
    session_id: int,
    body: SessionTeamAdd,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    link = SessionTeam(session_id=session_id, team_id=body.team_id)
    db.add(link)
    await db.flush()
    return {"message": "Team added to session"}


@router.delete("/{session_id}", status_code=204)
async def delete_session(
    session_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(Session).where(Session.id == session_id))
    session = result.scalar_one_or_none()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    await db.delete(session)
