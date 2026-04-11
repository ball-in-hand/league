from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.user import User, UserRole
from app.models.team import Player, TeamPlayer
from app.auth.deps import require_role
from app.schemas.player import PlayerCreate, PlayerResponse, TeamPlayerCreate

router = APIRouter()


@router.get("/", response_model=list[PlayerResponse])
async def list_players(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    result = await db.execute(select(Player))
    return result.scalars().all()


@router.post("/", response_model=PlayerResponse, status_code=201)
async def create_player(
    body: PlayerCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    player = Player(name=body.name, user_id=body.user_id)
    db.add(player)
    await db.flush()
    return player


@router.post("/assign", status_code=201)
async def assign_player_to_team(
    body: TeamPlayerCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    """Assign a player to a team for a session. Enforces one-team-per-session."""
    link = TeamPlayer(team_id=body.team_id, player_id=body.player_id, session_id=body.session_id)
    db.add(link)
    try:
        await db.flush()
    except Exception:
        raise HTTPException(status_code=409, detail="Player already assigned to a team in this session")
    return {"message": "Player assigned to team"}
