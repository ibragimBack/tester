from datetime import date, time

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128, str_256


class Consultation(BaseModel):
    __tablename__ = "consultations"

    id: Mapped[intpk]
    date: Mapped[date]
    time: Mapped[time]
    full_name: Mapped[str_128]
    company: Mapped[str_128] = mapped_column(nullable=True)
    phone_number: Mapped[str] = mapped_column(String(13), default="+996")
    email: Mapped[str]
    description: Mapped[str] = mapped_column(String(700))

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id", ondelete="CASCADE"), nullable=True
    )

    employee: Mapped["Employee"] = relationship(
        "Employee", back_populates="consultations"
    )


