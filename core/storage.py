from typing import BinaryIO

from fastapi_storages import FileSystemStorage, S3Storage
from smart_open import smart_open

from core.config import settings


class PublicStorage(FileSystemStorage):
    def open(self, name: str) -> BinaryIO:
        """
        Open a file handle of the file object in binary mode.
        """
        return smart_open(self.get_path(name))


storage = PublicStorage(path="./static/files")