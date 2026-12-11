from fastapi import FastAPI, Depends, HTTPException
from services import AnalysisService
from repositories import PostgresRemarkRepository
from interfaces import ITaskPublisher

app = FastAPI()

class CeleryTaskPublisher(ITaskPublisher):
    def publish_analysis_task(self, project_id: int) -> str:
        print(f"[REDIS] Публикуем задачу в очередь для project_id={project_id}")
        return "task_12345"

# Фабрика зависимостей (DIP)
def get_analysis_service() -> AnalysisService:
    repo = PostgresRemarkRepository()
    publisher = CeleryTaskPublisher()
    return AnalysisService(reader=repo, writer=repo, publisher=publisher)

@app.post("/api/analyze/{project_id}")
def start_analysis(project_id: int, service: AnalysisService = Depends(get_analysis_service)):
    try:
        mock_remarks = [{"id": 10, "text": "Нет доступа"}]
        # В реальности здесь вызов парсера
        task_id = service.process_new_remarks(project_id, mock_remarks)
        return {"status": "accepted", "task_id": task_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
