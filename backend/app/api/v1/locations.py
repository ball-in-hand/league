from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.user import User, UserRole
from app.models.league import Location, Table, DivisionLocation
from app.auth.deps import require_role
from app.schemas.location import (
    LocationCreate, LocationResponse, LocationUpdate,
    TableCreate, TableResponse,
    DivisionLocationCreate, DivisionLocationResponse,
)

router = APIRouter()


@router.get("/", response_model=list[LocationResponse])
async def list_locations(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    result = await db.execute(select(Location))
    return result.scalars().all()


@router.post("/", response_model=LocationResponse, status_code=201)
async def create_location(
    body: LocationCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    location = Location(name=body.name, address=body.address, contact_info=body.contact_info)
    db.add(location)
    await db.flush()
    return location


@router.patch("/{location_id}", response_model=LocationResponse)
async def update_location(
    location_id: int,
    body: LocationUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(Location).where(Location.id == location_id))
    location = result.scalar_one_or_none()
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    for field in ("name", "address", "contact_info"):
        val = getattr(body, field, None)
        if val is not None:
            setattr(location, field, val)
    return location


# --- Tables within a location ---

@router.post("/{location_id}/tables", response_model=TableResponse, status_code=201)
async def add_table(
    location_id: int,
    body: TableCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    result = await db.execute(select(Location).where(Location.id == location_id))
    if not result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Location not found")
    table = Table(location_id=location_id, name=body.name)
    db.add(table)
    await db.flush()
    return table


@router.get("/{location_id}/tables", response_model=list[TableResponse])
async def list_tables(
    location_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo, UserRole.dr)),
):
    result = await db.execute(select(Table).where(Table.location_id == location_id))
    return result.scalars().all()


@router.delete("/tables/{table_id}", status_code=204)
async def delete_table(
    table_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    result = await db.execute(select(Table).where(Table.id == table_id))
    table = result.scalar_one_or_none()
    if not table:
        raise HTTPException(status_code=404, detail="Table not found")
    await db.delete(table)


# --- Division-Location links ---

@router.post("/division-link", response_model=DivisionLocationResponse, status_code=201)
async def link_division_location(
    body: DivisionLocationCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(require_role(UserRole.admin, UserRole.lo)),
):
    link = DivisionLocation(
        division_id=body.division_id,
        location_id=body.location_id,
        is_default=body.is_default,
    )
    db.add(link)
    await db.flush()
    return link
