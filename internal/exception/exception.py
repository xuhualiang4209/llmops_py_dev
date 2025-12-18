from dataclasses import field
from typing import Any

from pkg.response import HttpCode


class CustomException(Exception):
    code: HttpCode = HttpCode.FAIL
    message: str = ""
    data: Any = field(default_factory=dict)

    """
    自定义异常
    """

    def __init__(self, message: str = None, data: Any = None):
        super().__init__()
        self.message = message
        self.data = data


class FailException(CustomException):
    pass


class NotFoundException(CustomException):
    code = HttpCode.NOT_FOUND
    message = "Not Found"


class UnauthorizedException(CustomException):
    code = HttpCode.UNAUTHORIZED
    message = "Unauthorized"


class ForbiddenException(CustomException):
    code = HttpCode.FORBIDDEN
    message = "Forbidden"


class ValidateException(CustomException):
    code = HttpCode.VALIDATE_ERROR
    message = "Validate Error"
