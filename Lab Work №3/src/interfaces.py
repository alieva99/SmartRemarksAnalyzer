from abc import ABC, abstractmethod
from typing import List
from models import Remark

# ISP: Разделяем интерфейсы на чтение и запись (чтобы не пихать всё в один огромный класс)
class IRemarkReader(ABC):
    @abstractmethod
    def get_remarks_by_project(self, project_id: int) -> List[Remark]:
        pass

class IRemarkWriter(ABC):
    @abstractmethod
    def save_remarks(self, remarks: List[Remark]) -> None:
        pass

# DIP: Абстракция для отправки задач в Redis, чтобы сервис не зависел от Celery напрямую
class ITaskPublisher(ABC):
    @abstractmethod
    def publish_analysis_task(self, project_id: int) -> str:
        pass
