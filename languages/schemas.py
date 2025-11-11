from pydantic import BaseModel

class SLanguage(BaseModel):
    id: int
    code: str
    name: str
