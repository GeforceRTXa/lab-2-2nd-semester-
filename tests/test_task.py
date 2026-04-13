from datetime import datetime

from src.exceptions.exceptions import InvalidPriorityError, IncorrectDateError, IncorrectTaskIDError
from src.task.task import Task
from src.constants import allowed_statuses

def test_task_description_error():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    try:
        task.description = 1
        assert False
    except TypeError:
        assert True


def test_task_description():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    task.description = "correct"
    assert True


def test_task_status_error():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    try:
        task.status = 123
        assert False
    except TypeError:
        assert True


def test_task_status():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    for status in allowed_statuses:
        task.status = status
    assert True

def test_task_priority():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    for priority in range(1, 11):
        task.priority = priority
    assert True

def test_task_priority_error():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    try:
        task.priority = 11
        assert False
    except InvalidPriorityError:
        assert True

def test_task_priority_error_2():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    try:
        task.priority = "s"
        assert False
    except TypeError:
        assert True

def test_task_created_at():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    try:
        task.created_at = datetime.fromisoformat("2020-10-10")
    except AttributeError:
        assert True

def test_task_id():
    task = Task(task_id=1, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
    try:
        task.id = 1
    except AttributeError:
        assert True

def test_created_at_incorrect():
    try:
        Task(task_id=1, priority=1, description='test', created_at="123", status=allowed_statuses[0])
        assert False
    except TypeError:
        assert True

def test_created_at_incorrect_custom():
    try:
        Task(task_id=1, priority=1, description='test', created_at=datetime.fromisoformat("4000-10-10"),
             status=allowed_statuses[0])
        assert False
    except IncorrectDateError:
        assert True

def test_task_id_incorrect():
    try:
        Task(task_id=-5, priority=1, description='test', created_at=datetime.now(), status=allowed_statuses[0])
        assert False
    except IncorrectTaskIDError:
        assert True
