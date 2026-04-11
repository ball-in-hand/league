from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db import get_db
from app.models.user import User, UserRole
from app.models.league import League
from app.auth.deps import get_current_user, require_role
from app.schemas.league import LeagueCreate, LeagueResponse, LeagueUpdate

router = APIRouter()


@router.get("/", response_model=list[LeagueResponse])
async def list_leagues(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    if user.role == UserRole.admin:
        result = await db.execute(select(League))
    else:
        result = await db.execute(select(League).where(League.owner_id == user.id))
    return result.scalars().all()


@router.post("/", response_model=LeagueResponse, status_code=201)
async def create_league(
    body: LeagueCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    league = League(name=body.name, owner_id=user.id)
    db.add(league)
    await db.flush()
    return league


@router.get("/{league_id}", response_model=LeagueResponse)
async def get_league(league_id: int, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await db.execute(
        select(League).where(League.id == league_id).options(selectinload(League.divisions))
    )
    league = result.scalar_one_or_none()
    if not league:
        raise HTTPException(status_code=404, detail="League not found")
    return league


@router.patch("/{league_id}", response_model=LeagueResponse)
async def update_league(
    league_id: int,
    body: LeagueUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(League).where(League.id == league_id))
    league = result.scalar_one_or_none()
    if not league:
        raise HTTPException(status_code=404, detail="League not found")
    if user.role != UserRole.admin and league.owner_id != user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    if body.name is not None:
        league.name = body.name
    return league


@router.delete("/{league_id}", status_code=204)
async def delete_league(
    league_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(League).where(League.id == league_id))
    league = result.scalar_one_or_none()
    if not league:
        raise HTTPException(status_code=404, detail="League not found")
    if user.role != UserRole.admin and league.owner_id != user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    await db.delete(league)
