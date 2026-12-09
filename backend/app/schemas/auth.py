from pydantic import BaseModel, ConfigDict, Field

# Schema for user registration
class UserRegister(BaseModel):

    username: str = Field(min_length=3, max_length=50)
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=8, max_length=128)


# Schema for user login
class UserLogin(BaseModel):

    email: str
    password: str


# Schema for returning user information
class UserResponse(BaseModel):

    id: int
    username: str
    email: str
    role: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

# Schema for changing password
class ChangePassword(BaseModel):

    current_password: str
    new_password: str = Field(min_length=8, max_length=128)