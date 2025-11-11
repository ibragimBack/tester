from sqlalchemy.orm import Mapped, mapped_column

from core.models import intpk
from core.database import Base
from core.custom_types import FileType


class TemplateTable(Base):
    __tablename__ = "template_table"

    id: Mapped[intpk]
    title: Mapped[str]
    file: Mapped[str] = mapped_column(FileType, nullable=True)

