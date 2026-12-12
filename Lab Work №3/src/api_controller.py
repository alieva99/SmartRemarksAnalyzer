from fastapi import FastAPI, Depends, HTTPException
from services import AnalysisService
from repositories import PostgresRemarkRepository
from interfaces import ITaskPublisher
import httpx

app = FastAPI()

class CeleryTaskPublisher(ITaskPublisher):
    def publish_analysis_task(self, project_id: int) -> str:
        print(f"[REDIS] Публикуем задачу в очередь для project_id={project_id}")
        return "task_12345"

class PilotClient:
    def fetch_registry_from_pilot(self, project_id: int) -> dict:
        # Имитация запроса к API Pilot-ICE
        print(f"[PILOT-ICE] Запрос реестра для проекта {project_id}")
        return {"status": "success", "file_name": "pilot_registry_123.xlsx"}

# Фабрика зависимостей (DIP)
def get_analysis_service() -> AnalysisService:
    repo = PostgresRemarkRepository()
    publisher = CeleryTaskPublisher()
    return AnalysisService(reader=repo, writer=repo, publisher=publisher)

# 1. UploadController
@app.post("/api/analyze/{project_id}")
def start_analysis(project_id: int, service: AnalysisService = Depends(get_analysis_service)):
    try:
        mock_remarks = [{"id": 10, "text": "Нет доступа"}]
        task_id = service.process_new_remarks(project_id, mock_remarks)
        return {"status": "accepted", "task_id": task_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# 2. DashboardController
@app.get("/api/dashboard/{project_id}")
def get_dashboard_data(project_id: int, service: AnalysisService = Depends(get_analysis_service)):
    try:
        clusters = service.get_dashboard_clusters(project_id)
        return {"project_id": project_id, "clusters": clusters}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# 3. Pilot Integration
@app.post("/api/sync-pilot/{project_id}")
def sync_from_pilot(project_id: int):
    client = PilotClient()
    result = client.fetch_registry_from_pilot(project_id)
    return {"status": "synced", "details": result}
