from fastapi import HTTPException, status

class CustomExeption(HTTPException):
    status_code = 500
    detail = ""
    
    def __init__(self):
        super().__init__(status_code=self.status_code, detail=self.detail)


class FileTypeNotAllowedExeption(CustomExeption):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "File type not allowed"
