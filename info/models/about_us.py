from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.custom_types import FileType
from core.models import BaseModel, intpk
from core.database import str_128, str_500


class AboutUs(BaseModel):
    __tablename__ = "about_us"

    id: Mapped[intpk]
    title1: Mapped[str_128]
    title2: Mapped[str_128]
    title3: Mapped[str_128]
    title4: Mapped[str_128]

    number1: Mapped[str_128]
    number2: Mapped[str_128]
    number3: Mapped[str_128]
    number4: Mapped[str_128]

    description: Mapped[str_500]

    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    language: Mapped["Language"] = relationship(
        "Language", back_populates="about_us"
    )


class AboutUsDetail(BaseModel):
    __tablename__ = "about_us_detail"

    id: Mapped[intpk]

    about_us: Mapped[str] = mapped_column(Text, nullable=True)
    our_history: Mapped[str] = mapped_column(Text, nullable=True)

    image1: Mapped[str] = mapped_column(FileType, nullable=True)
    image2: Mapped[str] = mapped_column(FileType, nullable=True)

    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    language: Mapped["Language"] = relationship(
        "Language", back_populates="about_us_detail"
    )
