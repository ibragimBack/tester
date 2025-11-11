from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128, str_256
from languages.models import Language


class Faq(BaseModel):
    __tablename__ = "faqs"

    id: Mapped[intpk]
    title: Mapped[str_128]
    description: Mapped[str_256]

    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    language: Mapped["Language"] = relationship(
        "Language", back_populates="faqs"
    )