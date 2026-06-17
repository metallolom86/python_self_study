from fastapi import HTTPException


class BaseAPIException(HTTPException):
    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)


class NotFoundError(BaseAPIException):
    def __init__(self, resource: str = "Resource"):
        super().__init__(
            status_code=404,
            detail=f"{resource} not found"
        )


class UnauthorizedError(BaseAPIException):
    def __init__(self, detail: str = "Unauthorized"):
        super().__init__(status_code=401, detail=detail)


class ForbiddenError(BaseAPIException):
    def __init__(self, detail: str = "Access denied"):
        super().__init__(status_code=403, detail=detail)


class ConflictError(BaseAPIException):
    def __init__(self, resource: str = "Resource"):
        super().__init__(
            status_code=409,
            detail=f"{resource} already exists"
        )


class ValidationError(BaseAPIException):
    def __init__(self, detail: str):
        super().__init__(status_code=400, detail=detail)
