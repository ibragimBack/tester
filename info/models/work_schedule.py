from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128
from languages.models import Language


class WorkSchedule(BaseModel):
    __tablename__ = "work_schedules"

    id: Mapped[intpk]
    working_days: Mapped[str_128]
    working_hours: Mapped[str_128]
    weekend: Mapped[str_128]

    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    language: Mapped["Language"] = relationship(
        "Language", back_populates="work_schedules"
    )
