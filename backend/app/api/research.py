from fastapi import APIRouter
from app.agents.research_agent import research

router = APIRouter(prefix="/research", tags=["research"])

@router.get("/")
def get_research(topic: str):
    return {"research": research(topic)}
