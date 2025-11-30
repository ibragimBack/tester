from datetime import date, time
from typing import Annotated

from fastapi import APIRouter, Depends

from core.exeptions import UnAvailableDateExeption
from info.schemas import SConsultationForm
from info.service import (
    BannerTranslationService, AboutUsService,
    ServiceService, NewTranslationService,
    NewService, EmployeeService, WorkScheduleService,
    ContactService, FaqService, AboutUsDetailService,
    ConsultationService
)

router_info = APIRouter(prefix="", tags=["Info"])

@router_info.get("/")
async def get_main_page(language: str):
    banners = await BannerTranslationService.get_banners(language)
    about_us = await AboutUsService.get_about_us(language)
    services = await ServiceService.get_services(language)
    news = await NewService.get_news(language)
    employee = await EmployeeService.get_employee(language)
    work_schedules = await WorkScheduleService.get_work_schedule(language)
    contacts = await ContactService.get_contacts(language)
    faqs = await FaqService.get_faqs(language)

    return {
        "banners": banners,
        "about_us": about_us,
        "services": services,
        "news": news,
        "employee": employee,
        "work_schedules": work_schedules,
        "contacts": contacts,
        "faqs": faqs
    }


@router_info.get("/about_us")
async def get_about_us_page(language: str):
    return await AboutUsDetailService.get_about_us_detail(language)


@router_info.get("/services")
async def get_services_page(language: str):
    return await ServiceService.get_services(language)


@router_info.get("/news")
async def get_news_page(language: str):
    return await NewService.get_news(language)


@router_info.get("/news/{id}")
async def get_new_page(language: str, id: int):
    return await NewService.get_new(language=language, new_id=id)


@router_info.get("/employee")
async def get_employee_page(language: str):
    return await EmployeeService.get_employee(language)


@router_info.post("/consultation")
async def create_consultation(
        data: SConsultationForm,
        employee_id: int
):
    available_times, unavailable_times = await ConsultationService.get_available_time(employee_id, data.date)
    consultation = await ConsultationService.create_consultation_form(
        data, employee_id, available_times
    )
    await ConsultationService.send_message(data, employee_id)
    return consultation


@router_info.get("/consultation/available")
async def get_available_slots(employee_id: int):
    available_dates, unavailable_dates = await ConsultationService.get_available_date()
    result = {}
    for date in available_dates:
        available_times, unavailable_times = await ConsultationService.get_available_time(employee_id, date)
        result["unavailable_dates"] = unavailable_dates
        result[date] = {"available_times": available_times, "unavailable_times": unavailable_times}

    return result

