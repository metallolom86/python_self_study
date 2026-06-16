from pydantic import BaseModel, Field, field_validator

class ItemCreate(BaseModel):
    name:  str = Field(..., max_length=50)
    description: str | None = Field(None, max_length=255)

    @field_validator("name")
    def name_not_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Name cannot be empty or whitespace")
        return value

class ItemResponse(ItemCreate):
    id: int

    class Config:
        from_attributes = True

class CatCreate(BaseModel):
    name: str = Field(..., max_length=50)
    color: str | None = Field(None, max_length=255)

    @field_validator("name")
    def name_not_empty(cls,  value: str) -> str:
        if not value.strip():
            raise ValueError("Name cannot be empty or whitespace")
        return value

class CatResponse(CatCreate):
    id: int

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)


class UserResponse(UserCreate):
    id: int

    class Config:
        from_attributes = True


class LoginResponse(BaseModel):
    access_token: str