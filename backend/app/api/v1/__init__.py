from fastapi import APIRouter
from .auth import router as auth_router
from .users import router as users_router
from .leagues import router as leagues_router
from .divisions import router as divisions_router
from .locations import router as locations_router
from .sessions import router as sessions_router
from .teams import router as teams_router
from .players import router as players_router
from .schedules import router as schedules_router
from .public import router as public_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(users_router, prefix="/users", tags=["users"])
api_router.include_router(leagues_router, prefix="/leagues", tags=["leagues"])
api_router.include_router(divisions_router, prefix="/divisions", tags=["divisions"])
api_router.include_router(locations_router, prefix="/locations", tags=["locations"])
api_router.include_router(sessions_router, prefix="/sessions", tags=["sessions"])
api_router.include_router(teams_router, prefix="/teams", tags=["teams"])
api_router.include_router(players_router, prefix="/players", tags=["players"])
api_router.include_router(schedules_router, prefix="/schedules", tags=["schedules"])
api_router.include_router(public_router, prefix="/public", tags=["public"])
