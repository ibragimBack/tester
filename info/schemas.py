from datetime import date, time
from typing import Optional

from pydantic import BaseModel, EmailStr, Field, field_validator

from core.exeptions import PhoneCountryExeption, UnCorrectPhoneFormatExeption


class SConsultationForm(BaseModel):
    date: date
    time: time
    full_name: str = Field(max_length=128)
    company: Optional[str] = None
    phone_number: str = Field(max_length=13, default="+996")
    email: EmailStr
    description: str = Field(max_length=700)

    @field_validator("phone_number")
    def validate_phone_number(cls, v):
        if not v.startswith("+996"):
            raise PhoneCountryExeption

        number_part = v[4:]
        if not number_part.isdigit() or len(number_part) != 9:
            raise UnCorrectPhoneFormatExeption

        return v



