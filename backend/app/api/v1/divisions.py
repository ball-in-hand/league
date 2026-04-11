from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.user import User, UserRole
from app.models.league import Division, League
from app.auth.deps import require_role
from app.schemas.division import DivisionCreate, DivisionResponse, DivisionUpdate

router = APIRouter()


@router.get("/by-league/{league_id}", response_model=list[DivisionResponse])
async def list_divisions(
    league_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(Division).where(Division.league_id == league_id))
    return result.scalars().all()


@router.post("/", response_model=DivisionResponse, status_code=201)
async def create_division(
    body: DivisionCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(League).where(League.id == body.league_id))
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="League not found")
    division = Division(league_id=body.league_id, name=body.name, format=body.format)
    db.add(division)
    await db.flush()
    return division


@router.patch("/{division_id}", response_model=DivisionResponse)
async def update_division(
    division_id: int,
    body: DivisionUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(Division).where(Division.id == division_id))
    division = result.scalar_one_or_none()
    if not division:
        raise HTTPException(status_code=404, detail="Division not found")
    if body.name is not None:
        division.name = body.name
    if body.format is not None:
        division.format = body.format
    return division


@router.delete("/{division_id}", status_code=204)
async def delete_division(
    division_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(Division).where(Division.id == division_id))
    division = result.scalar_one_or_none()
    if not division:
        raise HTTPException(status_code=404, detail="Division not found")
    await db.delete(division)
