from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    token: str
    role: str

class ChangePassword(BaseModel):
    old_password: str
    new_password: str