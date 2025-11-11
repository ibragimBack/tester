from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128


class Contact(BaseModel):
    __tablename__ = "contacts"

    id: Mapped[intpk]
    latitude: Mapped[float] = mapped_column(nullable=True)
    longitude: Mapped[float] = mapped_column(nullable=True)
    phone_number1: Mapped[str_128]

    phone_number2: Mapped[str_128]

    contact_translations: Mapped[list["ContactTranslation"]] = relationship(
        "ContactTranslation", back_populates="contact"
    )


class ContactTranslation(BaseModel):
    __tablename__ = "contact_translations"

    id: Mapped[intpk]
    city: Mapped[str_128]
    address: Mapped[str_128]

    contact_id: Mapped[int] = mapped_column(
        ForeignKey("contacts.id", ondelete="CASCADE")
    )
    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    contact: Mapped["Contact"] = relationship(
        "Contact", back_populates="contact_translations"
    )
    language: Mapped["Language"] = relationship(
        "Language", back_populates="contact_translations"
    )
