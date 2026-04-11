from sqlalchemy import String, ForeignKey, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base, TimestampMixin


class League(Base, TimestampMixin):
    __tablename__ = "leagues"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    owner: Mapped["User"] = relationship()
    divisions: Mapped[list["Division"]] = relationship(back_populates="league", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<League {self.name}>"


class Division(Base, TimestampMixin):
    __tablename__ = "divisions"

    id: Mapped[int] = mapped_column(primary_key=True)
    league_id: Mapped[int] = mapped_column(ForeignKey("leagues.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(255))
    format: Mapped[str] = mapped_column(String(50))  # 8-ball, 9-ball, 10-ball

    league: Mapped["League"] = relationship(back_populates="divisions")
    locations: Mapped[list["DivisionLocation"]] = relationship(back_populates="division", cascade="all, delete-orphan")
    sessions: Mapped[list["Session"]] = relationship(back_populates="division", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Division {self.name} ({self.format})>"


class Location(Base, TimestampMixin):
    __tablename__ = "locations"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    address: Mapped[str | None] = mapped_column(String(500))
    contact_info: Mapped[str | None] = mapped_column(String(500))

    tables: Mapped[list["Table"]] = relationship(back_populates="location", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Location {self.name}>"


class Table(Base):
    __tablename__ = "tables"

    id: Mapped[int] = mapped_column(primary_key=True)
    location_id: Mapped[int] = mapped_column(ForeignKey("locations.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(50))  # Alphanumeric: "A", "B", "1", "2-3"

    location: Mapped["Location"] = relationship(back_populates="tables")

    def __repr__(self) -> str:
        return f"<Table {self.name}>"


class DivisionLocation(Base):
    __tablename__ = "division_locations"
    __table_args__ = (
        UniqueConstraint("division_id", "location_id", name="uq_division_location"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    division_id: Mapped[int] = mapped_column(ForeignKey("divisions.id", ondelete="CASCADE"))
    location_id: Mapped[int] = mapped_column(ForeignKey("locations.id", ondelete="CASCADE"))
    is_default: Mapped[bool] = mapped_column(default=False)

    division: Mapped["Division"] = relationship(back_populates="locations")
    location: Mapped["Location"] = relationship()
