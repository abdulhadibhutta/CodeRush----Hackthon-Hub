
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_admin_user
from app.models.user import User
from app.schemas.contest import ContestCreate, ContestResponse
from app.services.contest import (
    create_contest,
    get_published_contests,
    get_published_contest_by_id,
    get_all_contests,
    update_contest,
    set_contest_published
)


router = APIRouter(
    prefix="/api/v1/contests",
    tags=["Contests"]
)


@router.post(
    "/",
    response_model=ContestResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_contest(
    contest_data: ContestCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    return create_contest(
        db,
        contest_data,
        admin.id
    )


@router.get(
    "/",
    response_model=list[ContestResponse]
)
def list_contests(
    db: Session = Depends(get_db)
):
    return get_published_contests(db)


@router.get(
    "/admin/all",
    response_model=list[ContestResponse]
)
def list_all_contests(
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    return get_all_contests(db)


@router.get(
    "/{contest_id}",
    response_model=ContestResponse
)
def contest_details(
    contest_id: int,
    db: Session = Depends(get_db)
):
    contest = get_published_contest_by_id(
        db,
        contest_id
    )

    if contest is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contest not found"
        )

    return contest


@router.put(
    "/{contest_id}",
    response_model=ContestResponse
)
def update_existing_contest(
    contest_id: int,
    contest_data: ContestCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    contest = update_contest(
        db,
        contest_id,
        contest_data
    )

    if contest is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contest not found"
        )

    return contest


@router.patch(
    "/{contest_id}/publish",
    response_model=ContestResponse
)
def publish_or_unpublish_contest(
    contest_id: int,
    is_published: bool,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    contest = set_contest_published(
        db,
        contest_id,
        is_published
    )

    if contest is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contest not found"
        )

    return contest
