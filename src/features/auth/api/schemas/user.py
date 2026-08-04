from pydantic import BaseModel, Field, field_validator


class RegisterUserRequest(BaseModel):
    email: str
    password: str = Field(min_length=8)

    @field_validator("email")
    def validate_email(val):
        return val

    @field_validator("password")
    def validate_password(val):
        return val
