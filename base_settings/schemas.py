from pydantic import BaseModel, EmailStr

class SBaseSetting(BaseModel):
    id: int
    instagram: str
    facebook: str
    email: EmailStr
