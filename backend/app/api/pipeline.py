from fastapi import APIRouter
from app.pipelines.project_pipeline import build_project

router = APIRouter(
    prefix="/pipeline",
    tags=["pipeline"]
)


@router.get("/")
def create_content(topic: str):

    project = build_project(topic)

    return {
        "status": "completed",
        "project": project
    }
