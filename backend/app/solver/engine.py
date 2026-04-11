"""Table assignment solver — ported from tableAssignments-python.

Core algorithm unchanged: exhaustive permutation search with fairness scoring.
Adapted to work with database models instead of CSV/dataclass inputs.
"""
from __future__ import annotations
from collections import defaultdict
from itertools import permutations
from dataclasses import dataclass


@dataclass
class SolverTeam:
    id: int
    name: str


@dataclass
class SolverTable:
    id: int
    name: str


@dataclass
class SolverMatch:
    id: int
    home: SolverTeam
    away: SolverTeam
    week_number: int
    assigned_table: SolverTable | None = None

    def involves(self, team: SolverTeam) -> bool:
        return self.home.id == team.id or self.away.id == team.id


def solve(
    matches_by_week: dict[int, list[SolverMatch]],
    tables: list[SolverTable],
    bye_team: SolverTeam | None = None,
) -> dict:
    """Assign tables to matches across all weeks.

    Args:
        matches_by_week: {week_number: [SolverMatch, ...]}
        tables: Available tables at the venue
        bye_team: Team with a bye (excluded from active matches)

    Returns:
        Dict with solve stats and per-match table assignments.
    """
    usage: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
    stats = {"consecutive_violations": 0, "weeks_solved": 0, "assignments": {}}

    sorted_weeks = sorted(matches_by_week.keys())

    for i, week_num in enumerate(sorted_weeks):
        week_matches = matches_by_week[week_num]

        active = [
            m for m in week_matches
            if not (bye_team and (m.home.id == bye_team.id or m.away.id == bye_team.id))
        ]

        if not active:
            continue

        available_tables = tables[:len(active)]
        prev_matches = matches_by_week[sorted_weeks[i - 1]] if i > 0 else None

        best = _find_best_assignment(active, available_tables, tables, prev_matches, bye_team, usage)

        violations = 0
        for match, table in best:
            match.assigned_table = table
            usage[match.home.id][table.id] += 1
            usage[match.away.id][table.id] += 1
            stats["assignments"][match.id] = table.id

            if prev_matches and _is_consecutive(match, table, prev_matches, bye_team):
                violations += 1

        stats["consecutive_violations"] += violations
        stats["weeks_solved"] += 1

    stats["fairness"] = _compute_fairness(usage, tables)
    return stats


def _find_best_assignment(
    matches: list[SolverMatch],
    tables: list[SolverTable],
    all_tables: list[SolverTable],
    prev_matches: list[SolverMatch] | None,
    bye_team: SolverTeam | None,
    usage: dict[int, dict[int, int]],
) -> list[tuple[SolverMatch, SolverTable]]:
    all_table_ids = [t.id for t in all_tables]
    best_score = float("inf")
    best: list[tuple[SolverMatch, SolverTable]] = []

    for perm in permutations(tables, len(matches)):
        pairs = list(zip(matches, perm))
        score = _score_assignment(pairs, prev_matches, bye_team, usage, all_table_ids)
        if score < best_score:
            best_score = score
            best = pairs

    return best


def _score_assignment(
    pairs: list[tuple[SolverMatch, SolverTable]],
    prev_matches: list[SolverMatch] | None,
    bye_team: SolverTeam | None,
    usage: dict[int, dict[int, int]],
    all_table_ids: list[int],
) -> float:
    score = 0.0

    sim_usage: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
    for tid, table_counts in usage.items():
        for tbl_id, count in table_counts.items():
            sim_usage[tid][tbl_id] = count

    for match, table in pairs:
        sim_usage[match.home.id][table.id] += 1
        sim_usage[match.away.id][table.id] += 1

        if prev_matches and _is_consecutive(match, table, prev_matches, bye_team):
            score += 1000

    involved = set()
    for match, _ in pairs:
        involved.add(match.home.id)
        involved.add(match.away.id)

    for tid in involved:
        counts = [sim_usage[tid].get(tbl_id, 0) for tbl_id in all_table_ids]
        spread = max(counts) - min(counts)
        score += spread * spread

    return score


def _is_consecutive(
    match: SolverMatch,
    table: SolverTable,
    prev_matches: list[SolverMatch],
    bye_team: SolverTeam | None,
) -> bool:
    for prev in prev_matches:
        if bye_team and (prev.home.id == bye_team.id or prev.away.id == bye_team.id):
            continue
        if prev.assigned_table and prev.assigned_table.id == table.id:
            if prev.involves(match.home) or prev.involves(match.away):
                return True
    return False


def _compute_fairness(
    usage: dict[int, dict[int, int]],
    tables: list[SolverTable],
) -> dict:
    report = {}
    max_spread = 0
    table_ids = [t.id for t in tables]

    for team_id, table_counts in usage.items():
        counts = [table_counts.get(tid, 0) for tid in table_ids]
        if counts:
            spread = max(counts) - min(counts)
            max_spread = max(max_spread, spread)
            report[str(team_id)] = {
                "counts": {str(tid): table_counts.get(tid, 0) for tid in table_ids},
                "total": sum(counts),
                "spread": spread,
            }

    report["_max_spread"] = max_spread
    return report
