from pydantic import BaseModel, Field, field_validator
from app.config import (
    NAME_MAX_LENGTH,
    DESCRIPTION_MAX_LENGTH,
    COLOR_MAX_LENGTH,
    EMAIL_MAX_LENGTH,
    PASSWORD_MAX_LENGTH,
)
from app.validators import validate_non_empty_string, validate_email, validate_password


class ItemCreate(BaseModel):
    name: str = Field(..., max_length=NAME_MAX_LENGTH)
    description: str | None = Field(None, max_length=DESCRIPTION_MAX_LENGTH)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        return validate_non_empty_string(value, "Name")


class ItemResponse(ItemCreate):
    id: int

    class Config:
        from_attributes = True


class CatCreate(BaseModel):
    name: str = Field(..., max_length=NAME_MAX_LENGTH)
    color: str | None = Field(None, max_length=COLOR_MAX_LENGTH)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        return validate_non_empty_string(value, "Name")


class CatResponse(CatCreate):
    id: int

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    email: str = Field(..., max_length=EMAIL_MAX_LENGTH)
    password: str = Field(..., max_length=PASSWORD_MAX_LENGTH)

    @field_validator("email")
    @classmethod
    def validate_email_field(cls, value: str) -> str:
        return validate_email(value)

    @field_validator("password")
    @classmethod
    def validate_password_field(cls, value: str) -> str:
        return validate_password(value)


class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True


class LoginResponse(BaseModel):
    access_token: str