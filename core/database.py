from typing import Annotated

from sqlalchemy import NullPool, String
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from sqlalchemy.orm import DeclarativeBase

from core.config import settings

DATABASE_URL = settings.DATABASE_URL
DATABASE_PARAMS = {
    "pool_pre_ping": True
}

engine = create_async_engine(DATABASE_URL, **DATABASE_PARAMS)

async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

str_128 = Annotated[str, 128]
str_500 = Annotated[str, 500]


class Base(DeclarativeBase):
    type_annotation_map = {
        str_128: String(128),
        str_500: String(500)
    }

    repr_cols_num = 3
    repr_cols = tuple()

    def __repr__(self):
        """Relationships are not used in repr() because may lead to unexpected loads"""
        cols = []
        for idx, col in enumerate(self.__table__.columns.keys()):
            if col in self.repr_cols or idx < self.repr_cols_num:
                cols.append(f"{col}={getattr(self, col)}")

        return f"<{self.__class__.__name__} {', '.join(cols)}>"
