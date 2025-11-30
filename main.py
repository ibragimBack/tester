import time

from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqladmin import Admin

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from core.database import engine
from base_settings.models import BaseSetting
from info.models import (
    Banner, BannerTranslation,
    Service, ServiceDescription,
    WorkSchedule,
    Employee, EmployeeTranslation,
    AboutUs, AboutUsDetail,
    Faq,
    Contact, ContactTranslation,
    New, NewTranslation, NewDetail
)

from languages.models import Language
from languages.router import router_language
from base_settings.router import router_base_setting
from info.router import router_info
from admin.auth import authentication_backend

time.tzset()

app = FastAPI(
    title="LFC",
    description="",
    version="0.1.0",
    root_path="/api/v1",
    openapi_url="/lfc/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# set up static files
app.mount("/static", StaticFiles(directory="./static"), "static")

# set up templates
templates = Jinja2Templates(directory="templates")

# add routers

app.include_router(router_base_setting)

app.include_router(router_language)

app.include_router(router_info)

# set up admin
admin = Admin(
    app,
    engine,
    title="LFC",
    authentication_backend=authentication_backend
)

from admin.views import TemplateView
from admin.base_setting_views import BaseSettingView
from admin.language_views import LanguageView
from admin.info_views import (
    BannerView, BannerTranslationView,
    ServiceView, ServiceDescriptionView,
    WorkScheduleView, EmployeeView, EmployeeTranslationView,
    AboutUsView, NewView, NewTranslationView, NewDetailView,
    ContactView, ContactTranslationView, FaqView,
    AboutUsDetailView, ConsultationView
)

admin.add_view(BaseSettingView)
admin.add_view(LanguageView)
admin.add_view(BannerView)
admin.add_view(BannerTranslationView)
admin.add_view(ServiceView)
admin.add_view(ServiceDescriptionView)
admin.add_view(WorkScheduleView)
admin.add_view(EmployeeView)
admin.add_view(EmployeeTranslationView)
admin.add_view(AboutUsView)
admin.add_view(NewView)
admin.add_view(NewTranslationView)
admin.add_view(NewDetailView)
admin.add_view(ContactView)
admin.add_view(ContactTranslationView)
admin.add_view(FaqView)
admin.add_view(AboutUsDetailView)
admin.add_view(ConsultationView)
