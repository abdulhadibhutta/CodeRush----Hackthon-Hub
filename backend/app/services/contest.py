
from sqlalchemy.orm import Session

from app.models.contest import Contest
from app.schemas.contest import ContestCreate


def create_contest(
    db: Session,
    contest_data: ContestCreate,
    admin_id: int
):
    new_contest = Contest(
        **contest_data.model_dump(),
        created_by=admin_id
    )

    db.add(new_contest)
    db.commit()
    db.refresh(new_contest)

    return new_contest


def get_published_contests(db: Session):
    return db.query(Contest).filter(
        Contest.is_published == True
    ).order_by(
        Contest.start_time.asc()
    ).all()


def get_published_contest_by_id(
    db: Session,
    contest_id: int
):
    return db.query(Contest).filter(
        Contest.id == contest_id,
        Contest.is_published == True
    ).first()


def get_all_contests(db: Session):
    return db.query(Contest).order_by(
        Contest.created_at.desc()
    ).all()


def update_contest(
    db: Session,
    contest_id: int,
    contest_data: ContestCreate
):
    contest = db.query(Contest).filter(
        Contest.id == contest_id
    ).first()

    if contest is None:
        return None

    updated_data = contest_data.model_dump()

    for field, value in updated_data.items():
        setattr(contest, field, value)

    db.commit()
    db.refresh(contest)

    return contest


def set_contest_published(
    db: Session,
    contest_id: int,
    is_published: bool
):
    contest = db.query(Contest).filter(
        Contest.id == contest_id
    ).first()

    if contest is None:
        return None

    contest.is_published = is_published

    db.commit()
    db.refresh(contest)

    return contest
