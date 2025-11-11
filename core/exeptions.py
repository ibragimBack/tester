from fastapi import HTTPException, status

class CustomExeption(HTTPException):
    status_code = 500
    detail = ""
    
    def __init__(self):
        super().__init__(status_code=self.status_code, detail=self.detail)


class FileTypeNotAllowedExeption(CustomExeption):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "File type not allowed"

class NotFoundExeption(CustomExeption):
    status_code = status.HTTP_404_NOT_FOUND
    detail = "Not found"

class CantCreateMoreExeption(CustomExeption):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "You can't create more"

class PhoneCountryExeption(CustomExeption):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "Phone country not allowed"

class UnCorrectPhoneFormatExeption(CustomExeption):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "Uncorrect phone format"

class UnAvailableDateExeption(CustomExeption):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "Unavailable date"

class UnAvailableTimeExeption(CustomExeption):
    status_code = status.HTTP_400_BAD_REQUEST
    detail = "Unavailable time"