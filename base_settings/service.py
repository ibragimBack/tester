from core.service import BaseService
from base_settings.models import BaseSetting

class BaseSettingService(BaseService):
    model = BaseSetting

