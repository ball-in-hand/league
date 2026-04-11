"""Bridge between the database models and the solver engine."""
from collections import defaultdict
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.match import Match
from app.models.session import Session
from app.models.league import Division, DivisionLocation, Table as DBTable
from app.models.team import Team as DBTeam
from .engine import solve, SolverTeam, SolverTable, SolverMatch


async def run_table_assignment_solver(session_id: int, db: AsyncSession) -> dict:
    """Load session data from DB, run solver, write table assignments back."""
    # Load session and division
    result = await db.execute(select(Session).where(Session.id == session_id))
    session = result.scalar_one_or_none()
    if not session:
        raise ValueError(f"Session {session_id} not found")

    # Get default location tables for this division
    result = await db.execute(
        select(DivisionLocation)
        .where(DivisionLocation.division_id == session.division_id, DivisionLocation.is_default == True)
    )
    div_location = result.scalar_one_or_none()
    if not div_location:
        raise ValueError("No default location set for this division")

    result = await db.execute(
        select(DBTable).where(DBTable.location_id == div_location.location_id)
    )
    db_tables = result.scalars().all()
    solver_tables = [SolverTable(id=t.id, name=t.name) for t in db_tables]

    # Load matches
    result = await db.execute(
        select(Match).where(Match.session_id == session_id).order_by(Match.week_number)
    )
    db_matches = result.scalars().all()

    # Build team lookup
    team_ids = set()
    for m in db_matches:
        team_ids.add(m.home_team_id)
        team_ids.add(m.away_team_id)

    result = await db.execute(select(DBTeam).where(DBTeam.id.in_(team_ids)))
    db_teams = {t.id: SolverTeam(id=t.id, name=t.name) for t in result.scalars().all()}

    # Group matches by week
    matches_by_week: dict[int, list[SolverMatch]] = defaultdict(list)
    match_lookup: dict[int, Match] = {}

    for m in db_matches:
        solver_match = SolverMatch(
            id=m.id,
            home=db_teams[m.home_team_id],
            away=db_teams[m.away_team_id],
            week_number=m.week_number,
        )
        matches_by_week[m.week_number].append(solver_match)
        match_lookup[m.id] = m

    # Run solver
    stats = solve(matches_by_week, solver_tables)

    # Write assignments back to DB
    for match_id, table_id in stats.get("assignments", {}).items():
        db_match = match_lookup.get(match_id)
        if db_match:
            db_match.table_id = table_id

    return stats
