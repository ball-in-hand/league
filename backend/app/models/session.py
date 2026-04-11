import enum
from datetime import date
from sqlalchemy import String, ForeignKey, Date, Enum, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base, TimestampMixin


class SessionStatus(str, enum.Enum):
    draft = "draft"
    active = "active"
    complete = "complete"


class Session(Base, TimestampMixin):
    __tablename__ = "sessions"

    id: Mapped[int] = mapped_column(primary_key=True)
    division_id: Mapped[int] = mapped_column(ForeignKey("divisions.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(255))
    start_date: Mapped[date] = mapped_column(Date)
    end_date: Mapped[date] = mapped_column(Date)
    status: Mapped[SessionStatus] = mapped_column(Enum(SessionStatus), default=SessionStatus.draft)

    division: Mapped["Division"] = relationship(back_populates="sessions")
    teams: Mapped[list["SessionTeam"]] = relationship(back_populates="session", cascade="all, delete-orphan")
    matches: Mapped[list["Match"]] = relationship(back_populates="session", cascade="all, delete-orphan")
    schedules: Mapped[list["Schedule"]] = relationship(back_populates="session", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Session {self.name} ({self.status.value})>"


class SessionTeam(Base):
    __tablename__ = "session_teams"
    __table_args__ = (
        UniqueConstraint("session_id", "team_id", name="uq_session_team"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id", ondelete="CASCADE"))
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id", ondelete="CASCADE"))

    session: Mapped["Session"] = relationship(back_populates="teams")
    team: Mapped["Team"] = relationship()
