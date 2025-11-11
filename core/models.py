from typing import Annotated
import datetime

from sqlalchemy.orm import Mapped, mapped_column

from core.database import Base

intpk = Annotated[int, mapped_column(primary_key=True)]
created = Annotated[datetime.datetime, mapped_column(
    default=datetime.datetime.now
)]
updated = Annotated[datetime.datetime, mapped_column(
    default=datetime.datetime.now
)]


class BaseModel(Base):
    __abstract__ = True
    
    created: Mapped[created]
    updated: Mapped[updated]


