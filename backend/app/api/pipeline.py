from fastapi import APIRouter
from app.agents.script_writer import generate_script

router = APIRouter(prefix="/pipeline", tags=["pipeline"])

@router.get("/")
def create_content(topic: str):
    script = generate_script(topic)

    return {
        "topic": topic,
        "script": script,
        "status": "created"
    }
