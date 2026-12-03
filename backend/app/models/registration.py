
from datetime import datetime, timezone

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Registration(Base):
    __tablename__ = "registrations"

    __table_args__ = (
        UniqueConstraint(
            "contest_id",
            "user_id",
            name="unique_user_contest_registration"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    contest_id: Mapped[int] = mapped_column(
        ForeignKey("contests.id"),
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    team_name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    registered_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    members = relationship(
        "TeamMember",
        back_populates="registration",
        cascade="all, delete-orphan"
    )


class TeamMember(Base):
    __tablename__ = "team_members"

    __table_args__ = (
        UniqueConstraint(
            "registration_id",
            "email",
            name="unique_registration_member_email"
        ),
        CheckConstraint(
            "length(name) >= 2",
            name="check_member_name"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    registration_id: Mapped[int] = mapped_column(
        ForeignKey("registrations.id"),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    registration = relationship(
        "Registration",
        back_populates="members"
    )
