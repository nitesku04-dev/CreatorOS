from fastapi import APIRouter
from app.agents.image_agent import generate_image

router = APIRouter(
    prefix="/image",
    tags=["image"]
)


@router.get("/")
def create_image(prompt:str):

    result = generate_image(prompt)

    return {
        "status":"queued",
        "result":result
    }
