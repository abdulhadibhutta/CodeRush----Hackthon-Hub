
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ContestCreate(BaseModel):

    title: str = Field(min_length=3, max_length=150)
    description: str

    format: Literal["individual", "team"]

    start_time: datetime
    end_time: datetime
    registration_deadline: datetime

    min_team_size: int = Field(default=1, ge=1)
    max_team_size: int = Field(default=1, ge=1)

    @model_validator(mode="after")
    def validate_contest(self):

        if self.start_time.tzinfo is None or self.end_time.tzinfo is None or self.registration_deadline.tzinfo is None:
            raise ValueError("All contest dates must include a timezone")

        if self.end_time <= self.start_time:
            raise ValueError("End time must be after start time")

        if self.registration_deadline > self.start_time:
            raise ValueError("Registration deadline cannot be after contest start")

        if self.format == "individual":
            if self.min_team_size != 1 or self.max_team_size != 1:
                raise ValueError("Individual contests must have team size 1")

        if self.max_team_size < self.min_team_size:
            raise ValueError("Maximum team size cannot be smaller than minimum team size")

        return self


class ContestResponse(BaseModel):

    id: int
    title: str
    description: str
    format: str

    start_time: datetime
    end_time: datetime
    registration_deadline: datetime

    min_team_size: int
    max_team_size: int
    is_published: bool
    created_by: int

    model_config = ConfigDict(from_attributes=True)
