from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128, str_500
from core.custom_types import FileType


class Banner(BaseModel):
    __tablename__ = "banners"

    id: Mapped[intpk]
    image: Mapped[str] = mapped_column(FileType, nullable=True)

    banner_translations: Mapped[list["BannerTranslation"]] = relationship(
        "BannerTranslation", back_populates="banner"
    )


class BannerTranslation(BaseModel):
    __tablename__ = "banner_translations"

    id: Mapped[intpk]
    title: Mapped[str_128]
    description: Mapped[str_500]

    banner_id: Mapped[int] = mapped_column(
        ForeignKey("banners.id", ondelete="CASCADE")
    )
    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    banner: Mapped["Banner"] = relationship(
        "Banner", back_populates="banner_translations"
    )
    language: Mapped["Language"] = relationship(
        "Language", back_populates="banner_translations"
    )

