from http.client import HTTPException

class CustomException(HTTPException):
    def __init__(self, status_code=400, detail="something went wrong"):
        self.status_code = status_code
        self.detail = detail