from interfaces import IRemarkReader, IRemarkWriter
from models import Remark

# SRP: Класс отвечает только за сохранение/чтение из БД (PostgreSQL)
class PostgresRemarkRepository(IRemarkReader, IRemarkWriter):
    def get_remarks_by_project(self, project_id: int) -> list[Remark]:
        # Имитация SQL-запроса: SELECT * FROM remarks WHERE project_id = X
        print(f"[DB] SELECT remarks WHERE project_id={project_id}")
        return [Remark(id=1, project_id=project_id, text_content="Не указан диаметр трубы")]

    def save_remarks(self, remarks: list[Remark]) -> None:
        # Имитация SQL-запроса: INSERT INTO remarks ...
        print(f"[DB] INSERT {len(remarks)} remarks")

# LSP: Если мы сделаем фейковый репозиторий для тестов, он будет подставляться вместо реального без поломки кода.
class InMemoryRemarkRepository(IRemarkReader, IRemarkWriter):
    def __init__(self):
        self.db = []
    def get_remarks_by_project(self, project_id: int) -> list[Remark]:
        return [r for r in self.db if r.project_id == project_id]
    def save_remarks(self, remarks: list[Remark]) -> None:
        self.db.extend(remarks)
