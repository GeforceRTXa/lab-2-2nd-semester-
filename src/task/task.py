from datetime import datetime, timedelta

from src.constants import allowed_statuses
from src.descriptors.descriptors import StatusDescriptor, PriorityDescriptor, CreationDateDescriptor, IdDescriptor, DescriptionDescriptor
from uuid import uuid4

class Task:
    task_id: int = IdDescriptor()
    description: str = DescriptionDescriptor()
    priority: int = PriorityDescriptor()
    status: str = StatusDescriptor()
    created_at: datetime = CreationDateDescriptor()

    def __init__(self, description: str, task_id: int = uuid4().int, status: str = allowed_statuses[0], created_at: datetime = datetime.now(), priority: int = 1) -> None:
        self.created_at = created_at
        self.description = description
        self.task_id = task_id
        self.priority = priority
        self.status = status

    @property
    def is_ready(self) -> bool:
        return datetime.now() - self.created_at > timedelta(seconds=60)
