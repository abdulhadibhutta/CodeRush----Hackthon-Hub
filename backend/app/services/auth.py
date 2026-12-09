
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.user import User
from app.schemas.auth import UserRegister


# Hash a password before saving it
def hash_password(password: str) -> str:

    password_bytes = password.encode("utf-8")

    if len(password_bytes) > 72:
        raise ValueError("Password cannot exceed 72 bytes")

    hashed = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    )

    return hashed.decode("utf-8")


# Verify the entered password
def verify_password(password: str, hashed_password: str) -> bool:

    password_bytes = password.encode("utf-8")

    if len(password_bytes) > 72:
        return False

    hashed_bytes = hashed_password.encode("utf-8")

    return bcrypt.checkpw(
        password_bytes,
        hashed_bytes
    )


# Register a new user
def register_user(db: Session, user_data: UserRegister):

    existing_email = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_email:
        return None

    existing_username = db.query(User).filter(
        User.username == user_data.username
    ).first()

    if existing_username:
        return None

    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hash_password(user_data.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Authenticate an existing user
def authenticate_user(db: Session, email: str, password: str):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        return None

    if not user.is_active:
        return None

    if not verify_password(password, user.hashed_password):
        return None

    return user


# Generate a JWT access token
def create_access_token(user_id: int) -> str:

    expiration_time = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "exp": expiration_time
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )

    return token

# Change the current user's password
def change_user_password(
    db: Session,
    user: User,
    current_password: str,
    new_password: str
):
    if not verify_password(current_password, user.hashed_password):
        return False

    if current_password == new_password:
        raise ValueError("New password must be different")

    user.hashed_password = hash_password(new_password)

    db.commit()
    db.refresh(user)

    return True
