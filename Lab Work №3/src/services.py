from interfaces import IRemarkReader, IRemarkWriter, ITaskPublisher

# DRY: Выносим повторяющуюся логику проверки (например, пустой проект) в отдельный метод
class AnalysisService:
    def __init__(self, reader: IRemarkReader, writer: IRemarkWriter, publisher: ITaskPublisher):
        # DIP: Мы зависим от абстракций (интерфейсов), а не от конкретных классов
        self.reader = reader
        self.writer = writer
        self.publisher = publisher

    def process_new_remarks(self, project_id: int, raw_remarks: list) -> str:
        if not self._is_valid_project(project_id):
            raise ValueError("Invalid project ID")

        # Сохраняем сырые данные
        self.writer.save_remarks(raw_remarks)
        
        # Отправляем задачу в NLP Worker
        task_id = self.publisher.publish_analysis_task(project_id)
        return task_id

    def get_dashboard_clusters(self, project_id: int) -> list:
        if not self._is_valid_project(project_id):
            raise ValueError("Invalid project ID")
        
        # В реальности здесь был бы запрос к БД за результатами кластеризации
        return [
            {"id": 1, "name": "Проблемы с трубами", "frequency": 45},
            {"id": 2, "name": "Ошибки в чертежах", "frequency": 30}
        ]

    def _is_valid_project(self, project_id: int) -> bool:
        # DRY: единая точка проверки валидности
        return project_id > 0
