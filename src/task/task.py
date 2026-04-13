from datetime import datetime, timedelta

from src.constants import allowed_statuses
from src.descriptors.descriptors import StatusDescriptor, PriorityDescriptor, CreationDateDescriptor, IdDescriptor, DescriptionDescriptor
from uuid import uuid4
from typing import cast

class Task:
    task_id = IdDescriptor()
    description = DescriptionDescriptor()
    priority = PriorityDescriptor()
    status = StatusDescriptor()
    created_at = CreationDateDescriptor()

    def __init__(self, description: str, task_id: int = uuid4().int, status: str = allowed_statuses[0], created_at: datetime = datetime.now(), priority: int = 1) -> None:
        self.created_at = created_at
        self.description = description
        self.task_id = task_id
        self.priority = priority
        self.status = status

    @property
    def is_ready(self) -> bool:
        created_at = cast(datetime, self.created_at)
        return datetime.now() - created_at > timedelta(seconds=60)
