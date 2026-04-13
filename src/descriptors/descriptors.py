from src.exceptions.exceptions import InvalidPriorityError, IncorrectStatusError, IncorrectDateError, \
    IncorrectTaskIDError
from src.constants import allowed_statuses
from datetime import datetime
from typing import Generic, TypeVar, Optional, Type, overload

T = TypeVar('T')

class BaseDescriptor(Generic[T]):
    def __set_name__(self, owner: Type, name: str) -> None:
        self.private_name = f"_{name}"

    @overload
    def __get__(self, instance: None, owner: Type) -> "BaseDescriptor[T]": ...

    @overload
    def __get__(self, instance: object, owner: Type) -> T: ...

    def __get__(self, instance: Optional[object], owner: Type):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance: object, value: T) -> None:
        setattr(instance, self.private_name, value)


class PriorityDescriptor(BaseDescriptor[int]):
    def __set__(self, instance: object, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError(f'Incorrect priority. Expected int value, got {value}')
        if not 1 <= value <= 10:
            raise InvalidPriorityError(f"Incorrect priority value: {value}")
        super().__set__(instance, value)


class StatusDescriptor(BaseDescriptor[str]):
    def __set__(self, instance: object, status: str) -> None:
        if not isinstance(status, str):
            raise TypeError(f'Incorrect status. Expected str value, got {status}')
        if status not in allowed_statuses:
            raise IncorrectStatusError(f"Incorrect status: {status}")
        super().__set__(instance, status)


class DescriptionDescriptor(BaseDescriptor[str]):
    def __set__(self, instance: object, description: str) -> None:
        if not isinstance(description, str):
            raise TypeError(f'Incorrect description. Expected str value, got {description}')
        super().__set__(instance, description)


class IdDescriptor(BaseDescriptor[int]):
    def __set__(self, instance: object, task_id: int) -> None:
        if self.private_name in instance.__dict__:
            raise AttributeError("Field is immutable")
        if not isinstance(task_id, int):
            raise TypeError(f'Incorrect id. Expected int value, got {task_id}')
        if task_id <= 0:
            raise IncorrectTaskIDError(f"Incorrect id: {task_id}")
        super().__set__(instance, task_id)


class CreationDateDescriptor(BaseDescriptor[datetime]):
    def __set__(self, instance: object, date: datetime) -> None:
        if self.private_name in instance.__dict__:
            raise AttributeError("Field is immutable")
        if not isinstance(date, datetime):
            raise TypeError(f'Incorrect date. Expected datetime value, got {date}')
        now = datetime.now()
        if date > now:
            raise IncorrectDateError(f"Incorrect date: {date}. Current date: {now}")
        super().__set__(instance, date)
