from sqlalchemy.orm import Mapped, mapped_column

from core.models import BaseModel, intpk
from core.custom_types import FileType


class BaseSetting(BaseModel):
    __tablename__ = "base_settings"

    id: Mapped[intpk]
    instagram: Mapped[str]
    facebook: Mapped[str]
    email: Mapped[str]
    logo: Mapped[str] = mapped_column(FileType, nullable=True)

