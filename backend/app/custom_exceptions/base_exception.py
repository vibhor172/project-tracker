"""Root domain exception. Mapped to HTTP centrally in main.py."""


class AppException(Exception):
    status_code: int = 500
    code: str = "internal_error"

    def __init__(self, message: str | None = None):
        self.message = message or self.__class__.__doc__ or self.code
        super().__init__(self.message)
