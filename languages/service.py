from core.database import async_session_maker
from core.service import BaseService
from languages.models import Language


class LanguageService(BaseService):
    model = Language

