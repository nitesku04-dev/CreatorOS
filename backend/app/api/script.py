from fastapi import APIRouter
from app.agents.script_writer import generate_script

router = APIRouter(prefix="/script", tags=["script"])

@router.get("/")
def create_script(topic: str):
    return {"script": generate_script(topic)}
