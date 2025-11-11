from fastapi import APIRouter

from languages.service import LanguageService
from languages.schemas import SLanguage


router_language = APIRouter(prefix="/language", tags=["Language"])


@router_language.get("/", response_model=list[SLanguage])
async def get_languages():
    return await LanguageService.find_all()

