from typing import Optional
from pydantic import BaseModel, Field, EmailStr


class UserCreate(BaseModel):
    username: str = Field(description="Username")
    password: str = Field(description="Password", min_length=8)
    email: EmailStr = Field(description="Email address")
    phone_number: str = Field(description="Phone number", pattern=r"^[0-9]{10}$")

class UserUpdate(BaseModel):
    username: Optional[str] = Field(description="Username",default=None)
    phone_number: Optional[str] = Field(description="Phone number", default=None)
