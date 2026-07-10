from fastapi import FastAPI
from app.api.script import router as script_router
from app.api.research import router as research_router
from app.api.pipeline import router as pipeline_router

app = FastAPI(title="CreatorOS")

app.include_router(script_router)
app.include_router(research_router)
app.include_router(pipeline_router)

@app.get("/")
def root():
    return {"status": "running"}
