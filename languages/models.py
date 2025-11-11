from sqlalchemy.orm import Mapped, relationship

from core.models import BaseModel, intpk
from core.database import str_128


class Language(BaseModel):
    __tablename__ = "languages"

    id: Mapped[intpk]
    code: Mapped[str_128]
    name: Mapped[str_128]

    banner_translations: Mapped[list["BannerTranslation"]] = relationship(
        "BannerTranslation", back_populates="language"
    )
    about_us: Mapped[list["AboutUs"]] = relationship(
        "AboutUs", back_populates="language"
    )
    about_us_detail: Mapped[list["AboutUsDetail"]] = relationship(
        "AboutUsDetail", back_populates="language"
    )
    services: Mapped[list["Service"]] = relationship(
        "Service", back_populates="language"
    )
    new_translations: Mapped[list["New"]] = relationship(
        "NewTranslation", back_populates="language"
    )
    employee_translations: Mapped[list["EmployeeTranslation"]] = relationship(
        "EmployeeTranslation", back_populates="language"
    )
    contact_translations: Mapped[list["ContactTranslation"]] = relationship(
        "ContactTranslation", back_populates="language"
    )
    work_schedules: Mapped[list["WorkSchedule"]] = relationship(
        "WorkSchedule", back_populates="language"
    )
    faqs: Mapped[list["Faq"]] = relationship(
        "Faq", back_populates="language"
    )
