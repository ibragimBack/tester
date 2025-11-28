from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128
from core.custom_types import FileType


class Employee(BaseModel):
    __tablename__ = "employees"

    id: Mapped[intpk]
    image: Mapped[str] = mapped_column(FileType, nullable=True)
    telegram: Mapped[str]
    admin: Mapped[bool] = mapped_column(default=False)

    employee_translations: Mapped[list["EmployeeTranslation"]] = relationship(
        "EmployeeTranslation", back_populates="employee"
    )
    consultations: Mapped[list["Consultation"]] = relationship(
        "Consultation", back_populates="employee"
    )


class EmployeeTranslation(BaseModel):
    __tablename__ = "employee_translations"

    id: Mapped[intpk]
    full_name: Mapped[str_128]
    job: Mapped[str_128]
    branch: Mapped[str_128]

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id", ondelete="CASCADE")
    )
    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    employee: Mapped["Employee"] = relationship(
        "Employee", back_populates="employee_translations"
    )
    language: Mapped["Language"] = relationship(
        "Language", back_populates="employee_translations"
    )

