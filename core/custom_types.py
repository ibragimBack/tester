from pathlib import Path
from typing import Any, Optional

from fastapi_storages.integrations.sqlalchemy import (
    FileType as _FileType
)
from fastapi_storages.base import StorageFile
from sqlalchemy.engine.interfaces import Dialect

from core.exeptions import FileTypeNotAllowedExeption
from core.storage import storage
from core.utils import generate_random_file_name


class FileType(_FileType):
    chache_ok = True

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(storage=storage, *args, **kwargs)

    def allowed_file_extensions(self, filename: str) -> bool:
        """Test"""
        allowed_extensions = [
            ".jpeg", ".png", ".xlsx", ".pdf", ".mpeg-4", ".mov", ".webm",
            ".mp3", ".mp4", ".svg", ".jpg", ".gif"
        ]
        ext = Path(filename).suffix.lower()

        return ext in allowed_extensions
    
    def process_bind_param(
            self, value: Any, dialect: Dialect
    ) -> Optional[str]:
        if value is None:
            return value

        if len(value.file.read(1)) != 1:
            return None

        if not self.allowed_file_extensions(value.filename):
            raise FileTypeNotAllowedExeption

        if not Path(f"static/files/{value.filename}").is_file():
            value.filename = generate_random_file_name(
                extension=Path(value.filename).suffix
            )
            file = StorageFile(name=value.filename, storage=self.storage)
            file.write(file=value.file)

            value.file.close()
            return file.name
        else:
            return value.filename

