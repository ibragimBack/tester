from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.models import BaseModel, intpk
from core.database import str_128, str_256


class Service(BaseModel):
    __tablename__ = "services"

    id: Mapped[intpk]
    title: Mapped[str_128]

    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id", ondelete="CASCADE")
    )

    descriptions: Mapped[list["ServiceDescription"]] = relationship(
        "ServiceDescription", back_populates="service"
    )
    language: Mapped["Language"] = relationship(
        "Language", back_populates="services"
    )


class ServiceDescription(BaseModel):
    __tablename__ = "service_descriptions"

    id: Mapped[intpk]
    description: Mapped[str_256]

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id", ondelete="CASCADE")
    )

    service: Mapped["Service"] = relationship(
        "Service", back_populates="descriptions"
    )
