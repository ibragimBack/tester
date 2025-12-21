from sqlalchemy import select, func
from sqladmin import ModelView

from core.database import async_session_maker
from core.exeptions import CantCreateMoreExeption


from info.models import (
    Banner, BannerTranslation,
    Service, ServiceDescription,
    WorkSchedule,
    Employee, EmployeeTranslation,
    AboutUs, AboutUsDetail,
    Faq,
    Contact, ContactTranslation,
    New, NewTranslation, NewDetail, Consultation
)

class BannerView(ModelView, model=Banner):
    name = "Баннер"
    name_plural = "Баннер"
    icon = "fa-solid fa-image"
    category = "Главная страница"
    page_size = 100

    column_list = ["id", "image"]

    form_excluded_columns = ["created", "updated"]


class BannerTranslationView(ModelView, model=BannerTranslation):
    name = "Перевод Баннера"
    name_plural = "Переводы Баннера"
    icon = "fa-solid fa-language"
    category = "Главная страница"
    page_size = 100

    column_list = ["id", "title"]
    column_searchable_list = ["title"]
    column_sortable_list = ["id", "title"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "title": {
            "placeholder": "Введите заголовок для Баннера"
        },
        "description": {
            "placeholder": "Введите описания для Баннера"
        }
    }


class ServiceView(ModelView, model=Service):
    name = "Услуга"
    name_plural = "Услуги"
    icon = "fa-solid fa-concierge_bell"
    category = "Услуги"
    page_size = 100

    column_list = ["id", "title"]
    column_searchable_list = ["title"]
    column_sortable_list = ["id", "title"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "title": {
            "placeholder": "Введите название услуги"
        }
    }


class ServiceDescriptionView(ModelView, model=ServiceDescription):
    name = "Описание Услуги"
    name_plural = "Описание Услуг"
    icon = "fa-solid fa-alight-left"
    category = "Услуги"
    page_size = 100

    column_list = ["id", "description"]
    column_sortable_list = ["id", "description"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "description": {
            "placeholder": "Введите описание для услуги"
        }
    }


class WorkScheduleView(ModelView, model=WorkSchedule):
    name = "График работы"
    name_plural = "График работы"
    icon = "fa-solid fa-calendar-alt"
    category = "Главная страница"
    page_size = 100

    column_list = ["id", "working_days", "working_hours", "weekend"]
    column_sortable_list = ["id", "working_days", "working_hours", "weekend"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "working_days": {
            "placeholder": "Введите расписание рабочих дней"
        },
        "working_hours": {
            "placeholder": "Введите расписание рабочих часов"
        },
        "weekend": {
            "placeholder": "Введите расписание выходных дней"
        }
    }


class EmployeeView(ModelView, model=Employee):
    name = "Сотрудник"
    name_plural = "Сотрудники"
    icon = "fa-solid fa-user"
    category = "Сотрудники"
    page_size = 100

    column_list = ["id", "telegram"]
    column_sortable_list = ["id", "telegram"]

    can_delete = False

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "whatsapp": {
            "placeholder": "Введите ваш Whatsapp номер"
        }
    }


class EmployeeTranslationView(ModelView, model=EmployeeTranslation):
    name = "Перевод сотрудника"
    name_plural = "Перевод сотрудников"
    icon = "fa-solid fa-language"
    category = "Сотрудники"
    page_size = 100

    column_list = ["id", "full_name", "job", "branch"]
    column_searchable_list = ["full_name", "job", "branch"]
    column_sortable_list = ["id", "full_name", "job", "branch"]

    can_delete = False

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "full_name": {
            "placeholder": "Введите имя сотрудника"
        },
        "job": {
            "placeholder": "Введите направление сотрудника"
        },
        "branch": {
            "placeholder": "Введите филиал где работают данный сотрудник"
        }
    }


class AboutUsView(ModelView, model=AboutUs):
    name = "О нас"
    name_plural = "О нас"
    icon = "fa-solid fa-info-circle"
    category = "О нас"
    page_size = 100

    column_list = ["id"]
    column_sortable_list = ["id", "email"]

    form_excluded_columns = ["created", "updated"]


class AboutUsDetailView(ModelView, model=AboutUsDetail):
    name = "О нас детально"
    name_plural = "О нас детально"
    icon = "fa-solid fa-info-circle"
    category = "О нас"
    page_size = 100

    column_list = ["id"]
    column_sortable_list = ["id"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "about_us": {
            "placeholder": "Напишите о компании"
        },
        "our_history": {
            "placeholder": "Напишите историю компании"
        }
    }

    async def insert_model(self, request, data):
        async with async_session_maker() as session:
            count = await session.scalar(
                select(func.count(AboutUsDetail.id))
            )

            if count >= 3:
                raise CantCreateMoreExeption
        return await super().insert_model(request, data)


class FaqView(ModelView, model=Faq):
    name = "Часто задоваемый вопрос"
    name_plural = "Часто задоваемые вопросы"
    icon = "fa-solid fa-question-circle"
    category = "Главная страница"
    page_size = 100

    column_list = ["id", "title"]
    column_searchable_list = ["title"]
    column_sortable_list = ["id", "title"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "title": {
            "placeholder": "Введите вопрос"
        },
        "description": {
            "placeholder": "Введите ответ на вопрос"
        }
    }

    async def insert_model(self, request, data):
        async with async_session_maker() as session:
            count = await session.scalar(
                select(func.count(AboutUsDetail.id))
            )

            if count >= 21:
                raise CantCreateMoreExeption
        return await super().insert_model(request, data)


class ContactView(ModelView, model=Contact):
    name = "Контакт"
    name_plural = "Контакты"
    icon = "fa-solid fa-phone"
    category = "Главная страница"
    page_size = 100

    column_list = ["id", "phone_number1", "phone_number2"]
    column_sortable_list = ["id", "phone_number1", "phone_number2"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "maps": {
            "placeholder": "Введите ссылку адреса на картах"
        },
        "phone_number1": {
            "placeholder": "Введите номер телефона"
        },
        "phone_number2": {
            "placeholder": "Введите номер телефона"
        }
    }


class ContactTranslationView(ModelView, model=ContactTranslation):
    name = "Перевод контакта"
    name_plural = "Перевод контактов"
    icon = "fa-solid fa-language"
    category = "Главная страница"
    page_size = 100

    column_list = ["id", "city", "address"]
    column_searchable_list = ["city", "address"]
    column_sortable_list = ["id", "city", "address"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "city": {
            "placeholder": "Введите название города"
        },
        "address": {
            "placeholder": "Введите название адреса филиала"
        }
    }


class NewView(ModelView, model=New):
    name = "Новость"
    name_plural = "Новости"
    icon = "fa-solid fa-newspaper"
    category = "Новости"
    page_size = 100

    column_list = ["id", "date"]
    column_searchable_list = ["date"]
    column_sortable_list = ["id", "date"]

    form_excluded_columns = ["created", "updated"]


class NewTranslationView(ModelView, model=NewTranslation):
    name = "Перевод новости"
    name_plural = "Перевод новостей"
    icon = "fa-solid fa-language"
    category = "Новости"
    page_size = 100

    column_list = ["id", "title"]
    column_searchable_list = ["title"]
    column_sortable_list = ["id", "title"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "title": {
            "placeholder": "Введите заголовок новостя"
        },
        "description": {
            "placeholder": "Введите описание новостей"
        }
    }


class NewDetailView(ModelView, model=NewDetail):
    name = "Детальная новость"
    name_plural = "Детальные новости"
    icon = "fa-solid fa-file-lines"
    category = "Новости"
    page_size = 100

    column_list = ["id"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "text": {
            "placeholder": "Введите текст об этой новости"
        }
    }


class ConsultationView(ModelView, model=Consultation):
    name = "Консультация"
    name_plural = "Консультации"
    category = "Сотрудники"
    page_size = 100

    column_list = ["id", "employee_id", "full_name", "date", "time", "phone_number"]
    column_searchable_list = ["id", "employee_id", "full_name", "date", "time", "phone_number", "email"]
    column_sortable_list = ["id", "employee_id", "full_name", "date", "time", "phone_number"]

    form_excluded_columns = ["created", "updated"]
