from fastapi import APIRouter

from base_settings.models import BaseSetting
from base_settings.schemas import SBaseSetting
from base_settings.service import BaseSettingService

router_base_setting = APIRouter(prefix="/base_setting", tags=["Base Setting"])


@router_base_setting.get("/", response_model=list[SBaseSetting])
async def get_base_settings():
    return await BaseSettingService.find_all()
