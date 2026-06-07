"""Common handler behavior. Handlers own business rules + the UoW."""
from app.dependencies.uow import UnitOfWork


class BaseHandler:
    def __init__(self, uow: UnitOfWork):
        self._uow = uow
