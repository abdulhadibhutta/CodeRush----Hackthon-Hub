
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.database import Base


class Contest(Base):
    __tablename__ = "contests"

    __table_args__ = (
        CheckConstraint(
            "format IN ('individual', 'team')",
            name="check_contest_format"
        ),
        CheckConstraint(
            "end_time > start_time",
            name="check_contest_times"
        ),
        CheckConstraint(
            "registration_deadline <= start_time",
            name="check_registration_deadline"
        ),
        CheckConstraint(
            "min_team_size >= 1 AND max_team_size >= min_team_size",
            name="check_team_size"
        ),
    )

    # Unique contest ID
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Basic contest information
    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Contest format: individual or team
    format: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    # Contest schedule
    start_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    end_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    registration_deadline: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    # Team size settings
    min_team_size: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False
    )

    max_team_size: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False
    )

    # Contest visibility
    is_published: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    # Admin who created the contest
    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    # Contest creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
