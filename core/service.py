from typing import Any

from sqlalchemy import delete, update, insert, select, and_, func, asc

from core.exeptions import FileTypeNotAllowedExeption
from core.database import async_session_maker


class BaseService:
    model = None

    @classmethod
    async def find_one_or_none(cls, *filter, **filter_by):
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .filter(*filter)
                .filter_by(*filter_by)
            )
            result = await session.execute(query)
            return result.scalars().one_or_none()

    @classmethod
    async def find_all(
            cls,
            *filter,
            options: list = None,
            size: int = None,
            field: Any = None,
            **filter_by,):
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .filter(*filter)
                .filter_by(**filter_by)
            )
            if options:
                for opt in options:
                    query = query.options(opt)

            if field:
                query = query.order_by(asc(field))

            result = await session.execute(query.limit(size))
            return result.scalars().all()

    @classmethod
    async def add(cls, **data):
        try:
            async with async_session_maker() as session:
                query = insert(cls.model).values(**data).returning(
                    cls.model
                )
                result = await session.execute(query)
                await session.commit()
                return result.scalars().first()
        except Exception as e:
            if FileTypeNotAllowedExeption.detail in str(e):
                raise FileTypeNotAllowedExeption
            raise e
        
    @classmethod
    async def update(cls, model_id: int, **data):
        try:
            async with async_session_maker() as session:
                query = update(cls.model).filter_by(id=model_id).values(
                    **data).returning(cls.model)
                result = await session.execute(query)
                await session.commit()
                return result.scalars().first()
        except Exception as e:
            if FileTypeNotAllowedExeption.detail in str(e):
                raise FileTypeNotAllowedExeption
            raise e
        
    @classmethod
    async def delete(cls, **filter_by):
        async with async_session_maker() as session:
            query = delete(cls.model).filter_by(**filter_by)
            await session.execute(query)
            await session.commit()
