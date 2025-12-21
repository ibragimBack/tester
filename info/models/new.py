from datetime import date

from sqlalchemy import ForeignKey, Text, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128, str_500
from core.custom_types import FileType


class New(BaseModel):
    __tablename__ = "news"

    id: Mapped[intpk]
    image: Mapped[str] = mapped_column(FileType, nullable=True)
    date: Mapped[date]

    new_translations: Mapped[list["NewTranslation"]] = relationship(
        "NewTranslation", back_populates="new"
    )


class NewTranslation(BaseModel):
    __tablename__ = "news_translation"

    id: Mapped[intpk]
    title: Mapped[str] = mapped_column(String(400))
    description: Mapped[str_500]

    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )
    new_id: Mapped[int] = mapped_column(
        ForeignKey("news.id", ondelete="CASCADE")
    )

    language: Mapped["Language"] = relationship(
        "Language", back_populates="new_translations"
    )
    new: Mapped["New"] = relationship(
        "New", back_populates="new_translations"
    )
    new_detail: Mapped["NewDetail"] = relationship(
        "NewDetail", back_populates="new_translation"
    )


class NewDetail(BaseModel):
    __tablename__ = "new_detail"

    id: Mapped[intpk]
    text: Mapped[str] = mapped_column(Text, nullable=True)
    link: Mapped[str] = mapped_column(nullable=True)

    new_translation_id: Mapped[int] = mapped_column(
        ForeignKey("news_translation.id", ondelete="CASCADE")
    )

    new_translation: Mapped["NewTranslation"] = relationship(
        "NewTranslation", back_populates="new_detail"
    )

