
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.registration import (
    RegistrationCreate,
    RegistrationResponse
)
from app.services.registration import register_for_contest


router = APIRouter(
    prefix="/api/v1/contests",
    tags=["Registrations"]
)


@router.post(
    "/{contest_id}/register",
    response_model=RegistrationResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user_for_contest(
    contest_id: int,
    registration_data: RegistrationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    registration, error = register_for_contest(
        db,
        contest_id,
        current_user.id,
        registration_data
    )

    if error:
        if error == "Contest not found":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=error
            )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error
        )

    return registration
