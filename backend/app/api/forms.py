from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.form_record import (
    FormRecordCreate,
    FormRecordResponse
)
from app.services.form_record import (
    create_form_record,
    get_user_form_records
)


router = APIRouter(
    prefix="/api/v1/forms",
    tags=["Forms"]
)


@router.post(
    "/",
    response_model=FormRecordResponse,
    status_code=status.HTTP_201_CREATED
)
def submit_form(
    form_data: FormRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_form_record(
        db,
        current_user.id,
        form_data
    )


@router.get(
    "/",
    response_model=list[FormRecordResponse]
)
def get_my_forms(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_form_records(
        db,
        current_user.id
    )
