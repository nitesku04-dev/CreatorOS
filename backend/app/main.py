from fastapi import FastAPI

from app.api.script import router as script_router
from app.api.research import router as research_router
from app.api.pipeline import router as pipeline_router
from app.api.scenes import router as scenes_router
from app.api.image import router as image_router


app = FastAPI(title="CreatorOS")


app.include_router(script_router)
app.include_router(research_router)
app.include_router(pipeline_router)
app.include_router(scenes_router)
app.include_router(image_router)


@app.get("/")
def root():
    return {"status": "running"}
