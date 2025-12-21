from datetime import date, time, timedelta, datetime

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from core.database import async_session_maker
from core.exeptions import (
    NotFoundExeption, PhoneCountryExeption,
    UnAvailableDateExeption, UnAvailableTimeExeption
)
from core.service import BaseService
from core.time_zone import BISHKEK_TZ
from info.schemas import SConsultationForm

from info.models import (
    BannerTranslation, AboutUs,
    Service, ServiceDescription,
    New, NewTranslation,
    Employee, EmployeeTranslation,
    WorkSchedule, Contact,
    ContactTranslation, Faq,
    AboutUsDetail, Consultation
)
from bot.config import bot


class BannerTranslationService(BaseService):
    model = BannerTranslation

    @classmethod
    async def get_banners(cls, language: str):
        banners = await cls.find_all(
            cls.model.language.has(code=language),
            options=[
                selectinload(cls.model.banner),
                selectinload(cls.model.language)
            ]
        )
        return banners


class AboutUsService(BaseService):
    model = AboutUs

    @classmethod
    async def get_about_us(cls, language: str):
        about_us = await cls.find_all(
            cls.model.language.has(code=language),
            options=[
                selectinload(cls.model.language)
            ]
        )
        return about_us


class AboutUsDetailService(BaseService):
    model = AboutUsDetail

    @classmethod
    async def get_about_us_detail(cls, language: str):
        about_us_detail = await cls.find_all(
            cls.model.language.has(code=language),
            options=[selectinload(cls.model.language)]
        )
        return about_us_detail


class ServiceService(BaseService):
    model = Service

    @classmethod
    async def get_services(cls, language: str, size: int = None):
        services = await cls.find_all(
            cls.model.language.has(code=language),
            options=[selectinload(cls.model.language)],
            size=size
        )

        service_ids = [s.id for s in services]

        if not service_ids:
            return []

        descriptions = await ServiceDescriptionService.find_all(
            ServiceDescription.service_id.in_(service_ids),
            options=[selectinload(ServiceDescription.service)],
            size=size
        )

        descriptions_by_service = {}

        for d in descriptions:
            descriptions_by_service.setdefault(d.service_id, []).append(d)

        result = []
        for service in services:
            result.append({
                "id": service.id,
                "title": service.title,
                "language": service.language,
                "descriptions": [
                    {
                        "id": d.id,
                        "description": d.description,
                        "created": d.created,
                        "updated": d.updated
                    }
                    for d in descriptions_by_service.get(service.id, [])
                ]
            })

        return result


class ServiceDescriptionService(BaseService):
    model = ServiceDescription


class NewService(BaseService):
    model = New

    @classmethod
    async def find_all(
            cls,
            *filter,
            options: list = None,
            size: int = None,
            **filter_by
    ):
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .filter(*filter)
                .filter_by(*filter_by)
                .order_by(cls.model.id.desc())
            )
            if options:
                for opt in options:
                    query = query.options(opt)

            result = await session.execute(query.limit(size))
            return result.scalars().all()


    @classmethod
    async def get_new(cls, new_id: int, language: str):
        new = await cls.find_one_or_none(
            cls.model.id == new_id
        )

        if not new:
            raise NotFoundExeption

        new_translation = await NewTranslationService.find_all(
            NewTranslation.language.has(code=language),
            NewTranslation.new_id == new_id,
            options=[
                selectinload(NewTranslation.language),
                selectinload(NewTranslation.new_detail)
            ]
        )

        result = []

        result.append({
            "id": new.id,
            "date": new.date,
            "image": new.image,
            "new_translation": new_translation
        })
        return result

    @classmethod
    async def get_news(cls, language: str):
        news = await cls.find_all()

        new_ids = [n.id for n in news]

        new_translations = await NewTranslationService.find_all(
            NewTranslation.language.has(code=language),
            NewTranslation.new_id.in_(new_ids),
        )

        new_translations_by_new = {}

        for nt in new_translations:
            new_translations_by_new.setdefault(nt.new_id, []).append(nt)

        result = []
        for new in news:
            new_by_new_translations = new_translations_by_new.setdefault(new.id, [])
            result.append({
                "id": new.id,
                "date": new.date,
                "image": new.image,
                "new_translations": new_by_new_translations
            })

        return result


class NewTranslationService(BaseService):
    model = NewTranslation


class EmployeeService(BaseService):
    model = Employee

    @classmethod
    async def get_employee(cls, language: str):
        employee = await cls.find_all()

        employee_ids = [e.id for e in employee]

        employee_translations = await EmployeeTranslationService.find_all(
            EmployeeTranslation.language.has(code=language),
            EmployeeTranslation.employee_id.in_(employee_ids)
        )

        employee_translations_by_employee = {}

        for et in employee_translations:
            employee_translations_by_employee.setdefault(et.employee_id, []).append(et)

        result = []
        for e in employee:
            employee_by_et = employee_translations_by_employee.get(e.id, [])
            result.append({
                "id": e.id,
                "telegram": e.telegram,
                "admin": e.admin,
                "image": e.image,
                "employee_translations": employee_by_et
            })

        return result


class EmployeeTranslationService(BaseService):
    model = EmployeeTranslation


class WorkScheduleService(BaseService):
    model = WorkSchedule

    @classmethod
    async def get_work_schedule(cls, language: str):
        work_schedule = await cls.find_all(
            WorkSchedule.language.has(code=language),
            options=[selectinload(WorkSchedule.language)]
        )
        return work_schedule


class ContactService(BaseService):
    model = Contact

    @classmethod
    async def get_contacts(cls, language: str):
        contacts = await cls.find_all(field=cls.model.id)

        contact_ids = [c.id for c in contacts]

        contact_translations = await ContactTranslationService.find_all(
            ContactTranslation.language.has(code=language),
            ContactTranslation.contact_id.in_(contact_ids),
            field=ContactTranslation.id,
        )

        contact_translations_by_contact = {}
        for ct in contact_translations:
            contact_translations_by_contact.setdefault(ct.contact_id, []).append(ct)

        result = []
        for c in contacts:
            contact_by_ct = contact_translations_by_contact.setdefault(c.id, [])
            result.append({
                "id": c.id,
                "maps": c.maps,
                "phone_number1": c.phone_number1,
                "phone_number2": c.phone_number2,
                "contact_translations": contact_by_ct
            })

        return result


class ContactTranslationService(BaseService):
    model = ContactTranslation


class FaqService(BaseService):
    model = Faq

    @classmethod
    async def get_faqs(cls, language: str):
        faqs = await cls.find_all(
            Faq.language.has(code=language),
        )
        return faqs


class ConsultationService(BaseService):
    model = Consultation

    @classmethod
    async def create_consultation_form(
            cls,
            data: SConsultationForm,
            employee_id: int,
            available_times
    ):
        async with async_session_maker() as session:
            if data.time.strftime("%H:%M") not in available_times:
                raise UnAvailableTimeExeption

            employee = await EmployeeService.find_one_or_none(Employee.id == employee_id)

            if employee is None:
                raise NotFoundExeption

            consultation = cls.model(**data.model_dump())
            consultation.employee_id = employee.id

            session.add(consultation)
            await session.commit()
            await session.refresh(consultation)

            return consultation

    @classmethod
    async def send_message(cls, data, employee_id):
        employee = await EmployeeService.find_one_or_none(
            Employee.id == employee_id
        )

        if employee is None:
            raise NotFoundExeption

        result = {
            "Имя": data.full_name,
            "Компания": data.company or "-",
            "Телефон": data.phone_number,
            "Email": data.email,
            "Дата": data.date.strftime("%d.%m.%Y"),
            "Время": data.time.strftime("%H:%M"),
            "Описание": data.description
        }
        text = "\n".join(f"{k}: {v}" for k, v in result.items())

        await bot.send_message(employee.telegram, text)

    @classmethod
    async def get_available_date(cls):
        today = date.today()
        all_dates = [today + timedelta(days=i) for i in range(30)]
        available_dates = [d for d in all_dates if d.weekday() < 5]
        unavailable_dates = [d for d in all_dates if d.weekday() >= 5]

        return available_dates, unavailable_dates

    @classmethod
    async def get_available_time(
            cls,
            employee_id: int,
            date: date
    ):
        async with async_session_maker() as session:
            available_dates, unavailable_dates = await cls.get_available_date()

            if date not in available_dates:
                raise UnAvailableDateExeption

            start_work = datetime.combine(date, time(9, 0), tzinfo=BISHKEK_TZ)
            end_work = datetime.combine(date, time(18, 0), tzinfo=BISHKEK_TZ)

            all_slots = [
                (start_work + timedelta(hours=i))
                for i in
                range(int((end_work - start_work).total_seconds() // 3600))
            ]

            stmt = (
                select(Consultation.time)
                .where(
                    Consultation.date == date,
                    Consultation.employee_id == employee_id,
                )
            )

            unavailable_times = (await session.execute(stmt)).scalars().all()
            unavailable_times = [datetime.combine(date, t, tzinfo=BISHKEK_TZ) for t in unavailable_times]
            available_hours = [t for t in all_slots if t not in unavailable_times]

            available_hours = [t.strftime("%H:%M") for t in available_hours]
            unavailable_hours = [t.strftime("%H:%M") for t in unavailable_times]

            return available_hours, unavailable_hours
