
from pydantic import BaseModel, Field, EmailStr


class TeamMemberCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr


class RegistrationCreate(BaseModel):
    team_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    members: list[TeamMemberCreate] = Field(
        default_factory=list
    )


class TeamMemberResponse(BaseModel):
    id: int
    name: str
    email: str

    model_config = {"from_attributes": True}


class RegistrationResponse(BaseModel):
    id: int
    contest_id: int
    user_id: int
    team_name: str | None
    registered_at: object
    members: list[TeamMemberResponse]

    model_config = {"from_attributes": True}
