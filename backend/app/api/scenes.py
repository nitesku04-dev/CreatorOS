from fastapi import APIRouter
from app.agents.scene_planner import create_scenes

router = APIRouter(prefix="/scenes", tags=["scenes"])

@router.get("/")
def generate_scenes(script: str):
    return {
        "scenes": create_scenes(script)
    }
